<!--
  TOPIC · Task metrics: success, time, errors.
  Teaches: task success as a rate with a small-sample interval (adjusted Wald); levels of success; time on task as a skewed distribution (median or geometric mean; interval on the log scale); errors; the measured time against the keystroke-level prediction; reporting.
  Needs:   designing a usability test; measurement as evidence (confidence intervals).
  Demos:   none
  Program: topics/code/usability/testing.py (parts 1, 2)
  Figures: ut-success, ut-times (tools/gen-usability-figures.py)
  Budget:  ~15 min, 8 slides.
-->

### Task metrics

> For completion rates from small samples, the adjusted-Wald interval (add two successes and two failures, then compute as usual) keeps its stated coverage where the textbook formula does not.

<small>J. Sauro and J. R. Lewis, "Estimating Completion Rates from Small Samples Using Binomial Confidence Intervals", Human Factors and Ergonomics Society Annual Meeting, 2005</small>

--

## Task success

Decide before the session what each outcome is:

| Outcome | Definition |
| --- | --- |
| **success** | reached the checkable end, unaided |
| **success with help** | reached it after the facilitator intervened |
| **failure** | gave up, ran out of time, or believed they had finished and had not |

- the last kind of failure is the dangerous one: the user leaves satisfied and wrong
- the **success rate** is unaided successes over attempts
- report the counts: "6 of 8", never only "75%"

--

## A rate from eight people

<div><img src="../../topics/figures/usability/ut-success.svg" style="height:240px" alt="Success rates with 95 percent intervals for five samples. 3 of 3 succeed: interval 38 to 100 percent. 5 of 5: 51 to 100 percent. 6 of 8: 40 to 94 percent. 18 of 20: 69 to 98 percent. 45 of 50: 78 to 96 percent."></div>

<div class="thm"><span class="tag">Formula (adjusted Wald, 95%)</span>

$$\hat p = \frac{x + 2}{n + 4}, \qquad \hat p \pm 1.96\sqrt{\frac{\hat p (1 - \hat p)}{n + 4}}$$

</div>

- 6 of 8 is compatible with a true rate anywhere from 40% to 94%
- **5 of 5** does not show that everyone succeeds: the interval starts at 51%

--

## Time on task

<div><img src="../../topics/figures/usability/ut-times.svg" style="height:200px" alt="Six task times on a line from 0 to 160 seconds: 49, 58, 64, 71, 96 and 142. Marked: the model's prediction at 42.6, the median at 67.5, the geometric mean at 74.9, and the mean at 80.0."></div>

- times are **skewed**: bounded below, with a long tail of people who got stuck
- the mean (80.0 s) is pulled by one participant; the **median** (67.5 s) and the **geometric mean** (74.9 s) are not
- interval, computed on the logarithms: 50 to 112 s
- time is reported for **successes only**, beside the success rate

--

## Against the prediction

| | Time |
| --- | --- |
| keystroke-level model, practiced user | 42.6 s |
| measured, geometric mean of six first-time users | 74.9 s (50 to 112 s) |
| ratio | 1.8 |

Explain the gap by the model's assumptions:

- **not practiced**: they searched for the cart, read the form
- **errors**: one retyped the card number after the spinner changed it
- **method not known**: two looked for a review page before confirming

The scenario's 90 seconds: the interval **straddles** it.

--

## Errors

Errors are counted against a definition fixed in advance:

- a **slip**: the right intention, the wrong action (a mistyped digit)
- a **mistake**: the wrong intention (confirming the sample address as if it were a review step)
- count errors per task
- record whether each was noticed and recovered

--

## The report of a test

| Element | Example |
| --- | --- |
| who | 8 classmates, first use, desktop browser |
| task and success rule | as given to participants |
| success | 6 of 8 (95% interval 40% to 94%) |
| time, successes only | geometric mean 74.9 s (50 to 112 s), measured while thinking aloud |
| problems | ranked, each with how many met it and what they did |

--

## Quick check: six of eight

Eight participants attempt the task; six complete it without help. The requirement says 80% of users complete it.

Is the requirement met?

<details class="answer"><summary>Answer:</summary>

Adjusted Wald: the 95% interval for the completion rate is **40% to 94%**.

- the interval contains 80%, so the test does not show the requirement failed
- it also contains 50%, so the test does not show it met
- the honest report: 6 of 8, interval 40% to 94%, requirement undecided at this sample size

</details>

