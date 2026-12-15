<!--
  TOPIC · Back-of-envelope performance prediction.
  Teaches: the method (demands, utilizations, per-service response times, sum); the product page predicted at 50, 100 and 150 pages per second; what doubling the load does; what the model leaves out and which way each omission pushes; the prediction record carried to the measurement.
  Needs:   the operational laws; queueing.
  Demos:   none
  Program: topics/code/performance/queueing.py (part 7)
  Figures: pf-chain (tools/gen-performance-figures.py)
  Budget:  ~10 min, 5 slides.
-->

### Back-of-envelope prediction

> Jon Bentley devoted a "Programming Pearls" column to quick calculation as a design tool, under the title "The Back of the Envelope".

<small>J. Bentley, "Programming Pearls: The Back of the Envelope", *Communications of the ACM*, 1984</small>

--

## The method

1. list the services one request passes through
2. estimate each service's **demand** $D$ per request
3. choose the load $X$; compute each utilization $U = X \times D$
4. compute each service's response time $R = D / (1 - U)$
5. add them up; the largest $D$ gives the throughput bound $1 / D\_{\max}$

Where do the demands come from?

- a measurement of a similar system
- the utilization law run backwards on one light test
- a count of operations times a known cost per operation

--

## The product page, predicted

<div><img src="../../topics/figures/performance/pf-chain.svg" style="height:335px" alt="The product page as a chain: WebUI with demand 4 ms, Auth 1 ms, Persistence 3 ms, Database 6 ms, Image Provider 2 ms. At 50 pages per second the predicted response time is 20.4 ms, with the database 30 percent busy. At 100 pages per second it is 29.6 ms, with the database 60 percent busy and contributing 15.0 ms. At 150 pages per second it is 79.5 ms, with the database 90 percent busy and contributing 60.0 ms."></div>

--

## Doubling the load

| Load | Predicted response time | Change |
| --: | --: | --: |
| 50 pages per second | 20.4 ms | |
| 100 pages per second | 29.6 ms | +45% |
| 150 pages per second | 79.5 ms | +169% over 100 |
| 167 pages per second | unbounded | the database is 100% busy |

- doubling the load does not double the response time, and the factor depends on where you start
- the same 50 extra pages per second cost 9 ms the first time and 50 ms the second
- capacity questions are answered by the bottleneck's utilization, not by the average utilization

--

## What the model leaves out

| Left out | Pushes the real number |
| --- | --- |
| network time between services | up |
| calls made in parallel | down: the page waits for the slowest, not the sum |
| several threads or instances per service | down at high load |
| service times that are not exponential | either way |
| a load generator with a fixed number of users | down at high load |
| caches warming, garbage collection | up in the tail |

**The prediction record:** load, predicted value, model, assumptions. Write it before measuring, and keep it.

