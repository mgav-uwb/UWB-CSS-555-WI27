<!--
  TOPIC · Gates on noisy measurements.
  Teaches: a static check is deterministic, a dynamic one is a measurement with run-to-run spread; a gate as a decision with two errors (false alarm, miss); thresholds against noise (5/10/15% thresholds with 6% noise, one run or the median of five; numbers from simulation); remedies (repeat and take the median, compare against a fixed limit, quieter environment, statistical comparison, warn before fail); flaky gates get removed.
  Needs:   benchmarking method; percentiles.
  Demos:   none
  Program: topics/code/continuous/fitness.py (part 3)
  Figures: ce-gate (tools/gen-continuous-figures.py)
  Budget:  ~10 min, 5 slides.
-->

### Gates on noisy measurements

> At Google, about 1.5% of all test runs report a flaky result, and almost 16% of tests have some level of flakiness.

<small>J. Micco, "Flaky Tests at Google and How We Mitigate Them", Google Testing Blog, May 2016</small>

--

## A gate is a decision under noise

A gate fails the build when the measured value crosses a threshold. Two ways to be wrong:

| | The system did not change | The system got worse |
| --- | --- | --- |
| gate **fails** the build | **false alarm** | correct |
| gate **passes** the build | correct | **miss** |

- a false alarm costs an engineer's time and, repeated, the gate's credibility
- a miss lets the regression through, to be found later at higher cost
- moving the threshold trades one error for the other

--

## Threshold against spread

<div><img src="../../topics/figures/continuous/ce-gate.svg" style="height:250px" alt="Two bell-shaped distributions of the p95 measured by one run. With no change the values center on 200 milliseconds; with the true p95 up ten percent they center on 220. The two overlap heavily. Three gate thresholds are marked at plus 5, plus 10 and plus 15 percent: 210, 220 and 230 milliseconds."></div>

A p95 with baseline 200 ms and a run-to-run standard deviation of 12 ms (6%):

- the two distributions overlap: **no threshold separates them** with one run
- a gate at +5% fails one unchanged build in five
- a gate at +10% catches a 10% regression half the time

--

## One run or the median of five

| Gate | Decide on | False alarms | 10% regression caught | 20% caught |
| --- | --- | --- | --- | --- |
| +5% | one run | 20.2% | 79.9% | 99.4% |
| +5% | median of 5 | 5.9% | 94.0% | 100.0% |
| +10% | one run | 4.8% | 49.9% | 95.2% |
| +10% | median of 5 | 0.1% | 50.1% | 99.9% |
| +15% | one run | 0.6% | 20.3% | 79.7% |
| +15% | median of 5 | 0.0% | 6.0% | 93.9% |

- the median of five has about half the spread (6.4 ms against 12 ms)
- repetition **sharpens** the gate: it does not move it
- a regression equal to the threshold is caught half the time

--

## Making a gate usable

- **repeat and take the median**: paid in machine time
- **quieten the environment**: dedicated machines, fixed data, warm-up, no neighbours
- **gate on a fixed limit** from the scenario too: small steps add up
- **prefer stable measures**: a count of database queries per page is exact; a p99 is not
- **warn, then fail**: a soft band that reports and a hard limit that blocks
- **compare distributions**, not single numbers, when the budget allows

A gate that cries wolf is removed: measure its false-alarm rate.

--

## Quick check: how often it cries wolf

A benchmark's run-to-run standard deviation is 4% of its mean. The gate fails any build that measures more than 6% slower than a fixed baseline, on one run. The team merges 30 changes a day.

How many builds that changed nothing does the gate fail in a day?

<details class="answer"><summary>Answer:</summary>

- 6% is 1.5 standard deviations above the mean
- an unchanged build lands above that **6.7%** of the time
- 30 × 0.067 = **2 false alarms a day**

Two reruns a day, every day, is how a gate comes to be ignored. Decide on the median of several runs, or reduce the noise.

</details>

