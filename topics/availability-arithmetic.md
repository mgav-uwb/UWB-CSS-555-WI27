<!--
  TOPIC · Availability arithmetic.
  Teaches: resilience against availability; availability from time between failures and time to repair; a request that needs several services (availabilities multiply); replicas and shared causes of failure; degraded service.
  Needs:   service levels (availability objectives, error budgets).
  Demos:   none
  Program: topics/code/resilience/resilience.py (parts 1, 2, 3)
  Figures: rs-series (tools/gen-resilience-figures.py)
  Budget:  ~14 min, 6 slides.
-->

### Availability Arithmetic

> Jim Gray's 1985 study of failures reported by customers of Tandem's fault-tolerant systems attributed more outages to system administration and to software than to hardware.

<small>J. Gray, "Why Do Computers Stop and What Can Be Done About It?", Tandem Technical Report 85.7, 1985</small>

--

## Two words

<div class="def"><span class="tag">Definition (availability)</span>

The fraction of time, or of requests, for which the system gives correct service.

</div>

<div class="def"><span class="tag">Definition (resilience)</span>

How the system behaves **when something goes wrong**: how far the fault spreads, what users see meanwhile, and how long recovery takes.

</div>

- availability is the **outcome**; resilience is the **property of the design** that produces it
- a resilience scenario names the fault as its **stimulus**: "the image service stops answering"

--

## Availability of one service

<div class="thm"><span class="tag">Formula</span>

$$A = \frac{\text{MTTF}}{\text{MTTF} + \text{MTTR}}$$

MTTF is the mean time to failure (a period of working); MTTR is the mean time to repair. One whole cycle is the mean time between failures: MTBF = MTTF + MTTR.

</div>

| Runs before failing | Repaired in | Availability | Down per 30 days |
| --- | --- | --- | --- |
| 720 h | 0.5 h | 99.931% | 30 min |
| 720 h | 4 h | 99.448% | 239 min |
| 168 h | 0.5 h | 99.703% | 128 min |

- failing **four times as often** with fast repair beats failing rarely with slow repair
- time to repair = time to **detect** + time to **decide** + time to **fix**

--

## A request that needs several services

<div class="thm"><span class="tag">Rule (series)</span>

A request needs all $n$ services; they fail independently:

$$A = A\_1 \times A\_2 \times \dots \times A\_n$$

</div>

<div><img src="../../topics/figures/resilience/rs-series.svg" style="height:205px" alt="Availability of a request against the number of services it needs, each 99.9 percent available: 99.90 percent with 1, 99.70 with 3, 99.50 with 5, 99.00 with 10, 97.04 with 30. Downtime per 30 days rises from 43 minutes to 1277 minutes."></div>

- an objective of 99.9% for a page that needs 10 services demands far more than 99.9% of each

--

## Replicas, and what they share

<div class="thm"><span class="tag">Rule (parallel)</span>

If any one of $n$ independent replicas suffices: $A = 1 - (1 - A\_1)^n$

</div>

| Replicas of a 99% service | Independent | 10% of downtime has a shared cause |
| --- | --- | --- |
| 1 | 99.0000% | 99.0000% |
| 2 | 99.9900% | 99.8919% |
| 3 | 99.9999% | 99.8999% |

- a **shared cause** takes all replicas at once: the same deployment, the same configuration, the same bug, the same network
- with a shared cause, the third replica buys almost nothing

--

## Degraded service

The store's product page needs WebUI, Auth, Persistence, the database and the Image Provider.

| Design | Availability of the page |
| --- | --- |
| every service required | 99.70% |
| page served **without images** when the Image Provider is down | 99.75% |

- a dependency the request can do without should **not** be in the series
- the design question for every dependency: **required**, or **optional with a fallback**?
- a fallback is a claim; it is tested by removing the dependency

