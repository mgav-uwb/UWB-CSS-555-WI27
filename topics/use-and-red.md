<!--
  TOPIC · What to watch during a test: USE, RED and the golden signals.
  Teaches: two views of a running system (resources and services); the USE method for resources; the RED method for services; the four golden signals; how the views map onto the quantities of the performance model; finding the bottleneck with them.
  Needs:   the operational laws; latency and throughput.
  Demos:   none
  Program: none
  Budget:  ~10 min, 5 slides.
-->

### What to watch

> “The four golden signals of monitoring are latency, traffic, errors, and saturation.”

<small>R. Ewaschuk, "Monitoring Distributed Systems", in B. Beyer et al. (eds.), *Site Reliability Engineering*, O'Reilly, 2016, Chapter 6</small>

--

## Two views

| View | Unit of attention | Question |
| --- | --- | --- |
| **Resources** | a processor, memory, a disk, a network link, a connection pool | is something exhausted? |
| **Services** | each service's requests | is someone being served badly? |

- the service view finds **that** there is a problem, and for whom
- the resource view finds **why**

--

## USE: for every resource

<div class="def"><span class="tag">Method (USE)</span>

For every resource, check:

- **Utilization**: the fraction of time it was busy
- **Saturation**: the amount of work waiting for it
- **Errors**: the count of error events

</div>

| Resource | Utilization | Saturation |
| --- | --- | --- |
| processor | percent busy | threads waiting to run |
| memory | percent used | swapping, garbage-collection time |
| connection pool | connections in use | requests waiting for a connection |
| thread pool | threads busy | queued requests |

<small>B. Gregg, "Thinking Methodically about Performance", *Communications of the ACM*, 2013</small>

--

## RED: for every service

<div class="def"><span class="tag">Method (RED)</span>

For every service, measure:

- **Rate**: requests per second
- **Errors**: failed requests per second
- **Duration**: the distribution of response time

</div>

- rate is the throughput $X$; duration is the response time $R$
- errors keep the other two honest: a service that fails quickly has excellent latency
- the golden signals add **saturation**, borrowed from the resource view

RED is attributed to Tom Wilkie, as the service-side counterpart of USE.

--

## Finding the bottleneck

1. from the load generator: at what load does response time leave the flat part of the curve?
2. RED per service: which service's duration rises with it?
3. USE on that service's resources: which is saturated?
4. check with the utilization law: is $U \approx X \times D$ for the demand you assumed?

| If you see | Then |
| --- | --- |
| one service's processor near 100%, a line behind it | the bottleneck, as the model describes it |
| no resource busy, yet requests wait | a pool or a lock: look for a small fixed limit |
| every service slow at once | something shared: the database, the host machine |

