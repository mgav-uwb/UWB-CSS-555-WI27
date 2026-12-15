<!--
  TOPIC · Dependency structure: matrices, cycles, propagation.
  Teaches: the dependency structure matrix and how to read it; layering as a triangular matrix; cycles as strongly connected components and why they matter; TeaStore's module matrix and package cycles; propagation cost; run-time dependencies between services that source imports do not show.
  Needs:   package metrics.
  Demos:   none
  Program: topics/code/structure/structure.py (parts 2, 4, 6)
  Figures: st-dsm, st-services (tools/gen-structure-figures.py)
  Budget:  ~16 min, 7 slides.
-->

### Dependency Structure: Matrices, Cycles, Propagation

> MacCormack, Rusnak and Baldwin compared the source code of Linux and Mozilla using dependency matrices, and found that Mozilla's redesign of 1998 sharply reduced how far a change could propagate.

<small>A. MacCormack, J. Rusnak and C. Y. Baldwin, "Exploring the Structure of Complex Software Designs", *Management Science*, 2006</small>

--

## The dependency structure matrix

One row and one column per module. A mark in row $r$, column $c$: **$r$ depends on $c$**.

| | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| **1** types | · | | | |
| **2** storage | × | · | | |
| **3** logic | × | × | · | |
| **4** interface | × | | × | · |

- order the rows so that marks fall **below** the diagonal: each module depends only on earlier ones
- a matrix that can be made triangular is **layered**
- a mark **above** the diagonal, whatever the order, is part of a **cycle**

--

## The store's modules

<div><img src="../../topics/figures/structure/st-dsm.svg" style="height:330px" alt="The dependency structure matrix of TeaStore's eleven modules. All marks are below the diagonal. Every service module depends on the entities module and on the registryclient module, and on nothing else. The webui module uses registryclient classes 70 times and entities 33 times. No service module depends on another service module."></div>

- triangular: **no cycles** among modules
- every service depends on two shared modules, `entities` and `registryclient`, and on **no other service**

--

## Cycles

<div class="def"><span class="tag">Definition (dependency cycle)</span>

A set of modules each of which depends, directly or through others, on every other one in the set.

</div>

Modules in a cycle cannot be

- **understood** one at a time
- **tested** one at a time
- **released** or **reused** one at a time

For those purposes a cycle of five packages is **one package** with five names.

Inside the store's modules: **14 of 41 packages** are in a cycle (four cycles).

--

## Two of the cycles, read

| Cycle | Cause | Cost of the fix |
| --- | --- | --- |
| `persistence.domain` ⇄ `persistence.repository` (10 uses one way, 8 the other) | concrete repositories sit in `domain` and extend a base class in `repository`, which uses the domain classes | move five classes |
| `recommender.algorithm` ⇄ its `impl` packages | a selector class in the interface package names every implementation | move one class, or register implementations |

- a cycle is found by the tool; its **cause** is found by reading
- the weakest edge of a cycle (fewest uses) is usually the place to cut

--

## Propagation cost

<div class="def"><span class="tag">Definition (propagation cost)</span>

The share of all pairs of classes (A, B) such that A depends on B, **directly or through other classes**.

</div>

| The store | |
| --- | --- |
| direct dependencies | 2.7% of pairs |
| with indirect dependencies | **7.9%** |
| inside `webui` alone | 10.5% |
| inside `image` alone | 20.8% |
| inside `persistence` alone | 39.8% |

- a change to an average class can reach 7.9% of the system
- within `persistence`, 40% of pairs are connected: its cycle ties the module together

--

## What imports do not show

<div><img src="../../topics/figures/structure/st-services.svg" style="height:300px" alt="Two graphs of TeaStore's six services. In the first, built from source imports, no service depends on another; each depends only on the shared entities and registryclient modules. In the second, built from the places in the code that name a remote service, WebUI calls Persistence, Auth, Image and Recommender, and Auth, Image and Recommender each call Persistence."></div>

- at run time the services **call each other** over the network, through the shared client library
- the code-level matrix shows none of it
- a service-level matrix is built from **calls**: client code, configuration, or traces

--

## Quick check: find the cycle

Four modules. A uses B and C. B uses C. C uses D. D uses B.

1. Which modules form a cycle?
2. Which one dependency would you remove, and what does removing it buy?

<details class="answer"><summary>Answer:</summary>

1. **B, C and D**: B uses C, C uses D, D uses B. No two of them use each other, so no pair of marks in the matrix is symmetric.
2. **D uses B.** What remains is layered: A over B over C over D. D can then be built, tested and released alone, and a change to B no longer reaches D.

</details>

