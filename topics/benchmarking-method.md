<!--
  TOPIC · The method of a load test.
  Teaches: a load test as an experiment with a plan; the workload model (request mix, think time, data); open and closed load and why the choice changes the result; warm-up, duration and repetition; coordinated omission; what to record with every run.
  Needs:   variation and repetition, validity; queueing (assumptions).
  Demos:   none
  Program: none
  Budget:  ~13 min, 6 slides.
-->

### The method of a load test

> Jim Gray's four criteria for a benchmark: it must be relevant to the problem, portable across systems, scalable to larger ones, and simple enough to be understood.

<small>J. Gray (ed.), *The Benchmark Handbook for Database and Transaction Processing Systems*, Morgan Kaufmann, 1991</small>

--

## A load test is an experiment

| Part of the plan | Question it answers |
| --- | --- |
| **Claim** | which scenario, or which prediction, is being tested? |
| **Workload** | which requests, in what mix, at what rate? |
| **Environment** | which machine, versions, data, and what else is running? |
| **Measure** | which percentile of response time, measured where? |
| **Runs** | how long, how many, in what order? |
| **Pass rule** | what result would refute the claim? |

A test run without a plan produces numbers. A test run against a plan produces evidence.

--

## The workload model

- the **mix**: which requests, in what proportion
  - a store sees many product views per purchase; a test of purchases only measures a different system
- **think time**: the pause between one user's requests
- the **data**: how many products, how many users, how large the carts
  - a query that is fast on 100 products may be slow on 100,000
- the **rate**, and how it changes: steady, a ramp, a spike

Each is a construct-validity question: does this workload stand for the load the scenario names?

--

## Open and closed load

| | Closed | Open |
| --- | --- | --- |
| Model | a fixed number of users; each waits for an answer before sending the next request | requests arrive at a set rate, whether or not earlier ones were answered |
| When the system slows | the users send less | arrivals continue, and the line grows |
| Stands for | a call center's staff, a batch of workers | the public internet |
| In a tool | "virtual users" | "arrival rate" |

- $R = S / (1 - U)$ describes open load
- a closed test cannot overload the system: it reports a comfortable response time at saturation, where real users would have met a growing line

--

## The response the tool never timed

A closed test sends one request per second per user. The server stalls for 10 seconds.

- the tool records **one** slow request per user: the one that was waiting
- in real traffic, 10 requests per user would have arrived during the stall, each waiting up to 10 seconds
- the nine that were never sent are missing from the percentiles

This is **coordinated omission**: the load generator slows down together with the system it measures, and omits exactly the samples that matter.

- defense: generate open load, at a set arrival rate

--

## Warm-up, duration, repetition

- **warm-up**: the first minutes are different
  - caches are empty, connections are not yet open, code has not yet been compiled by the runtime
  - discard them, or report them separately
- **duration**: long enough to see what happens periodically
  - garbage collection, cache expiry, a scheduled job
- **repetition**: one run is one sample
  - several runs, in interleaved order, a mean with its interval

With every run, record: versions, configuration, machine, start time, the load script, and anything else that was running.

