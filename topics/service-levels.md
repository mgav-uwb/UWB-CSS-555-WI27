<!--
  TOPIC · Service levels: indicators, objectives, error budgets.
  Teaches: service-level indicator (SLI), objective (SLO) and agreement (SLA); an indicator as good events over valid events; an SLO as a scenario's response measure watched continuously; the indicator computed on two designs; the error budget and what each "nine" allows in a 30-day window; a month with one incident; burn rate; why the target is not 100%; how an SLO misleads.
  Needs:   quality-attribute scenarios; evaluation as evidence (designs A and B).
  Demos:   none
  Program: code/service-levels/slo.py (every number on these slides)
  Figures: rq-budget-burn (tools/gen-requirements-figures.py)
  Budget:  ~20 min, 9 slides.
-->

### Service levels

> “100% is the wrong reliability target for basically everything.”

<small>B. Treynor Sloss, in B. Beyer et al. (eds.), *Site Reliability Engineering*, O'Reilly, 2016, Introduction</small>

--

## Three terms

<div class="def"><span class="tag">Definition (indicator, objective, agreement)</span>

A **service-level indicator (SLI)** is a measured ratio:

$$\text{SLI} = \frac{\text{good events}}{\text{valid events}}$$

A **service-level objective (SLO)** is a target for an indicator over a window: *SLI at least 99% over 30 days*.

A **service-level agreement (SLA)** is a contract that attaches a consequence to missing a level.

</div>

- an event is usually one request; "good" needs a rule, such as *answered correctly within 50 ms*
- "valid" excludes what should not count, such as requests the client canceled

--

## A scenario, watched all month

<div class="problem-card"><b>Scenario</b>100 shoppers request product pages<br>normal operation<br>99% within 50 ms</div>

| Scenario | Service-level objective |
| --- | --- |
| judged once, in a test | judged continuously, in production |
| a stated load | whatever load arrives |
| a stated environment | every state the system passes through |
| pass or fail | how much of the allowance is left |

The objective for the product page:

**99% of product-page requests are answered correctly within 50 ms, over a rolling 30 days, measured at the load balancer.**

--

## The indicator on two designs

| Design | SLI: within 50 ms | Against 99% |
| --- | --: | --- |
| A: database only | 96.69% | misses |
| B: cache, 90% hits | 99.64% | meets |
| B: cache, 50% hits | 98.15% | misses |
| B: cache, 0% hits | 96.26% | misses |

- an objective is met or missed by the **mix of states** over the window
- a month that is 90% hits most days and 0% hits for a day after each deployment lands between the rows

--

## The error budget

<div class="def"><span class="tag">Definition (error budget)</span>

$$\text{error budget} = (1 - \text{SLO}) \times \text{valid events in the window}$$

The number of bad events the objective allows.

</div>

For availability, with events counted as minutes of a 30-day window (43,200 minutes):

| Objective | Allowed bad | Budget per 30 days |
| --- | --: | --: |
| 99% | 1% | 7.2 hours |
| 99.9% | 0.1% | 43.2 minutes |
| 99.95% | 0.05% | 21.6 minutes |
| 99.99% | 0.01% | 4.3 minutes |

--

## A month with one incident

<div><img src="../../topics/figures/requirements/rq-budget-burn.svg" style="height:320px" alt="Error budget remaining over 30 days for an objective of 99.9% of requests good. The budget falls slowly from 100% to 85% by day 11, drops to 19% on day 12 when 2% of requests fail, then falls slowly again and crosses zero on day 27. A dashed line shows even spending from 100% to 0% over the 30 days."></div>

One million requests a day; objective 99.9%; budget 30,000 bad requests.

Ordinary days fail 0.04% of requests. Without day 12 the month spends 39.9% of its budget; with it, 105.3%.

--

## Burn rate

<div class="def"><span class="tag">Definition (burn rate)</span>

$$\text{burn rate} = \frac{\text{bad fraction now}}{1 - \text{SLO}}$$

At burn rate 1 the budget lasts exactly the window.

</div>

| | bad fraction | burn rate | a 30-day budget lasts |
| --- | --: | --: | --: |
| ordinary day | 0.04% | 0.40 | 75 days |
| day 12 | 2.003% | 20.03 | 1.5 days |

- alert on the burn rate, since it says how soon the budget runs out
- budget left: spend it on change, such as deployments and experiments
- budget gone: stop risky change until the window recovers

--

## Why the target is not 100%

- users cannot tell: their own network and device fail more often than 0.01% of the time
- each added nine costs more than the one before: redundancy, slower releases, more people on call
- a 100% target has an error budget of **zero**, so the first failed request is a violation and no change is ever safe to make

Choose the target from what users need and what the design can reach, then check both:

- too loose: users complain while the objective is met
- too tight: the objective is missed while nobody complains

--

## How an objective misleads

- **averaged over users**: one customer is down all month and the ratio still reads 99.95%
- **measured at the server**: requests that never arrived are not valid events, so an outage of the network in front looks like a quiet day
- **a lenient rule for "good"**: an error page returned in 5 ms with status 200 counts as good
- **the window**: a calendar month resets on the first, so two incidents either side of the reset both pass; a rolling window recovers after 30 days whether or not anything was fixed

Each is a choice made when the indicator was defined. Read the definition before trusting the number.

