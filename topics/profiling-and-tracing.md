<!--
  TOPIC · Where the time goes: profiling and tracing.
  Teaches: a trace follows one request across services (spans, parent and child, OpenTelemetry as the common format); a profile shows where one process spends its time (sampling, flame graph); which question each answers; the cost of observing.
  Needs:   what to watch (USE, RED).
  Demos:   none
  Program: none
  Figures: pm-trace (tools/gen-perfmeasure-figures.py)
  Budget:  ~9 min, 4 slides.
-->

### Where the time goes

> “We should forget about small efficiencies, say about 97% of the time: premature optimization is the root of all evil. Yet we should not pass up our opportunities in that critical 3%.”

<small>D. E. Knuth, "Structured Programming with go to Statements", *ACM Computing Surveys*, 1974</small>

--

## A trace: one request, across services

<div><img src="../../topics/figures/perfmeasure/pm-trace.svg" style="height:225px" alt="A trace of one product-page request drawn as horizontal bars on a time axis. The top bar is the WebUI span covering the whole request. Beneath it, in order: a short Auth span, a Persistence span containing a Database span, a second Persistence span containing a Database span, and an Image Provider span. Gaps between the child spans are time spent in WebUI itself."></div>

- a **span** is one timed operation in one service; it records its parent
- the spans of one request share a **trace identifier**, passed along with every call
- OpenTelemetry is the common format and library set for producing them

--

## A profile: one process, over time

- a **sampling profiler** interrupts the process many times per second and records the call stack
- functions that appear in many samples are where the time went
- a **flame graph** draws the samples: width is time, height is call depth

| Question | Tool |
| --- | --- |
| which service is slow for this request? | a trace |
| why is this service slow? | a profile of that service |
| is it slow for everyone, or for some requests? | the duration distribution (RED) |
| is a resource exhausted? | USE |

--

## Observing costs something

- a profiler interrupts the program it measures
- every span is work: created, timed, sent over the network
- logging each request can cost more than serving it

Defenses:

- **sample**: trace 1 request in 100, profile at a modest rate
- measure the overhead: run the test with and without the instrument
- report the instrumentation as part of the environment

A measurement taken with heavy instrumentation describes the instrumented system.

