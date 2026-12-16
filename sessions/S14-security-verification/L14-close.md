<!--
  CSS 555 · Winter 2027 · Lecture 14, closing: Lab 5, recap, this week.
  Session logistics only.
-->

### Lab 5 and wrap

<small>(~50 min)</small>

--

## Lab 5

**Verify the reference store; reconcile with your threat model.**

- project teams; the handout is <a href="../../labs/lab5/LAB.html">Lab 5</a>
- your own predictions were due before class; open them
- measure the attack surface: published ports, pages that answer without sign-in
- check eight requirements, each with a verdict and evidence
- scan the WebUI image for known-vulnerable components
- run the passive baseline scan
- reconcile: your five predicted threats against what you found
- due **Mon Mar 1, 11:59 PM** on Canvas, one report per team

--

## Recap

- a **verification standard** lists requirements that an observation can fail
- every requirement gets a **verdict and evidence**; "not checked" is a verdict
- a pass rate is not a measure of security; **coverage** bounds every conclusion
- the **attack surface**: entry points, channels, untrusted data; compare versions of one system
- a **bill of materials** answers "are we affected?"
- **dynamic scanners** cannot see authorization or business rules
- scan only what you **own** or have written permission to test
- **reconcile**: surprises show gaps in the model; "not found" is as strong as the test

--

## This week

- **Lab 5 report**: due **Mon Mar 1**, 11:59 PM
- **Reading quiz 14**: due at the start of Lecture 15
- **Milestone E3**: due **Sun Mar 7**
- for Lecture 15: bring one finding from E1 or E2 that you would want checked on every commit
