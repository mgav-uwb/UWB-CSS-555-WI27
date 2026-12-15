"""
omission.py: the same server and the same stall, measured by a closed and by an open load
generator. Deterministic: no random numbers.

Part 1  the two tests side by side
Part 2  what each generator sent during the stall
Part 3  how many requests a percentile rests on

    python3 omission.py
"""
import heapq
import math

SERVICE = 0.020        # seconds of work per request, one server, first come first served
USERS = 20             # closed test: 20 users, each sending one request per second
RATE = 20              # open test: 20 requests per second, whatever happens
DURATION = 120.0       # seconds
STALL = (60.0, 65.0)   # the server does nothing between these times


def serve(arrival, free_at):
    """When a request arriving at `arrival` starts and finishes; the server is free at `free_at`."""
    start = max(arrival, free_at)
    if STALL[0] <= start < STALL[1]:
        start = STALL[1]
    return start, start + SERVICE


def closed():
    """Each user sends, waits for the answer, and sends again one second after its previous send, or at once if late."""
    sends = [(i / USERS, i) for i in range(USERS)]
    heapq.heapify(sends)
    free_at, out = 0.0, []
    while sends:
        t, user = heapq.heappop(sends)
        if t >= DURATION:
            continue
        start, done = serve(t, free_at)
        free_at = done
        out.append((t, done - t))
        heapq.heappush(sends, (max(t + 1.0, done), user))
    return out


def open_load():
    """A request every 1 / RATE seconds, whether or not earlier ones were answered."""
    free_at, out = 0.0, []
    for i in range(int(DURATION * RATE)):
        t = i / RATE
        start, done = serve(t, free_at)
        free_at = done
        out.append((t, done - t))
    return out


def pct(values, p):
    """The p-th percentile, nearest rank."""
    s = sorted(values)
    return s[max(0, math.ceil(p / 100 * len(s)) - 1)]


def main():
    c, o = closed(), open_load()
    print(f"Part 1: one server, {1000 * SERVICE:.0f} ms per request; it stalls from second {STALL[0]:.0f} to {STALL[1]:.0f} of a {DURATION:.0f} s test")
    print("  generator                    requests    mean    median       p99       max   slower than 1 s")
    for name, rows in ((f"closed, {USERS} users", c), (f"open, {RATE} per second", o)):
        r = [x[1] for x in rows]
        slow = sum(1 for v in r if v > 1.0)
        print(f"  {name:26s} {len(r):8d}  {1000 * sum(r) / len(r):6.0f}  {1000 * pct(r, 50):6.0f} ms  {1000 * pct(r, 99):6.0f} ms  {1000 * max(r):6.0f} ms   {slow:4d} ({100 * slow / len(r):.1f}%)")
    print()

    print("Part 2: requests sent while the server was stalled")
    for name, rows in (("closed", c), ("open", o)):
        n = sum(1 for t, _ in rows if STALL[0] <= t < STALL[1])
        print(f"  {name:7s} {n:4d}")
    back = max(t for t, r in o if r > 2 * SERVICE)
    print(f"  the open test's response time is back to normal for requests sent after second {back:.1f}")
    print()

    print("Part 3: requests that lie above a percentile, by test size")
    print("  requests     above p95   above p99   above p99.9")
    for n in (100, 1000, 6000, 100000):
        print(f"  {n:8d}   {n * 0.05:9.0f}   {n * 0.01:9.0f}   {n * 0.001:11.1f}")


if __name__ == "__main__":
    main()
