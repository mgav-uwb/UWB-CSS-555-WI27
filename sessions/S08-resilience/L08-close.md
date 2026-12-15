<!--
  CSS 555 · Winter 2027 · Lecture 8, closing: Lab 3, recap, this week.
  Session logistics only.
-->

### Lab 3 and wrap

<small>(~35 min)</small>

--

## Lab 3

**Inject two faults into the store and test your predictions.**

- the same teams; the handout is <a href="../../labs/lab3/LAB.html">Lab 3</a>
- first, on paper: the failure-mode table for the product page, one row per dependency and mode
- then two experiments under steady load: a dependency **stopped**, and a dependency **slow**
- for each: steady state, hypothesis, what you observed, time to recover, verdict
- due **before Lecture 9** (Wed Feb 3, start of class) on Canvas, one submission per team

--

## Recap

- availability comes from **time to repair** as much as from failure rate
- services in **series** multiply; **replicas** help only as far as they are independent
- a **slow** dependency is worse than a stopped one: it holds the caller's threads
- the **failure-mode table** turns a diagram into predictions
- retries help against rare faults and **sustain** an overload; budget them
- **stress, spike, soak**: the fault is the load, or time
- an **experiment**: steady state, hypothesis, fault, observation, verdict

--

## This week

- **Lab 3 report**: due **Wed Feb 3**, start of class
- **Reading quiz 8**: due at the start of Lecture 9
- **E1** (performance, scalability, resilience on your project system): due **Sun Feb 7, 11:59 PM**
