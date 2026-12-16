<!--
  TOPIC · Failure-mode analysis.
  Teaches: kinds of fault (stopped, slow, wrong, overloaded); guide words for timing and order (early, late, repeated, out of order); why a slow dependency does more damage than a stopped one; the failure-mode table for a design (mode, effect, detection, mitigation, severity); blast radius; a worked table for the store.
  Needs:   availability arithmetic; queueing (threads waiting).
  Demos:   none
  Program: none
  Figures: rs-slow (tools/gen-resilience-figures.py)
  Budget:  ~14 min, 7 slides.
-->

### Failure-Mode Analysis

> Failure mode and effects analysis was set down as a United States military procedure in 1949 (MIL-P-1629): list each part, each way it can fail, and the effect of that failure on the whole.

<small>MIL-P-1629, "Procedures for Performing a Failure Mode, Effects and Criticality Analysis", 1949</small>

--

## Ways a dependency can fail

| Mode | What the caller sees | Example |
| --- | --- | --- |
| **stopped** | an immediate error (connection refused) | the process crashed |
| **slow** | no answer for a long time | a full disk, a lock, an overloaded database |
| **wrong** | an answer that is incorrect | stale cache, a bad deployment |
| **overloaded** | some requests answered, others refused or slow | traffic above capacity |
| **unreachable** | nothing: the network between them is cut | a partition |

- "the service is down" is one mode of five, and the **easiest** to handle
- each mode needs its own row in the analysis

--

## When every service is healthy

Messages can still go wrong in **time** and **order**. Ask four guide words of every flow:

| Word | What if a message arrives | Example |
| --- | --- | --- |
| **early** | before the receiver is ready? | a request reaches an instance still starting |
| **late** | after the sender gave up? | the answer comes after the caller's timeout |
| **repeated** | twice? | a retry stores the same order again |
| **out of order** | after one sent later? | an older price overwrites a newer one |

Each answer is a row for the failure-mode table.

<small>The method is the hazard and operability study (HAZOP), from the chemical industry: IEC 61882</small>

--

## Why slow is worse than stopped

<div><img src="../../topics/figures/resilience/rs-slow.svg" style="height:300px" alt="Two cases of a caller with a pool of four threads. When the dependency is stopped, each call fails at once, the thread is free again, and the caller serves other requests. When the dependency is slow, each thread waits on its call; all four threads are held, and the caller can serve nothing, including requests that do not need the dependency."></div>

- a stopped dependency returns the caller's thread **at once**
- a slow dependency **holds** the thread; the pool drains; the caller stops serving **everything**
- the fault has moved up one level: this is a **cascading failure**

--

## The failure-mode table

For each dependency and each mode:

| Column | Question |
| --- | --- |
| **Effect** | what does the user see? what else stops working? |
| **Detection** | how would the team know, and how soon? |
| **Mitigation** | what in the design limits the effect: a timeout, a fallback, a replica? |
| **Severity** | how bad (1 to 4) and how likely (1 to 4)? |
| **Scenario** | which resilience scenario does it threaten? |

- one row is one **prediction**, written before any experiment
- rows with a severe effect and **no mitigation in the design** are the risks

--

## Blast radius

<div class="def"><span class="tag">Definition (blast radius)</span>

Everything that stops working when one component fails.

</div>

Read it off the dependency diagram:

- everything that **calls** the failed component, directly or through others
- **minus** the callers that have a fallback
- **plus** anything that shares a resource with a caller: its thread pool, its machine, its database connections

A design limits blast radius with **bulkheads**: separate pools, so that one slow dependency can exhaust only its own.

--

## The store: three rows

| Dependency, mode | Predicted effect | Mitigation in the design | Check |
| --- | --- | --- | --- |
| Recommender **stopped** | product page shows no recommendations | fallback: omit the list? | read the WebUI code; test |
| Image Provider **slow** | every page with images waits; WebUI threads held | a timeout? how long? | find the timeout; test |
| Database **stopped** | no page with data can be served | none: one database | accept, or add a replica |

- the question marks are honest: a diagram does not say whether a fallback or a timeout exists
- each one is settled by reading the code or configuration, then by **experiment**

