<!--
  TOPIC · How many users are enough.
  Teaches: the Nielsen-Landauer model and where "five users" comes from; what the model assumes; problems that differ in frequency (simulation: mean 70% with five, as low as 40%); rare problems; the different question of estimating a rate (sample sizes for a margin); iterating small tests.
  Needs:   heuristic evaluation (the found(n) formula); task metrics.
  Demos:   none
  Program: topics/code/usability/testing.py (parts 4, 5)
  Figures: ut-users (tools/gen-usability-figures.py)
  Budget:  ~11 min, 5 slides.
-->

### How many users are enough?

> In Nielsen and Landauer's data from eleven studies, a single test user or evaluator found on average 31 percent of the usability problems, and the number of problems found by *i* of them followed N(1 − (1 − λ)^i).

<small>J. Nielsen and T. K. Landauer, "A Mathematical Model of the Finding of Usability Problems", ACM INTERCHI 1993</small>

--

## Where "five users" comes from

$$\text{found}(n) = 1 - (1 - \lambda)^n, \qquad \lambda = 0.31$$

| Users | 1 | 3 | 5 | 8 | 10 | 15 |
| --- | --- | --- | --- | --- | --- | --- |
| Problems seen | 31% | 67% | 84% | 95% | 98% | 100% |

The argument:

- five users show about 84% of the problems
- the sixth mostly repeats what the first five showed
- better: test with five, **fix**, and test the new design with five more

--

## When problems differ

<div><img src="../../topics/figures/usability/ut-users.svg" style="height:270px" alt="Share of problems seen against users tested, from 1 to 15. The formula with every problem met by 31 percent of users rises to 84 percent at 5 users and nearly 100 percent at 15. A simulation with 20 problems of mixed frequency rises more slowly: a mean of 70 percent at 5 users, 81 percent at 10 and 86 percent at 15, with bars showing that 90 percent of random groups of five fall between 60 and 80 percent."></div>

- nearly the same average (0.32); 6 problems common, 8 moderate, 6 rare
- five users: a mean of **70%**, and as low as **40%** in an unlucky group

--

## The rare, severe problem

A problem met by 5% of users:

$$P(\text{five users all miss it}) = 0.95^5 = 77\%$$

- frequency and severity are **independent**: a rare problem can be the one that loses an order or corrupts a record
- small tests find what is common; inspections, logs and support tickets find what is rare
- "we tested with five users and found no problem with X" is weak evidence that X is fine

--

## Two questions, two answers

| Question | Kind | Participants |
| --- | --- | --- |
| what are the main problems? | formative | 3 to 5 per round, several rounds |
| is the success rate at least 90%? | summative | by the interval needed |
| is design B faster than design A? | comparative | by the size of the difference and the spread |

Participants needed to estimate a success rate, at 95% confidence:

| Within ± | 20 points | 10 points | 5 points |
| --- | --- | --- | --- |
| Participants | 25 | 97 | 385 |

A scenario with a rate in its response measure cannot be confirmed by five people.

