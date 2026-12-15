"""
compare.py: comparing two measurements when every run differs.

A load test is run against two configurations of the same service. Configuration P is the
baseline; configuration Q has a larger database connection pool. One RUN yields one number:
the median response time of that run, in milliseconds. Runs differ from one another because
the machine, the network and the data are never in exactly the same state.

Part 1  one run of each: how often the comparison points the wrong way
Part 2  ten runs of each: mean, standard deviation, standard error, confidence interval
Part 3  the difference Q - P with a confidence interval, at 5, 10 and 30 runs; effect size
Part 4  how many runs a wanted precision needs
Part 5  checking the method: how often a 95% interval contains the true difference
Part 6  a confound: the machine speeds up during the session, and the order of runs decides the answer
Part 7  an ordinal scale: why a mean of severity ratings misleads

    python3 compare.py
"""
import math
import random
import statistics

SEED = 555            # fixed, so the output is reproducible
TRUE_P = 40.0         # true median response time of configuration P, ms
TRUE_Q = 38.0         # true median response time of configuration Q, ms (5% lower)
RUN_SD = 2.0          # run-to-run standard deviation, ms
DRIFT_PER_RUN = 0.4   # part 6: each later run is this much faster, ms

# Two-sided 95% critical values of Student's t distribution, by degrees of freedom.
T95 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228,
       11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131, 16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093,
       20: 2.086, 58: 2.002}


def t95(df):
    """The critical value for df degrees of freedom; between table rows, the next lower row (slightly wide)."""
    return T95[max(k for k in T95 if k <= df)]


def one_run(rng, true_value):
    """The median response time one load-test run reports."""
    return rng.gauss(true_value, RUN_SD)


def runs(rng, true_value, n):
    return [one_run(rng, true_value) for _ in range(n)]


def mean_ci(xs):
    """Mean, standard deviation, standard error and 95% confidence half-width of one sample."""
    n = len(xs)
    m = statistics.mean(xs)
    s = statistics.stdev(xs)
    se = s / math.sqrt(n)
    return m, s, se, T95[n - 1] * se


def diff_ci(p, q):
    """Difference of means q - p, its 95% half-width (equal sample sizes, pooled), and Cohen's d."""
    n = len(p)
    d = statistics.mean(q) - statistics.mean(p)
    pooled = math.sqrt((statistics.variance(p) + statistics.variance(q)) / 2)
    half = T95[2 * n - 2] * pooled * math.sqrt(2 / n)
    return d, half, d / pooled


def welch_ci(p, q):
    """Difference of means q - p and its 95% half-width WITHOUT assuming equal variances (Welch).
    The degrees of freedom come from the Welch-Satterthwaite formula, rounded down."""
    vp, vq = statistics.variance(p) / len(p), statistics.variance(q) / len(q)
    df = (vp + vq) ** 2 / (vp ** 2 / (len(p) - 1) + vq ** 2 / (len(q) - 1))
    return statistics.mean(q) - statistics.mean(p), t95(int(df)) * math.sqrt(vp + vq), int(df)


def paired_ci(p, q):
    """Mean and 95% half-width of the differences q[i] - p[i] of runs made in pairs."""
    d = [b - a for a, b in zip(p, q)]
    m, _, _, half = mean_ci(d)
    return m, half


def wrong_way(trials=100_000):
    """Fraction of single-run comparisons in which Q looks slower than P."""
    rng = random.Random(SEED)
    wrong = 0
    for _ in range(trials):
        if one_run(rng, TRUE_Q) > one_run(rng, TRUE_P):
            wrong += 1
    return wrong / trials


def sample(n):
    """The first n of 30 runs of P and of 30 runs of Q; the same 30 every time."""
    rng = random.Random(SEED)
    p, q = runs(rng, TRUE_P, 30), runs(rng, TRUE_Q, 30)
    return p[:n], q[:n]


def runs_needed(half_width):
    """Runs per configuration for a 95% interval on the difference no wider than +/- half_width."""
    return math.ceil(2 * (1.96 * RUN_SD / half_width) ** 2)


def coverage(n=10, trials=10_000):
    """Fraction of repeated experiments whose 95% interval contains the true difference."""
    rng = random.Random(SEED)
    hits = 0
    for _ in range(trials):
        d, half, _ = diff_ci(runs(rng, TRUE_P, n), runs(rng, TRUE_Q, n))
        if d - half <= TRUE_Q - TRUE_P <= d + half:
            hits += 1
    return hits / trials


def drift_session(order):
    """Part 6: P and Q are IDENTICAL (both 40 ms). Run k of the session is k * DRIFT_PER_RUN faster."""
    rng = random.Random(SEED)
    p, q, log = [], [], []
    for k, which in enumerate(order):
        value = one_run(rng, TRUE_P) - k * DRIFT_PER_RUN
        (p if which == "P" else q).append(value)
        log.append((k + 1, which, value))
    return p, q, log


def bootstrap(p, q, resamples=10_000):
    """A 95% interval for the difference of means by resampling the runs with replacement."""
    rng = random.Random(SEED)
    ds = []
    for _ in range(resamples):
        ds.append(statistics.mean(rng.choices(q, k=len(q))) - statistics.mean(rng.choices(p, k=len(p))))
    ds.sort()
    return ds[int(0.025 * resamples)], ds[int(0.975 * resamples) - 1]


def main():
    print(f"True values: P {TRUE_P:.1f} ms, Q {TRUE_Q:.1f} ms, difference {TRUE_Q - TRUE_P:+.1f} ms; "
          f"run-to-run standard deviation {RUN_SD:.1f} ms")
    print()
    print("Part 1: one run of each")
    print(f"  Q looks slower than P in {100 * wrong_way():.1f}% of 100,000 single-run comparisons")
    print()

    p, q = sample(10)
    print("Part 2: ten runs of each (ms)")
    for name, xs in (("P", p), ("Q", q)):
        m, s, se, half = mean_ci(xs)
        print(f"  {name}: " + " ".join(f"{x:5.1f}" for x in xs))
        print(f"     mean {m:.2f}  sd {s:.2f}  standard error {se:.2f}  95% interval {m - half:.2f} to {m + half:.2f}")
    print(f"  fastest P run {min(p):.1f}, slowest Q run {max(q):.1f}")
    print()

    print("Part 3: the difference Q - P")
    print("  runs each   difference   95% interval        Cohen's d   contains 0?")
    for n in (5, 10, 30):
        pn, qn = sample(n)
        d, half, cohen = diff_ci(pn, qn)
        zero = "yes" if d - half <= 0 <= d + half else "no"
        print(f"  {n:9d}   {d:+10.2f}   {d - half:+6.2f} to {d + half:+6.2f}   {cohen:+9.2f}   {zero}")
    lo, hi = bootstrap(p, q)
    d10 = statistics.mean(q) - statistics.mean(p)
    print(f"  bootstrap, 10 runs each: {lo:+.2f} to {hi:+.2f}")
    dw, halfw, df = welch_ci(p, q)
    print(f"  Welch (variances not assumed equal), 10 runs each: {dw - halfw:+.2f} to {dw + halfw:+.2f}, {df} degrees of freedom")
    print(f"  relative change at 10 runs: {100 * d10 / statistics.mean(p):+.1f}%")
    print()

    print("Part 4: runs per configuration for a 95% interval of the difference within +/- w")
    for w in (2.0, 1.0, 0.5):
        print(f"  w = {w:.1f} ms: {runs_needed(w)} runs")
    print()

    print("Part 5: 10,000 repeated experiments of 10 runs each")
    print(f"  the 95% interval contains the true difference in {100 * coverage():.1f}% of them")
    print()

    print(f"Part 6: P and Q identical at {TRUE_P:.1f} ms; each later run is {DRIFT_PER_RUN:.1f} ms faster")
    orders = {"all P, then all Q": ["P"] * 10 + ["Q"] * 10,
              "alternating P Q P Q": ["P", "Q"] * 10}
    rng = random.Random(SEED)
    shuffled = ["P"] * 10 + ["Q"] * 10
    rng.shuffle(shuffled)
    orders["random order"] = shuffled
    for name, order in orders.items():
        dp, dq, _ = drift_session(order)
        d, half, _ = diff_ci(dp, dq)
        print(f"  {name:20s} difference {d:+.2f} ms, 95% interval {d - half:+.2f} to {d + half:+.2f}")
    dp, dq, _ = drift_session(orders["alternating P Q P Q"])
    d, half = paired_ci(dp, dq)
    print(f"  alternating, in pairs  difference {d:+.2f} ms, 95% interval {d - half:+.2f} to {d + half:+.2f}"
          f"   (each Q minus the P just before it; expect {-DRIFT_PER_RUN:+.1f})")
    print("  random order used: " + "".join(shuffled))
    print()

    print("Part 7: severity of the open defects in two modules (1 = cosmetic ... 5 = data loss)")
    for name, xs in (("module X", [1, 1, 1, 1, 5]), ("module Y", [2, 2, 2, 2, 2])):
        print(f"  {name}: {xs}  mean {statistics.mean(xs):.1f}  median {statistics.median(xs)}  worst {max(xs)}")


if __name__ == "__main__":
    main()
