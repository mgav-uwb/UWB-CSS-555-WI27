<!--
  TOPIC · Coupling, cohesion, and class metrics.
  Teaches: coupling and cohesion defined by change; fan-in and fan-out; the Chidamber and Kemerer suite; class sizes and outliers in TeaStore; what validation studies found (fault-proneness, and class size as a confounder); how to use a class metric.
  Needs:   information hiding; measurement scales and validity.
  Demos:   none
  Program: topics/code/structure/structure.py (parts 1, 5)
  Figures: st-sizes (tools/gen-structure-figures.py)
  Budget:  ~15 min, 7 slides.
-->

### Coupling, Cohesion, and Class Metrics

> Chidamber and Kemerer proposed six metrics for object-oriented designs in 1994. Thirty years on, their abbreviations (WMC, DIT, NOC, CBO, RFC, LCOM) still label the columns of most code-analysis tools.

<small>S. R. Chidamber and C. F. Kemerer, "A Metrics Suite for Object Oriented Design", *IEEE Transactions on Software Engineering*, 1994</small>

--

## Coupling and cohesion, by change

<div class="def"><span class="tag">Definition (coupling)</span>

Two modules are coupled when a change to one can **require** a change to the other.

</div>

<div class="def"><span class="tag">Definition (cohesion)</span>

A module is cohesive when its parts **change together**, for the same reasons.

</div>

- low coupling: a change stays inside one module
- high cohesion: the things a change touches are already in one place
- both restate information hiding: one decision, one module

--

## What can be counted from source

| Count | Meaning | Reading |
| --- | --- | --- |
| **fan-out** | classes this one depends on | how much it must know; how many changes can reach it |
| **fan-in** | classes that depend on this one | how many a change to it can reach |
| lines of code | size | effort to understand |
| decision points | branches and loops | paths to test |

A **dependency** here: the class names the other one in its source.

- high fan-in is **good** for something stable and **dangerous** for something that changes
- high fan-out with high size is the usual profile of a class that does too much

--

## The Chidamber and Kemerer suite

| Metric | Counts | Attribute intended |
| --- | --- | --- |
| **WMC** weighted methods per class | methods, by complexity | effort to understand the class |
| **DIT** depth of inheritance tree | ancestors | how much is inherited |
| **NOC** number of children | direct subclasses | reach of a change to the class |
| **CBO** coupling between objects | other classes used or using | coupling |
| **RFC** response for a class | methods a message can set running | testing effort |
| **LCOM** lack of cohesion in methods | method pairs sharing no field | cohesion |


--

## The store's classes

<div><img src="../../topics/figures/structure/st-sizes.svg" style="height:270px" alt="A histogram of lines of code per class for TeaStore's 160 classes. Most classes are small: the median is 42 lines and the 90th percentile 131. A long tail reaches one class of 548 lines, SetupController."></div>

| Class | Module | Lines | Methods | Decisions | Fan-in | Fan-out |
| --- | --- | --- | --- | --- | --- | --- |
| SetupController | image | 548 | 27 | 84 | 3 | 33 |
| DataGenerator | persistence | 304 | 15 | 20 | 7 | 16 |
| Service | registryclient | 15 | 1 | 0 | 32 | 0 |

--

## What the evidence says

- Basili, Briand and Melo (1996) found several of the six metrics to be **predictors of fault-prone classes** in student projects
- El Emam and colleagues (2001) showed that much of that association **disappears when class size is controlled for**

| Claim | Supported? |
| --- | --- |
| classes with high coupling have more faults | yes, as an association |
| coupling **causes** faults, beyond what size explains | weakly |
| a class above a threshold is defective | no |
| the **largest, most coupled** classes deserve a look first | yes |

--

## Using a class metric

- **rank**, do not grade: the top few classes by size, fan-out and decisions
- compare a class with **its own system's** distribution, not with a universal threshold
- treat an outlier as a **hypothesis**: "a change to image setup is expensive"
- **test** the hypothesis: read the class; check how often and with what it changes

SetupController: the largest class, 84 decision points, depends on 33 others.

- hypothesis: changes to image storage, caching or generation all pass through it
- evidence still needed: does it change often? (Lecture 10)

