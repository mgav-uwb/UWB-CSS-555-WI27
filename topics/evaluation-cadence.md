<!--
  TOPIC · Choosing an evaluation cadence.
  Teaches: how often each evaluation should run; the trade between the cost of running and the delay and cost of finding a regression late (40 commits a week: runs per week, days to detection, bisection runs); matching the check to the stage (commit, merge, nightly, release, quarter, production); what stays periodic and human; the pipeline as an evaluation plan.
  Needs:   fitness functions; gates and noise.
  Demos:   none
  Program: topics/code/continuous/fitness.py (part 4)
  Figures: ce-cadence (tools/gen-continuous-figures.py)
  Budget:  ~8 min, 4 slides.
-->

### How often?

> In their study of practices across some 23,000 survey responses, Forsgren, Humble and Kim report that the highest-performing software organizations deploy on demand and restore service in under an hour.

<small>N. Forsgren, J. Humble and G. Kim, *Accelerate: The Science of Lean Software and DevOps*, IT Revolution, 2018</small>

--

## Cost against delay

<div><img src="../../topics/figures/continuous/ce-cadence.svg" style="height:250px" alt="Four cadences for a team making 8 commits a day, 5 days a week. Every commit: 40 runs a week, 0 days to detection, the commit is known. Nightly: 5 runs a week, half a day to detection, 3 more runs to find the commit. Weekly: 1 run a week, 2.5 days, 6 more runs. Each release of 4 weeks: a quarter of a run a week, 10 working days, 8 more runs."></div>

- a check on every commit names the commit that broke it
- a check over a batch of *k* commits needs about log₂ *k* more runs to find the one
- the later a regression is found, the more has been built on top of it

--

## Match the check to the stage

| Stage | Budget | Belongs here |
| --- | --- | --- |
| every commit | seconds to a few minutes | architecture rules, size limits, dependency scan, unit tests |
| every merge | about ten minutes | a short load test on the key scenario; a passive security scan |
| nightly | an hour or more | the full load test, the capacity series, failure injection |
| each release | a day | soak tests, the verification checklist's manual rows, the production readiness review |
| each quarter, or on a major change | days, with people | architecture review, threat model, usability test |
| production, continually | always on | service-level objectives and error-budget alerts |

--

## What stays periodic, and with people

Automated checks hold the line on **known** requirements. They do not:

- notice that the scenarios are out of date
- find the threat nobody modeled or the task no user can finish
- weigh one quality against another

A complete plan has both:

- **continuous**: fitness functions, for findings that can be stated as limits
- **periodic**: a review that revises the scenarios and the checks

The pipeline's list of checks **is** the team's evaluation plan.

