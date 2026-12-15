<!--
  TOPIC · Interactions and uncertainty in a cost-benefit ranking.
  Teaches: benefits of strategies acting on the same scenario do not add (A + C: 2800 when added, 1820 together; C's marginal benefit 280, return 3.1); estimates as ranges; rank stability by simulation (A first 51%, E 49%; A and E in the best subset 99%, C 91%, D 90%, B 9%, F 0%); which conclusions are robust; where a measurement would change the decision (value of information).
  Needs:   CBAM.
  Demos:   none
  Program: topics/code/tradeoffs/cbam.py (parts 4, 5)
  Figures: tf-stable (tools/gen-tradeoff-figures.py)
  Budget:  ~9 min, 4 slides.
-->

### How far to trust the ranking

> "It is better to be vaguely right than exactly wrong."

<small>Carveth Read, *Logic: Deductive and Inductive*, 1898</small>

--

## Benefits do not add

A (cache) and C (precompute) both act on latency.

| | Latency | Latency benefit |
| --- | --- | --- |
| A alone | 1,800 → 700 ms | 1,540 |
| C alone | 1,800 → 900 ms | 1,260 |
| added | | 2,800 |
| A and C together | 1,800 → 500 ms | **1,820** |

- the utility curve is flat near the best case, and latency cannot fall below zero
- once A is in place, C adds 280 for $90k: a return of **3.1**, not 14.0
- the chosen set's benefit is 2,909, not 3,889; without C, 2,629 for $125k

**Evaluate strategies in the sets you would build**, not one at a time.

--

## Estimates as ranges

Every input was a single number. Let each improvement and side effect vary by 40% either way and each cost by 25%, and recompute 10,000 times:

<div><img src="../../topics/figures/tradeoffs/tf-stable.svg" style="height:270px" alt="For each strategy, how often it ranks first by return and how often it is in the best subset under the budget, over 10,000 draws. A: first 51%, in the subset 99%. B: 0% and 9%. C: 0% and 91%. D: 0% and 90%. E: first 49%, in the subset 99%. F: 0% and 0%."></div>

--

## Which conclusions survive

| Claim | Under uncertainty |
| --- | --- |
| "A has the highest return" | a coin toss with E: **not supported** |
| "A and E are worth doing" | in the best subset 99% of the time: **robust** |
| "the rewrite is the worst use of money" | never chosen: **robust** |
| "do not build the second region" | chosen 9% of the time: fairly robust, **at this budget** |

- report the conclusions that survive, and say which did not
- where the choice is unstable, a **measurement** is worth buying: a prototype of the cache would settle the freshness cost before any larger spend
- a measurement that could not change the decision is not worth its cost

