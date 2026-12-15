<!--
  TOPIC · Tradeoffs between qualities.
  Teaches: a design decision as a set of effects on several scenarios; side effects (the cache: latency up 1540, freshness down 475); sensitivity and tradeoff points revisited with numbers; why "best" needs a weighting; from findings to a decision: what an evaluation hands to a decision maker.
  Needs:   scenario-based evaluation (risks, sensitivity points, tradeoff points).
  Demos:   none
  Program: topics/code/tradeoffs/cbam.py (parts 1, 2)
  Figures: tf-benefit (tools/gen-tradeoff-figures.py)
  Budget:  ~8 min, 4 slides.
-->

### Tradeoffs between qualities

> "There are no solutions. There are only trade-offs."

<small>Thomas Sowell, *A Conflict of Visions*, 1987</small>

--

## A decision has several effects

A city's transit trip planner, four scenarios:

| Scenario | Measure | Today |
| --- | --- | --- |
| latency | p95 of a trip plan at peak | 1,800 ms |
| availability | downtime a month | 90 minutes |
| freshness | age of the vehicle positions shown | 30 s |
| modifiability | time to add a transit agency's feed | 25 days |

One proposed strategy: **cache computed trip plans for 60 seconds**.

- latency: 1,800 ms → 700 ms
- freshness: 30 s → 75 s (a cached plan shows old positions)

A **tradeoff point**: one decision, two qualities, opposite directions.

--

## Six strategies, by scenario

<div><img src="../../topics/figures/tradeoffs/tf-benefit.svg" style="height:330px" alt="Stacked bars of benefit by scenario for six strategies. A, the cache: latency plus 1540, freshness minus 475, net 1065. B, a second region: availability 1341 and latency 420, net 1761. C, precompute: latency 1260. D, adapter layer: modifiability 707. E, health checks: availability 857. F, rewrite: latency 1820, modifiability minus 150, net 1670."></div>

Two strategies have a part **below zero**: the side effect.

--

## "Best" needs a weighting

- no strategy is best on every scenario
- which is best overall depends on **how much each scenario matters**, and that is the stakeholders' judgment, not the evaluator's
- an evaluation hands a decision maker:

| Item | From |
| --- | --- |
| what each option does to each scenario | measurement and models |
| how sure we are | repetition, validity, coverage |
| what each option costs | estimates, with ranges |
| what was not evaluated | an honest list |

The decision maker supplies the weights. A method for combining the two follows.

