<!--
  TOPIC · Interactions and uncertainty in a cost-benefit ranking.
  Teaches: benefits of strategies acting on the same scenario do not add (A + C: 2800 when added, 2030 together; C's marginal benefit 490, return 5.4); estimates as ranges; rank stability by simulation (A first 51%, E 49%; in the best subset with sets valued together: A 80%, E 93%, C 88%, D 92%, B 9%, F 0%); which conclusions are robust; where a measurement would change the decision (value of information).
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
| A and C together | 1,800 → 350 ms | **2,030** |

- together: each multiplies the latency by its own factor; the utility curve flattens toward the best case
- once A is in place, C adds 490 for $90k: a return of **5.4**, not 14.0
- the chosen set's benefit is 3,119, not 3,889; without C, 2,629 for $125k

**Evaluate strategies in the sets you would build**, not one at a time.

--

## Estimates as ranges

Every input was a single number. Let each improvement and side effect vary by 40% either way and each cost by 25%, and recompute 10,000 times:

<div><img src="../../topics/figures/tradeoffs/tf-stable.svg" style="height:270px" alt="For each strategy, how often it ranks first by return and how often it is in the best subset under the budget when each set is valued together, over 10,000 draws. A: first 51%, in the subset 80%. B: 0% and 9%. C: 0% and 88%. D: 0% and 92%. E: first 49%, in the subset 93%. F: 0% and 0%."></div>

--

## Which conclusions survive

| Claim | Under uncertainty |
| --- | --- |
| "A has the highest return" | a coin toss with E: **not supported** |
| "E is worth doing" | in the best subset 93% of the time: **robust** |
| "A is worth doing" | 80% of the time: **depends on C** |
| "the rewrite is the worst use of money" | never chosen: **robust** |
| "do not build the second region" | chosen 9% of the time: fairly robust, **at this budget** |

- report the conclusions that survive, and say which did not
- where the choice is unstable, a **measurement** is worth buying: a prototype of the cache would settle the freshness cost before any larger spend
- a measurement that could not change the decision is not worth its cost

