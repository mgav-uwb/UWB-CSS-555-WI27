<!--
  TOPIC · Quality-attribute scenarios.
  Teaches: why a quality requirement must be a scenario; the six parts (source, stimulus, artifact, environment, response, response measure) on one product-page scenario; the scenario as a test specification, decided against two designs; one scenario per quality dimension; four common faults; how the environment changes the scenario; what a set of scenarios cannot show.
  Needs:   evaluation as evidence (designs A and B and their run), quality models.
  Demos:   none
  Program: code/service-levels/slo.py, part 2 (the fraction of requests within 50 ms)
  Figures: rq-scenario-parts (tools/gen-requirements-figures.py)
  Budget:  ~22 min, 9 slides.
-->

### Quality-attribute scenarios

> “The hardest single part of building a software system is deciding precisely what to build.”

<small>F. P. Brooks, Jr., "No Silver Bullet: Essence and Accidents of Software Engineering", *IEEE Computer*, 1987</small>

--

## A wish

**"The product page shall be fast."**

Nobody can test a system against this sentence. It does not say

- fast **for whom**: one shopper, or a hundred at once?
- fast **when**: on an ordinary day, or during a sale with one service down?
- **how** fast, and by which statistic?
- measured **where**: in the browser, or at the server?

Two teams can both claim to have met it and both be honest.

--

## Six parts

<div><img src="../../topics/figures/requirements/rq-scenario-parts.svg" style="height:320px" alt="A scenario drawn left to right. Source: 100 shoppers. Stimulus: each requests a product page. Artifact: the WebUI service, in the environment normal operation. Response: the page is returned. Response measure: 99% within 50 ms."></div>

A **quality-attribute scenario** states one quality requirement as one event and its judged outcome.

<small>L. Bass, P. Clements and R. Kazman, *Software Architecture in Practice*, 4th edition, 2022, chapter 3</small>

--

## The parts, defined

<div class="def"><span class="tag">Definition (quality-attribute scenario)</span>

| Part | Question it answers | Product page |
| --- | --- | --- |
| **Source** | who or what acts? | 100 shoppers |
| **Stimulus** | what do they do? | each requests a product page |
| **Artifact** | what receives it? | the WebUI service |
| **Environment** | under what conditions? | normal operation, cache warm |
| **Response** | what does the system do? | returns the page |
| **Response measure** | how is that judged? | 99% within 50 ms |

</div>

--

## A scenario is a test

<div class="problem-card"><b>Scenario</b>100 shoppers request product pages<br>normal operation<br>99% within 50 ms</div>

| Scenario part | Becomes, in a test |
| --- | --- |
| source and stimulus | the load script |
| artifact and environment | what is deployed, and in what state |
| response measure | the pass or fail rule |

<div style="clear:both"></div>

| Design | within 50 ms | Verdict |
| --- | --: | --- |
| A: database only | 96.69% | fails |
| B: cache, 90% hits | 99.64% | passes |
| B: cache, 50% hits | 98.15% | fails |

--

## One per quality

| Quality | Stimulus | Response measure |
| --- | --- | --- |
| Performance | 100 shoppers request product pages | 99% within 50 ms |
| Scalability | shoppers grow from 100 to 400 | met by adding WebUI instances only |
| Resilience | the Recommender stops | pages still load within 1 s |
| Maintainability | a developer adds a payment provider | 3 person-days, 1 service changed |
| Usability | a new shopper places a first order | done in 3 minutes, unaided |
| Security | a logged-in shopper requests another's order | refused; the attempt is logged |

The source need not be a user, and the artifact need not be running code.

--

## Your turn: find the fault

Each of these fails as a scenario. Why?

1. "Under peak load the checkout responds quickly."
2. "The store shall cache product data in Redis."
3. "A shopper requests a product page and receives it within 50 ms."
4. "Developers find the code easy to change."

<details class="answer"><summary>Answer:</summary>

1. **No response measure**: "quickly" cannot be tested. "Peak load" is not a number either.
2. **A solution, not a requirement**: it names a design decision and no quality.
3. **No environment and no load**: one shopper on an idle system, or a thousand?
4. **No stimulus and no measure**: which change, judged how?

</details>

--

## The environment matters

One stimulus, three scenarios:

| Environment | Response measure |
| --- | --- |
| normal operation | 99% within 50 ms |
| the first minute after a deployment | 99% within 100 ms |
| the Recommender is down | 99% within 50 ms, without suggestions |

- a system is not required to behave equally well in every state
- writing the states down is how a team agrees which ones matter

--

## What scenarios cannot show

- they are a **sample**: fifteen scenarios leave most situations unstated
- a system can pass every scenario and fail on the first event nobody wrote down
- the threshold is a **negotiated guess**: nobody measured that shoppers need 50 ms and not 80
- a scenario judges one quality at a time; conflicts between scenarios show up only when they are evaluated together

A scenario set is evidence about the listed cases, and about nothing else.

