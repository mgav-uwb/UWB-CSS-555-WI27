<!--
  TOPIC · What scalability is.
  Teaches: scalability as a relation between resources and capacity; speedup and efficiency; scaling up and scaling out; what a scalability claim has to state; why performance at one size says nothing about the next.
  Needs:   latency and throughput; the operational laws.
  Demos:   none
  Program: none
  Budget:  ~8 min, 4 slides.
-->

### Scalability

> Bondi distinguishes four kinds of scalability: load, space, space-time, and structural. A system can have one and lack another.

<small>A. B. Bondi, "Characteristics of Scalability and Their Impact on Performance", Workshop on Software and Performance (WOSP), 2000</small>

--

## A relation, not a number

<div class="def"><span class="tag">Definition (scalability)</span>

How a system's capacity changes as resources are added, with the response-time requirement held fixed.

</div>

- performance: how fast is it **at this size**?
- scalability: what happens to that **as the size changes**?
- a system can be fast and not scale (a tuned single server), or slow and scale well

The scalability scenario from the utility tree: shoppers grow from 100 to 400, and the response-time scenario still holds after adding instances.

--

## Speedup and efficiency

<div class="def"><span class="tag">Definition</span>

With $X(N)$ the throughput on $N$ workers (processors, instances, nodes):

$$\text{speedup}(N) = \frac{X(N)}{X(1)} \qquad\qquad \text{efficiency}(N) = \frac{\text{speedup}(N)}{N}$$

</div>

| | Speedup at $N = 8$ | Efficiency |
| --- | --: | --: |
| linear (the ideal) | 8 | 100% |
| typical | 5 to 7 | 60 to 90% |
| retrograde | less than at $N = 4$ | falling fast |

- efficiency is what the eighth worker's cost buys
- **retrograde** scaling: adding workers reduces throughput

--

## Up and out

| | Scale up (vertical) | Scale out (horizontal) |
| --- | --- | --- |
| How | a bigger machine | more machines |
| Design needs | nothing | work that can be divided; no state tied to one machine |
| Limit | the largest machine sold | coordination among the machines |
| Failure | one machine, all or nothing | one of many |

A scalability claim states:

- **what** is added (processors, instances, partitions)
- **what** is held fixed (the response measure, the workload mix)
- **over what range** it was tested, and what model extends it

