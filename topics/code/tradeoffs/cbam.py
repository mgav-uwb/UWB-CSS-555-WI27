"""
cbam.py: choosing among architectural strategies by benefit and cost, after the Cost Benefit
Analysis Method (Kazman, Asundi and Klein, 2001). The system is a city's transit trip planner;
every weight, curve, response level and cost is illustrative.

Part 1  scenarios: weights and utility-response curves
Part 2  strategies: the benefit of each, scenario by scenario, including the side effects
Part 3  return on investment, and three rankings (by benefit, by cost, by return)
Part 4  choosing under a budget: by return in order, and the best subset by exhaustive search;
        strategies that act on the same scenario, whose benefits do not add
Part 5  uncertainty: how stable the ranking and the choice are when the estimates are ranges
        (simulation, seed 555)

Combining strategies: each strategy is taken to multiply a scenario's response by its own factor
(expected level / current level), so two strategies on one scenario compound, and the utility
is read once, at the combined level.

    python3 cbam.py
"""
import itertools
import random

# ---- scenarios --------------------------------------------------------------------------
# name: (weight, unit, utility-response curve as (response level, utility) points, current level)
# Weights are stakeholders' votes and sum to 100. Utility runs from 0 (worst case) to 100 (best case).
SCENARIOS = {
    "latency":       (35, "ms, p95 of a trip plan at peak",          [(4000, 0), (1800, 40), (800, 80), (300, 100)], 1800),
    "availability":  (30, "minutes of downtime a month",             [(240, 0), (90, 45), (20, 85), (4, 100)], 90),
    "freshness":     (20, "s, age of vehicle positions shown",       [(300, 0), (60, 60), (30, 80), (10, 100)], 30),
    "modifiability": (15, "days to add a transit agency's feed",     [(60, 0), (25, 35), (10, 75), (3, 100)], 25),
}

# ---- strategies -------------------------------------------------------------------------
# name: (cost in thousands of dollars, {scenario: expected response level})
STRATEGIES = {
    "A cache trip plans for 60 s":         (30,  {"latency": 700, "freshness": 75}),
    "B second region with failover":       (220, {"availability": 15, "latency": 1500}),
    "C precompute the transfer graph":     (90,  {"latency": 900}),
    "D adapter layer for agency feeds":    (70,  {"modifiability": 8}),
    "E health checks, automatic restart":  (25,  {"availability": 40}),
    "F rewrite the planner's core":        (400, {"latency": 500, "modifiability": 35}),
}
BUDGET = 250


def utility(scenario, level):
    """Utility of a response level, by straight lines between the curve's points."""
    pts = SCENARIOS[scenario][2]
    lo, hi = min(p[0] for p in pts), max(p[0] for p in pts)
    level = min(max(level, lo), hi)
    for (x1, u1), (x2, u2) in zip(pts, pts[1:]):
        if min(x1, x2) <= level <= max(x1, x2):
            return u1 + (u2 - u1) * (level - x1) / (x2 - x1)
    raise ValueError(level)


def benefit(effects):
    """Total benefit of a strategy and its contribution scenario by scenario."""
    parts = {}
    for scenario, expected in effects.items():
        weight, _, _, current = SCENARIOS[scenario]
        parts[scenario] = weight * (utility(scenario, expected) - utility(scenario, current))
    return sum(parts.values()), parts


def combined_benefit(effects_list):
    """Benefit of several strategies done together. On each scenario their factors multiply;
    the utility is read at the combined response level, so it can never pass the curve's top."""
    factor = {}
    for effects in effects_list:
        for scenario, expected in effects.items():
            factor[scenario] = factor.get(scenario, 1.0) * expected / SCENARIOS[scenario][3]
    levels = {scenario: SCENARIOS[scenario][3] * f for scenario, f in factor.items()}
    return benefit(levels)[0], levels


def table():
    rows = []
    for name, (cost, effects) in STRATEGIES.items():
        total, parts = benefit(effects)
        rows.append((name, cost, total, total / cost, parts))
    return rows


def best_subset(rows, budget, effects=None):
    """The affordable subset with the largest benefit. Without `effects` the strategies' benefits
    are added; with it ({name: {scenario: level}}) the subset is valued by combined_benefit."""
    best = (0, 0, ())
    for r in range(len(rows) + 1):
        for combo in itertools.combinations(rows, r):
            cost = sum(c[1] for c in combo)
            if cost > budget:
                continue
            gain = sum(c[2] for c in combo) if effects is None else combined_benefit([effects[c[0]] for c in combo])[0]
            if gain > best[0]:
                best = (gain, cost, tuple(c[0] for c in combo))
    return best


def in_order(rows, budget):
    chosen, spent, gain = [], 0, 0
    for name, cost, total, roi, _ in sorted(rows, key=lambda r: -r[3]):
        if total > 0 and spent + cost <= budget:
            chosen.append(name)
            spent += cost
            gain += total
    return gain, spent, tuple(chosen)


def main():
    print("Part 1: scenarios")
    print("  scenario        weight   worst -> best (utility 0 -> 100)            current   utility now")
    for name, (weight, unit, pts, current) in SCENARIOS.items():
        curve = ", ".join(f"{x}:{u}" for x, u in pts)
        print(f"  {name:14s}  {weight:5d}   {curve:42s} {current:7d}   {utility(name, current):8.0f}")
        print(f"                           ({unit})")
    now = sum(w * utility(n, cur) for n, (w, _, _, cur) in SCENARIOS.items())
    print(f"  weighted utility of the system today: {now:.0f} of {100 * sum(v[0] for v in SCENARIOS.values())}")
    print()

    rows = table()
    print("Part 2: strategies and their benefit (weight x change in utility)")
    for name, cost, total, roi, parts in rows:
        detail = "; ".join(f"{s} {SCENARIOS[s][3]} -> {STRATEGIES[name][1][s]}: {v:+.0f}" for s, v in parts.items())
        print(f"  {name:36s} benefit {total:6.0f}   ({detail})")
    print()

    print("Part 3: return on investment (benefit per thousand dollars)")
    print("  strategy                               cost   benefit   return   rank by benefit   rank by return")
    by_benefit = [r[0] for r in sorted(rows, key=lambda r: -r[2])]
    by_roi = [r[0] for r in sorted(rows, key=lambda r: -r[3])]
    for name, cost, total, roi, _ in rows:
        print(f"  {name:36s} {cost:6d}   {total:7.0f}   {roi:6.1f}   {by_benefit.index(name) + 1:15d}   {by_roi.index(name) + 1:14d}")
    print()

    print(f"Part 4: a budget of {BUDGET} thousand dollars")
    g, c, names = in_order(rows, BUDGET)
    print(f"  taken in order of return:  benefit {g:.0f}, cost {c}: " + "; ".join(n[:1] for n in names))
    g2, c2, names2 = best_subset(rows, BUDGET)
    print(f"  best subset (all {2 ** len(rows)} tried): benefit {g2:.0f}, cost {c2}: " + "; ".join(n[:1] for n in names2))
    g3, c3, names3 = best_subset([r for r in rows if not r[0].startswith("A")], BUDGET)
    print(f"  best subset if A is ruled out: benefit {g3:.0f}, cost {c3}: " + "; ".join(n[:1] for n in names3))
    print("  A and C together: both act on latency; their benefits do not add")
    effects = {name: e for name, (_, e) in STRATEGIES.items()}
    a_name, c_name = rows[0][0], rows[2][0]
    _, levels = combined_benefit([effects[a_name], effects[c_name]])
    both = SCENARIOS["latency"][0] * (utility("latency", levels["latency"]) - utility("latency", 1800))
    print(f"    compounded, A and C reach {levels['latency']:.0f} ms: latency benefit {both:.0f}, against "
          f"{rows[0][4]['latency']:.0f} + {rows[2][4]['latency']:.0f} = {rows[0][4]['latency'] + rows[2][4]['latency']:.0f} when added")
    marginal = both - rows[0][4]["latency"]
    print(f"    C's benefit once A is in place: {marginal:.0f} for {rows[2][1]} thousand dollars, a return of {marginal / rows[2][1]:.1f}")
    corrected = combined_benefit([effects[n] for n in names])[0]
    without_c = combined_benefit([effects[n] for n in names if n != c_name])[0]
    print(f"    the chosen set's benefit, valued together: {corrected:.0f}, not {g:.0f}; without C: {without_c:.0f} for {c - rows[2][1]} thousand dollars")
    g4, c4, names4 = best_subset(rows, BUDGET, effects)
    print(f"  best subset when every subset is valued together: benefit {g4:.0f}, cost {c4}: " + "; ".join(n[:1] for n in names4))
    print()

    print("Part 5: the estimates as ranges (improvement and side effect within 40% either way, cost within 25%; 10,000 draws)")
    rng = random.Random(555)
    draws = 10_000
    first = {name: 0 for name in STRATEGIES}
    top3 = {name: 0 for name in STRATEGIES}
    chosen = {name: 0 for name in STRATEGIES}
    chosen_together = {name: 0 for name in STRATEGIES}
    negative = {name: 0 for name in STRATEGIES}
    for _ in range(draws):
        sample, drawn_effects = [], {}
        for name, (cost, effects) in STRATEGIES.items():
            drawn = {}
            for scenario, expected in effects.items():
                current = SCENARIOS[scenario][3]
                drawn[scenario] = current + (expected - current) * rng.uniform(0.6, 1.4)
            total, _ = benefit(drawn)
            c = cost * rng.uniform(0.75, 1.25)
            sample.append((name, c, total, total / c, None))
            drawn_effects[name] = drawn
            negative[name] += total < 0
        order = [r[0] for r in sorted(sample, key=lambda r: -r[3])]
        first[order[0]] += 1
        for n in order[:3]:
            top3[n] += 1
        for n in best_subset(sample, BUDGET)[2]:
            chosen[n] += 1
        for n in best_subset(sample, BUDGET, drawn_effects)[2]:
            chosen_together[n] += 1
    print("                                                                               in the best subset")
    print("  strategy                               first by return   in the top three   benefits added   valued together   benefit below zero")
    for name in STRATEGIES:
        print(f"  {name:36s} {100 * first[name] / draws:14.0f}%   {100 * top3[name] / draws:15.0f}%   "
              f"{100 * chosen[name] / draws:13.0f}%   {100 * chosen_together[name] / draws:14.0f}%   {100 * negative[name] / draws:16.0f}%")


if __name__ == "__main__":
    main()
