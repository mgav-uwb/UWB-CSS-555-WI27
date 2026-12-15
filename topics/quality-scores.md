<!--
  TOPIC · Why single-number quality scores mislead.
  Teaches: how composite scores are built (the maintainability index, letter grades); four defects: averaging over a skewed distribution, arithmetic on ordinal ratings, hidden weights, no scenario; Goodhart's law; what to report instead.
  Needs:   measurement scales; hotspots.
  Demos:   none
  Program: topics/code/history/history.py (part 7)
  Figures: none
  Budget:  ~8 min, 4 slides.
-->

### Single-Number Quality Scores

> "Any observed statistical regularity will tend to collapse once pressure is placed upon it for control purposes."

<small>C. A. E. Goodhart, "Problems of Monetary Management: The U.K. Experience", 1975</small>

--

## How a score is built

The maintainability index (Oman and Hagemeister, 1992), per module:

$$MI = 171 - 5.2 \ln V - 0.23\, G - 16.2 \ln L$$

$V$ is Halstead volume, $G$ cyclomatic complexity, $L$ lines of code.

- three size-like measures, combined with **weights fitted to a few systems of the 1990s**
- then **averaged** over all modules, and often mapped to a grade

Letter grades from current tools work the same way: rule violations, each with an assigned cost, summed and divided by size.

--

## Four defects

| Defect | Example |
| --- | --- |
| **averaging a skewed distribution** | `image`: mean 59 lines per class, and one class of 548 that takes 60% of the changes |
| **arithmetic on ordinal ratings** | "severity 3" plus "severity 1" is not "severity 4" |
| **hidden weights** | who decided a long method costs 20 minutes and a cycle costs 2 hours? |
| **no scenario** | the score is the same whether the hot code or the dead code is the tangled part |

And once a score is a target, it is **gamed**: splitting a class in two improves every average and no change scenario.

--

## What to report instead

| In place of | Report |
| --- | --- |
| a grade for the code base | the **five** places where change is costly and frequent |
| an average | the **distribution**: median, tail, and the named outliers |
| a rule count | each finding with its **scenario** and its evidence |
| a score over time | the **trend** of specific measures: propagation cost, commits crossing modules, fix density |

A single number is useful in one role: the **trend of one well-defined measure** on one system.

