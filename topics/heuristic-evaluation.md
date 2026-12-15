<!--
  TOPIC · Heuristic evaluation.
  Teaches: Nielsen's ten heuristics; the procedure (independent evaluators, two passes, merge, rate severity); a worked evaluation of the reference app's order page (six findings, from its source); the evaluator effect and the found(n) curve; severity ratings; what an inspection cannot show.
  Needs:   usability as a quality attribute.
  Demos:   none
  Program: topics/code/usability/klm.py (part 6)
  Figures: us-order, us-found (tools/gen-usability-figures.py)
  Budget:  ~17 min, 8 slides.
-->

### Heuristic evaluation

> In four experiments, single evaluators found between 20 and 51 percent of the usability problems in an interface; the merged findings of three to five evaluators did far better.

<small>J. Nielsen and R. Molich, "Heuristic Evaluation of User Interfaces", ACM CHI 1990</small>

--

## The ten heuristics

| | Heuristic | | Heuristic |
| --- | --- | --- | --- |
| 1 | visibility of system status | 6 | recognition rather than recall |
| 2 | match between system and the real world | 7 | flexibility and efficiency of use |
| 3 | user control and freedom | 8 | aesthetic and minimalist design |
| 4 | consistency and standards | 9 | help users recognize, diagnose and recover from errors |
| 5 | error prevention | 10 | help and documentation |

<small>J. Nielsen, "Enhancing the Explanatory Power of Usability Heuristics", ACM CHI 1994</small>

A heuristic is a **prompt for looking**. The finding is the specific place where the interface breaks it.

--

## The procedure

1. three to five evaluators, each working **alone**
2. first pass: get the flow of the interface; second pass: examine each element against each heuristic
3. each records: **where**, **what** happens, **which** heuristic, and why it is a problem
4. merge the lists; duplicates become one finding
5. each evaluator rates the **severity** of every merged finding; average the ratings

Evaluators work alone so that one person's view does not become everyone's.

--

## The order page, inspected

<div><img src="../../topics/figures/usability/us-order.svg" style="height:330px" alt="A schematic of the store's order page: a Billing Address column with First Name, Last Name, Address 1 and Address 2 fields already filled in with Jon, Snow, Winterfell and an address; a Payment Details column with Card Type, Card Number and Expiry Date fields, also filled in; and a Confirm button. Six numbered findings: 1 fields arrive filled with sample data; 2 no order summary or total; 3 Confirm orders at once, no review, no cancel; 4 card number is a numeric spinner field; 5 Address 2 is required; 6 any month of any year from 1900 is accepted."></div>

--

## Findings, with heuristic and severity

| | Finding | Heuristic | Severity |
| --- | --- | --- | --- |
| 1 | fields arrive filled with sample data; Confirm accepts them | error prevention | 4 |
| 2 | no order summary or total on the page that places the order | recognition rather than recall | 3 |
| 3 | Confirm orders at once: no review, no cancel, no way back | user control and freedom | 3 |
| 4 | card number is a numeric spinner: arrow keys and the scroll wheel change it | error prevention | 3 |
| 5 | Address 2 is required | match with the real world | 2 |
| 6 | an expiry date in 1999 is accepted | error prevention | 2 |

--

## Severity

| Rating | Meaning |
| --- | --- |
| 0 | not a usability problem |
| 1 | cosmetic: fix if time allows |
| 2 | minor: low priority |
| 3 | major: important to fix |
| 4 | catastrophe: fix before release |

Severity combines three things:

- **frequency**: how many users meet it
- **impact**: how hard it is to get past
- **persistence**: once, or every time

The scale is **ordinal**; one evaluator's ratings are unreliable.

--

## How many evaluators

<div><img src="../../topics/figures/usability/us-found.svg" style="height:290px" alt="Share of problems found against the number of evaluators whose findings are merged, for three evaluator skill levels. If one evaluator finds 20 percent, five find 67 percent. If one finds 31 percent, five find 84 percent. If one finds 51 percent, five find 97 percent. All three curves flatten toward 100 percent."></div>

$$\text{found}(n) = 1 - (1 - p)^n$$

- assumes every problem is equally easy to find, and evaluators are independent
- neither holds: some problems are found by nobody who inspects, only by users

--

## Quick check: three lists

Three evaluators inspect the same screens alone and report 9, 7 and 8 problems. With duplicates merged, the list has 15.

What do the numbers say about relying on one evaluator?

<details class="answer"><summary>Answer:</summary>

- with no overlap the merged list would have 24; with complete overlap, about 9
- 15 means the lists overlap only partly: each evaluator found **between 47% and 60%** of what the three found together
- and the 15 are not all the problems there are: a fourth evaluator would add more

One evaluator misses about half of what three find.

</details>

