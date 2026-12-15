"""
slo.py: service-level indicators, objectives and error budgets, computed.

Part 1  the error budget of an availability objective over a 30-day window
Part 2  a latency indicator on the two product-page designs of cache_claim.py:
        the fraction of requests answered within a threshold
Part 3  thirty days of traffic with one incident: how the budget is spent, and the burn rate

    python3 slo.py
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "evaluation-as-evidence"))
import cache_claim as cc   # the two designs and their simulated response times

WINDOW_DAYS = 30                 # the objective is judged over a rolling 30 days
MINUTES = WINDOW_DAYS * 24 * 60  # 43,200 minutes in the window
SEED = 555                       # fixed, so the output is reproducible
THRESHOLD_MS = 50.0              # a product page is "good" if answered within this
REQUESTS_PER_DAY = 1_000_000     # traffic in part 3
OBJECTIVE = 0.999                # part 3's objective: 99.9% of requests good
BASE_BAD = 0.0004                # ordinary days: 0.04% of requests fail
INCIDENT_DAY = 12                # the day of the incident
INCIDENT_BAD = 0.02              # on that day 2% of requests fail


def budget_minutes(objective):
    """Minutes of full outage a time-based availability objective allows per window."""
    return (1 - objective) * MINUTES


def good_fraction(sample, threshold):
    """The indicator: the fraction of simulated requests answered within the threshold."""
    rng = random.Random(SEED)
    good = 0
    for _ in range(cc.REQUESTS):
        if sample(rng) <= threshold:
            good += 1
    return good / cc.REQUESTS


def b90(rng):
    return cc.design_b(rng, 0.90)


def b50(rng):
    return cc.design_b(rng, 0.50)


def b0(rng):
    return cc.design_b(rng, 0.0)


def thirty_days():
    """Bad requests per day: binomial draws around the day's failure probability."""
    rng = random.Random(SEED)
    days = []
    for day in range(1, WINDOW_DAYS + 1):
        p = INCIDENT_BAD if day == INCIDENT_DAY else BASE_BAD
        # a normal approximation to the binomial count of bad requests
        mean = REQUESTS_PER_DAY * p
        sd = (REQUESTS_PER_DAY * p * (1 - p)) ** 0.5
        days.append(max(0, round(rng.gauss(mean, sd))))
    return days


if __name__ == "__main__":
    print("Part 1: error budget of an availability objective, 30-day window (43,200 minutes)")
    print(f"{'objective':>10} {'allowed bad':>12} {'minutes':>9}   as time")
    for objective in (0.99, 0.995, 0.999, 0.9995, 0.9999):
        m = budget_minutes(objective)
        as_time = f"{m / 60:.1f} hours" if m >= 120 else f"{m:.1f} minutes"
        print(f"{objective:>10.2%} {1 - objective:>12.2%} {m:>9.1f}   {as_time}")

    print()
    print(f"Part 2: indicator = fraction of product-page requests answered within {THRESHOLD_MS:.0f} ms")
    rows = (("A: database only", cc.design_a), ("B: cache, 90% hits", b90),
            ("B: cache, 50% hits", b50), ("B: cache,  0% hits", b0))
    for label, sample in rows:
        f = good_fraction(sample, THRESHOLD_MS)
        verdict = "meets" if f >= 0.99 else "misses"
        print(f"  {label:<20} {f:8.2%}   {verdict} the objective of 99%")

    print()
    budget = round((1 - OBJECTIVE) * REQUESTS_PER_DAY * WINDOW_DAYS)
    print(f"Part 3: objective {OBJECTIVE:.1%} of requests good over 30 days; "
          f"{REQUESTS_PER_DAY * WINDOW_DAYS:,} requests; budget {budget:,} bad requests")
    print(f"{'day':>4} {'bad':>7} {'burn rate':>10} {'budget spent':>13}")
    spent = 0
    exhausted = None
    days = thirty_days()
    for day, bad in enumerate(days, start=1):
        spent += bad
        burn = (bad / REQUESTS_PER_DAY) / (1 - OBJECTIVE)   # 1.0 spends the budget exactly in 30 days
        if exhausted is None and spent > budget:
            exhausted = day
        if day in (1, 2, 11, 12, 13, 20, 26, 27, 28, 29, 30):
            print(f"{day:>4} {bad:>7,} {burn:>10.2f} {spent / budget:>12.1%}")
    print(f"total bad {spent:,}; indicator over the window {1 - spent / (REQUESTS_PER_DAY * WINDOW_DAYS):.4%}")
    print(f"budget exhausted on day {exhausted}" if exhausted else "budget not exhausted")
    without = spent - days[INCIDENT_DAY - 1] + round(REQUESTS_PER_DAY * BASE_BAD)
    print(f"without the incident: {without:,} bad, {without / budget:.1%} of the budget")
