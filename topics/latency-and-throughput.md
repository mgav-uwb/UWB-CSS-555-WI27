<!--
  TOPIC · Latency and throughput.
  Teaches: the two measures of performance and their units; a service as a queue and the four quantities X, S, R, N plus utilization U; response time as a distribution (mean, median, percentiles); why the mean hides the tail; what a performance prediction has to state.
  Needs:   quality-attribute scenarios (response measure); variation and repetition.
  Demos:   none
  Program: topics/code/performance/queueing.py (part 3)
  Figures: pf-queue (tools/gen-performance-figures.py)
  Budget:  ~10 min, 5 slides.
-->

### Latency and throughput

> Nielsen's three limits for response time: about 0.1 second feels instantaneous, about 1 second keeps the user's flow of thought, and about 10 seconds is the limit for keeping attention. They go back to Miller's 1968 study of conversational computing.

<small>J. Nielsen, *Usability Engineering*, Academic Press, 1993; R. B. Miller, "Response Time in Man-Computer Conversational Transactions", AFIPS Fall Joint Computer Conference, 1968</small>

--

## Two measures

| | Question | Unit | Who cares |
| --- | --- | --- | --- |
| **Latency** (response time) | how long does one request take? | milliseconds | the user waiting |
| **Throughput** | how many requests are completed per unit time? | requests per second | the owner paying for servers |

- they are different attributes: a system can be good at one and bad at the other
- they are linked through load: as throughput approaches capacity, latency rises
- a performance scenario states both: the response measure (latency) **under** a stated load (throughput)

--

## A service as a queue

<div><img src="../../topics/figures/performance/pf-queue.svg" style="height:250px" alt="Requests arrive at X per second, wait in a line, are served by a server taking S seconds per request, and depart at X per second. R is the response time, waiting plus service. N is the number of requests inside, waiting or in service. U is the fraction of time the server is busy."></div>

| Symbol | Meaning |
| --- | --- |
| $X$ | throughput: completions per second |
| $S$ | service time: work one request needs, with no waiting |
| $R$ | response time: waiting plus service |
| $N$ | requests in the system; $U$: fraction of time the server is busy |

--

## Latency is a distribution

One server, service time 10 ms, 80 requests per second (simulated, 200,000 requests):

| Summary | Response time |
| --- | --: |
| median (50th percentile) | 34.1 ms |
| mean | 48.6 ms |
| 90th percentile | 111.8 ms |
| 99th percentile | 220.7 ms |

- the mean is above the median: a few long waits pull it up
- 1 request in 100 takes more than 4 times the mean
- a user who loads 20 pages meets a 99th-percentile response on about 1 visit in 5 ($1 - 0.99^{20} = 18\\%$)

--

## What a prediction states

A performance prediction, in the form a measurement can test:

- the **load**: how many requests per second, of what kind
- the **quantity**: mean, or a named percentile, of response time; or the throughput bound
- the **value**, with the model that produced it
- the **assumptions** the model makes

"The product page will have a mean response time of 30 ms at 100 pages per second, assuming each service is a single queue and demands are as estimated."

