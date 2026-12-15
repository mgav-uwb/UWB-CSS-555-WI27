"""
usl.py: two models of scalability, and a fit of the second to measurements.

Amdahl's law           speedup(N) = 1 / ((1 - p) + p / N)
Universal Scalability  X(N) = lam * N / (1 + sigma * (N - 1) + kappa * N * (N - 1))
Law (Gunther)          sigma: contention, the share of work that must queue for something shared
                       kappa: coherency, the cost of keeping the N workers consistent with each other
                       lam:   throughput of one worker

Part 1  Amdahl's law: speedup against the number of processors, for several parallel fractions
Part 2  Gustafson's view: the same serial fraction when the problem grows with the machine
Part 3  the Universal Scalability Law: three systems, and where each one's throughput peaks
Part 4  fitting: recover sigma and kappa from noisy measurements of a known system
Part 5  how far a fit from few points can be trusted

    python3 usl.py                 the five parts
    python3 usl.py data.csv        fit your own measurements (two columns: N, throughput)
"""
import csv
import math
import random
import sys

SEED = 555   # fixed, so the output is reproducible


def amdahl(p, n):
    """Speedup on n processors when a fraction p of the work can be done in parallel."""
    return 1.0 / ((1.0 - p) + p / n)


def gustafson(s, n):
    """Scaled speedup on n processors when a fraction s of the time on the BIG machine is serial."""
    return n - s * (n - 1)


def usl(n, lam, sigma, kappa):
    """Throughput of n workers under the Universal Scalability Law."""
    return lam * n / (1.0 + sigma * (n - 1) + kappa * n * (n - 1))


def peak(sigma, kappa):
    """The number of workers at which throughput is largest. There is a peak only when the
    coherency cost kappa is positive and sigma is below 1; otherwise the result is infinity."""
    return math.sqrt((1.0 - sigma) / kappa) if kappa > 0 and sigma < 1 else float("inf")


def fit_contention_only(points, lam):
    """The same least-squares fit with kappa fixed at 0: Amdahl's law, one unknown."""
    saa = say = 0.0
    for n, x in points:
        if n > 1:
            a = n - 1.0
            saa += a * a
            say += a * (n / (x / lam) - 1.0)
    return say / saa if saa else 0.0


def fit(points):
    """
    Least-squares fit of the law to (N, throughput) pairs.

    Dividing by the throughput of one worker gives the relative capacity C(N) = X(N) / X(1).
    The law then reads  N / C(N) - 1 = sigma * (N - 1) + kappa * N * (N - 1),  which is
    linear in sigma and kappa: two unknowns, solved from the 2 x 2 normal equations.
    Needs a measurement at N = 1 and at least two other values of N.
    """
    lam = [x for n, x in points if n == 1]
    if not lam:
        sys.exit("the fit needs a measurement at N = 1")
    lam = sum(lam) / len(lam)
    saa = sab = sbb = say = sby = 0.0
    for n, x in points:
        if n == 1:
            continue
        a, b = n - 1.0, n * (n - 1.0)
        y = n / (x / lam) - 1.0
        saa += a * a; sab += a * b; sbb += b * b; say += a * y; sby += b * y
    det = saa * sbb - sab * sab
    if abs(det) < 1e-12:
        sys.exit("the fit needs at least two different values of N above 1")
    sigma = (say * sbb - sby * sab) / det
    kappa = (saa * sby - sab * say) / det
    return lam, sigma, kappa


def measurements(ns, lam, sigma, kappa, noise, rng):
    """Simulated measurements: the law's value with relative noise of the given standard deviation."""
    return [(n, usl(n, lam, sigma, kappa) * rng.gauss(1.0, noise)) for n in ns]


def report_fit(points):
    lam, sigma, kappa = fit(points)
    print(f"  one worker: {lam:.1f} per second;  sigma = {sigma:.4f};  kappa = {kappa:.5f}")
    if sigma < 0:
        print("  sigma is negative: somewhere the measurements rise faster than in proportion to N, which the")
        print("  law does not allow. The fit describes this range of N and is no basis for extrapolation.")
    if kappa > 0 and sigma < 1:
        n_star = peak(sigma, kappa)
        print(f"  throughput peaks at N = {n_star:.1f}, at {usl(n_star, lam, sigma, kappa):.0f} per second")
    elif kappa > 0:
        # sigma of 1 or more: the fitted curve falls from the first worker on
        print("  sigma is 1 or more: the fitted throughput falls from N = 1 on, so there is no peak to report.")
    else:
        # a kappa that is not positive is noise: with it the fitted curve has no ceiling at all.
        # Refit with kappa = 0 (contention only) and report that curve's ceiling.
        sigma0 = fit_contention_only(points, lam)
        print(f"  no peak: kappa is not positive. Refitted with kappa = 0: sigma = {sigma0:.4f}; "
              + (f"the ceiling is {lam / sigma0:.0f} per second" if sigma0 > 0 else "no contention detected either"))
    print("     N   measured     fitted")
    for n, x in sorted(points):
        print(f"  {n:4.0f}   {x:8.1f}   {usl(n, lam, sigma, kappa):8.1f}")
    return lam, sigma, kappa


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], newline="") as f:
            points = [(float(r[0]), float(r[1])) for r in csv.reader(f) if r and r[0][0].isdigit()]
        print(f"Fit of the Universal Scalability Law to {len(points)} measurements in {sys.argv[1]}")
        report_fit(points)
        return

    print("Part 1: Amdahl's law, speedup on N processors")
    print("  parallel part      N=2     N=4     N=8    N=16    N=64  N=1024    limit")
    for p in (0.50, 0.90, 0.95, 0.99):
        row = "  ".join(f"{amdahl(p, n):6.2f}" for n in (2, 4, 8, 16, 64, 1024))
        print(f"  {100 * p:10.0f}%   {row}  {1 / (1 - p):7.1f}")
    print()

    print("Part 2: Gustafson's view, serial share 5% of the time on the big machine")
    for n in (8, 64, 1024):
        print(f"  N = {n:4d}: scaled speedup {gustafson(0.05, n):7.1f}   (Amdahl, fixed problem, 95% parallel: {amdahl(0.95, n):5.2f})")
    print()

    print("Part 3: Universal Scalability Law, one worker serves 100 per second")
    systems = (("no shared cost", 0.0, 0.0), ("contention only", 0.05, 0.0), ("contention and coherency", 0.05, 0.002))
    print("  system                      sigma   kappa     N=1     N=4     N=8    N=16    N=32    N=64   peak at")
    for name, sigma, kappa in systems:
        row = "  ".join(f"{usl(n, 100.0, sigma, kappa):6.0f}" for n in (1, 4, 8, 16, 32, 64))
        pk = f"N = {peak(sigma, kappa):.1f}" if kappa > 0 else ("none" if sigma == 0 else f"ceiling {100 / sigma:.0f}")
        print(f"  {name:26s} {sigma:5.2f}  {kappa:6.3f}  {row}   {pk}")
    print()

    rng = random.Random(SEED)
    print("Part 4: fit to noisy measurements of the third system (true sigma 0.05, kappa 0.002; noise 3%)")
    points = measurements((1, 2, 4, 8, 12, 16, 24, 32), 100.0, 0.05, 0.002, 0.03, rng)
    report_fit(points)
    print()

    print("Part 5: the same system measured only up to N = 4, 200 times over (noise 3%)")
    rng = random.Random(SEED)
    peaks, failed, negative = [], 0, 0
    for _ in range(200):
        lam, sigma, kappa = fit(measurements((1, 2, 3, 4), 100.0, 0.05, 0.002, 0.03, rng))
        if kappa <= 0:
            failed += 1
        elif sigma < 0:
            negative += 1                  # a peak could be computed, from a sigma the law does not allow
        elif sigma >= 1:
            raise AssertionError("a fit with sigma of 1 or more: report it as its own row")
        else:
            peaks.append(peak(sigma, kappa))
    peaks.sort()
    print(f"  true peak: N = {peak(0.05, 0.002):.1f}")
    print(f"  fits with no peak at all (kappa not positive): {failed} of 200")
    print(f"  fits with a negative sigma, which the law does not allow: {negative} of 200")
    print(f"  predicted peak in the remaining {len(peaks)}: median N = {peaks[len(peaks) // 2]:.1f}, "
          f"middle 80% from {peaks[len(peaks) // 10]:.1f} to {peaks[9 * len(peaks) // 10]:.1f}")
    rng = random.Random(SEED)
    peaks = []
    for _ in range(200):
        lam, sigma, kappa = fit(measurements((1, 2, 4, 8, 12, 16, 24, 32), 100.0, 0.05, 0.002, 0.03, rng))
        if kappa > 0 and 0 <= sigma < 1:
            peaks.append(peak(sigma, kappa))
    peaks.sort()
    print(f"  measured up to N = 32 instead ({len(peaks)} of 200 fits usable): median N = {peaks[len(peaks) // 2]:.1f}, "
          f"middle 80% from {peaks[len(peaks) // 10]:.1f} to {peaks[9 * len(peaks) // 10]:.1f}")


if __name__ == "__main__":
    main()
