<!--
  TOPIC · Timeouts, retries, and overload.
  Teaches: the timeout as a design parameter; what a retry buys and costs (success probability, load amplification); the retry storm as a metastable failure, simulated; retry budgets, backoff and jitter; circuit breakers and load shedding.
  Needs:   failure modes; utilization and queueing.
  Demos:   none
  Program: topics/code/resilience/resilience.py (parts 4, 5)
  Figures: rs-storm (tools/gen-resilience-figures.py)
  Budget:  ~16 min, 7 slides.
-->

### Timeouts, Retries, and Overload

> Bronson and colleagues named the metastable failure: a system that stays in a failed state after the fault that put it there has been removed, held there by its own behavior, most often by retries.

<small>N. Bronson, A. Aghayev, A. Charapko and T. Zhu, "Metastable Failures in Distributed Systems", HotOS, 2021</small>

--

## The timeout

<div class="def"><span class="tag">Definition (timeout)</span>

How long a caller waits for an answer before treating the call as failed.

</div>

- it converts a **slow** dependency into a **stopped** one, which the caller can handle
- too **long**: threads are held, and the fault spreads to the caller
- too **short**: healthy but slow answers are thrown away, and the work is wasted
- a starting rule: a little above the dependency's **99th-percentile** response time under normal load

A call with **no** timeout, or a default of 30 seconds or more, is a finding in a review.

--

## What a retry buys

If each attempt fails independently with probability $q$:

| $q$ | Success in 1 attempt | In up to 3 | Attempts sent per request |
| --- | --- | --- | --- |
| 0.01 | 99.00% | 99.9999% | 1.01 |
| 0.10 | 90.00% | 99.9000% | 1.11 |
| 0.50 | 50.00% | 87.5000% | 1.75 |
| 0.90 | 10.00% | 27.1000% | 2.71 |
| 1.00 | 0.00% | 0.0000% | 3.00 |

- against **rare, independent** failures, retries are nearly free and very effective
- against a dependency that is **overloaded**, failures are not independent, and retries **triple its load**

--

## A retry storm

One server, capacity 100 per second; users send 50 per second; timeout 100 ms. For five seconds the server is three times slower.

<div><img src="../../topics/figures/resilience/rs-storm.svg" style="height:330px" alt="Requests answered in time per second over 60 seconds for three client policies. All three run at about 50 per second until second 20, when the server slows for five seconds and all three fall to near zero. With no retries the system is back to normal at second 27. With retries inside a 10 percent budget it is back at second 28. With up to three immediate retries it never recovers: arrivals stay near 145 per second, above the capacity of 100, and nothing is answered in time."></div>

--

## Why it does not recover

| Policy | Arrivals after the fault | Answered in time, seconds 20 to 60 | Back to normal |
| --- | --- | --- | --- |
| no retry | 50/s | 1594 | second 27 |
| up to 3 attempts, at once | about 145/s | 8 | never |
| the same, retries capped at 10% of the last 10 s | 50/s | 1559 | second 28 |

- the server still does the work for requests whose clients have **given up**
- so it stays busy producing answers nobody is waiting for
- the load that keeps it down is **its own clients' retries**

<div class="def"><span class="tag">Definition (metastable failure)</span>

A failed state that persists after its trigger is gone, sustained by a feedback loop.

</div>

--

## Retrying safely

- a **retry budget**: retries may be at most a set share of all requests (10% is a common choice)
- **backoff**: wait longer before each further attempt (for example 100 ms, 200 ms, 400 ms)
- **jitter**: randomize the wait, so that clients do not retry in step
- retry at **one layer** only: three layers of three attempts are 27 attempts at the bottom
- retry only what is **safe to repeat** (an idempotent operation): every retry is the guide word **repeated**

--

## Protecting the callee and the caller

<div class="def"><span class="tag">Definition (circuit breaker)</span>

A guard in the **caller**: after repeated failures it stops calling the dependency for a while and fails at once, then lets a trial call through.

</div>

<div class="def"><span class="tag">Definition (load shedding)</span>

A guard in the **callee**: when overloaded, it refuses the excess quickly instead of queueing it.

</div>

- both turn **slow** into **stopped**, on purpose
- both need a decision about what the user sees instead: a fallback, or an honest error
- a limit on queue length is load shedding in its simplest form

