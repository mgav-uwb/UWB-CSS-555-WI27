<!--
  TOPIC · The Cost Benefit Analysis Method (CBAM).
  Teaches: CBAM (Kazman, Asundi, Klein 2001) as the step after an architecture review; scenario weights by vote; utility-response curves (worst, current, desired, best) and why utility is not linear in the response; benefit = sum of weight x change in utility; return on investment = benefit / cost; three rankings disagree (B first by benefit, fifth by return); choosing under a budget (250: A, C, D, E).
  Needs:   tradeoffs between qualities; utility trees.
  Demos:   none
  Program: topics/code/tradeoffs/cbam.py (parts 1 to 4)
  Figures: tf-utility, tf-plane (tools/gen-tradeoff-figures.py)
  Budget:  ~14 min, 8 slides.
-->

### Benefit and cost

> Kazman, Asundi and Klein developed the Cost Benefit Analysis Method with NASA's Earth Observing System Data and Information System core system as its case study.

<small>R. Kazman, J. Asundi and M. Klein, "Quantifying the Costs and Benefits of Architectural Decisions", *International Conference on Software Engineering*, 2001</small>

--

## The method in outline

1. choose the scenarios that matter most (from the review's utility tree)
2. stakeholders **vote weights** onto the scenarios: 100 votes in all
3. for each scenario, agree a **utility-response curve**
4. list the candidate **architectural strategies**
5. for each strategy, estimate the response it would achieve on each scenario it touches
6. compute each strategy's **benefit**
7. estimate each strategy's **cost**
8. rank by **return on investment**; choose within the budget

Weights here: latency 35, availability 30, freshness 20, modifiability 15.

--

## Utility is not the response

<div><img src="../../topics/figures/tradeoffs/tf-utility.svg" style="height:290px" alt="The utility-response curve for latency, drawn through four points: 4000 milliseconds with utility 0, 1800 with 40, 800 with 80 and 300 with 100. Today's level of 1800 has utility 40; strategy C reaches 900 milliseconds, utility 76; strategy A reaches 700 milliseconds, utility 84."></div>

Four points per scenario: **worst** case (utility 0), **current**, **desired**, **best** case (utility 100).

- from 1,800 ms to 800 ms is worth 40 points; from 800 ms to 300 ms, only 20
- the curve records that stakeholders stop caring past a point

--

## Benefit

<div class="def"><span class="tag">Definition (benefit of a strategy)</span>

$$B\_i = \sum\_{j} W\_j \,\bigl(U\_j(\text{expected}\_{ij}) - U\_j(\text{current}\_j)\bigr)$$

summed over the scenarios *j* the strategy affects, with $W\_j$ the scenario's weight and $U\_j$ its utility curve.

</div>

Strategy A, the cache:

| Scenario | Weight | Utility now → expected | Contribution |
| --- | --- | --- | --- |
| latency, 1,800 → 700 ms | 35 | 40 → 84 | +1,540 |
| freshness, 30 → 75 s | 20 | 80 → 56 | −475 |
| | | **benefit** | **1,065** |

--

## Return on investment

<div class="def"><span class="tag">Definition (return on investment of a strategy)</span>

$R\_i = B\_i / C\_i$, with $B\_i$ the benefit and $C\_i$ the cost of implementing strategy $i$.

</div>

| Strategy | Cost ($k) | Benefit | Return | By benefit | By return |
| --- | --- | --- | --- | --- | --- |
| A cache trip plans | 30 | 1,065 | 35.5 | 4 | **1** |
| B second region | 220 | 1,761 | 8.0 | **1** | 5 |
| C precompute transfers | 90 | 1,260 | 14.0 | 3 | 3 |
| D adapter layer | 70 | 707 | 10.1 | 6 | 4 |
| E health checks | 25 | 857 | 34.3 | 5 | 2 |
| F rewrite the core | 400 | 1,670 | 4.2 | 2 | 6 |

--

## Under a budget

<div><img src="../../topics/figures/tradeoffs/tf-plane.svg" style="height:290px" alt="Six strategies on a plane of cost against benefit, with dashed lines of equal return at 5, 10 and 30. A and E sit near the return-30 line at low cost. C and D lie between 10 and 30. B, at cost 220 and benefit 1761, and F, at cost 400 and benefit 1670, lie below the return-10 line. A, C, D and E are in the best subset under a budget of 250."></div>

Budget $250k: taking strategies in order of return gives **A, E, C, D** for $215k. An exhaustive search of all 64 subsets agrees.

--

## What the number is

- weights are votes; utilities are elicited judgments; responses are estimates; costs are estimates
- the benefit is **arithmetic on judgments**: it orders options, and its third digit means nothing
- its value:
  - every assumption is written down and can be challenged
  - side effects are priced, not forgotten
  - the option with the loudest advocate has to show its numbers

A CBAM result is reported with its inputs. A ranking without them is an opinion with a decimal point.

--

## Quick check: return and budget

| Strategy | Benefit | Cost |
| --- | --: | --: |
| P | 900 | 60 |
| Q | 400 | 16 |

The budget is 70. Which strategy does the ranking by return put first, and which do you fund?

<details class="answer"><summary>Answer:</summary>

- return: P = 900 / 60 = **15**; Q = 400 / 16 = **25**. By return, Q is first
- both cost 76, over the budget, so the choice is one or the other
- P alone gives 900; Q alone gives 400. **Fund P**

Return ranks strategies one at a time. A budget is spent on a set, and the best set is not always the top of the ranking.

</details>

