<!--
  TOPIC · Reconciling predictions with findings.
  Teaches: the four outcomes when a threat model meets measurement (predicted and found; found, not predicted; predicted, tested, not found; predicted, not tested) and what each means; the worked case (3 / 3 / 3 / 2); a finding's report form (asset, evidence, reproduction, severity, response); absence of findings is weak evidence; security as an argument with stated assumptions.
  Needs:   STRIDE; verification against a standard; dependency scanning; dynamic scanning.
  Demos:   none
  Program: topics/code/security/surface.py (part 4)
  Figures: sv-reconcile (tools/gen-security-figures.py)
  Budget:  ~9 min, 5 slides.
-->

### Predictions against findings

> "Program testing can be used to show the presence of bugs, but never to show their absence!"

<small>E. W. Dijkstra, "Notes on Structured Programming", in *Structured Programming*, Academic Press, 1972</small>

--

## Four outcomes

<div><img src="../../topics/figures/security/sv-reconcile.svg" style="height:330px" alt="Four boxes. Predicted and found, 3: leaked passwords reused, replayed unlock command, rider positions read; the model was right, fix. Found, not predicted, 3: session survives sign-out, debug endpoint publishes configuration, log library with a critical known vulnerability; the model has a gap, revise it. Predicted, tested, not found, 3: flood of unlock requests, rider token used for override, false position ends ride; a control works, or the test was weak. Predicted, not tested, 2: card details in logs, refunds denied afterwards; unknown, say so."></div>

--

## Reading each box

| Outcome | What it says | What to do |
| --- | --- | --- |
| predicted and found | the model was right | fix by rank |
| **found, not predicted** | the model has a **gap** | fix; ask why it was missed |
| predicted, tested, not found | a control works, **or** the test was weak | state the test |
| predicted, not tested | unknown | report as unknown |

The surprises here:

- the debug endpoint was **not on the diagram**
- a vulnerable library is not a threat the enumeration raises
- the session flaw sits inside one box of the diagram

--

## A security finding

A security finding is reported with:

| Field | Content |
| --- | --- |
| asset and effect | what is exposed or changed, for whom |
| evidence | the request and response, or the line of source |
| reproduction | steps another person can follow |
| severity | likelihood and impact, with the argument |
| response | mitigate, eliminate, transfer or accept, and who decides |

--

## The limits of the whole

What the evaluation supports:

- "these weaknesses exist" (strong: each has evidence)
- "these controls held against these tests" (moderate: as strong as the tests)
- "the system is secure" (**not supported** by any amount of testing)

--

## Quick check: four groups

A threat model predicted 12 threats. Verification confirmed 5, found no evidence for 4, and could not test 3. It also found 2 problems the model had not predicted.

What does the report say about each group?

<details class="answer"><summary>Answer:</summary>

| Group | In the report |
| --- | --- |
| 5 confirmed | findings, each with its evidence |
| 4 without evidence | which test ran and what it could have seen; "not found", never "absent" |
| 3 untested | open risks, listed by name |
| 2 unpredicted | findings, and a question for the model: which element or boundary was missing from the diagram? |

</details>

