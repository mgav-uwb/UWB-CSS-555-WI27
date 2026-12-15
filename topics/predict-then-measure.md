<!--
  TOPIC · Predict, then measure.
  Teaches: analytical (prescriptive) and empirical (agile) evaluation, with one of each per quality dimension; what each can and cannot show; the predict, measure, explain-the-gap method and why the prediction is written first; the method worked on the cache (a model that matches the mean and says nothing about the 99th percentile); the three sources of a gap.
  Needs:   evaluation as evidence (designs A and B, the run).
  Demos:   none
  Program: code/evaluation-as-evidence/cache_claim.py (the predicted and simulated means)
  Budget:  ~16 min, 7 slides.
-->

### Predict, then measure

> “If it disagrees with experiment, it's wrong. In that simple statement is the key to science.”

<small>R. P. Feynman, *The Character of Physical Law*, 1965, chapter 7</small>

--

## Two families of evaluation

<div class="def"><span class="tag">Definition (analytical and empirical evaluation)</span>

**Analytical**: reason about the design without running it, using models, structure and reviews.

**Empirical**: observe the system, by measuring it while it runs or by mining its history.

</div>

The catalog's words for them are **prescriptive** and **agile**:

- a prescriptive process evaluates the design at a gate, before building on it
- an agile process evaluates continuously, on what has been built

--

## One of each, per dimension

| Dimension | Analytical | Empirical |
| --- | --- | --- |
| Performance | queueing model | load test |
| Scalability | scalability law, predicted | the same law, fitted to measurements |
| Resilience | failure-mode analysis | fault injection |
| Maintainability | coupling and dependency structure | change and defect history |
| Usability | heuristic evaluation | user test |
| Security | threat model | scans and verification |

All dimensions together: a scenario-based architecture review, then checks that run on every build.

--

## What each can show

| | Analytical | Empirical |
| --- | --- | --- |
| Available | before anything runs | once something runs |
| Cost | hours | days, plus the test environment |
| Covers | cases nobody has built or dares to run | only the cases that were run |
| Fails when | an assumption is wrong | the test differs from real use |
| Surprises | none: it returns what was assumed | whatever the system does |

Each covers the other's weak row.

--

## The method

1. **Predict.** Write the expected result and the reasoning behind it.
2. **Measure.**
3. **Explain the gap** between the two.

Why the prediction is written first:

- after seeing a result, people recall having expected it
- a prediction made afterwards always agrees, and teaches nothing

<small>B. Fischhoff, "Hindsight ≠ Foresight: The Effect of Outcome Knowledge on Judgment Under Uncertainty", *Journal of Experimental Psychology: Human Perception and Performance*, 1975</small>

--

## Predicting the cache

<div class="problem-card"><b>Inputs</b>mean lookup 1.05 ms<br>mean database read 22.66 ms<br>hits 90%</div>

<div class="thm"><span class="tag">Model (mean response time of design B)</span>

$$\text{mean}\_B = \text{lookup} + (1 - h) \times \text{read}$$

$h$ is the hit ratio; every request pays for the lookup, a miss also pays for the read.

</div>

$$\text{mean}\_B = 1.05 + 0.10 \times 22.66 = 3.31 \text{ ms}$$

| | predicted | simulated |
| --- | --: | --: |
| mean of B, 90% hits | 3.31 | 3.3 |
| mean of B, 50% hits | 12.38 | 12.4 |
| p99 of B, 90% hits | no prediction | 38.6 |

--

## Where a gap comes from

- the **model** leaves something out
  - the cache model has no term for a cold start
- an **input** is wrong
  - the hit ratio was assumed, never measured
- the **measurement** is wrong
  - the test asked for the same 10 products, so every request hit

The third is as common as the first two. A measurement is not correct because it is a measurement.

