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
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERVICES = ["webui", "auth", "persistence", "db", "image", "recommender", "registry"]
NETWORK = "teastore_default"
K6_IMAGE = "grafana/k6:2.4.0"


def cpu_stat(name):
    """(processor seconds used, seconds held back by the processor limit) of one container, cumulative.
    Reads the control group's counters from inside the container: one call for both numbers.
    Newer systems (cgroup v2) have /sys/fs/cgroup/cpu.stat; older ones (v1) keep the two numbers
    in cpuacct.usage (nanoseconds) and cpu/cpu.stat (throttled_time, nanoseconds)."""
    out = subprocess.run(
        ["docker", "exec", name, "sh", "-c",
         "cat /sys/fs/cgroup/cpu.stat 2>/dev/null; echo ---; "
         "cat /sys/fs/cgroup/cpuacct/cpuacct.usage 2>/dev/null; echo ---; "
         "cat /sys/fs/cgroup/cpu/cpu.stat 2>/dev/null; true"],
        capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(f"cannot read processor time of {name}: is TeaStore running?\n{out.stderr}")
    v2, v1_usage, v1_stat = (out.stdout.split("---") + ["", ""])[:3]
    fields = dict(line.split()[:2] for line in v2.splitlines() if len(line.split()) >= 2)
    if "usage_usec" in fields:
        return int(fields["usage_usec"]) / 1e6, int(fields.get("throttled_usec", 0)) / 1e6
    if v1_usage.strip().isdigit():
        old = dict(line.split()[:2] for line in v1_stat.splitlines() if len(line.split()) >= 2)
        return int(v1_usage.strip()) / 1e9, int(old.get("throttled_time", 0)) / 1e9
    sys.exit(f"{name}: no processor counters found under /sys/fs/cgroup")


def snapshot():
    """Processor counters of every service, read once each."""
    return {s: cpu_stat(f"teastore-{s}-1") for s in SERVICES}


def user_flag():
    """Run k6 as the person running this script, so that out/ is not left owned by root (Linux)."""
    return f"{os.getuid()}:{os.getgid()}" if hasattr(os, "getuid") else "0"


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
        before = snapshot()
        t0 = time.time()
        time.sleep(args.duration)
        elapsed = time.time() - t0
        after = snapshot()
        idle = {s: (after[s][0] - before[s][0]) / elapsed for s in SERVICES}
        idle_file.write_text(json.dumps(idle, indent=1))
        print(f"no load for {args.duration} s: idle utilization per service")
        for s in SERVICES:
            print(f"{s:12s} {idle[s]:6.3f}")
        return
    if idle_file.exists():
        idle = json.loads(idle_file.read_text())
    else:
        idle = {s: 0.0 for s in SERVICES}
        print("note: no out/idle.json, so idle processor time is NOT removed from the demands. "
              "Run with --rate 0 first.", file=sys.stderr)

    before = snapshot()
    t0 = time.time()
    k6 = subprocess.run(
        ["docker", "run", "--rm", "--network", NETWORK, "--user", user_flag(),
         "-e", f"RATE={args.rate}", "-e", f"DURATION={args.duration}s",
         "-v", f"{HERE}:/lab", K6_IMAGE, "run", "--quiet", f"/lab/{args.script}"],
        capture_output=True, text=True)
    elapsed = time.time() - t0
    after = snapshot()
    if not summary.exists():
        sys.exit("k6 did not produce a summary:\n" + k6.stdout[-2000:] + k6.stderr[-2000:])

    report = json.loads(summary.read_text())
    m = report["metrics"]
    # The test itself is shorter than the time k6's container was up (it starts, and it waits for
    # late answers at the end). T is the test; outside it the services are taken to be idle.
    T = report.get("state", {}).get("testRunDurationMs", 1000.0 * args.duration) / 1000.0
    T = min(max(T, 1.0), elapsed)
    dur = m["http_req_duration"]["values"]
    pages = m["http_reqs"]["values"]["count"]
    failed = m["http_req_failed"]["values"]["rate"]
    dropped = m.get("dropped_iterations", {}).get("values", {}).get("count", 0)
    good = round(pages * (1.0 - failed))
    x = good / T

    print(f"rate asked {args.rate}/s for {args.duration} s (the test ran {T:.1f} s); answered correctly {good} of {pages} pages, "
          f"throughput {x:.1f}/s; failed {100 * failed:.1f}%; dropped {dropped}")
    if failed > 0 or dropped:
        print("note: pages failed or were dropped. Throughput counts correct answers only; "
              "the response times and demands below describe an overloaded or broken run.", file=sys.stderr)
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
        used = after[s][0] - before[s][0]
        # U over the test: what was used, less the idle use of the seconds outside the test
        u = max(0.0, used - idle[s] * (elapsed - T)) / T
        # demand per page = (U - idle U) / X, with X counted over ALL pages served, failed ones included
        d = 1000.0 * max(0.0, u - idle[s]) * T / pages if pages else 0.0
        total += d
        held = after[s][1] - before[s][1]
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
