<!--
  TOPIC · Comparing two measurements.
  Teaches: the confidence interval on a difference of means; reading it against zero and against the smallest difference that matters; the same comparison at 5, 10 and 30 runs; effect size (Cohen's d, relative change); statistical vs. practical significance; the bootstrap as a formula-free check; what to report.
  Needs:   variation and repetition.
  Demos:   none
  Program: topics/code/measurement/compare.py (part 3)
  Figures: mv-ci-n (tools/gen-measurement-figures.py)
  Budget:  ~15 min, 7 slides.
-->

### Comparing two measurements

> Jacob Cohen titled his 1994 paper on the misuse of significance tests "The Earth Is Round (p < .05)".

<small>J. Cohen, "The Earth Is Round (p < .05)", *American Psychologist*, 1994</small>

--

## The interval on a difference

<div class="def"><span class="tag">Formula (difference of two means, n runs of each)</span>

$$\Delta = \bar{x}\_Q - \bar{x}\_P \qquad\qquad \text{95\\% interval} = \Delta \pm t \times s\_p \sqrt{\frac{2}{n}}$$

Δ (capital delta) is the difference of the means; $s\_p$ is the pooled standard deviation, $\sqrt{(s\_P^2 + s\_Q^2)/2}$; $t$ has $2n - 2$ degrees of freedom.

</div>

With ten runs of each:

$$\Delta = 38.47 - 39.38 = -0.91 \text{ ms} \qquad\qquad \text{interval: } -2.60 \text{ to } +0.78 \text{ ms}$$

The interval contains 0. Ten runs cannot say whether Q is faster.

--

## More runs

<div><img src="../../topics/figures/measurement/mv-ci-n.svg" style="height:270px" alt="The 95 percent interval on the difference Q minus P. With 5 runs each: plus 0.12, from minus 2.80 to plus 3.05. With 10 runs each: minus 0.91, from minus 2.60 to plus 0.78. With 30 runs each: minus 1.78, from minus 2.74 to minus 0.81. The true difference, minus 2, lies inside all three; only the third excludes zero."></div>

- 5 runs: the estimate has the wrong sign
- 30 runs: the interval excludes zero, and Q is faster by 0.8 to 2.7 ms

--

## Reading an interval

Decide beforehand the **smallest difference that matters**. Suppose it is 1 ms.

| The interval | Reading |
| --- | --- |
| lies entirely beyond −1 ms | Q is faster by an amount that matters |
| excludes 0, includes −1 (here: −2.74 to −0.81) | Q is faster; whether by enough is not settled |
| includes 0, and is narrower than ±1 | no difference that matters |
| includes 0, and is wide | the experiment could not tell; run more |

"No significant difference" covers the last two rows, which call for opposite decisions.

--

## Effect size

<div class="def"><span class="tag">Definition (effect size)</span>

$$\text{Cohen's } d = \frac{\bar{x}\_Q - \bar{x}\_P}{s\_p} \qquad\qquad \text{relative change} = \frac{\bar{x}\_Q - \bar{x}\_P}{\bar{x}\_P}$$

</div>

| Runs of each | Difference | Cohen's $d$ |
| --: | --: | --: |
| 5 | +0.12 ms | +0.06 |
| 10 | −0.91 ms | −0.51 |
| 30 | −1.78 ms | −0.95 |

- Cohen's $d$ expresses the difference in units of run-to-run noise; the true value here is $-2.0 / 2.0 = -1.0$
- the relative change says what it is worth: 38 ms against 40 ms is −5%

--

## Significant and important

- with enough runs, **any** difference becomes statistically detectable
  - at 123 runs of each, a 0.5 ms difference is found reliably
- whether 0.5 ms in 40 matters is a question about the scenario's response measure
- the reverse also happens: a difference that matters, hidden by too few runs

| | Matters | Does not matter |
| --- | --- | --- |
| **Detected** | act on it | report it, do not act |
| **Not detected** | run more | stop |

--

## Reporting a comparison

- what was compared, and the one thing that differed
- the environment: machine, data, versions, warm-up
- the number of runs, and the order they were made in
- each mean with its 95% interval
- the **difference** with its 95% interval, and the relative change
- the smallest difference that matters, and the reading
- the main threat to validity

A check that needs no formula: resample the runs with replacement 10,000 times and take the middle 95% of the differences (the **bootstrap**). For ten runs of each it gives −2.37 to +0.59 ms, against −2.60 to +0.78 from the formula.

