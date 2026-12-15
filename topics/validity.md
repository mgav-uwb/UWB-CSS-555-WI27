<!--
  TOPIC · Validity of a measurement.
  Teaches: reliability vs. validity; construct validity (does the measure capture the attribute), internal validity (did the cause we name produce the difference; confounds), external validity (does it hold elsewhere), conclusion validity (is the difference real or noise); a confound shown numerically (a drifting machine and the order of runs); defenses (randomize, interleave, control, report); what happens when a measure becomes a target.
  Needs:   measurement scales; evaluation as evidence (threats to validity named).
  Demos:   none
  Program: topics/code/measurement/compare.py (part 6)
  Figures: mv-drift (tools/gen-measurement-figures.py)
  Budget:  ~15 min, 7 slides.
-->

### Validity

> “Far better an approximate answer to the right question, which is often vague, than an exact answer to the wrong question, which can always be made precise.”

<small>J. W. Tukey, "The Future of Data Analysis", *Annals of Mathematical Statistics*, 1962</small>

--

## Reliable and valid

<div class="def"><span class="tag">Definition</span>

A measurement is **reliable** if repeating it gives nearly the same value.

It is **valid** if the value reflects the attribute it claims to measure.

</div>

- a clock that is always 10 minutes fast is reliable and not valid
- lines of code is highly reliable; whether it is a valid measure of *effort to understand* is a separate question
- reliability can be checked by repeating; validity needs an argument and outside evidence

--

## Four questions of validity

| Kind | Question | Fails when |
| --- | --- | --- |
| **Construct** | does the measure capture the attribute? | test coverage is taken as test quality |
| **Internal** | did the cause we name produce the difference? | the faster run also had a warm cache |
| **External** | does the result hold outside this study? | a laptop result is applied to production |
| **Conclusion** | is the difference real, or noise? | one run of each, 4% apart, called an improvement |

Every evaluation report in this course names its main threat under each.

--

## A confound, measured

<div><img src="../../topics/figures/measurement/mv-drift.svg" style="height:300px" alt="Two panels of 20 load-test runs on a machine that gets 0.4 ms faster with each run. Left, all ten P runs first and then all ten Q runs: the measured difference is minus 3.40 ms, interval minus 5.31 to minus 1.49. Right, alternating P and Q: the measured difference is plus 0.29 ms, interval minus 2.26 to plus 2.83."></div>

P and Q are **identical**. The machine gets 0.4 ms faster with each run, as its background load falls through the evening.

--

## Defenses

| Order of the 20 runs | Measured difference | 95% interval |
| --- | --: | --- |
| all P, then all Q | −3.40 ms | −5.31 to −1.49 |
| alternating P, Q, P, Q | +0.29 ms | −2.26 to +2.83 |
| random order | +1.38 ms | −1.08 to +3.83 |

- **interleave or randomize** the order, so that drift falls on both configurations
- **control** what can be controlled: same machine, same data, same warm-up
- **record** what cannot: time, machine, versions, background load
- change **one thing** between the configurations

--

## When a measure becomes a target

> “When a measure becomes a target, it ceases to be a good measure.”

<small>M. Strathern, "'Improving Ratings': Audit in the British University System", *European Review*, 1997, restating Goodhart's law</small>

| Target | What people do | What the measure now shows |
| --- | --- | --- |
| 80% test coverage | write tests that execute lines and assert nothing | lines executed |
| fewer open defects | close reports as "cannot reproduce" | closing behavior |
| lines of code per week | write longer code | typing |

--

## Your turn: name the threat

1. "Version 2 is faster: we tested it on the new servers."
2. "Our design is more maintainable: its classes are shorter."
3. "Students completed checkout in 40 seconds, so customers will."
4. "Response time is 12.4 ms. We ran the test once."

<details class="answer"><summary>Answer:</summary>

1. **Internal**: version and hardware changed together.
2. **Construct**: class length is not established as a measure of effort to change.
3. **External**: the participants are not the population.
4. **Reliability**: one run says nothing about run-to-run variation.

</details>

