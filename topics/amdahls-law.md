<!--
  TOPIC · Amdahl's law.
  Teaches: the serial fraction bounds speedup; the formula and its limit, on computed tables; reading the law as a statement about the serial part; what the serial part is in a service system; Gustafson's scaled speedup as the same arithmetic with a growing problem; a worked "your turn".
  Needs:   what scalability is.
  Demos:   none
  Program: topics/code/scalability/usl.py (parts 1, 2)
  Figures: sc-amdahl (tools/gen-scalability-figures.py)
  Budget:  ~13 min, 7 slides.
-->

### Amdahl's law

> Amdahl's 1967 paper contains no formula. The law that carries his name was written down by others from its argument: the part of a computation that must run sequentially limits what parallel hardware can gain.

<small>G. M. Amdahl, "Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities", AFIPS Spring Joint Computer Conference, 1967</small>

--

## The law

<div class="thm"><span class="tag">Law (Amdahl)</span>

If a fraction $p$ of the work can be divided among $N$ processors and the rest cannot:

$$\text{speedup}(N) = \frac{1}{(1 - p) + \dfrac{p}{N}} \qquad\qquad \text{limit as } N \text{ grows: } \frac{1}{1 - p}$$

</div>

- the serial part, $1 - p$, takes the same time however many processors there are
- the parallel part shrinks toward nothing
- so the serial part alone sets the ceiling

--

## The numbers

| Parallel part | $N = 8$ | $N = 64$ | $N = 1024$ | Limit |
| --: | --: | --: | --: | --: |
| 50% | 1.78 | 1.97 | 2.00 | 2 |
| 90% | 4.71 | 8.77 | 9.91 | 10 |
| 95% | 5.93 | 15.42 | 19.64 | 20 |
| 99% | 7.48 | 39.26 | 91.18 | 100 |

- with 95% parallel, 64 processors give a speedup of 15: three quarters of them are wasted
- going from 95% to 99% parallel is worth more than going from 64 to 1024 processors

--

## The curve

<div><img src="../../topics/figures/scalability/sc-amdahl.svg" style="height:400px" alt="Amdahl's law: speedup against the number of processors on a doubling axis, for parallel fractions of 50, 90, 95 and 99 percent. Each curve flattens toward its limit: 2, 10, 20 and 100. The ideal line, speedup equal to N, leaves all of them behind."></div>

--

## The serial part of a service

In a system of services, "serial" means: work that every request must queue for, one at a time.

- a single database that every request writes to
- a lock around shared state
- one coordinator, one leader, one registry
- a single-threaded stage in a pipeline

The architecture review's question was Amdahl's: *adding WebUI instances does not relieve the database*.

--

## Your turn: the ceiling

A request spends 2 ms of its 40 ms in a step that only one request at a time may execute.

What is the largest speedup from adding instances?

<details class="answer"><summary>Answer:</summary>

Serial fraction $2 / 40 = 5\\%$, so $p = 0.95$ and the limit is $1 / 0.05 = 20$ times the throughput of one instance.

The same answer from the bottleneck bound: the serial step completes at most $1 / 0.002 = 500$ per second; one instance does $1 / 0.040 = 25$ per second; the ratio is 20.

</details>

--

## Gustafson's reply

Amdahl fixes the problem and adds processors. In practice a bigger machine is given a **bigger problem**.

<div class="thm"><span class="tag">Law (Gustafson)</span>

If the serial part is a fraction $s$ of the time **on the $N$-processor machine**:

$$\text{scaled speedup}(N) = N - s \times (N - 1)$$

</div>

| $N$ | Amdahl, 95% parallel, fixed problem | Gustafson, 5% serial, scaled problem |
| --: | --: | --: |
| 8 | 5.93 | 7.7 |
| 64 | 15.42 | 60.9 |
| 1024 | 19.64 | 972.9 |

The two laws do not conflict: they answer different questions.

