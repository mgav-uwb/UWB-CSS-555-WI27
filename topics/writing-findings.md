<!--
  TOPIC · Writing findings for decision makers.
  Teaches: who reads an evaluation report and what each needs; the form of a finding (statement, evidence, consequence, confidence, recommendation); a weak and a strong version; conclusion first; numbers with units, context and uncertainty; consolidating findings into risk themes tied to business goals; the report's shape (one-page summary, findings, method and limits, appendices).
  Needs:   scenario-based evaluation (risk themes); comparing measurements.
  Demos:   none
  Program: none
  Figures: none
  Budget:  ~12 min, 6 slides.
-->

### Writing findings

> "Omit needless words."

<small>W. Strunk Jr., *The Elements of Style*, 1918</small>

--

## Who reads it

| Reader | Wants to know | Reads |
| --- | --- | --- |
| the decision maker (a manager, a client, a product owner) | what to do, what it costs, what happens otherwise | the first page |
| the architect or lead | which decisions are in question, and on what evidence | the findings |
| the engineer who will act | exactly what was observed, and how to reproduce it | the evidence and appendices |
| a later evaluator | what was measured, how, and what was left out | the method and limits |

Write so that each can stop at the end of their part with what they need.

--

## The form of a finding

| Part | Content |
| --- | --- |
| **statement** | one sentence, the conclusion, in the reader's terms |
| **evidence** | what was measured or observed, with the number and its uncertainty |
| **consequence** | what it means for a scenario or business goal, and when |
| **confidence** | how sure, and what would change the conclusion |
| **recommendation** | an action, an owner, and what it would cost |

- the statement is a **claim**, not a topic: "Checkout fails above 80 requests a second", not "Performance results"
- every number has a unit, a condition and a comparison

--

## Weak and strong

**Weak:**

- "Testing revealed some scalability concerns under higher loads. Further investigation is recommended."

**Strong:**

- **The service cannot carry the planned launch.** One instance saturates near 70 requests a second (runs: 66, 81); the plan needs 250.
- Instances help up to three; then the database is 97% busy.
- At 250 a second: waits of seconds, then timeouts.
- **Recommend** a database replica before launch (two days); retest. Confidence: high on the limit, moderate on the fix.

--

## From findings to themes

A report with forty findings is not read. Group them:

<div class="def"><span class="tag">Definition (risk theme)</span>

A set of related findings that together threaten **one business goal**, stated as a single sentence.

</div>

| Theme | Findings under it | Goal at risk |
| --- | --- | --- |
| "Every request depends on one database instance" | the capacity limit; the outage when it stops; the scaling plateau | the launch |
| "One shared library couples all services" | divergences in the conformance check; services that change together with the library | independent releases |

- three to five themes, ranked
- the first page is the themes; the findings are their evidence

--

## The report

| Part | Length | Content |
| --- | --- | --- |
| **summary** | one page | the question; three to five themes; the recommendation and its cost |
| **findings** | up to a page each | the five parts |
| **non-risks** | short | what was checked and found sound |
| **method and limits** | a page or two | what was evaluated, how, on what version; what was not |
| **appendices** | as needed | data, scripts, configurations: enough to repeat it |

- say what is **sound**: it is a finding, and it earns the reader's trust in the rest
- one figure per finding, with the conclusion as its caption
- state the date and the version evaluated

