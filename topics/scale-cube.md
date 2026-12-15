<!--
  TOPIC · Three ways to scale out: the scale cube and data partitioning.
  Teaches: the three axes (clone, split by function, split by data); what each requires of the design and what it costs; choosing a partition key; hot partitions and rebalancing; which USL parameter each axis moves.
  Needs:   the Universal Scalability Law.
  Demos:   none
  Program: none
  Figures: sc-cube (tools/gen-scalability-figures.py)
  Budget:  ~11 min, 5 slides.
-->

### Three ways to scale out

> Abbott and Fisher's scale cube names three directions in which a system can be divided: by cloning, by function, and by data.

<small>M. L. Abbott and M. T. Fisher, *The Art of Scalability*, Addison-Wesley, 2009</small>

--

## The scale cube

<div><img src="../../topics/figures/scalability/sc-cube.svg" style="height:330px" alt="Three axes from one origin, which is one instance holding all functions and all data. X axis, clone: identical copies behind a load balancer. Y axis, split by function: a service per kind of work, such as auth, catalog and orders. Z axis, split by data: each copy owns part of the data, such as customers A to H, I to P and Q to Z."></div>

--

## What each axis needs and costs

| Axis | Needs | Costs | Leaves shared |
| --- | --- | --- | --- |
| **X: clone** | no state tied to one instance | a load balancer; state moved elsewhere | the data store behind the clones |
| **Y: by function** | functions that can be separated | calls over the network; a failure mode per call | data that two functions both need |
| **Z: by data** | a key that divides the data | routing by key; queries that span partitions | whatever cannot be divided by that key |

- X is the cheapest, and stops at the first thing the clones share
- Z is the only axis that divides the **data**, and the hardest to add later

--

## Choosing a partition key

A **partition** (or shard) holds the rows for some values of the key. A good key:

- spreads the **load** evenly, which is different from spreading the rows evenly
- keeps the rows that are read together in one partition
- does not need to change as the system grows

| Key for an order table | Problem |
| --- | --- |
| customer identifier | one very large customer makes a **hot partition** |
| order date | all of today's writes go to one partition |
| hash of the order identifier | even load; "all orders of a customer" now asks every partition |

--

## Rebalancing, and the model

- adding a partition means moving data; with a plain `hash(key) mod N`, changing $N$ moves almost every row
- **consistent hashing** moves only about $1/N$ of the rows when a partition is added
- a query that touches every partition is a fan-out: the tail-latency arithmetic of Lecture 5 applies

| Decision | Effect in the scalability law |
| --- | --- |
| clone a stateless service | raises $N$; σ is set by what the clones share |
| partition the shared store | lowers σ |
| replicate with every write confirmed by all replicas | raises κ |
| cache per instance, invalidated by broadcast | raises κ |

