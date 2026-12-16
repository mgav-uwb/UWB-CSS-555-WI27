<!--
  CSS 555 · Winter 2027 · Lecture 6, closing: Lab 1, recap, this week.
  Session logistics only.
-->

### Lab 1 and wrap

<small>(~69 min)</small>

--

## Lab 1

**Load-test the reference app; compare with the prediction.**

- pairs or project teams; the handout is <a href="../../labs/lab1/LAB.html">Lab 1</a>
- first, on your own: submit **your predictions** on Canvas before the first run
- measure the idle store, then one light run: compute each service's **demand**
- from the demands: the bottleneck, the bound, and a predicted response time at three loads
- run those loads; put measured beside predicted
- explain the gap in one paragraph
- due **Thu Jan 28, 11:59 PM** on Canvas, one report per team

--

## Recap

- a load test is an **experiment**: claim, workload, environment, measure, runs, pass rule
- **open** load for scenarios about the public; closed load hides overload
- discard the **warm-up**; repeat; report dropped requests
- **USE** for resources, **RED** for services; duration is read next to errors
- demand is measured with the utilization law: $D = U / X$
- a **trace** says which service; a **profile** says why

--

## This week

- **Lab 1 report**: due **Thu Jan 28**, 11:59 PM
- **Reading quiz 6**: due at the start of Lecture 7
- keep the store installed: Lab 2 uses it on Wednesday
