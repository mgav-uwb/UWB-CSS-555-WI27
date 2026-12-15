<!--
  TOPIC · Tail latency and fan-out.
  Teaches: why a page that calls many services is as slow as its slowest call; the chance of at least one slow call against the number of calls; where slow calls come from; hedged requests and their cost; why the tail is a design concern at scale.
  Needs:   latency and throughput; queueing.
  Demos:   none
  Program: topics/code/performance/queueing.py (part 6)
  Figures: pf-fanout (tools/gen-performance-figures.py)
  Budget:  ~9 min, 4 slides.
-->

### Tail latency

> Dean and Barroso's example: a server answers in 10 ms typically and in one second at its 99th percentile. A request that must collect answers from 100 such servers in parallel takes more than one second 63% of the time.

<small>J. Dean and L. A. Barroso, "The Tail at Scale", *Communications of the ACM*, 2013</small>

--

## Fan-out multiplies the tail

<div><img src="../../topics/figures/performance/pf-fanout.svg" style="height:330px" alt="Bar chart: the percentage of pages with at least one slow call, when each call is slow 1 percent of the time. 1 call: 1.0 percent. 5 calls: 4.9 percent. 10 calls: 9.6 percent. 50 calls: 39.5 percent. 100 calls: 63.4 percent."></div>

$$P(\text{at least one slow call}) = 1 - 0.99^n$$

A page that waits for all of its calls is as slow as the **slowest** one.

--

## Where slow calls come from

- a queue: the request arrived behind a burst
- shared machines: another program took the processor, the disk or the network
- background work: garbage collection, log compaction, a periodic job
- a cache miss, or a cold connection
- one slow replica among healthy ones

Most are temporary and local to one server: the same request, sent again or sent elsewhere, would be fast.

--

## Hedged requests

Send the call to one replica. If no answer arrives within a short delay, send it to a second replica and take whichever answers first.

| | Slow calls | Pages with a slow call, $n = 100$ |
| --- | --: | --: |
| no hedge | 1% | 63.4% |
| hedge after the 95th-percentile time | 0.01% | 1.0% |

- cost: a hedge after the 95th-percentile time goes out for **5%** of calls; after the 99th, 1%, and too late to help
- the two replicas must be slow **independently**; a slow shared database defeats it
- the request must be safe to perform twice

<small>Reported at Google: hedging after 10 ms cut the 99.9th-percentile latency of a 1,000-key read from 1,800 ms to 74 ms, for 2% more requests (Dean and Barroso, 2013).</small>

