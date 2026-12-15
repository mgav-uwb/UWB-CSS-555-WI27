<!--
  TOPIC · The operational laws: utilization, Little's Law, the bottleneck bound.
  Teaches: the utilization law U = X S; Little's Law N = X R, checked on a simulation; service demand per page; the bottleneck and the throughput bound X <= 1 / D_max; each law worked on numbers.
  Needs:   latency and throughput.
  Demos:   none
  Program: topics/code/performance/queueing.py (parts 1, 7)
  Budget:  ~14 min, 7 slides.
-->

### The operational laws

> The relation between queue length, arrival rate and waiting time was used for years before John Little proved it in 1961. His paper is titled "A Proof for the Queuing Formula: L = λW".

<small>J. D. C. Little, *Operations Research*, 1961. λ (lambda) is the arrival rate</small>

--

## The utilization law

<div class="thm"><span class="tag">Law (utilization)</span>

$$U = X \times S$$

The fraction of time a server is busy is its throughput times the service time per request.

</div>

A database handles 100 queries per second, and each needs 6 ms of its processor:

$$U = 100 \times 0.006 = 0.60$$

- busy 60% of the time
- read backwards: measure $U$ and $X$, and the law gives $S$, which is hard to measure directly

--

## Little's Law

<div class="thm"><span class="tag">Law (Little)</span>

$$N = X \times R$$

The average number of requests in a system is its throughput times the average time each spends there.

</div>

- it holds for any system in steady state: one queue, a whole service, a data centre
- it needs no assumption about arrival or service times
- it lets you compute whichever of the three is hardest to measure

--

## Little's Law, checked

One server, service time 10 ms, 80 arrivals per second, simulated for 200,000 requests:

| Quantity | How obtained | Value |
| --- | --- | --: |
| throughput $X$ | completions divided by elapsed time | 80.0 per second |
| response time $R$ | mean over all requests | 48.6 ms |
| $X \times R$ | the law | 3.89 requests |
| $N$ | counted at 20,000 random instants | 3.92 requests |

The count and the product are separate measurements of the same run, and they agree.

--

## Using Little's Law

A connection pool has 20 connections. Each request holds one for 40 ms on average. How many requests per second before requests wait for a connection?

<details class="answer"><summary>Answer:</summary>

Take the pool as the system: $N \le 20$ and $R = 0.040$ s.

$$X = \frac{N}{R} \le \frac{20}{0.040} = 500 \text{ requests per second}$$

Above 500 per second the pool is the limit, whatever the database could do.

</details>

--

## Service demand and the bottleneck

One product page uses several services. Its **demand** $D$ at a service is the total service time the page needs there.

| Service | Demand per page (assumed) |
| --- | --: |
| WebUI | 4 ms |
| Auth | 1 ms |
| Persistence | 3 ms |
| Database | 6 ms |
| Image Provider | 2 ms |

- by the utilization law, each service's $U = X \times D$
- the service with the largest demand reaches 100% first: the **bottleneck**

--

## The throughput bound

<div class="thm"><span class="tag">Law (bottleneck bound)</span>

$$X \le \frac{1}{D\_{\max}}$$

No service can be more than 100% busy, so throughput cannot exceed the reciprocal of the largest demand.

</div>

$$X \le \frac{1}{0.006} = 167 \text{ pages per second}$$

- speeding up WebUI, Auth or the Image Provider does not move this bound
- to raise it: reduce the database's demand per page, or add database capacity
- with $m$ identical servers at the bottleneck the bound is $m / D\_{\max}$

