#!/usr/bin/env python3
"""
run-capacity.py: measure TeaStore's capacity with N instances of the WebUI service.

    python3 run-capacity.py --instances 2

What it does:
  1. scales the WebUI service to N instances (docker compose ... --scale webui=N) and waits
     until every instance answers
  2. warms the store up, unless --no-warmup is given
  3. runs k6 with closed load at saturation and reads each container's processor time
  4. prints the capacity (completed pages per second), the response time at saturation,
     and each service's utilization; appends "N,capacity" to out/usl.csv

Then fit the law:    python3 ../../topics/code/scalability/usl.py out/usl.csv
(or wherever you saved usl.py).
"""
import argparse
import csv
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
COMPOSE = ["docker", "compose", "-f", str(HERE.parent / "teastore" / "docker-compose.yaml"),
           "-f", str(HERE / "scale.yaml")]
NETWORK = "teastore_default"
SINGLE = ["auth", "persistence", "db", "image", "recommender", "registry"]


def sh(cmd, check=True):
    out = subprocess.run(cmd, capture_output=True, text=True)
    if check and out.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd)}\n{out.stderr[-1500:]}")
    return out.stdout


def containers(service):
    names = sh(COMPOSE + ["ps", "--format", "{{.Name}}", service]).split()
    return sorted(names)


def cpu_seconds(name):
    for line in sh(["docker", "exec", name, "cat", "/sys/fs/cgroup/cpu.stat"]).splitlines():
        if line.startswith("usage_usec"):
            return int(line.split()[1]) / 1e6
    sys.exit(f"{name}: no usage_usec in cpu.stat")


def k6(vus, seconds):
    summary = HERE / "out" / "summary.json"
    if summary.exists():
        summary.unlink()
    sh(["docker", "run", "--rm", "--network", NETWORK, "--user", "0",
        "-e", f"VUS={vus}", "-e", f"DURATION={seconds}s",
        "-v", f"{HERE}:/lab", "grafana/k6", "run", "--quiet", "/lab/capacity.js"], check=False)
    if not summary.exists():
        sys.exit("k6 did not produce a summary")
    return json.loads(summary.read_text())["metrics"]


def wait_ready(names):
    """Every WebUI instance must serve a product page."""
    deadline = time.time() + 240
    for name in names:
        while True:
            out = subprocess.run(["docker", "run", "--rm", "--network", NETWORK, "curlimages/curl", "-s", "-o",
                                  "/dev/null", "-w", "%{http_code}", "-m", "10",
                                  f"http://{name}:8080/tools.descartes.teastore.webui/product?id=7"],
                                 capture_output=True, text=True)
            if out.stdout.strip() == "200":
                break
            if time.time() > deadline:
                sys.exit(f"{name} did not become ready")
            time.sleep(5)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--instances", type=int, required=True)
    ap.add_argument("--vus", type=int, default=0, help="virtual users; default 24 per instance")
    ap.add_argument("--duration", type=int, default=60)
    ap.add_argument("--no-warmup", action="store_true")
    ap.add_argument("--discard", action="store_true", help="do not record this run in out/usl.csv and out/capacity.csv")
    args = ap.parse_args()
    n = args.instances
    vus = args.vus or 24 * n
    (HERE / "out").mkdir(exist_ok=True)

    sh(COMPOSE + ["up", "-d", "--scale", f"webui={n}"])
    web = containers("webui")
    if len(web) != n:
        sys.exit(f"expected {n} WebUI instances, found {len(web)}")
    wait_ready(web)
    if not args.no_warmup:
        print(f"warming up {n} instance(s) for 90 s ...", flush=True)
        k6(vus, 90)

    names = web + [f"teastore-{s}-1" for s in SINGLE]
    before = {c: cpu_seconds(c) for c in names}
    t0 = time.time()
    m = k6(vus, args.duration)
    elapsed = time.time() - t0
    after = {c: cpu_seconds(c) for c in names}

    pages = m["http_reqs"]["values"]["count"]
    failed = m["http_req_failed"]["values"]["rate"]
    dur = m["http_req_duration"]["values"]
    capacity = pages / args.duration
    print(f"{n} WebUI instance(s), {vus} virtual users, {args.duration} s: "
          f"capacity {capacity:.1f} pages per second; failed {100 * failed:.1f}%")
    print(f"response time at saturation (ms): mean {dur['avg']:.1f}  median {dur['med']:.1f}  p99 {dur['p(99)']:.1f}")
    print("container                      U")
    for c in names:
        print(f"{c:28s} {(after[c] - before[c]) / elapsed:5.2f}")

    if args.discard:
        return
    with (HERE / "out" / "usl.csv").open("a", newline="") as f:
        csv.writer(f).writerow([n, round(capacity, 1)])
    row = {"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "instances": n, "vus": vus, "capacity": round(capacity, 2),
           "failed": round(failed, 4), "mean": round(dur["avg"], 1), "p99": round(dur["p(99)"], 1)}
    web_u = [(after[c] - before[c]) / elapsed for c in web]
    row["U_webui_mean"] = round(sum(web_u) / len(web_u), 3)
    for s in SINGLE:
        c = f"teastore-{s}-1"
        row[f"U_{s}"] = round((after[c] - before[c]) / elapsed, 3)
    detail = HERE / "out" / "capacity.csv"
    new = not detail.exists()
    with detail.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(row))
        if new:
            w.writeheader()
        w.writerow(row)


if __name__ == "__main__":
    main()
