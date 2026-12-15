#!/usr/bin/env python3
"""
run-test.py: one load-test run against TeaStore, with each service's processor time.

    python3 run-test.py --rate 20 --duration 60

What it does:
  1. reads each TeaStore container's cumulative processor time (from its cgroup)
  2. runs k6 in a container on TeaStore's network: open load on the product page
  3. reads the processor time again
  4. prints throughput, the response-time distribution, and for each service its
     utilization U and its demand per page, D = processor time / pages  (the utilization
     law read backwards). "Held back" is the time a container's threads spent stopped
     because the container had used up its processor limit.

A service uses some processor time even with no requests (heartbeats, housekeeping).
Measure that first, with no load:

    python3 run-test.py --rate 0 --duration 30

It is stored in out/idle.json, and later runs subtract it before computing the demand.

Needs: Docker, TeaStore running (labs/teastore), Python 3. k6 runs from the grafana/k6
image, so nothing else is installed. Results are appended to out/runs.csv.
"""
import argparse
import csv
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERVICES = ["webui", "auth", "persistence", "db", "image", "recommender", "registry"]
NETWORK = "teastore_default"


def cpu_seconds(service, field="usage_usec"):
    """Cumulative processor time a container has used, in seconds.
    With field="throttled_usec": the time it was held back by its processor limit."""
    name = f"teastore-{service}-1"
    out = subprocess.run(["docker", "exec", name, "cat", "/sys/fs/cgroup/cpu.stat"],
                         capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(f"cannot read processor time of {name}: is TeaStore running?\n{out.stderr}")
    for line in out.stdout.splitlines():
        if line.startswith(field):
            return int(line.split()[1]) / 1e6
    if field != "usage_usec":
        return 0.0
    sys.exit(f"{name}: no usage_usec in cpu.stat (cgroup v1?)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rate", type=int, required=True, help="pages per second")
    ap.add_argument("--duration", type=int, default=60, help="seconds")
    ap.add_argument("--script", default="product-page.js")
    ap.add_argument("--label", default="", help="a note stored with the run")
    args = ap.parse_args()

    (HERE / "out").mkdir(exist_ok=True)
    summary = HERE / "out" / "summary.json"
    if summary.exists():
        summary.unlink()

    idle_file = HERE / "out" / "idle.json"
    if args.rate == 0:
        before = {s: cpu_seconds(s) for s in SERVICES}
        t0 = time.time()
        time.sleep(args.duration)
        elapsed = time.time() - t0
        idle = {s: (cpu_seconds(s) - before[s]) / elapsed for s in SERVICES}
        idle_file.write_text(json.dumps(idle, indent=1))
        print(f"no load for {args.duration} s: idle utilization per service")
        for s in SERVICES:
            print(f"{s:12s} {idle[s]:6.3f}")
        return
    idle = json.loads(idle_file.read_text()) if idle_file.exists() else {s: 0.0 for s in SERVICES}

    before = {s: cpu_seconds(s) for s in SERVICES}
    held0 = {s: cpu_seconds(s, "throttled_usec") for s in SERVICES}
    t0 = time.time()
    k6 = subprocess.run(
        ["docker", "run", "--rm", "--network", NETWORK, "--user", "0",
         "-e", f"RATE={args.rate}", "-e", f"DURATION={args.duration}s",
         "-v", f"{HERE}:/lab", "grafana/k6", "run", "--quiet", f"/lab/{args.script}"],
        capture_output=True, text=True)
    elapsed = time.time() - t0
    after = {s: cpu_seconds(s) for s in SERVICES}
    held1 = {s: cpu_seconds(s, "throttled_usec") for s in SERVICES}
    if not summary.exists():
        sys.exit("k6 did not produce a summary:\n" + k6.stdout[-2000:] + k6.stderr[-2000:])

    m = json.loads(summary.read_text())["metrics"]
    dur = m["http_req_duration"]["values"]
    pages = m["http_reqs"]["values"]["count"]
    failed = m["http_req_failed"]["values"]["rate"]
    dropped = m.get("dropped_iterations", {}).get("values", {}).get("count", 0)
    x = pages / args.duration

    print(f"rate asked {args.rate}/s for {args.duration} s; completed {pages} pages, "
          f"throughput {x:.1f}/s; failed {100 * failed:.1f}%; dropped {dropped}")
    print(f"response time (ms): mean {dur['avg']:.1f}  median {dur['med']:.1f}  "
          f"p90 {dur['p(90)']:.1f}  p99 {dur['p(99)']:.1f}  max {dur['max']:.1f}")
    print("service        processor s     U   idle U   demand per page (idle removed)   held back s")
    row = {"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "label": args.label, "rate": args.rate,
           "duration": args.duration, "pages": pages, "throughput": round(x, 2),
           "failed": round(failed, 4), "dropped": dropped,
           "mean": round(dur["avg"], 2), "median": round(dur["med"], 2),
           "p90": round(dur["p(90)"], 2), "p99": round(dur["p(99)"], 2), "max": round(dur["max"], 2)}
    total = 0.0
    for s in SERVICES:
        used = after[s] - before[s]
        u = used / elapsed
        d = 1000.0 * max(0.0, used - idle[s] * elapsed) / pages if pages else 0.0
        total += d
        held = held1[s] - held0[s]
        print(f"{s:12s} {used:11.2f}  {u:5.2f}  {idle[s]:6.3f}  {d:9.2f} ms {held:27.1f}")
        row[f"held_{s}"] = round(held, 2)
        row[f"U_{s}"] = round(u, 3)
        row[f"D_{s}"] = round(d, 3)
    print(f"{'sum':12s} {'':11s}  {'':5s}  {'':6s}  {total:9.2f} ms")

    runs = HERE / "out" / "runs.csv"
    new = not runs.exists()
    with runs.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(row))
        if new:
            w.writeheader()
        w.writerow(row)


if __name__ == "__main__":
    main()
