<!--
  TOPIC · Reviews as evidence.
  Teaches: what published ATAM data show about which qualities stakeholders raise; a review as inspection evidence and its validity threats; closing the loop from finding to measurement; what a review report contains.
  Needs:   the ATAM, lightweight reviews; evaluation as evidence (kinds of evidence).
  Demos:   none
  Program: none
  Budget:  ~12 min, 5 slides.
-->

### Reviews as evidence

> Fagan's 1976 report on inspections at IBM is the origin of the formal review in software: a defined process, assigned roles, and recorded findings.

<small>M. E. Fagan, "Design and Code Inspections to Reduce Errors in Program Development", *IBM Systems Journal*, 1976</small>

--

## What stakeholders ask about

An analysis of the scenarios from 15 years of ATAM evaluations found these qualities raised most often:

1. modifiability
2. performance
3. availability
4. interoperability
5. deployability

- the most frequent concern is about **changing** the system, a quality no load test measures
- deployability appears in few quality models of the time; stakeholders raised it anyway

<small>S. Bellomo, I. Gorton and R. Kazman, "Toward Agile Architecture: Insights from 15 Years of ATAM Data", *IEEE Software*, 2015</small>

--

## A review's validity

| Threat | What happens |
| --- | --- |
| the document is not the system | the review approves a design that was never built that way |
| who was in the room | no operator present, no deployment findings |
| the presenter frames the design | reviewers examine what they were shown |
| severity is a vote | the loudest concern becomes the top risk |
| absence of findings | read as approval, when it may be absence of expertise |

A review report states who attended and what was examined, so a reader can judge these.

--

## Closing the loop

1. the review produces findings: predictions about scenarios
2. each risk and each sensitivity point gets the **measurement** that would test it
3. the measurement is made
4. the finding is confirmed, revised, or withdrawn, with the data attached

- a risk with data is a result
- a risk without data is a hypothesis; say which it is

--

## The review report

| Section | Contains |
| --- | --- |
| Scope | what was examined, in which version; who took part |
| Goals and scenarios | the utility tree, with ratings |
| Approaches | the design decisions that bear on the top scenarios |
| Findings | risks, non-risks, sensitivity points, tradeoff points, each tied to a scenario and a decision |
| Evidence | for each finding: prediction, method, data, the main threat to validity |
| Risk themes | grouped risks and the goal each threatens |
| Recommendations | what to change or measure next, in priority order |

