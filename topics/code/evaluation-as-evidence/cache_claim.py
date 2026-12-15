"""
cache_claim.py: what does "the cache makes the product page faster" mean?

Two designs for one request, "show a product page":
  A  read the product from the database on every request
  B  look in a cache first; on a miss, read the database (the cache is filled afterwards,
     off the request path)

The script simulates both designs under the same workload and prints the statistics the
slides and the chapter quote. Every number in "Evaluation as Evidence" comes from this run.

    python3 cache_claim.py
"""
import math
import random

REQUESTS = 100_000        # requests per design
SEED = 555                # fixed, so the output is reproducible
DB_MEDIAN_MS = 20.0       # median time of one database read
DB_SIGMA = 0.5            # spread of the database read time (log-normal shape)
CACHE_MEDIAN_MS = 1.0     # median time of one cache lookup
CACHE_SIGMA = 0.3         # spread of the cache lookup time


def db_read(rng):
    """One database read time in milliseconds (log-normal: most fast, a few slow)."""
    return rng.lognormvariate(math.log(DB_MEDIAN_MS), DB_SIGMA)


def cache_lookup(rng):
    """One cache lookup time in milliseconds."""
    return rng.lognormvariate(math.log(CACHE_MEDIAN_MS), CACHE_SIGMA)


def design_a(rng):
    """Design A: every request reads the database."""
    return db_read(rng)


def design_b(rng, hit_ratio):
    """Design B: a cache lookup; a miss also pays for the database read."""
    t = cache_lookup(rng)
    if rng.random() >= hit_ratio:      # a miss
        t += db_read(rng)
    return t


def percentile(sorted_times, p):
    """The p-th percentile by the nearest-rank rule: the smallest value with p% at or below it."""
    rank = math.ceil(p / 100 * len(sorted_times))
    return sorted_times[rank - 1]


def summarize(times):
    """Mean, median, 99th and 99.9th percentile of a list of times."""
    s = sorted(times)
    return (sum(s) / len(s), percentile(s, 50), percentile(s, 99), percentile(s, 99.9))


def run(label, sample):
    """Simulate REQUESTS requests with a fresh generator and print one table row."""
    rng = random.Random(SEED)
    stats = summarize([sample(rng) for _ in range(REQUESTS)])
    print(f"{label:<22} {stats[0]:8.1f} {stats[1]:8.1f} {stats[2]:8.1f} {stats[3]:8.1f}")
    return stats


def hit90(rng):
    return design_b(rng, 0.90)


def hit99(rng):
    return design_b(rng, 0.99)


def hit50(rng):
    return design_b(rng, 0.50)


def hit0(rng):
    return design_b(rng, 0.0)


if __name__ == "__main__":
    print(f"{REQUESTS} requests per row, times in milliseconds")
    print(f"{'design':<22} {'mean':>8} {'median':>8} {'p99':>8} {'p99.9':>8}")
    a = run("A: database only", design_a)
    b = run("B: cache, 90% hits", hit90)
    run("B: cache, 99% hits", hit99)
    run("B: cache, 50% hits", hit50)
    run("B: cache,  0% hits", hit0)
    print()
    # the model: a log-normal with median m and shape s has mean m * exp(s^2 / 2)
    db_mean = DB_MEDIAN_MS * math.exp(DB_SIGMA ** 2 / 2)
    cache_mean = CACHE_MEDIAN_MS * math.exp(CACHE_SIGMA ** 2 / 2)
    print("predicted means (model: cache + miss ratio * database)")
    print(f"  database read {db_mean:.2f}   cache lookup {cache_mean:.2f}")
    for h in (0.90, 0.99, 0.50, 0.0):
        print(f"  B at {h:4.0%} hits  {cache_mean + (1 - h) * db_mean:5.2f}")
    print()
    print("A / B at 90% hits (how many times faster B is, by each statistic)")
    for name, x, y in zip(("mean", "median", "p99", "p99.9"), a, b):
        print(f"  {name:<7} {x / y:5.1f}x")
