<!--
  TOPIC · Measurement and its scales.
  Teaches: measurement as a mapping from an attribute of an entity to a symbol that preserves a relation; entities (product, process, resource) and internal vs. external attributes; direct vs. derived measures; the four scales (nominal, ordinal, interval, ratio) and the statements each permits; the mean of an ordinal rating.
  Needs:   evaluation as evidence.
  Demos:   none
  Program: topics/code/measurement/compare.py (part 7)
  Budget:  ~13 min, 6 slides.
-->

### Measurement and its scales

> “When you can measure what you are speaking about, and express it in numbers, you know something about it; but when you cannot measure it, when you cannot express it in numbers, your knowledge is of a meagre and unsatisfactory kind.”

<small>W. Thomson (Lord Kelvin), "Electrical Units of Measurement", lecture of 1883, in *Popular Lectures and Addresses*, vol. 1</small>

--

## What measuring is

<div class="def"><span class="tag">Definition (measurement)</span>

Assigning a number or symbol to an **attribute** of an **entity**, by a stated rule, so that relations among the numbers reflect relations among the entities.

</div>

| Entity | Internal attribute | External attribute |
| --- | --- | --- |
| product: a module | size, coupling | how hard it is to change |
| process: a code review | duration, comments made | how many defects it prevents |
| resource: a server | processors, memory | requests it can serve per second |

- an **internal** attribute is measured from the entity alone
- an **external** attribute appears only when the entity meets an environment

--

## Direct and derived

- a **direct** measure involves one attribute: lines of code, a response time, a count of defects
- a **derived** measure is computed from others: defects per thousand lines, requests per second

A derived measure inherits the faults of every measure in it.

| Derived measure | Hidden choice |
| --- | --- |
| defects per thousand lines | which lines count; which reports are defects |
| availability | which minutes count as down |
| test coverage | lines, branches, or paths |

--

## Four scales

| Scale | The numbers say | Software example | Meaningful summary |
| --- | --- | --- | --- |
| **Nominal** | same or different | defect type, programming language | counts, the mode |
| **Ordinal** | also: more or less | severity 1 to 5, a satisfaction rating | the median, percentiles |
| **Interval** | also: how much more | a calendar date, a timestamp | the mean, differences |
| **Ratio** | also: how many times more | response time, lines of code, memory | all of these, and ratios |

A statement is meaningful only if it stays true under every change of numbers the scale allows.

<small>S. S. Stevens, "On the Theory of Scales of Measurement", *Science*, 1946</small>

--

## The mean of a rating

Open defects in two modules, by severity (1 = cosmetic, 5 = data loss):

| | Severities | Mean | Median | Worst |
| --- | --- | --: | --: | --: |
| Module X | 1, 1, 1, 1, 5 | 1.8 | 1 | 5 |
| Module Y | 2, 2, 2, 2, 2 | 2.0 | 2 | 2 |

- by the mean, X is in better shape than Y
- X has a defect that loses data

The mean treats the step from 4 to 5 as equal to the step from 1 to 2. Nothing in the scale says so.

--

## Your turn: which scale?

1. the HTTP status code of a response
2. a usability rating from "strongly disagree" to "strongly agree"
3. 99th-percentile response time
4. the commit timestamp of a change
5. the number of modules that depend on a module

<details class="answer"><summary>Answer:</summary>

1. **Nominal**: 404 is not "twice" 202.
2. **Ordinal**.
3. **Ratio**: zero means no time, and "twice as slow" is meaningful.
4. **Interval**: differences are meaningful, ratios of dates are not.
5. **Ratio** (a count, sometimes called absolute).

</details>

