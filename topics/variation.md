<!--
  TOPIC · Variation and repetition.
  Teaches: every run gives a different number; how often a single-run comparison points the wrong way; mean, standard deviation, standard error; the 95% confidence interval for a mean and what it does and does not say; how many runs a wanted precision needs.
  Needs:   measurement scales, validity.
  Demos:   none
  Program: topics/code/measurement/compare.py (parts 1, 2, 4, 5)
  Figures: mv-runs (tools/gen-measurement-figures.py)
  Budget:  ~15 min, 7 slides.
-->

### Variation and repetition

> William Sealy Gosset, a brewer at Guinness, published the distribution of the mean of a small sample in 1908 under the pseudonym "Student". His samples were small because each one was a batch of beer.

<small>Student, "The Probable Error of a Mean", *Biometrika*, 1908</small>

--

## The question

<div class="problem-card"><b>Problem</b>P: connection pool of 16<br>Q: connection pool of 64<br>is Q faster?</div>

- one **run** is a 5-minute load test; it reports one number, the median response time
- no two runs give the same number: the machine, the network and the data are never in the same state
- here the truth is known, because the runs are simulated:

| | True median | Run-to-run standard deviation |
| --- | --: | --: |
| P | 40.0 ms | 2.0 ms |
| Q | 38.0 ms | 2.0 ms |

Q is 5% faster. Can measurement find that?

--

## One run of each

Run P once and Q once, and compare.

**In 23.9% of such comparisons, Q looks slower than P.**

- the difference of two runs has standard deviation $2.0 \times \sqrt{2} = 2.83$ ms, larger than the 2.0 ms being looked for
- nothing in a single pair of numbers reveals whether it is one of the 23.9%

--

## Ten runs of each

<div><img src="../../topics/figures/measurement/mv-runs.svg" style="height:290px" alt="Dot plot of ten runs each. Configuration P: runs from 35.8 to 41.7 ms, mean 39.38, 95 percent interval 38.00 to 40.76; true value 40. Configuration Q: runs from 36.5 to 40.9 ms, mean 38.47, interval 37.27 to 39.66; true value 38."></div>

The runs overlap almost completely: the fastest P run (35.8 ms) beats every Q run.

--

## Three numbers for a sample

<div class="def"><span class="tag">Definition</span>

For $n$ runs with mean $\bar{x}$ and standard deviation $s$:

$$\text{standard error} = \frac{s}{\sqrt{n}} \qquad\qquad \text{95\\% interval} = \bar{x} \pm t \times \frac{s}{\sqrt{n}}$$

$t$ is taken from Student's distribution for $n - 1$ degrees of freedom; for $n = 10$, $t = 2.262$.

</div>

| | Mean | $s$ | Standard error | 95% interval |
| --- | --: | --: | --: | --- |
| P | 39.38 | 1.92 | 0.61 | 38.00 to 40.76 |
| Q | 38.47 | 1.66 | 0.53 | 37.27 to 39.66 |

- $s$ describes the **runs**; the standard error describes the **mean**

--

## What "95%" means

Repeat the whole experiment 10,000 times, ten runs of each configuration, and compute the interval each time.

**The interval contains the true value in 95.0% of the experiments.**

- 95% is a property of the **procedure**: it is right 19 times in 20
- for any one interval, the truth is inside or it is not, and we cannot tell which
- the interval covers run-to-run variation only; a confound moves the whole interval and it stays just as narrow

--

## How many runs?

For a 95% interval on the **difference** of two means no wider than $\pm w$:

$$n \approx 2 \left( \frac{1.96 \times s}{w} \right)^2 \text{ runs of each}$$

| Wanted precision $w$ | Runs of each, with $s = 2.0$ ms |
| --: | --: |
| ±2.0 ms | 8 |
| ±1.0 ms | 31 |
| ±0.5 ms | 123 |

- half the width costs four times the runs
- to find a 2 ms difference, ±1 ms is a sensible aim: 31 runs of each

