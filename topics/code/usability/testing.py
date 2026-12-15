"""
testing.py: the arithmetic of a small usability test. The observations are invented for the
example (a checkout test with eight participants); the methods are the point.

Part 1  task success: a rate from a small sample, with a confidence interval
Part 2  time on task: mean, median, geometric mean; an interval; against the model's prediction
Part 3  the System Usability Scale: scoring ten answers
Part 4  how many users? the formula, and what happens when problems differ in how often they occur
Part 5  how many users for a success rate of a given precision

    python3 testing.py
"""
import math
import random
import statistics

Z = 1.96   # 95% confidence

# Eight participants, one task (check out the cart). success: completed without help.
# time: seconds, recorded for those who completed.
SUCCESS = [1, 1, 0, 1, 1, 1, 0, 1]
TIMES = [58, 71, 64, 142, 49, 96]            # the six who completed
PREDICTED = 42.6                              # keystroke-level model, design A

# One participant's answers to the ten System Usability Scale items, 1 (strongly disagree) to 5.
SUS_ONE = [4, 2, 4, 1, 3, 2, 5, 2, 4, 2]
SUS_ALL = [[4, 2, 4, 1, 3, 2, 5, 2, 4, 2], [3, 3, 3, 2, 3, 3, 4, 3, 3, 3], [2, 4, 2, 4, 3, 4, 2, 4, 2, 4],
           [5, 1, 5, 1, 4, 2, 5, 1, 5, 1], [4, 2, 3, 2, 3, 2, 4, 2, 4, 3], [3, 3, 4, 2, 3, 3, 4, 3, 3, 2],
           [2, 4, 2, 3, 2, 4, 3, 4, 2, 4], [4, 2, 4, 2, 4, 2, 4, 2, 4, 2]]

T_TABLE = {2: 12.706, 3: 4.303, 4: 3.182, 5: 2.776, 6: 2.571, 7: 2.447, 8: 2.365, 9: 2.306, 10: 2.262}  # two-sided 95%, by n


def wald(x, n):
    p = x / n
    half = Z * math.sqrt(p * (1 - p) / n)
    return p - half, p + half


def adjusted_wald(x, n):
    """Add two successes and two failures, then use the usual formula (Agresti and Coull, 1998)."""
    p = (x + Z * Z / 2) / (n + Z * Z)
    half = Z * math.sqrt(p * (1 - p) / (n + Z * Z))
    return max(0.0, p - half), min(1.0, p + half)


def t_interval(values):
    n = len(values)
    m, s = statistics.mean(values), statistics.stdev(values)
    half = T_TABLE[n] * s / math.sqrt(n)
    return m - half, m + half


def sus(answers):
    """Odd items: answer - 1. Even items: 5 - answer. Sum, times 2.5. Range 0 to 100."""
    total = 0
    for i, a in enumerate(answers, start=1):
        total += (a - 1) if i % 2 == 1 else (5 - a)
    return total * 2.5


def found(n, p):
    return 1 - (1 - p) ** n


def simulate(problem_p, users, trials, rng):
    """Share of the problems seen at least once by `users` random participants; many trials."""
    shares = []
    for _ in range(trials):
        seen = 0
        for p in problem_p:
            if any(rng.random() < p for _ in range(users)):
                seen += 1
        shares.append(seen / len(problem_p))
    return shares


def main():
    print("Part 1: task success")
    x, n = sum(SUCCESS), len(SUCCESS)
    print(f"  {x} of {n} completed without help: {100 * x / n:.0f}%")
    lo, hi = wald(x, n)
    print(f"  95% interval, simple formula:   {100 * lo:.0f}% to {100 * hi:.0f}%")
    lo, hi = adjusted_wald(x, n)
    print(f"  95% interval, adjusted Wald:    {100 * lo:.0f}% to {100 * hi:.0f}%")
    for x2, n2 in ((5, 5), (3, 3), (18, 20), (45, 50)):
        lo, hi = adjusted_wald(x2, n2)
        print(f"  {x2} of {n2}: {100 * x2 / n2:.0f}%, adjusted Wald {100 * lo:.0f}% to {100 * hi:.0f}%")
    print()

    print("Part 2: time on task, the six who completed (seconds)")
    print(f"  times: {sorted(TIMES)}")
    mean, med = statistics.mean(TIMES), statistics.median(TIMES)
    logs = [math.log(t) for t in TIMES]
    geo = math.exp(statistics.mean(logs))
    print(f"  mean {mean:.1f}   median {med:.1f}   geometric mean {geo:.1f}")
    lo, hi = t_interval(logs)
    print(f"  95% interval for the geometric mean: {math.exp(lo):.0f} to {math.exp(hi):.0f} s")
    print(f"  the keystroke-level prediction for a practiced user: {PREDICTED} s; observed / predicted = {geo / PREDICTED:.1f}")
    print()

    print("Part 3: System Usability Scale")
    contrib = [(a - 1) if i % 2 == 1 else (5 - a) for i, a in enumerate(SUS_ONE, start=1)]
    print(f"  one participant's answers: {SUS_ONE}")
    print(f"  item contributions:        {contrib}   sum {sum(contrib)}   score {sus(SUS_ONE):.1f}")
    scores = [sus(a) for a in SUS_ALL]
    print(f"  eight participants: {[f'{s:.1f}' for s in scores]}")
    lo, hi = t_interval(scores)
    print(f"  mean {statistics.mean(scores):.1f}, 95% interval {lo:.1f} to {hi:.1f}; median {statistics.median(scores):.1f}")
    print()

    print("Part 4: share of the problems seen by n users")
    print("  the formula 1 - (1 - p)^n, every problem met by a user with probability p = 0.31:")
    print("    " + "  ".join(f"n={n}: {100 * found(n, 0.31):.0f}%" for n in (1, 3, 5, 8, 10, 15)))
    rng = random.Random(555)
    mixed = [0.60] * 6 + [0.31] * 8 + [0.05] * 6     # 20 problems: 6 common, 8 moderate, 6 rare; mean p about 0.32
    print(f"  20 problems that differ: 6 met by 60% of users, 8 by 31%, 6 by 5% (mean p = {statistics.mean(mixed):.2f})")
    for users in (5, 10, 15):
        shares = sorted(simulate(mixed, users, 2000, rng))
        print(f"    {users:2d} users, 2000 random groups: mean {100 * statistics.mean(shares):.0f}%, "
              f"lowest {100 * shares[0]:.0f}%, middle 90% from {100 * shares[100]:.0f}% to {100 * shares[1899]:.0f}%")
    rare = 1 - found(5, 0.05)
    print(f"  chance that five users all miss a problem that 5% of users meet: {100 * rare:.0f}%")
    print()

    print("Part 5: participants needed to estimate a success rate within a margin (95%, worst case p = 0.5)")
    for margin in (0.20, 0.10, 0.05):
        print(f"  within {100 * margin:.0f} points: {math.ceil(Z * Z * 0.25 / margin ** 2)}")


if __name__ == "__main__":
    main()
