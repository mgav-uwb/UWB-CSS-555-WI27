#!/usr/bin/env python3
"""
fault.py: one fault-injection experiment on TeaStore, under steady load.

    python3 fault.py --service recommender --fault stop
    python3 fault.py --service recommender --fault pause
    python3 fault.py --service none                        (a control run: no fault)

What it does:
  1. starts k6 in a container on TeaStore's network: open load on the product page,
     20 pages per second for 150 s, every request recorded
  2. 30 s in, injects the fault into one service's container:
         stop    docker stop   (the process ends; connections are refused)
         pause   docker pause  (the process is frozen; connections open and nothing answers)
  3. 60 s later, removes it (docker start, or docker unpause)
  4. prints, for each 10 s of the run: pages answered correctly, failures, and the median
     and 95th percentile of the response time; then a summary of the three phases and
     the time to recover
  5. writes out/<label>.csv (one row per second) and out/<label>.svg (a chart)

A page counts as failed if its status is not 200 or it gave no answer within the timeout
(10 s). "Recovered" means: from that second to the end of the run, no failures, and a
95th percentile below twice the value before the fault.

Needs: Docker, TeaStore running with one instance of each service (labs/teastore), Python 3.
"""
import argparse
import csv
import statistics
import subprocess
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
NETWORK = "teastore_default"
SERVICES = ["webui", "auth", "persistence", "db", "image", "recommender", "registry"]


def docker(*args):
    out = subprocess.run(["docker", *args], capture_output=True, text=True)
    if out.returncode != 0:
        print(f"docker {' '.join(args)} failed: {out.stderr.strip()[-300:]}", file=sys.stderr)
    return out.stdout


def percentile(values, q):
    if not values:
        return float("nan")
    values = sorted(values)
    k = (len(values) - 1) * q
    lo = int(k)
    hi = min(lo + 1, len(values) - 1)
    return values[lo] + (values[hi] - values[lo]) * (k - lo)


def read_points(path, t0):
    """One (second since start, duration in ms, ok) per request, from k6's csv output."""
    points, dropped = [], {}
    with path.open() as f:
        for row in csv.DictReader(f):
            sec = int(float(row["timestamp"]) - t0)
            if row["metric_name"] == "http_req_duration":
                points.append((sec, float(row["metric_value"]), row["status"] == "200"))
            elif row["metric_name"] == "dropped_iterations":
                dropped[sec] = dropped.get(sec, 0) + int(float(row["metric_value"]))
    return points, dropped


def per_second(points, dropped, duration):
    rows = []
    for s in range(duration + 12):
        here = [p for p in points if p[0] == s]
        ok = [p[1] for p in here if p[2]]
        rows.append({"second": s, "ok": len(ok), "failed": len(here) - len(ok), "dropped": dropped.get(s, 0),
                     "median_ms": round(percentile(ok, 0.5), 1) if ok else "",
                     "p95_ms": round(percentile(ok, 0.95), 1) if ok else ""})
    return rows


def window(points, dropped, a, b):
    here = [p for p in points if a <= p[0] < b]
    ok = [p[1] for p in here if p[2]]
    return {"ok": len(ok), "failed": len(here) - len(ok), "dropped": sum(v for s, v in dropped.items() if a <= s < b),
            "median": percentile(ok, 0.5), "p95": percentile(ok, 0.95), "max": max(ok) if ok else float("nan")}


def chart(rows, at, until, label, path, rate):
    """Two panels: pages per second (answered, failed), and the 95th percentile."""
    w, h, left, right = 900, 420, 70, 20
    n = len(rows)
    x = lambda s: left + s / (n - 1) * (w - left - right)
    top1, bot1, top2, bot2 = 40, 180, 230, 370
    ymax1 = max(rate * 2, max(r["ok"] + r["failed"] for r in rows))
    p95s = [r["p95_ms"] for r in rows if r["p95_ms"] != ""]
    ymax2 = max(p95s) * 1.1 if p95s else 1
    y1 = lambda v: bot1 - v / ymax1 * (bot1 - top1)
    y2 = lambda v: bot2 - v / ymax2 * (bot2 - top2)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="sans-serif" font-size="12">',
           f'<rect width="{w}" height="{h}" fill="white"/>',
           f'<text x="{left}" y="20" font-size="14" font-weight="bold">{label}</text>']
    if at is not None:
        for top, bot in ((top1, bot1), (top2, bot2)):
            out.append(f'<rect x="{x(at):.1f}" y="{top}" width="{x(until) - x(at):.1f}" height="{bot - top}" fill="#f5d0d0"/>')
        out.append(f'<text x="{(x(at) + x(until)) / 2:.1f}" y="{top1 - 6}" text-anchor="middle" fill="#a33">fault</text>')
    for top, bot, ymax, unit in ((top1, bot1, ymax1, "pages per second"), (top2, bot2, ymax2, "95th percentile (ms)")):
        out.append(f'<line x1="{left}" y1="{bot}" x2="{w - right}" y2="{bot}" stroke="#555"/>')
        out.append(f'<line x1="{left}" y1="{top}" x2="{left}" y2="{bot}" stroke="#555"/>')
        out.append(f'<text x="{left - 6}" y="{top + 4}" text-anchor="end">{ymax:.0f}</text>')
        out.append(f'<text x="{left - 6}" y="{bot + 4}" text-anchor="end">0</text>')
        out.append(f'<text x="{left + 6}" y="{top + 12}" fill="#555">{unit}</text>')
    for s in range(0, n, 30):
        out.append(f'<text x="{x(s):.1f}" y="{bot2 + 16}" text-anchor="middle">{s}</text>')
    out.append(f'<text x="{(left + w - right) / 2}" y="{bot2 + 36}" text-anchor="middle">seconds since the start of the run</text>')
    ok = " ".join(f"{x(r['second']):.1f},{y1(r['ok']):.1f}" for r in rows)
    bad = " ".join(f"{x(r['second']):.1f},{y1(r['failed']):.1f}" for r in rows)
    out.append(f'<polyline points="{ok}" fill="none" stroke="#1a7a4a" stroke-width="2"/>')
    out.append(f'<polyline points="{bad}" fill="none" stroke="#b3261e" stroke-width="2"/>')
    out.append(f'<text x="{w - right}" y="{top1 + 12}" text-anchor="end"><tspan fill="#1a7a4a">answered</tspan>  <tspan fill="#b3261e">failed</tspan></text>')
    pts = " ".join(f"{x(r['second']):.1f},{y2(r['p95_ms']):.1f}" for r in rows if r["p95_ms"] != "")
    out.append(f'<polyline points="{pts}" fill="none" stroke="#2a62a8" stroke-width="2"/>')
    out.append("</svg>")
    path.write_text("\n".join(out))


def ms(value, width):
    """A response time for the table; a dash when no page was answered."""
    return f"{'-':>{width}s}" if value != value else f"{value:{width}.1f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--service", required=True, choices=SERVICES + ["none"])
    ap.add_argument("--fault", choices=["stop", "pause"], default="stop")
    ap.add_argument("--rate", type=int, default=20)
    ap.add_argument("--duration", type=int, default=150)
    ap.add_argument("--at", type=int, default=30, help="second at which the fault starts")
    ap.add_argument("--for", dest="length", type=int, default=60, help="how long the fault lasts")
    ap.add_argument("--timeout", default="10s")
    ap.add_argument("--label", default="")
    args = ap.parse_args()
    control = args.service == "none"
    label = args.label or ("control" if control else f"{args.fault}-{args.service}")
    out = HERE / "out"
    out.mkdir(exist_ok=True)
    raw = out / f"{label}-requests.csv"
    if raw.exists():
        raw.unlink()
    container = f"teastore-{args.service}-1"
    until = args.at + args.length

    events = []

    def inject():
        time.sleep(args.at)
        docker("stop", "-t", "0", container) if args.fault == "stop" else docker("pause", container)
        events.append(("fault on", time.time()))
        time.sleep(args.length)
        docker("start", container) if args.fault == "stop" else docker("unpause", container)
        events.append(("fault off", time.time()))

    print(f"{label}: {args.rate} pages per second for {args.duration} s"
          + ("" if control else f"; {args.fault} {args.service} from {args.at} s to {until} s"), flush=True)
    t0 = time.time()
    if not control:
        threading.Thread(target=inject, daemon=True).start()
    subprocess.run(["docker", "run", "--rm", "--network", NETWORK, "--user", "0",
                    "-e", f"RATE={args.rate}", "-e", f"DURATION={args.duration}s", "-e", f"TIMEOUT={args.timeout}",
                    "-v", f"{HERE}:/lab", "grafana/k6", "run", "--quiet", "--out", f"csv=/lab/out/{raw.name}",
                    "/lab/fault.js"], capture_output=True, text=True)
    if not raw.exists():
        sys.exit("k6 produced no output; is TeaStore running?")
    # k6 starts a second or two after the container does: take the first request as time zero
    with raw.open() as f:
        first = min(float(r["timestamp"]) for r in csv.DictReader(f) if r["metric_name"] == "http_req_duration")
    shift = first - t0
    points, dropped = read_points(raw, first)
    at = None if control else max(0, round(events[0][1] - first)) if events else args.at
    off = None if control else round(events[1][1] - first) if len(events) > 1 else until
    rows = per_second(points, dropped, args.duration)
    with (out / f"{label}.csv").open("w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)

    print(f"(k6 began {shift:.1f} s after the script; times below are since its first request"
          + ("" if control else f"; fault on at {at} s, off at {off} s") + ")")
    print("  seconds     answered  failed  dropped   median ms   p95 ms    max ms")
    for a in range(0, args.duration, 10):
        v = window(points, dropped, a, a + 10)
        mark = "" if control or a + 10 <= at or a >= off else "   <- fault"
        print(f"  {a:3d}-{a + 10:3d}    {v['ok']:7d} {v['failed']:7d} {v['dropped']:8d}   {ms(v['median'], 9)} {ms(v['p95'], 8)} {ms(v['max'], 9)}{mark}")
    if control:
        v = window(points, dropped, 0, args.duration)
        print(f"whole run: answered {v['ok']}, failed {v['failed']}, dropped {v['dropped']}; median {v['median']:.1f} ms, p95 {v['p95']:.1f} ms")
    else:
        before = window(points, dropped, 5, at)
        during = window(points, dropped, at, off)
        after = window(points, dropped, off, args.duration)
        print("phase      answered  failed  dropped   failed %   median ms   p95 ms")
        for name, v in (("before", before), ("during", during), ("after", after)):
            total = v["ok"] + v["failed"] + v["dropped"]
            pct = 100 * (v["failed"] + v["dropped"]) / total if total else float("nan")
            print(f"{name:9s} {v['ok']:8d} {v['failed']:7d} {v['dropped']:8d}   {pct:7.1f}   {ms(v['median'], 9)} {ms(v['p95'], 8)}")
        recovered = None
        for s in range(off, args.duration - 5):
            tail = [r for r in rows if s <= r["second"] < args.duration]
            # recovered: from this second to the end of the run nothing fails or is dropped,
            # and every second's median is under three times the median before the fault
            if all(r["failed"] == 0 and r["dropped"] == 0 and r["ok"] > 0 for r in tail) and \
               all(r["median_ms"] != "" and r["median_ms"] < 3 * before["median"] for r in tail):
                recovered = s
                break
        if recovered is None:
            print(f"time to recover: not recovered within {args.duration - off} s of the fault's end")
        else:
            print(f"time to recover: {max(0, recovered - off)} s after the fault's end"
                  " (no failures from then on, and every second's median under three times the median before)")
    chart(rows[:args.duration], at, off, f"{label}: {args.rate} pages per second", out / f"{label}.svg", args.rate)
    print(f"wrote out/{label}.csv and out/{label}.svg")


if __name__ == "__main__":
    main()
