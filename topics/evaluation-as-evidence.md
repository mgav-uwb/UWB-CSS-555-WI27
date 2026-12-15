<!--
  TOPIC · Evaluation as evidence.
  Teaches: an evaluation claim taken apart on one example (a cache in front of a database): the statistic chosen decides the answer (mean, median, 99th and 99.9th percentile), the assumption the claim rests on (hit ratio), the parts of a checkable claim, the kinds of evidence and what each can get wrong, and the test "what observation would change your mind?".
  Needs:   what is being evaluated (the reference app).
  Demos:   none
  Program: code/evaluation-as-evidence/cache_claim.py (every number on these slides)
  Figures: ev-cache-designs, ev-cache-hist (tools/gen-evidence-figures.py)
  Budget:  ~20 min, 9 slides.
-->

### Evaluation as evidence

> “It is wrong always, everywhere, and for anyone, to believe anything upon insufficient evidence.”

<small>W. K. Clifford, "The Ethics of Belief", *Contemporary Review*, 1877</small>

--

## A claim

<div><img src="../../topics/figures/evidence/ev-cache-designs.svg" style="height:255px" alt="Design A: the product page reads the database on every request; a read has a median of 20 ms. Design B: the product page looks in a cache first (median 1 ms) and reads the database only on a miss; 9 requests in 10 stop at the cache."></div>

**"Design B makes the product page faster."**

How many times faster? Write down a number before the next slide.

--

## The run

<div class="problem-card"><b>Workload</b>100,000 requests per design<br>database read: median 20 ms<br>cache lookup: median 1 ms<br>hits: 90%</div>

| Design | mean | median | p99 | p99.9 |
| --- | --: | --: | --: | --: |
| A: database only | 22.7 | 20.0 | 63.7 | 92.7 |
| B: cache, 90% hits | 3.3 | 1.0 | 38.6 | 64.4 |
| **A ÷ B** | **6.9×** | **19.2×** | **1.7×** | **1.4×** |

Times in milliseconds. **p99** is the 99th percentile: 99% of requests finish at or under it.

One system, one run, four answers to "how many times faster".

--

## Why four answers

<div><img src="../../topics/figures/evidence/ev-cache-hist.svg" style="height:420px" alt="Two histograms of response time from 0 to 100 ms. A: one hump around 16 ms with a long right tail; mean 22.7 ms, p99 63.7 ms. B: 89% of requests under 2 ms, and a small copy of A's hump for the misses; mean 3.3 ms, p99 38.6 ms."></div>

B is two populations: the hits, and the misses, which still pay for the database.

--

## What the claim assumes

<div class="problem-card"><b>Design A</b>mean 22.7 ms<br>p99 63.7 ms</div>

| Design B with | mean | p99 |
| --- | --: | --: |
| 99% hits | 1.3 | 2.8 |
| 90% hits | 3.3 | 38.6 |
| 50% hits | 12.4 | 57.0 |
| 0% hits | 23.8 | 65.6 |

- the result belongs to the **hit ratio** as much as to the design
- at 0% hits, B is **slower** than A: it pays for the lookup and gets nothing
- 0% happens: after a restart or a deployment the cache is empty

--

## A claim that can be checked

<div class="def"><span class="tag">Definition (evaluation claim)</span>

A statement about a design that names

- the **quality** (response time of the product page)
- the **measure** and its statistic (99th percentile, in milliseconds)
- the **conditions** (the workload, the hit ratio, the hardware)
- the **comparison** (against design A, or against a required value)

</div>

"B is faster" becomes: *at 90% hits, B's p99 is 38.6 ms against A's 63.7 ms; at 0% hits it is 65.6 ms.*

--

## Kinds of evidence

| Kind | Example | What can go wrong |
| --- | --- | --- |
| **Argument** from a principle | "a cache avoids repeated work" | the principle does not apply here |
| **Model** | mean = lookup + miss ratio × read | an input is wrong, or the model omits something |
| **Inspection** | reviewers read the design | reviewers share a blind spot |
| **Measurement** | time 100,000 requests | the test is not the real workload |
| **History** | last year's incidents and changes | the past system is not this one |

No kind is free of error; they fail in different ways, so they check each other.

--

## What would change your mind?

A claim is evidence-based if its author can name the observation that would refute it.

| Claim | Refuted by |
| --- | --- |
| "B's mean is under 5 ms" | a production hit ratio under about 83% |
| "B never does worse than A" | the first minute after any restart |
| "users will find B faster" | most page loads touching a product that is not cached |

A claim that no observation could refute carries no information about the design.

--

## Check the conditions of a number

A number repeated for decades: *a defect costs 100 times more to fix after delivery than during requirements.*

- its source is data from large projects of the 1970s
- the same authors report about **5 to 1** for small, non-critical systems
- both figures come with conditions; the repeated version dropped them

<small>B. Boehm and V. Basili, "Software Defect Reduction Top 10 List", *IEEE Computer*, January 2001</small>

