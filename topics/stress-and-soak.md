<!--
  TOPIC · Stress, spike, and soak tests.
  Teaches: the four load shapes and the question each answers; what to observe in a stress test (how it fails, whether it recovers); what a soak test finds; reading recovery.
  Needs:   load generation (open load); measuring performance.
  Demos:   none
  Program: none
  Figures: rs-shapes (tools/gen-resilience-figures.py)
  Budget:  ~9 min, 4 slides.
-->

### Stress, Spike, and Soak Tests

> On February 25, 1991, a Patriot battery at Dhahran failed to track an incoming missile. It had been running for over 100 hours, and its clock, kept as a count of tenths of a second, had drifted by about a third of a second.

<small>United States General Accounting Office, "Patriot Missile Defense: Software Problem Led to System Failure at Dhahran, Saudi Arabia", GAO/IMTEC-92-26, 1992</small>

--

## Four shapes of load

<div><img src="../../topics/figures/resilience/rs-shapes.svg" style="height:270px" alt="Four small charts of load against time. Load test: a steady level below capacity. Stress test: steps rising past capacity, then back down. Spike test: a low level with one sudden tall burst. Soak test: a steady moderate level held for hours."></div>

| Test | Question |
| --- | --- |
| **load** | does it meet the scenario at the expected load? |
| **stress** | how does it fail above capacity, and does it recover? |
| **spike** | what happens when load jumps faster than the system can adapt? |
| **soak** | what changes after hours at a normal load? |

--

## What a stress test shows

Above capacity, observe **how** it fails, **what else** fails, and **whether it recovers** when the load returns to normal.

| Behavior above capacity | Reading |
| --- | --- |
| throughput holds at capacity; excess refused quickly | sheds load: good |
| throughput holds; response time grows without limit | unbounded queue |
| throughput **falls** as load rises | work wasted on requests that time out |
| stays failed after load returns to normal | metastable |

--

## What a soak test finds

Things that grow slowly:

- memory that is never released (a **leak**)
- connections, file handles or threads that are never returned
- disks filling with logs; tables and caches growing without limit
- counters and clocks that overflow or drift

Observe the **trend** of each resource over hours at constant load. A flat line passes; a slope gives a time to failure.

- memory rising 40 MB per hour with 1,000 MB free: 25 hours to failure
- a test shorter than that would report nothing wrong

