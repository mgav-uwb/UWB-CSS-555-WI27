<!--
  TOPIC · Utility trees.
  Teaches: the utility tree as a way to organize and prioritize scenarios (quality, refinement, scenario); the (importance, difficulty) rating and the order of analysis it gives; how to build one; its limits.
  Needs:   quality-attribute scenarios.
  Demos:   none
  Program: none
  Figures: rq-utility-tree (tools/gen-requirements-figures.py)
  Budget:  ~10 min, 5 slides.
-->

### Utility trees

> The utility tree was introduced with the Architecture Tradeoff Analysis Method, as the step that turns an organization's goals for a system into prioritized scenarios.

<small>R. Kazman, M. Klein and P. Clements, *ATAM: Method for Architecture Evaluation*, Software Engineering Institute, CMU/SEI-2000-TR-004, 2000</small>

--

## From goals to scenarios

<div><img src="../../topics/figures/requirements/rq-utility-tree.svg" style="height:375px" alt="A utility tree for TeaStore. Utility branches into six qualities, each with one refinement and one scenario and a rating of importance and difficulty. Performance, page latency: product page 99% within 50 ms at 100 shoppers, H M. Scalability, growth: 4 times the shoppers by adding WebUI instances only, H H. Resilience, service failure: Recommender down, pages still load within 1 s, H M. Maintainability, new feature: add a payment provider in 3 person-days, 1 service, M H. Usability, first purchase: a new shopper completes an order in 3 minutes unaided, M L. Security, access control: no request can read another shopper's orders, H M."></div>

Utility, then the qualities, then a refinement of each, then scenarios at the leaves.

--

## Two ratings per scenario

<div class="def"><span class="tag">Definition (utility-tree rating)</span>

Each scenario gets a pair **(importance, difficulty)**, each High, Medium or Low.

- **importance**: how much the system's success depends on it, rated by the stakeholders
- **difficulty**: how hard the architecture makes it to achieve, rated by the architects

</div>

Analyze in this order: **(H, H)** first, then (H, M) and (M, H).

| Rating | Scenarios in the example tree |
| --- | --- |
| (H, H) | scalability: 4 times the shoppers |
| (H, M) | performance, resilience, security |
| (M, H) | maintainability: a payment provider |

--

## Building one

1. start from what the system is **for**: the two or three business goals
2. under each quality that matters, name its **refinements**
3. write at least one **scenario** per refinement, with all six parts
4. stakeholders rate **importance**
5. architects rate **difficulty**
6. order the leaves by rating

A quality from the checklist with no scenario under it is a decision too: record that nobody asked for it.

--

## Limits

- the ratings are **votes**: they reflect who was in the room
- High, Medium and Low hide distance: two (H, H) scenarios can differ tenfold in what failure costs
- the tree shows no **interactions**: a scenario for speed and one for security sit on separate branches even when one design decision serves the first and hurts the second
- it is a snapshot: priorities change, the tree does not

