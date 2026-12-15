<!--
  TOPIC · STRIDE.
  Teaches: the six threat categories and the property each violates; STRIDE per element (which categories apply to which element type); the count for the bike-share diagram (75 candidates, 47 at the boundaries); writing a threat (who, does what, to which element, with what effect); ranking by likelihood and impact on ordinal scales; the four responses (mitigate, eliminate, transfer, accept); the threat model as a list of predictions.
  Needs:   data-flow diagrams.
  Demos:   none
  Program: topics/code/security/threats.py (parts 2, 3)
  Figures: se-stride, se-risk (tools/gen-security-figures.py)
  Budget:  ~17 min, 7 slides.
-->

### What can go wrong?

> STRIDE was written down at Microsoft in 1999 by Loren Kohnfelder and Praerit Garg, as a memory aid for the kinds of threat a product faces.

<small>L. Kohnfelder and P. Garg, "The Threats to Our Products", Microsoft, 1999; A. Shostack, *Threat Modeling: Designing for Security*, Wiley, 2014</small>

--

## Six kinds of threat

| | Threat | Violates | Example |
| --- | --- | --- | --- |
| **S** | Spoofing | authentication | signing in as another rider |
| **T** | Tampering | integrity | changing an unlock command in transit |
| **R** | Repudiation | non-repudiation | an operator denies having issued a refund |
| **I** | Information disclosure | confidentiality | reading where riders have been |
| **D** | Denial of service | availability | flooding the ride service with requests |
| **E** | Elevation of privilege | authorization | a rider's token accepted for an operator's action |

Each is the negation of a property the system is supposed to have.

--

## STRIDE per element

<div><img src="../../topics/figures/security/se-stride.svg" style="height:260px" alt="A table of element types against the six STRIDE categories. External entity: spoofing and repudiation. Process: all six. Data store: tampering, information disclosure, denial of service, and repudiation if the store is a log. Data flow: tampering, information disclosure, denial of service."></div>

- for each element of the diagram, ask each question its row allows
- only a **process** can be made to do more than it should: elevation of privilege

--

## The count

For the bike-share diagram:

| Elements | Candidate threats |
| --- | --- |
| 4 external entities × 2 | 8 |
| 4 processes × 6 | 24 |
| 3 data stores × 3, plus 1 for the log | 10 |
| 11 data flows × 3 | 33 |
| **total** | **75** |

- at the 5 boundary-crossing flows and the elements at their ends: **47**
- a candidate is a **question**, not a threat: "can the unlock command on F4 be tampered with?"
- most are answered quickly: "no, because ..." is a recorded assumption

--

## Writing a threat

| Weak | Strong |
| --- | --- |
| "Tampering on F4." | "Someone near a bike records the radio message that unlocks it and sends it again later: the lock opens with no ride started." |
| "The database could be hacked." | "A flaw in the ride service lets a request read other riders' rows in the rides store: positions of all riders are exposed." |

A threat states:

- **who**, with what access or capability
- **does what**, to **which element**
- with what **effect** on which asset

It does not yet state the fix.

--

## Ranking

<div><img src="../../topics/figures/security/se-risk.svg" style="height:330px" alt="A three by three grid of likelihood against impact with eight threats placed in it. Highest: rider positions read from the rides store, likelihood 2 and impact 3; replayed unlock command and leaked passwords reused, both likelihood 3 and impact 2. Middle: a flood of unlock requests, 2 and 2; refunds denied afterwards, a rider token used for the override, and card details in logs, each likelihood 1 and impact 3. Lowest: a false position ends a ride, likelihood 2 and impact 1."></div>

- likelihood and impact are **ordinal** ratings; their product is a convention for sorting
- rate by argument: what does the attacker need, and what is lost?

--

## What are we going to do about it?

| Response | Meaning | Example |
| --- | --- | --- |
| **mitigate** | add a control | a counter in every unlock command |
| **eliminate** | remove the feature or the data | stop storing positions after billing |
| **transfer** | hand it to another party, by contract | the payment provider holds the cards |
| **accept** | decide to live with it, on the record | a cut lock |

A threat model is a list of **predictions**:

- "this can go wrong here" (threat)
- "this control stops it" (mitigation)

Both kinds can be checked against the running system.

--

## Quick check: one flow

A password-reset link travels from the mail service to the user's mailbox, across a trust boundary.

1. Which STRIDE categories apply to a data flow?
2. Write the threat you would rank first, in the strong form.

<details class="answer"><summary>Answer:</summary>

1. **Tampering, Information disclosure, Denial of service.**
2. Information disclosure: *anyone who can read the message in transit or in the mailbox obtains the reset link and sets a new password for the account; the account's owner loses it.*

The strong form names who, what they do, to which element, and the effect.

</details>

