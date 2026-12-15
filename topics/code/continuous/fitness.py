"""
fitness.py: checks that keep an evaluation's findings true as the system changes.

Part 1  a reflexion model: an architect's model of the reference store against the dependencies
        extracted from its source (the data written by structure.py)
Part 2  architecture rules as tests, with a ratchet: frozen violations, and a build that fails
        only when a count rises
Part 3  a performance gate on a noisy measurement: false alarms and misses for three thresholds,
        deciding on one run or on the median of five (simulation, seed 555)
Part 4  cadence: what each choice of "how often" costs and how late it finds a regression

    python3 fitness.py
"""
import json
import math
import random
import statistics
from pathlib import Path

DATA = json.loads((Path(__file__).resolve().parent.parent / "structure" / "teastore-v1.4.2.json").read_text())

# ---- Part 1 ------------------------------------------------------------------------------
# The mapping: source modules to the boxes of the architect's model.
MAPPING = {"webui": "WebUI", "auth": "Auth", "image": "Image", "recommender": "Recommender",
           "persistence": "Persistence", "registry": "Registry",
           "entities": "Shared library", "registryclient": "Shared library"}
# The architect's model: which box is expected to depend on which.
SERVICES = ["WebUI", "Auth", "Image", "Recommender", "Persistence"]
EXPECTED = ({("WebUI", "Auth"), ("WebUI", "Image"), ("WebUI", "Recommender"), ("WebUI", "Persistence"),
             ("Auth", "Persistence"), ("Image", "Persistence"), ("Recommender", "Persistence")}
            | {(s, "Shared library") for s in SERVICES}
            | {(s, "Registry") for s in SERVICES})


def source_model():
    """Box-to-box dependencies found in the source, with the number of uses behind each."""
    found, unmapped = {}, set()
    for a, b, n in DATA["module_uses"] + DATA["service_calls"]:
        if a not in MAPPING or b not in MAPPING:
            unmapped.add(a if a not in MAPPING else b)
            continue
        ha, hb = MAPPING[a], MAPPING[b]
        if ha != hb:
            found[(ha, hb)] = found.get((ha, hb), 0) + n
    return found, unmapped | {m for m in DATA["modules"] if m not in MAPPING}


def reflexion():
    found, unmapped = source_model()
    convergences = sorted(e for e in EXPECTED if e in found)
    divergences = sorted(e for e in found if e not in EXPECTED)
    absences = sorted(e for e in EXPECTED if e not in found)
    return found, convergences, divergences, absences, sorted(unmapped)


# ---- Part 2 ------------------------------------------------------------------------------
def module_of(package):
    for p in DATA["packages"]:
        if p["name"] == package:
            return p["module"]
    return package.split(".")[0]


def rule_no_cycles(uses):
    """Packages take part in no dependency cycle (counted: cycles)."""
    return len(cycles(uses))


def rule_services_independent(uses):
    """No service module depends on another service module at compile time."""
    services = {"webui", "auth", "image", "recommender", "persistence", "registry"}
    return sum(1 for a, b, _ in uses
               if module_of(a) in services and module_of(b) in services and module_of(a) != module_of(b))


def rule_rest_is_a_leaf(uses):
    """Nothing depends on a service's rest package."""
    services = {"webui", "auth", "image", "recommender", "persistence", "registry"}
    return sum(1 for a, b, _ in uses if b.endswith(".rest") and module_of(b) in services and a != b)


def rule_domain_ignores_repository(uses):
    """persistence.domain does not depend on persistence.repository."""
    return sum(1 for a, b, _ in uses if a == "persistence.domain" and b == "persistence.repository")


def rule_class_size(uses):
    """No class is longer than 300 lines."""
    return sum(1 for n in DATA["class_lines"] if n > 300)


RULES = [("no cycles among packages", rule_no_cycles),
         ("service modules do not depend on each other", rule_services_independent),
         ("nothing depends on a service's rest package", rule_rest_is_a_leaf),
         ("persistence.domain does not use persistence.repository", rule_domain_ignores_repository),
         ("no class longer than 300 lines", rule_class_size)]


def cycles(uses):
    """Strongly connected components with more than one package (Tarjan)."""
    graph = {}
    for a, b, _ in uses:
        graph.setdefault(a, set()).add(b)
        graph.setdefault(b, set())
    index, low, stack, on, out, counter = {}, {}, [], set(), [], [0]

    def visit(v):
        index[v] = low[v] = counter[0]
        counter[0] += 1
        stack.append(v)
        on.add(v)
        for w in graph[v]:
            if w not in index:
                visit(w)
                low[v] = min(low[v], low[w])
            elif w in on:
                low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            comp = []
            while True:
                w = stack.pop()
                on.discard(w)
                comp.append(w)
                if w == v:
                    break
            if len(comp) > 1:
                out.append(sorted(comp))
    for v in sorted(graph):
        if v not in index:
            visit(v)
    return sorted(out)


def check(uses, baseline=None):
    """Evaluate every rule. With a baseline, a rule fails only when its count rises above it."""
    rows = []
    for name, rule in RULES:
        n = rule(uses)
        limit = 0 if baseline is None else baseline[name]
        rows.append((name, n, limit, "pass" if n <= limit else "FAIL"))
    return rows


# ---- Part 3 ------------------------------------------------------------------------------
BASE_P95, NOISE_SD = 200.0, 12.0          # ms: run-to-run spread of the p95 of one test run
TRIALS = 100_000


def gate_rates(threshold_pct, runs, regression_pct, rng):
    """Share of builds failed by the gate when the true p95 has shifted by regression_pct."""
    limit = BASE_P95 * (1 + threshold_pct / 100)
    true = BASE_P95 * (1 + regression_pct / 100)
    failed = 0
    for _ in range(TRIALS):
        value = statistics.median(rng.gauss(true, NOISE_SD) for _ in range(runs))
        failed += value > limit
    return failed / TRIALS


# ---- Part 4 ------------------------------------------------------------------------------
COMMITS_PER_DAY, DAYS_PER_WEEK = 8, 5
CADENCES = [("every commit", 1), ("nightly", COMMITS_PER_DAY), ("weekly", COMMITS_PER_DAY * DAYS_PER_WEEK),
            ("each release (4 weeks)", COMMITS_PER_DAY * DAYS_PER_WEEK * 4)]


def main():
    print("Part 1: reflexion model of the reference store")
    found, conv, div, absent, unmapped = reflexion()
    print(f"  architect's model: {len(set(MAPPING.values()))} boxes, {len(EXPECTED)} expected dependencies")
    print(f"  source model: {len(DATA['module_uses']) + len(DATA['service_calls'])} module-level dependencies; "
          f"{len(found)} between boxes after mapping; unmapped modules: {', '.join(unmapped)}")
    print(f"  convergences {len(conv)}, divergences {len(div)}, absences {len(absent)}")
    for title, edges in (("convergence", conv), ("DIVERGENCE", div), ("ABSENCE", absent)):
        for a, b in edges:
            uses = f"{found[(a, b)]:3d} uses" if (a, b) in found else "  0 uses"
            print(f"    {title:12s} {a:15s} -> {b:15s} {uses}")
    print()

    print("Part 2: architecture rules")
    uses = DATA["package_uses"]
    first = check(uses)
    print("  first run, no baseline (every violation fails):")
    for name, n, limit, verdict in first:
        print(f"    {verdict:4s}  {n:2d} violation(s)  {name}")
    baseline = {name: n for name, n, _, _ in first}
    print("  the counts are frozen as the baseline; a build now fails only if a count rises")
    change = uses + [["webui.servlet", "persistence.domain", 1]]
    print("  change A: a WebUI servlet imports a Persistence domain class")
    for name, n, limit, verdict in check(change, baseline):
        if n != limit:
            print(f"    {verdict:4s}  {n:2d} (baseline {limit})  {name}")
    fixed = [u for u in uses if not (u[0] == "persistence.domain" and u[1] == "persistence.repository")]
    print("  change B: persistence.domain stops using persistence.repository")
    for name, n, limit, verdict in check(fixed, baseline):
        if n != limit:
            print(f"    {verdict:4s}  {n:2d} (baseline {limit}; lower the baseline to {n})  {name}")
    print()

    print(f"Part 3: a gate on p95 (baseline {BASE_P95:.0f} ms, run-to-run standard deviation {NOISE_SD:.0f} ms; {TRIALS:,} simulated builds each)")
    rng = random.Random(555)
    print("  gate fails the build when p95 exceeds the baseline by more than the threshold")
    print("  threshold   decide on        false alarms    10% regression caught    20% regression caught")
    for threshold in (5, 10, 15):
        for runs in (1, 5):
            fa = gate_rates(threshold, runs, 0, rng)
            c10 = gate_rates(threshold, runs, 10, rng)
            c20 = gate_rates(threshold, runs, 20, rng)
            label = "one run" if runs == 1 else "median of 5"
            print(f"  +{threshold:2d}%        {label:12s}     {100 * fa:6.1f}%          {100 * c10:6.1f}%                  {100 * c20:6.1f}%")
    medians = [statistics.median(rng.gauss(BASE_P95, NOISE_SD) for _ in range(5)) for _ in range(TRIALS)]
    print(f"  noise as a share of the baseline: {100 * NOISE_SD / BASE_P95:.0f}%; "
          f"standard deviation of a median of 5: {statistics.pstdev(medians):.1f} ms")
    print()

    print(f"Part 4: cadence ({COMMITS_PER_DAY} commits a day, {DAYS_PER_WEEK} days a week)")
    print("  check runs          runs per week   commits per run   mean days to detection   extra runs to find the commit")
    for name, batch in CADENCES:
        per_week = COMMITS_PER_DAY * DAYS_PER_WEEK / batch
        delay = (batch / COMMITS_PER_DAY) / 2 if batch > 1 else 0
        bisect = math.ceil(math.log2(batch)) if batch > 1 else 0
        print(f"  {name:22s} {per_week:8.2f}   {batch:13d}   {delay:18.1f}   {bisect:18d}")


if __name__ == "__main__":
    main()
