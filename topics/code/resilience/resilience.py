"""
resilience.py: the arithmetic of availability, and a retry storm.

Part 1  availability of one service from its time to failure and its time to repair
Part 2  a request that needs several services: availabilities multiply
Part 3  replicas: what redundancy buys, and what a shared cause of failure takes back
Part 4  retries: the chance of success after n attempts, and the extra load they send
Part 5  a retry storm: a server slows for five seconds; three client policies compared

    python3 resilience.py
"""
import heapq
import random
from collections import deque

SEED = 555                    # fixed, so the output is reproducible
MONTH_MIN = 30 * 24 * 60      # minutes in a 30-day month

# Part 5
SERVICE_MS = 10.0             # mean service time: capacity 100 requests per second
RATE = 50.0                   # requests per second from users: utilization 0.50
TIMEOUT_MS = 100.0            # a client gives up on an attempt after this long
SLOW_FROM, SLOW_TO = 20.0, 25.0   # seconds: service times are tripled in this window
SLOW_FACTOR = 3.0
END_S = 60.0
BUDGET_WINDOW_S = 10.0        # a retry budget looks this far back
BUDGET = 0.10                 # retries allowed, as a share of the attempts in the window


def availability(mttf_h, mttr_h):
    """Fraction of time up, from mean time to failure (the length of an up period) and mean
    time to repair (the length of a down period), in hours. One cycle, failure to failure,
    lasts MTTF + MTTR: that sum is the mean time between failures."""
    return mttf_h / (mttf_h + mttr_h)


def down_minutes(a):
    return (1.0 - a) * MONTH_MIN


def series(avails):
    """All of them are needed."""
    p = 1.0
    for a in avails:
        p *= a
    return p


def replicas(a, n, shared=0.0):
    """n replicas, any one suffices. A fraction `shared` (the beta factor) of each replica's
    downtime has a cause common to all of them (the same bad deployment, the same network, the
    same bug); the rest strikes each replica independently."""
    u = 1.0 - a
    common, own = shared * u, (1.0 - shared) * u
    return 1.0 - (common + own ** n)        # both are rare, so their overlap is left out


def after_attempts(p_fail, n):
    """Chance that at least one of n independent attempts succeeds, and the mean attempts sent."""
    success = 1.0 - p_fail ** n
    mean_attempts = (1.0 - p_fail ** n) / (1.0 - p_fail) if p_fail < 1.0 else float(n)
    return success, mean_attempts


def storm(policy):
    """
    One server, first come first served. Users send RATE requests per second. An attempt that
    has not been answered within TIMEOUT_MS has failed for its client, but the server still
    does the work: it cannot tell that nobody is waiting.

    policy "none"    one attempt, no retry
    policy "retry"   up to 3 attempts, each retry sent the moment the previous attempt times out
    policy "budget"  the same, but a retry is sent only if, over the last BUDGET_WINDOW_S seconds,
                     retries have been under 10% of all attempts; the test is made when the
                     attempt times out, which is when the client learns that it failed

    Returns per-second lists: attempts arriving, and requests answered in time.
    """
    rng = random.Random(SEED)
    events, t = [], 0.0
    while t < END_S:
        t += rng.expovariate(RATE)
        heapq.heappush(events, (t, 1))               # (send time in s, attempt number)
    seconds = int(END_S)
    arrived, good = [0] * seconds, [0] * seconds
    free_at = 0.0
    sent, retried = deque(), deque()        # send times of all attempts, and of retries, in the window
    while events:
        t, attempt = heapq.heappop(events)
        if t >= END_S:
            continue
        for window in (sent, retried):
            while window and window[0] < t - BUDGET_WINDOW_S:
                window.popleft()
        if attempt > 1:                     # a timeout has just happened: may this client retry?
            if policy == "budget" and len(retried) >= BUDGET * len(sent):
                continue
            retried.append(t)
        sent.append(t)
        arrived[int(t)] += 1
        start = max(t, free_at)
        service = rng.expovariate(1.0 / SERVICE_MS) / 1000.0
        if SLOW_FROM <= start < SLOW_TO:
            service *= SLOW_FACTOR
        free_at = start + service
        if free_at - t <= TIMEOUT_MS / 1000.0:
            if free_at < END_S:
                good[int(free_at)] += 1
            continue
        if policy != "none" and attempt < 3:
            heapq.heappush(events, (t + TIMEOUT_MS / 1000.0, attempt + 1))
    return arrived, good


def main():
    print("Part 1: one service")
    for mttf, mttr in ((720, 0.5), (720, 4), (168, 0.5)):
        a = availability(mttf, mttr)
        print(f"  runs {mttf:4d} h before failing, repaired in {mttr:3.1f} h: availability {100 * a:.3f}%, "
              f"down {down_minutes(a):.0f} minutes a month")
    print()

    print("Part 2: a request that needs every one of several services")
    for n in (1, 3, 5, 10, 30):
        a = series([0.999] * n)
        print(f"  {n:2d} services at 99.9% each: {100 * a:.2f}%, down {down_minutes(a):.0f} minutes a month")
    page = [("WebUI", 0.9995), ("Auth", 0.9995), ("Persistence", 0.9995), ("Database", 0.999), ("Image Provider", 0.9995)]
    a = series([x for _, x in page])
    print(f"  the product page ({', '.join(f'{n} {100 * x:.2f}%' for n, x in page)}): {100 * a:.2f}%")
    a = series([x for n, x in page if n != "Image Provider"])
    print(f"  the same page if it can be served without the Image Provider: {100 * a:.2f}%")
    print()

    print("Part 3: replicas of a service that is 99% available")
    print("  replicas   independent   10% of downtime shared")
    for n in (1, 2, 3):
        print(f"  {n:8d}   {100 * replicas(0.99, n):10.4f}%   {100 * replicas(0.99, n, 0.10):10.4f}%")
    print()

    print("Part 4: retries when each attempt fails with probability q")
    print("      q   success with 1, 2, 3 attempts       mean attempts sent (up to 3)")
    for q in (0.01, 0.10, 0.50, 0.90, 1.00):
        s = [after_attempts(q, n)[0] for n in (1, 2, 3)]
        print(f"  {q:5.2f}   {100 * s[0]:6.2f}%  {100 * s[1]:6.2f}%  {100 * s[2]:8.4f}%    {after_attempts(q, 3)[1]:5.2f}")
    print()

    print(f"Part 5: capacity {1000 / SERVICE_MS:.0f}/s, users send {RATE:.0f}/s, timeout {TIMEOUT_MS:.0f} ms; "
          f"service is {SLOW_FACTOR:.0f} times slower from second {SLOW_FROM:.0f} to {SLOW_TO:.0f}")
    results = {p: storm(p) for p in ("none", "retry", "budget")}
    print("                  no retry          retry at once      retry within a budget")
    print("  seconds     arrive  in time      arrive  in time      arrive  in time    (per second)")
    for lo in range(10, 60, 5):
        cells = []
        for p in ("none", "retry", "budget"):
            arrived, good = results[p]
            cells.append(f"{sum(arrived[lo:lo + 5]) / 5:6.0f}  {sum(good[lo:lo + 5]) / 5:7.0f}")
        print(f"  {lo:2d} to {lo + 5:2d}    " + "     ".join(cells))
    for p, name in (("none", "no retry"), ("retry", "retry at once"), ("budget", "retry within a budget")):
        arrived, good = results[p]
        back = next((s for s in range(int(SLOW_TO), int(END_S)) if good[s] >= 0.9 * RATE), None)
        total = sum(good[int(SLOW_FROM):])
        print(f"  {name:22s} answered in time from second {SLOW_FROM:.0f} on: {total:5d}; "
              + (f"back to normal in second {back}" if back is not None else "never back to normal in this run"))


if __name__ == "__main__":
    main()
