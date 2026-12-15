<!--
  TOPIC · The Universal Scalability Law.
  Teaches: two costs of adding workers, contention (sigma) and coherency (kappa); the law; three systems computed; the peak and retrograde scaling; what coherency is physically; fitting the law to measurements; how little a fit from few points can be trusted.
  Needs:   Amdahl's law.
  Demos:   none
  Program: topics/code/scalability/usl.py (parts 3, 4, 5)
  Figures: sc-usl (tools/gen-scalability-figures.py)
  Budget:  ~15 min, 7 slides.
-->

### The Universal Scalability Law

> Neil Gunther's Universal Scalability Law adds one term to Amdahl's law. With that term a system's throughput can fall as workers are added, which Amdahl's law cannot describe and real systems do.

<small>N. J. Gunther, *Guerrilla Capacity Planning*, Springer, 2007</small>

--

## Two costs of adding a worker

| | Contention | Coherency |
| --- | --- | --- |
| Symbol | σ (sigma) | κ (kappa) |
| What happens | workers **queue** for something shared | workers must **agree** with each other |
| Grows with | $N$ | $N^2$: every pair of workers |
| Examples | one database, a lock, a single-threaded stage | cache invalidation across instances, replicas confirming a write, cluster membership messages |
| Effect alone | a ceiling (Amdahl) | a peak, then decline |

--

## The law

<div class="thm"><span class="tag">Law (Universal Scalability Law)</span>

$$X(N) = \frac{\lambda N}{1 + \sigma (N - 1) + \kappa N (N - 1)}$$

λ (lambda) is the throughput of one worker; σ is the contention share; κ is the coherency cost per pair.

</div>

- with $\sigma = 0$ and $\kappa = 0$: $X = \lambda N$, linear
- with $\kappa = 0$: Amdahl's law, with serial fraction σ and ceiling $\lambda / \sigma$
- with $\kappa > 0$: throughput peaks at

$$N^\* = \sqrt{\frac{1 - \sigma}{\kappa}}$$

--

## Three systems

<div><img src="../../topics/figures/scalability/sc-usl.svg" style="height:400px" alt="Throughput against workers for three systems, each with 100 per second from one worker. With no shared cost throughput rises linearly. With contention of 0.05 it bends toward a ceiling of 2000, reaching 1542 at 64 workers. With contention 0.05 and coherency 0.002 it peaks at 21.8 workers near 727 per second and declines to 524 at 64. Eight noisy measurements lie along the third curve."></div>

--

## In numbers

One worker serves 100 per second.

| System | $N = 8$ | $N = 16$ | $N = 32$ | $N = 64$ | |
| --- | --: | --: | --: | --: | --- |
| no shared cost | 800 | 1600 | 3200 | 6400 | linear |
| σ = 0.05 | 593 | 914 | 1255 | 1542 | ceiling 2000 |
| σ = 0.05, κ = 0.002 | 547 | 717 | 706 | 524 | peak at $N = 21.8$ |

- a coherency cost of 0.2% per pair is enough to make 64 workers slower than 12
- doubling from 32 to 64 workers **loses** a quarter of the throughput

--

## Fitting the law

Measure throughput at several $N$, then find the σ and κ that fit best.

| True values | Fitted from 8 noisy measurements, $N = 1$ to 32 |
| --- | --- |
| σ = 0.05 | σ = 0.0515 |
| κ = 0.002 | κ = 0.00209 |
| peak at $N = 21.8$ | peak at $N = 21.3$ |

- the fit is ordinary least squares after one rearrangement: $\dfrac{N}{C(N)} - 1 = \sigma (N - 1) + \kappa N (N - 1)$, with $C(N) = X(N) / X(1)$
- every measurement must be at the **same response-time requirement**, at saturation or at a fixed percentile

--

## How far to trust a fit

The same system, fitted from measurements at $N = 1, 2, 3, 4$ only, repeated 200 times with 3% noise:

| | Result |
| --- | --- |
| true peak | $N = 21.8$ |
| fits that find **no peak at all** | 92 of 200 |
| predicted peak, where there is one | median 9.9; middle 80% from 6.7 to 22.1 |
| measured up to $N = 32$ instead | median 22.0; middle 80% from 20.2 to 24.3 |

- κ is estimated from curvature that barely exists at small $N$
- a model fitted on 1 to 4 workers is a statement about 1 to 4 workers
- to predict a peak, measure near it

