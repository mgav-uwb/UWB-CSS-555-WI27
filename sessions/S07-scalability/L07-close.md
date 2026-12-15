<!--
  CSS 555 · Winter 2027 · Lecture 7, closing: Lab 2, recap, this week.
  Session logistics only.
-->

### Lab 2 and wrap

<small>(~50 min)</small>

--

## Lab 2

**Fit the Universal Scalability Law to measured throughput.**

- the same teams as Lab 1; the handout is <a href="../../labs/lab2/LAB.html">Lab 2</a>
- predict first: which service limits the store, and what does adding instances of it buy?
- measure the store's capacity with 1, 2, 3 and 4 instances
- fit the law; read off σ, κ and the peak
- say what the contention **is**, with evidence from the per-service processor times
- due **before Lecture 8** (Mon Feb 1, start of class) on Canvas, one submission per team

--

## Recap

- scalability is a **relation**: capacity against resources, at a fixed response-time requirement
- **Amdahl**: the serial fraction sets a ceiling, $1 / (1 - p)$
- **Gustafson**: a problem that grows with the machine has a shrinking serial fraction
- **Universal Scalability Law**: contention σ gives a ceiling, coherency κ gives a peak
- a fit is trustworthy over the range that was measured
- the **scale cube**: clone, split by function, split by data; each leaves something shared

--

## This week

- **Lab 2 report**: due **Mon Feb 1**, start of class
- **Reading quiz 7**: due at the start of Lecture 8
- **E1** (performance, scalability, resilience on your project system): due **Sun Feb 7, 11:59 PM**
