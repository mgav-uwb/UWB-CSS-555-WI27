<!--
  TOPIC · Chaos experiments.
  Teaches: a resilience experiment as hypothesis test: steady state, hypothesis, fault, observation, abort; the four principles of Basiri et al.; choosing the steady-state measure; limiting the blast radius of the experiment itself; judging the result against a service-level objective; reporting.
  Needs:   failure-mode analysis; service levels; comparing measurements.
  Demos:   none
  Program: none
  Figures: rs-experiment (tools/gen-resilience-figures.py)
  Budget:  ~14 min, 6 slides.
-->

### Chaos Experiments

> Netflix's Chaos Monkey stops virtual machine instances in the production system at random. It runs during working hours, when the engineers who must respond are at their desks.

<small>A. Basiri et al., "Chaos Engineering", *IEEE Software*, 2016</small>

--

## An experiment, with a hypothesis

<div><img src="../../topics/figures/resilience/rs-experiment.svg" style="height:240px" alt="A timeline of requests answered in time per second. A steady state near 50 per second; a fault injected at second 20 and removed at second 25, during which the measure falls to near zero; then recovery to the steady state by second 27. The parts are labeled steady state, fault, and time to recover, and a band marks the range the hypothesis allows."></div>

1. define the **steady state**: a measure of normal service, with its normal range
2. state the **hypothesis**: "with this fault, the measure stays within this range"
3. **inject** the fault, in a controlled way
4. **observe** the measure during the fault and after it is removed
5. the hypothesis holds, or you have found a weakness

--

## Principles

From Basiri and colleagues:

- build the hypothesis around **steady-state behavior**
- vary **real-world events**: the faults that happen, in the modes they happen
- run the experiment **in production**
- **automate** experiments to run continuously

In this course experiments run on your **own local deployment**: the third principle needs an organization prepared for it.

--

## Choosing the steady-state measure

| Good | Poor |
| --- | --- |
| requests answered in time, per second | processor utilization |
| share of orders completed | "all services up" |
| the indicator behind a service-level objective | a count of log errors |

- measure what **users** receive, at the edge of the system
- use the **same indicator** as the service-level objective, so the result has a verdict
- record it for long enough **before** the fault to know its normal variation

--

## Keeping the experiment small

- start with the **smallest** fault that could refute the hypothesis: one instance, one dependency
- fix the **abort condition** in advance: "stop if the error rate passes 20% for 30 seconds"
- have the **way back** ready and tested: the command that removes the fault
- one fault per experiment, so the cause of what you see is known
- tell the people who will see the effects

--

## Judging and reporting

Judge against the scenario:

- "when the Recommender stops, 99% of product pages are still served within 500 ms, and service is normal within 30 s of its return"

Report, for each experiment:

| | |
| --- | --- |
| **Prediction** | the row of the failure-mode table |
| **Steady state** | the measure and its range before the fault |
| **Fault** | what, how injected, for how long |
| **Observed** | the measure during and after; time to recover |
| **Verdict** | hypothesis held or refuted; scenario met or not |
| **Cost** | share of the error budget the experiment would have spent |

--

## Quick check: a verdict

A team stops one of a service's three replicas for five minutes at midday. Hypothesis: no visible effect.

- before the fault: 99.95% of requests answered within 300 ms
- during it: 99.2%

What is the verdict, and what is the first thing to find out?

<details class="answer"><summary>Answer:</summary>

**Refuted**: slow or failed requests went from 0.05% to 0.8%, sixteen times the usual share. First find out **when** in the five minutes they fell.

- all in the first seconds: detection and failover are slow (a timeout, a health-check interval)
- spread over the five minutes: two replicas cannot carry the midday load (capacity)

</details>

