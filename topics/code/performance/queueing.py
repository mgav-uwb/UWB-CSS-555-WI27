"""
queueing.py: the laws used to predict performance, each checked against a simulation.

A service is modeled as a queue: requests arrive, wait if every server is busy, are served,
and leave. Arrivals are random (exponential gaps between them) unless stated otherwise.

Part 1  Little's Law, N = X * R, checked by counting requests in the system at random instants
Part 2  the utilization law, U = X * S, and response time against utilization: R = S / (1 - U)
Part 3  the tail: percentiles of response time at each utilization
Part 4  variability of the service time: constant against exponential service
Part 5  several servers behind one queue
Part 6  fan-out: the chance that a page touching n services meets at least one slow one,
        without and with hedged requests
Part 7  a page as a chain of services: predicted response time as load doubles

    python3 queueing.py
"""
import bisect
import heapq
import math
import random

SEED = 555           # fixed, so the output is reproducible
JOBS = 200_000       # simulated requests per experiment
SERVICE_MS = 10.0    # mean service time of the single service in parts 1 to 5

# Part 7: one product page, as service demand per request at each service (assumed values, ms).
DEMANDS = [("WebUI", 4.0), ("Auth", 1.0), ("Persistence", 3.0), ("Database", 6.0), ("Image Provider", 2.0)]


def simulate(rate_per_s, service_ms, servers=1, constant=False, jobs=JOBS, seed=SEED):
    """First-come first-served queue. Returns (arrival times, departure times), in ms."""
    rng = random.Random(seed)
    gap = 1000.0 / rate_per_s
    free = [0.0] * servers            # when each server next becomes free
    heapq.heapify(free)
    t, arrivals, departures = 0.0, [], []
    for _ in range(jobs):
        t += rng.expovariate(1.0 / gap)
        service = service_ms if constant else rng.expovariate(1.0 / service_ms)
        start = max(t, heapq.heappop(free))
        heapq.heappush(free, start + service)
        arrivals.append(t)
        departures.append(start + service)
    return arrivals, departures


def summary(arrivals, departures):
    """Throughput (per s), mean response time and percentiles (ms)."""
    rs = sorted(d - a for a, d in zip(arrivals, departures))
    n = len(rs)
    return {"X": 1000.0 * n / max(departures), "R": sum(rs) / n,     # completions over elapsed time
            "p50": rs[n // 2], "p90": rs[int(0.90 * n)], "p99": rs[int(0.99 * n)]}


def mean_in_system(arrivals, departures, samples=20_000):
    """Mean number of requests present, by looking at random instants."""
    rng = random.Random(SEED + 1)
    deps = sorted(departures)
    total = 0
    for _ in range(samples):
        t = rng.uniform(0.0, arrivals[-1])
        total += bisect.bisect_right(arrivals, t) - bisect.bisect_right(deps, t)
    return total / samples


def mm1_response(service_ms, u):
    """Mean response time of a single server with random arrivals and exponential service."""
    return service_ms / (1.0 - u)


def md1_response(service_ms, u):
    """Mean response time with constant service time (Pollaczek-Khinchine, variability 0)."""
    return service_ms + u * service_ms / (2.0 * (1.0 - u))


def mmc_response(service_ms, rate_per_s, c):
    """Mean response time of c servers behind one queue (Erlang C)."""
    a = rate_per_s * service_ms / 1000.0          # offered load, in servers
    u = a / c
    tail = a ** c / math.factorial(c) / (1.0 - u)
    p_wait = tail / (sum(a ** k / math.factorial(k) for k in range(c)) + tail)
    return service_ms + p_wait * service_ms / (c * (1.0 - u))


def page_response(rate_per_s):
    """Part 7: sum over the chain of S / (1 - U), each service a single server."""
    total, rows = 0.0, []
    for name, d in DEMANDS:
        u = rate_per_s * d / 1000.0
        r = d / (1.0 - u) if u < 1.0 else float("inf")
        rows.append((name, d, u, r))
        total += r
    return total, rows


def main():
    print(f"Part 1: Little's Law. One server, mean service time {SERVICE_MS:.0f} ms, 80 requests/s arriving")
    arr, dep = simulate(80.0, SERVICE_MS)
    s = summary(arr, dep)
    n = mean_in_system(arr, dep)
    print(f"  measured throughput X = {s['X']:.1f}/s, mean response time R = {s['R']:.1f} ms")
    print(f"  X * R = {s['X'] * s['R'] / 1000.0:.2f} requests; counted at 20,000 random instants: N = {n:.2f}")
    print()

    print("Part 2 and 3: response time against utilization (one server, S = 10 ms)")
    print("  arrivals/s     U   R predicted   R simulated     p50     p90     p99")
    for rate in (10, 30, 50, 70, 80, 90, 95):
        u = rate * SERVICE_MS / 1000.0
        s = summary(*simulate(float(rate), SERVICE_MS))
        print(f"  {rate:10d}  {u:.2f}   {mm1_response(SERVICE_MS, u):9.1f}   {s['R']:11.1f}   "
              f"{s['p50']:5.1f}   {s['p90']:5.1f}   {s['p99']:5.1f}")
    print()

    print("Part 4: the same mean service time, constant against exponential (R in ms)")
    print("     U   exponential: predicted  simulated   constant: predicted  simulated")
    for rate in (50, 80, 90):
        u = rate * SERVICE_MS / 1000.0
        e = summary(*simulate(float(rate), SERVICE_MS))["R"]
        c = summary(*simulate(float(rate), SERVICE_MS, constant=True))["R"]
        print(f"  {u:.2f}   {mm1_response(SERVICE_MS, u):22.1f}  {e:9.1f}   {md1_response(SERVICE_MS, u):19.1f}  {c:9.1f}")
    print()

    print("Part 5: c servers behind one queue, each at 80% utilization (S = 10 ms)")
    print("  servers  arrivals/s   R predicted   R simulated")
    for c in (1, 2, 4, 8):
        rate = 80.0 * c
        s = summary(*simulate(rate, SERVICE_MS, servers=c))
        print(f"  {c:7d}  {rate:10.0f}   {mmc_response(SERVICE_MS, rate, c):11.1f}   {s['R']:11.1f}")
    print()

    print("Part 6: fan-out. Each service is slow on 1% of calls; a page calls n of them")
    for n_calls in (1, 5, 10, 50, 100):
        print(f"  n = {n_calls:3d}: at least one slow call on {100 * (1 - 0.99 ** n_calls):.1f}% of pages")
    print("  with a hedge: a call not answered within the 95th-percentile time is repeated on a second,")
    print("  independent replica, so the hedge goes out for 5% of calls")
    # slow only if the first copy is slow (1%) and the second does not answer in the time left (taken as 1%)
    slow_both = 0.01 * 0.01
    print(f"  a call is slow only if the first copy is slow and the second does not answer in the time left: "
          f"{100 * slow_both:.2f}% of calls")
    for n_calls in (10, 100):
        print(f"  n = {n_calls:3d}: at least one slow call on {100 * (1 - (1 - slow_both) ** n_calls):.1f}% of pages")
    print()

    print("Part 7: a product page as a chain of single-server services (assumed demands)")
    worst = max(d for _, d in DEMANDS)
    print(f"  total demand {sum(d for _, d in DEMANDS):.1f} ms; largest demand {worst:.1f} ms; "
          f"throughput bound 1000 / {worst:.1f} = {1000.0 / worst:.0f} pages/s")
    for rate in (50.0, 100.0, 150.0):
        total, rows = page_response(rate)
        print(f"  at {rate:.0f} pages/s: predicted response time {total:.1f} ms")
        for name, d, u, r in rows:
            print(f"      {name:15s} demand {d:.1f} ms   U = {u:.2f}   R = {r:5.1f} ms")


if __name__ == "__main__":
    main()
