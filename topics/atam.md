<!--
  TOPIC · The Architecture Tradeoff Analysis Method (ATAM).
  Teaches: what an architecture review is for; the method's inputs and outputs; the four kinds of finding (risk, non-risk, sensitivity point, tradeoff point) and risk themes; the nine steps in two phases; one scenario analyzed against one TeaStore decision (session state in a signed cookie); each finding as a prediction with the measurement that would test it; what the method costs and where it fails.
  Needs:   quality-attribute scenarios, utility trees; predict, then measure.
  Demos:   none
  Program: none
  Figures: rv-atam-flow, rv-atam-steps, rv-session-blob (tools/gen-review-figures.py)
  Budget:  ~26 min, 11 slides.
-->

### Architecture reviews: the ATAM

> The Architecture Tradeoff Analysis Method was published by the Software Engineering Institute in 1998. It grew out of the Software Architecture Analysis Method of 1994, which judged a design by walking scenarios through it.

<small>R. Kazman et al., "The Architecture Tradeoff Analysis Method", ICECCS 1998; R. Kazman, L. Bass, G. Abowd and M. Webb, "SAAM: A Method for Analyzing the Properties of Software Architectures", ICSE 1994</small>

--

## What a review is for

- an architecture review is **inspection**: people examine the design against scenarios
- it needs no running system, so it can happen when changing the design is still cheap
- it covers every quality at once, which is where conflicts between qualities appear
- its product is a list of **findings**, each tied to a scenario and a design decision

A review does not measure anything. It says where to measure.

--

## Inputs and outputs

<div><img src="../../topics/figures/reviews/rv-atam-flow.svg" style="height:330px" alt="Business goals lead to scenarios, in a rated utility tree. The architecture as documented leads to approaches, the decisions taken. The analysis takes each scenario against each approach and produces risks, non-risks, sensitivity points and tradeoff points. Risks are grouped into risk themes, which are fed back against the business goals they threaten."></div>

Two things go in: what the system must be good at, and what was decided. Four kinds of finding come out.

--

## Four kinds of finding

<div class="def"><span class="tag">Definition (ATAM findings)</span>

- **Risk**: a design decision that may cause a scenario to fail.
- **Non-risk**: a decision that is sound, given assumptions that are now written down.
- **Sensitivity point**: a property of the design that one quality's response depends on strongly.
- **Tradeoff point**: a property that is a sensitivity point for more than one quality, pulling them in different directions.

</div>

**Risk themes** group the risks by a shared cause and name the business goal each theme threatens.

--

## Nine steps, two phases

<div><img src="../../topics/figures/reviews/rv-atam-steps.svg" style="height:300px" alt="Phase 1, with the evaluation team and the project's decision makers: 1 present the method, 2 present the business goals, 3 present the architecture, 4 identify the approaches, 5 build the utility tree, 6 analyze the approaches. Outputs so far: the utility tree and the first risks. Phase 2, with the same people plus the wider stakeholders: 7 brainstorm and rank scenarios, 8 analyze the approaches again, 9 present the results. Outputs: the full list of findings and the risk themes."></div>

Phase 1 is about a day of meetings; phase 2 about two days, a week or two later.

--

## A decision under review

<div><img src="../../topics/figures/reviews/rv-session-blob.svg" style="height:250px" alt="A browser holds a cookie containing the shopper's cart and login. Each request carries the cookie to one of several WebUI instances; no WebUI instance keeps session state. Each WebUI instance asks the Auth service to validate the cookie's signature, on every page."></div>

**Scenario (H, H):** shoppers grow from 100 to 400; the response-time scenario still holds after adding WebUI instances only.

**Approach:** TeaStore keeps the session (login and cart) in a cookie that the Auth service signs and checks.

--

## The analysis

<div class="problem-card"><b>Under review</b>scenario: 4 times the shoppers,<br>add WebUI instances only<br>approach: session in a signed cookie</div>

| Finding | Kind |
| --- | --- |
| any WebUI instance can serve any request, so instances can be added freely | **non-risk**, assuming the cookie stays small |
| every page calls Auth to check the cookie; Auth's capacity bounds the store's | **sensitivity point** for scalability |
| every page also reads through Persistence and one database; adding WebUI instances does not relieve them | **risk** to the scenario |
| the cookie's signature: a stronger check costs time on every page | **tradeoff point**: security against performance |

--

## Each finding is a prediction

| Finding | The measurement that would test it |
| --- | --- |
| WebUI instances add freely | double the instances; throughput should nearly double until something else saturates |
| Auth bounds capacity | under rising load, find which service's processor saturates first |
| the database is not relieved | the same test: database time per page as shoppers grow |
| stronger signature costs time | time the check with each algorithm, per page |

A review ends with a list of predictions. The measurements belong to the empirical half of the evaluation.

--

## Risk themes

Three risks from one review:

- every page reads through one database
- the Recommender reads all orders through the same database at startup
- no scenario states what happens when the database is slow

**Theme:** the database is a single point through which every scenario passes.

**Business goal threatened:** serving a sale at four times the ordinary load.

- a theme is what decision makers read; the individual risks are its evidence

--

## Your turn: classify

1. "Order data is replicated to a second database; we assume the two are in one data center."
2. "The number of items per page sets both the page's response time and how many pages a shopper must click through."
3. "Product images are resized on every request."
4. "Response time depends heavily on the image cache's size."

<details class="answer"><summary>Answer:</summary>

1. **Non-risk**, with its assumption stated.
2. **Tradeoff point**: one property, performance against usability.
3. **Risk**: a decision that may fail the response-time scenario.
4. **Sensitivity point**: one property, one quality.

</details>

--

## Where the method loses

- **cost**: an evaluation team of 4 for 3 days, 3 decision makers for 3 days and 12 stakeholders for 2 is 45 person-days of meetings, before preparation and the report
- it judges the architecture **as documented**; the built system may differ
- findings are the judgments of the people present; an absent expert is an absent finding
- it produces no numbers: "risk" does not say how likely or how costly
- "no risks found" means none were found

