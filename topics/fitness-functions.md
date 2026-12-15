<!--
  TOPIC · Fitness functions.
  Teaches: an evaluation is true on the day it was done; architectural drift; a fitness function as a scenario's response measure turned into an automated check (measure, threshold, trigger, action); kinds (static or dynamic, atomic or holistic, triggered or continual); one fitness function for each quality measured in the course; what makes one good; what cannot be automated.
  Needs:   quality-attribute scenarios; the measurement topics.
  Demos:   none
  Program: none
  Figures: none
  Budget:  ~10 min, 6 slides.
-->

### Fitness functions

> Ford, Parsons, Kua and Sadalage define an architectural fitness function as an objective assessment of the integrity of some architectural characteristic.

<small>N. Ford, R. Parsons, P. Kua and P. Sadalage, *Building Evolutionary Architectures*, 2nd edition, O'Reilly, 2022</small>

--

## An evaluation expires

- an architecture review is true of the design **on the day of the review**
- a load test is true of the build it ran against
- every later commit can invalidate either

**Drift**: the built system moves away from the intended design one reasonable change at a time.

- nobody decides to add a dependency cycle; a deadline adds an import
- nobody decides to double the response time; ten changes add 8% each

The remedy is to run the evaluation again, automatically, **whenever the system changes**.

--

## A scenario's measure, automated

<div class="def"><span class="tag">Definition (fitness function)</span>

An automated check that a system still meets one stated quality requirement. It has four parts:

- a **measure**, taken from the code or the running system
- a **threshold**, from the scenario's response measure
- a **trigger**: when it runs
- an **action**: what happens when it fails

</div>

| Scenario's response measure | Fitness function |
| --- | --- |
| "95% of page loads within 300 ms at 50 requests per second" | a load test on every merge; the build fails if p95 > 300 ms |

--

## Kinds

| Distinction | One | The other |
| --- | --- | --- |
| what it examines | **static**: the code and its structure | **dynamic**: the running system |
| scope | **atomic**: one characteristic in isolation | **holistic**: several together, as in a load test with a failure injected |
| when it runs | **triggered**: by a commit, a merge, a schedule | **continual**: always, in production, as a monitor with an alert |

- a service-level objective with an alert on its error budget is a continual fitness function
- static, atomic, triggered checks are the cheapest; start there

--

## One for each quality

| Quality | Measure and threshold | Trigger |
| --- | --- | --- |
| performance | p95 of the browse scenario ≤ 300 ms at 50/s | every merge |
| scalability | capacity with 2 instances ≥ 1.7 times capacity with 1 | nightly |
| availability | with one instance stopped, error rate ≤ 1% | nightly |
| maintainability | no dependency cycles among packages; no class over 300 lines | every commit |
| security | no component with a critical known vulnerability and an available fix | every commit |
| usability | task time by the keystroke-level model ≤ 15 s for checkout | on change to the form |

--

## A good fitness function

- **tied to a scenario**: a failure names a requirement
- **objective**: two runs on the same system agree
- **fast enough for its trigger**: seconds per commit, minutes per merge, hours nightly
- **actionable**: a failure names what changed and who should look
- **owned**: when it becomes wrong, someone changes it on purpose

What stays with people:

- whether the scenarios are still the right ones
- anything that needs a user, an adversary, or a tradeoff

