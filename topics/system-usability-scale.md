<!--
  TOPIC · The System Usability Scale.
  Teaches: satisfaction measured by a standard questionnaire; the ten items and the scoring rule; what the score is (0 to 100, not a percentage); reading a score against published norms; small samples and the interval; what the scale cannot tell.
  Needs:   task metrics; measurement as evidence (scales).
  Demos:   none
  Program: topics/code/usability/testing.py (part 3)
  Figures: ut-sus (tools/gen-usability-figures.py)
  Budget:  ~10 min, 5 slides.
-->

### The System Usability Scale

> John Brooke wrote the System Usability Scale at Digital Equipment Corporation in 1986 and called it "quick and dirty". Ten statements, five response options each.

<small>J. Brooke, "SUS: A 'Quick and Dirty' Usability Scale", in P. W. Jordan et al. (eds.), *Usability Evaluation in Industry*, Taylor and Francis, 1996</small>

--

## The ten items

Each rated from 1 (strongly disagree) to 5 (strongly agree), right after the tasks:

<div style="font-size:0.78em">

1. I think that I would like to use this system frequently.
2. I found the system unnecessarily complex.
3. I thought the system was easy to use.
4. I think that I would need the support of a technical person to be able to use this system.
5. I found the various functions in this system were well integrated.
6. I thought there was too much inconsistency in this system.
7. I would imagine that most people would learn to use this system very quickly.
8. I found the system very cumbersome to use.
9. I felt very confident using the system.
10. I needed to learn a lot of things before I could get going with this system.

</div>

--

## Scoring

<div class="def"><span class="tag">Rule (scoring)</span>

- odd items: answer − 1
- even items: 5 − answer
- add the ten contributions (0 to 40) and multiply by **2.5**

</div>

| Item | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Answer | 4 | 2 | 4 | 1 | 3 | 2 | 5 | 2 | 4 | 2 |
| Contribution | 3 | 3 | 3 | 4 | 2 | 3 | 4 | 3 | 3 | 3 |

Sum 31, score $31 \times 2.5 = 77.5$.

- the result runs from 0 to 100 and is **not a percentage**

--

## Reading a score

<div><img src="../../topics/figures/usability/ut-sus.svg" style="height:190px" alt="Eight System Usability Scale scores on a line from 0 to 100: 27.5, 30, 55, 60, 67.5, 75, 77.5 and 95. Their mean is 60.9 with a 95 percent interval from 41.5 to 80.4. A reference line at 68 marks the average across published studies."></div>

- across several hundred published studies the average score is about **68**
- eight participants here: mean 60.9, interval **41.5 to 80.4**
- the interval contains 68: this sample cannot say whether the system is below or above average

<small>J. Sauro, *A Practical Guide to the System Usability Scale*, 2011</small>

--

## What the score cannot do

- it does not say **what** is wrong: two systems with different problems can score alike
- it measures the participant's **impression**, which follows the last task more than the first
- people rate systems they failed with surprisingly kindly: a participant who never finished may still answer 4 to "easy to use"
- the answers are **ordinal**; summing them is a convention, accepted because the result behaves well in practice

Report it beside success and time. A score without the other two is satisfaction with an unknown experience.

