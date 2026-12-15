<!--
  TOPIC · Queueing: why response time rises before the server is full.
  Teaches: waiting below 100% utilization comes from variability; R = S / (1 - U) for one server with random arrivals, against simulation; the curve of mean and 99th percentile; the effect of service-time variability (constant vs. exponential); several servers behind one queue; the queue lab demo; what the formula assumes.
  Needs:   the operational laws.
  Demos:   lib/demos/queue-lab.html
  Program: topics/code/performance/queueing.py (parts 2 to 5)
  Figures: pf-curve (tools/gen-performance-figures.py)
  Budget:  ~17 min, 8 slides.
-->

### Queueing

> Agner Krarup Erlang, an engineer at the Copenhagen Telephone Company, published the first paper of queueing theory in 1909. He wanted to know how many circuits an exchange needed.

<small>A. K. Erlang, "The Theory of Probabilities and Telephone Conversations", *Nyt Tidsskrift for Matematik B*, 1909</small>

--

## Waiting without being full

A server is busy 80% of the time. Requests still wait. Why?

- arrivals are not evenly spaced: some come in bursts
- service times differ: one slow request holds up those behind it
- the idle 20% falls at moments when nobody is there to use it

Waiting comes from **variability**. A server with perfectly regular arrivals and identical service times has no line until it is 100% busy.

--

## Response time of one server

<div class="thm"><span class="tag">Formula (one server, random arrivals, exponential service times)</span>

$$R = \frac{S}{1 - U}$$

</div>

| $U$ | Predicted $R$ | Simulated $R$ | Simulated 99th percentile |
| --: | --: | --: | --: |
| 0.10 | 11.1 ms | 11.1 ms | 50.9 ms |
| 0.50 | 20.0 ms | 19.8 ms | 91.9 ms |
| 0.80 | 50.0 ms | 48.6 ms | 220.7 ms |
| 0.90 | 100.0 ms | 96.4 ms | 452.0 ms |
| 0.95 | 200.0 ms | 187.9 ms | 936.8 ms |

Service time 10 ms throughout. At 80% busy, a request spends four fifths of its time waiting.

--

## The curve

<div><img src="../../topics/figures/performance/pf-curve.svg" style="height:430px" alt="Mean and 99th-percentile response time against utilization for one server with a 10 ms service time. Both stay nearly flat to about 50 percent utilization and then rise steeply: the mean reaches 50 ms at 80 percent and 100 ms at 90 percent; the 99th percentile reaches 220 ms at 80 percent and 452 ms at 90 percent. Simulated points lie on the predicted lines."></div>

--

## Queue lab

<iframe src="../../lib/demos/queue-lab.html?embed=1" title="Queue lab: sliders for arrival rate, service time and servers, with measured and predicted values" style="width:100%; height:500px; border:0;"></iframe>

--

## Variability matters

The same mean service time, 10 ms, with and without variation:

| $U$ | Exponential service | Constant service |
| --: | --: | --: |
| 0.50 | 19.8 ms | 15.1 ms |
| 0.80 | 48.6 ms | 30.3 ms |
| 0.90 | 96.4 ms | 58.1 ms |

- with constant service times the **waiting** is halved (prediction: 15.0, 30.0 and 55.0 ms)
- a service with a few very slow requests among fast ones is worse than the formula
- making service times more uniform is a performance improvement even when the mean does not change

--

## More servers, one line

Each server stays 80% busy; arrivals grow with the number of servers.

| Servers | Arrivals | Predicted $R$ | Simulated $R$ |
| --: | --: | --: | --: |
| 1 | 80 per second | 50.0 ms | 48.6 ms |
| 2 | 160 per second | 27.8 ms | 27.1 ms |
| 4 | 320 per second | 17.5 ms | 17.1 ms |
| 8 | 640 per second | 12.9 ms | 12.7 ms |

- at the same utilization, a larger pool waits less: an arriving request needs only **one** of the servers to be free
- large pools can be run hotter than small ones for the same response time
- this holds for one shared line; a separate line per server loses most of it

--

## What the formula assumes

| Assumption | When it fails |
| --- | --- |
| arrivals are random and independent | traffic arrives in bursts, or a retry storm makes arrivals depend on delay |
| service times are exponential | a mix of cache hits and misses; long-tailed requests |
| one request at a time, first come first served | thread pools, priorities, timeouts |
| the load comes from outside and does not slow when the system does | a fixed number of users who wait for each answer |
| the system is in steady state | just after start, or during a spike |

The formula is a first prediction. Where an assumption fails, expect the measurement to differ, and in which direction.

