<!--
  TOPIC · Lightweight design reviews.
  Teaches: why lighter reviews exist; Active Reviews for Intermediate Designs (ARID); the Tiny Architectural Review Approach (TARA); everyday reviews (decision records, pull-request design review, checklists); a comparison by reviewer, effort, strength and blind spot; choosing among them; the common failure (a review with no scenarios); running a review (leader, recorder, author, who stays out of which kind).
  Needs:   the ATAM; quality-attribute scenarios.
  Demos:   none
  Program: none
  Budget:  ~17 min, 8 slides.
-->

### Lightweight reviews

> In 1985 Parnas and Weiss proposed that design reviewers be given questions they can answer only by using the design, in place of being asked whether it looks right.

<small>D. L. Parnas and D. M. Weiss, "Active Design Reviews: Principles and Practices", ICSE 1985</small>

--

## Why lighter

- a full review costs tens of person-days and needs every stakeholder in a room
- it needs an architecture that is documented and mostly complete
- most design decisions are smaller than that: one interface, one service, one change

The lighter methods each drop something:

- the stakeholders' workshop
- the whole-system scope
- the formality

Each keeps the scenarios. A review without scenarios is a discussion of taste.

--

## ARID: use the design

**Active Reviews for Intermediate Designs** reviews a partial design, typically one interface, before it is finished.

1. the designer presents the interface
2. the reviewers are its **future users**: the developers who will call it
3. together they brainstorm and rank scenarios of use
4. for each top scenario, the reviewers **write code or pseudo-code** against the interface
5. every place they could not, or had to guess, is a finding

The review passes a scenario when the reviewers could write it.

<small>P. Clements, *Active Reviews for Intermediate Designs*, Software Engineering Institute, CMU/SEI-2000-TN-009, 2000</small>

--

## TARA: one assessor, the real system

The **Tiny Architectural Review Approach**:

- one or two assessors, a few days
- inputs: the documents **and** the code and the running system
- structure analysis and metrics computed by tools, where the Architecture Tradeoff Analysis Method (ATAM) relies on the architects' account
- a short list of requirements stands in for the utility tree
- output: findings and recommendations, with no stakeholders' workshop

It trades breadth of viewpoint for evidence from the implementation.

<small>E. Woods, "Industrial Architectural Assessment Using TARA", WICSA 2011</small>

--

## Everyday reviews

- **decision records**: a short document per decision, stating its context, the decision and its consequences, reviewed before it is accepted
- **design review in a pull request**: the change and its rationale, read by one or two colleagues
- **checklists**: a fixed list of questions per quality, asked of every design

The question that turns each into an evaluation:

**which scenario does this decision serve, and which does it hurt?**

--

## Side by side

| Method | Reviews | Who | Effort | Blind spot |
| --- | --- | --- | --- | --- |
| ATAM | a whole architecture | evaluation team, all stakeholders | tens of person-days | the built system |
| ARID | one interface, unfinished | its future users | one or two days | everything but usability for developers |
| TARA | a built system | one or two assessors | days | viewpoints the assessor lacks |
| Decision record, pull request | one decision | one or two colleagues | an hour | the whole: decisions that conflict |
| Checklist | any design | anyone | an hour | what the list omits |

--

## Choosing

- **what exists?** A document, an interface sketch, or a running system
- **what is at stake?** A decision that is expensive to reverse earns more reviewers
- **who can be had?** A method that needs twelve stakeholders is no use if three will come

The same failure threatens all of them:

- no scenarios stated, so the review argues preferences
- the reviewers are the authors' close colleagues and share their assumptions
- findings are recorded and never tested

--

## Running a review

| Role | Job |
| --- | --- |
| **leader** | keeps the time, keeps the discussion on the scenarios |
| **recorder** | writes each finding down when it is made |
| **author** | presents and answers questions; does not lead or record |
| **reviewers** | raise findings; fixing them comes later |

Who stays out:

- of an **inspection** (a search for defects): anyone who **manages** a member of the team
- of a **technical review** (is it fit for use?): nobody; managers, customers and users may attend

<small>IEEE Std 1028-2008, *IEEE Standard for Software Reviews and Audits*, sections 5.2 and 6.2</small>

