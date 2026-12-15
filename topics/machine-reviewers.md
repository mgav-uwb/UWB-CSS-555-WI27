<!--
  TOPIC · A language model as a design reviewer.
  Teaches: a large language model's design review treated as an inspection by an evaluator of unknown reliability; what it is given and what it has not seen (the running system, measurements, stakeholders); grading its findings against evidence (supported, refuted, unverifiable; specific or generic); precision and recall against the team's own findings; uses and limits; confidentiality of what is pasted in.
  Needs:   heuristic evaluation; scenario-based evaluation.
  Demos:   none
  Program: none
  Figures: none
  Budget:  ~7 min, 4 slides.
-->

### A machine reviewer

> In Nielsen's studies a single evaluator found about 35% of a design's usability problems, and different evaluators found different ones.

<small>J. Nielsen, "How to Conduct a Heuristic Evaluation", Nielsen Norman Group, 1994</small>

--

## What the reviewer has seen

A large language model (LLM) reviewing a design is given text: a description, diagrams as text, perhaps source files.

| It has | It has not |
| --- | --- |
| the documents you paste | the running system |
| general knowledge of patterns and common failures | your measurements, unless you supply them |
| fluent, confident prose | your stakeholders' priorities |
| no stake in the design | any way to check its own claims |

- its output is a list of **hypotheses**, in the form of findings
- it reviews the **description**: an error or omission in the document becomes a "finding" about the system

--

## Grading a review

Treat each finding as a claim and check it against your evidence:

| Grade | Meaning |
| --- | --- |
| **supported** | your measurements or the code confirm it |
| **refuted** | your evidence contradicts it |
| **unverifiable** | too vague to test, or no evidence either way |

And separately: **specific** (names a component, a scenario, a mechanism) or **generic** (true of any system: "consider adding caching").

Two rates, against your own evaluation as the reference:

- **precision**: of its findings, the share that are supported
- **recall**: of the findings you established by measurement, the share it raised

--

## Using one

Reasonable uses:

- a **checklist that talks back**: scenarios, threats, failure modes
- a second inspector to widen coverage before a human review
- a reader that finds gaps and contradictions in a design document

Not supported:

- a finding accepted without evidence
- a number (a capacity, a response time) taken from its text
- "no issues found" read as a result

Source and design documents may be **confidential**: paste only what the owner permits.

