<!--
  TOPIC · Honest reporting: validity threats and Goodhart's law.
  Teaches: threats to validity stated in the report (construct, internal, external, and conclusion validity, each with an evaluation-report example); the limits section; ways reported evidence misleads (cherry-picked runs, averages hiding tails, truncated axes, surrogate measures, survivorship in what was tested); Goodhart's law for metrics reported upward (coverage, velocity, ticket counts, the SLO that is always met); defenses (pairs of measures, predictions written first, raw data attached, reporting what was not found).
  Needs:   validity; comparing measurements.
  Demos:   none
  Program: none
  Figures: none
  Budget:  ~12 min, 6 slides.
-->

### Honest reporting

> "The first principle is that you must not fool yourself, and you are the easiest person to fool."

<small>Richard Feynman, "Cargo Cult Science", Caltech commencement address, 1974</small>

--

## Four questions a reader will ask

| Threat to | The question | In an evaluation report |
| --- | --- | --- |
| **construct** validity | did you measure the thing you claim? | "maintainability" reported as a lines-of-code count |
| **internal** validity | was it the cause you say? | the new version was tested on a quieter machine |
| **external** validity | does it hold elsewhere? | a laptop with test data stands for production with real data |
| **conclusion** validity | is the difference real? | one run each, 4% apart, called an improvement |

- name each threat that applies, and what was done about it
- a threat acknowledged costs little credibility; one discovered by the reader costs all of it

--

## The limits section

State plainly:

- **what was evaluated**: version, configuration, data, load
- **what was not**: qualities skipped, components out of scope, scenarios untested
- **what was assumed**: the workload mix, the user population, the attacker
- **what would change the conclusions**

| Weak | Strong |
| --- | --- |
| "Results may not generalize." | "Measured on one 16-core laptop with each service limited to one processor and 100 products. Production has 40,000 products; catalog queries will be slower by an amount we did not measure." |

"Not evaluated" is a finding. Silence is read as "evaluated and fine".

--

## How reported numbers mislead

| Practice | Effect |
| --- | --- |
| the **best run** of several | reports luck as capability |
| a **mean** for a skewed measure | hides the tail that users feel |
| a **truncated axis** | turns 3% into a cliff |
| a **percentage** without the count | "50% faster" on two samples |
| a **surrogate** for the quality | test coverage for correctness; lines changed for effort |
| only the **scenarios that passed** | the reader assumes the rest were tested |
| **precision** beyond the data | "capacity 86.05 pages per second" |

Each is avoidable by showing the distribution, the count, the full axis, and the failures.

--

## When the measure becomes the target

**Goodhart's law**: a measure used to reward or punish stops measuring.

| Reported upward | What the team learns to do |
| --- | --- |
| test coverage ≥ 80% | write tests that assert nothing |
| zero critical scanner findings | mark findings "accepted" |
| a service-level objective always met | set it where it cannot be missed |
| a maintainability index above a line | move code out of the measured folder |

The evaluator's measures become targets the moment the report is read.

--

## Defenses

- **pair each measure with its counterweight**: coverage with mutation score; delivery speed with failure rate
- **measure the outcome** the surrogate stands for, at intervals
- **write predictions first**, before you measure
- **attach the data and scripts**: a claim others can recompute
- **report what did not work**: the wrong model, the empty test
- **separate** measures used to learn from measures used to judge people

