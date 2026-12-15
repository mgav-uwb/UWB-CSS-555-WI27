#!/usr/bin/env python3
"""
predict.py: from one light run's measured demands, predict the response time at other loads,
and put the prediction beside whatever has been measured.

    python3 predict.py --from-rate 20 --rates 40 60 80 90

Reads out/runs.csv (written by run-test.py), or the file given with --runs. Where a load was
run several times, the median of the runs is used and the range of their means is shown. The model is the
one from the lecture: each service is a single server with random arrivals, visited one after
another, so

    U = X * D          for each service
    R = D / (1 - U)    for each service, added up
    X <= 1 / D_max     the throughput bound

The registry is left out: pages do not pass through it.
"""
import argparse
import csv
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERVICES = ["webui", "auth", "persistence", "db", "image", "recommender"]


def load(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def typical(rows, rate):
    """
    The runs at this rate, reduced to one row: the MEDIAN of every measured column, so that
    one disturbed run does not decide the result. Adds "runs" (how many) and the lowest and
    highest mean response time among them. None if there is no run at this rate.
    """
    hits = [r for r in rows if int(r["rate"]) == rate and r.get("label", "") != "warmup"]
    if not hits:
        return None
    out = {}
    for key in hits[0]:
        try:
            out[key] = statistics.median(float(r[key]) for r in hits)
        except ValueError:
            out[key] = hits[-1][key]
    means = [float(r["mean"]) for r in hits]
    out["runs"], out["mean_low"], out["mean_high"] = len(hits), min(means), max(means)
    return out


def demands(row):
    """Demand per page at each service, in ms, from one run."""
    return {s: float(row[f"D_{s}"]) for s in SERVICES}


def predict(d, rate):
    """Predicted mean response time (ms) at `rate` pages per second, or None past the bound."""
    total = 0.0
    for s in SERVICES:
        u = rate * d[s] / 1000.0
        if u >= 1.0:
            return None
        total += d[s] / (1.0 - u)
    return total


def bound(d):
    worst = max(SERVICES, key=lambda s: d[s])
    if d[worst] <= 0:
        raise SystemExit("every measured demand is zero: the light run served no pages, or ran before "
                         "the store was up. Repeat it.")
    return worst, 1000.0 / d[worst]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-rate", type=int, required=True, help="the light run whose demands to use")
    ap.add_argument("--rates", type=int, nargs="+", required=True, help="loads to predict, pages per second")
    ap.add_argument("--runs", default=str(HERE / "out" / "runs.csv"))
    args = ap.parse_args()

    rows = load(args.runs)
    base = typical(rows, args.from_rate)
    if base is None:
        raise SystemExit(f"no run at {args.from_rate} pages per second in {args.runs}")
    d = demands(base)
    print(f"Demands per page, median of {base['runs']} run(s) at {args.from_rate} pages per second (idle removed):")
    for s in SERVICES:
        print(f"  {s:12s} {d[s]:6.2f} ms")
    worst, limit = bound(d)
    print(f"  sum          {sum(d.values()):6.2f} ms   (measured mean response time at that load: {float(base['mean']):.1f} ms)")
    print(f"Bottleneck: {worst}; throughput bound 1000 / {d[worst]:.2f} = {limit:.0f} pages per second")
    print()
    print("  rate   predicted mean   measured mean (lowest to highest run)   measured p99   U of bottleneck (predicted, measured)   dropped")
    for rate in args.rates:
        p = predict(d, rate)
        m = typical(rows, rate)
        ptxt = f"{p:11.1f} ms" if p is not None else "  past the bound"
        mtxt = (f"{m['mean']:10.1f} ms ({m['mean_low']:7.1f} to {m['mean_high']:7.1f})   {m['p99']:9.1f} ms"
                if m else "          -                                  -   ")
        utxt = f"{rate * d[worst] / 1000.0:.2f}" + (f", {float(m['U_' + worst]):.2f}" if m else "")
        dtxt = f"{float(m.get('dropped', 0)):8.0f}" if m else "       -"
        low_high = m and m["runs"] >= 2 and m["mean_high"] > 1.2 * m["mean_low"]
        print(f"  {rate:4d}   {ptxt}   {mtxt}   {utxt:38s} {dtxt}"
              + ("   <- runs differ by more than a fifth: run this load a third time" if low_high and m["runs"] < 3 else ""))


if __name__ == "__main__":
    main()
