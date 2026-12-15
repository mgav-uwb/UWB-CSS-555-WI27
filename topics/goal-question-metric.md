<!--
  TOPIC · Goal-Question-Metric.
  Teaches: why metrics chosen for availability mislead; the Goal-Question-Metric (GQM) approach and its goal template; a worked tree for one maintainability scenario; what a metric's definition must state; the measurement-plan row used in the project; the method's limits.
  Needs:   quality-attribute scenarios.
  Demos:   none
  Program: none
  Budget:  ~12 min, 6 slides.
-->

### Goal, question, metric

> “You can't control what you can't measure.”

<small>T. DeMarco, *Controlling Software Projects*, Yourdon Press, 1982</small>

--

## Metrics without a question

A dashboard shows

- processor use, per service
- lines of code, per module
- number of tests

Each is easy to collect. None was chosen because someone needed to know it.

- when a number moves, nobody can say whether that is good
- when a decision is due, the number that would inform it is missing

--

## The approach

<div class="def"><span class="tag">Definition (Goal-Question-Metric, GQM)</span>

1. state a **goal**
2. list the **questions** whose answers would show whether the goal is met
3. for each question, define the **metrics** that answer it

A goal names five things: analyze an **object**, for a **purpose**, with respect to a **quality focus**, from a **viewpoint**, in a **context**.

</div>

Measure nothing that does not trace up to a question, and ask no question that does not trace up to a goal.

<small>V. Basili, G. Caldiera and H. D. Rombach, "The Goal Question Metric Approach", *Encyclopedia of Software Engineering*, Wiley, 1994</small>

--

## Worked: one scenario

<div class="problem-card"><b>Scenario</b>a developer adds a payment provider<br>3 person-days, 1 service changed</div>

**Goal:** analyze the *checkout code* to *evaluate* its *modifiability* from the viewpoint of *its developers*, for *adding a payment provider*.

| Question | Metric |
| --- | --- |
| How many services does a checkout change touch? | services changed per commit that touches checkout, last 12 months |
| How long does a checkout change take? | days from first commit to merge, median |
| Where do checkout changes go wrong? | bug-fix commits per module, last 12 months |

--

## A metric, fully defined

| | services changed per checkout commit |
| --- | --- |
| **Counts** | distinct top-level service directories with a changed file |
| **Unit** | services |
| **Source** | the version history, main branch |
| **Population** | commits in the last 12 months that touch checkout |
| **Statistic** | median and 90th percentile |
| **Decision** | a median above 1 says the scenario's "1 service" is unlikely |

The last row is the test of a metric: name the value that would change what you do.

--

## Limits

- a goal has **one viewpoint**: the developers' modifiability goal says nothing about the operator who must deploy the change
- the metrics that are **available** still win: version history is there, so questions drift toward what it can answer
- a metric answers its question only if it measures what it claims to; whether it does is a separate question, **validity**
- once a metric is reported, people work to move it

