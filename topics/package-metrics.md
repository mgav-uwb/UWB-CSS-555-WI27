<!--
  TOPIC · Package metrics: instability and abstractness.
  Teaches: afferent and efferent coupling; instability; the stable-dependencies principle; abstractness; the main sequence and distance from it; TeaStore's packages plotted; what the metric cannot see (volatility).
  Needs:   coupling and cohesion.
  Demos:   none
  Program: topics/code/structure/structure.py (part 3)
  Figures: st-mainseq (tools/gen-structure-figures.py)
  Budget:  ~13 min, 6 slides.
-->

### Package Metrics: Instability and Abstractness

> Robert Martin's instability metric is a single ratio: of all the dependencies that touch a package, the share that point outward.

<small>R. C. Martin, *Agile Software Development: Principles, Patterns, and Practices*, Prentice Hall, 2002</small>

--

## Two counts per package

<div class="def"><span class="tag">Definition</span>

**Afferent coupling** $C\_a$: classes **outside** the package that depend on classes inside it.

**Efferent coupling** $C\_e$: classes **inside** the package that depend on classes outside it.

</div>

- $C\_a$ is incoming: who is affected when this package changes
- $C\_e$ is outgoing: whose changes can affect this package

| Package (the store) | $C\_a$ | $C\_e$ |
| --- | --- | --- |
| entities | 56 | 0 |
| registryclient | 30 | 1 |
| webui.servlet | 0 | 15 |
| persistence.rest | 0 | 7 |

--

## Instability

<div class="thm"><span class="tag">Formula (instability)</span>

$$I = \frac{C\_e}{C\_a + C\_e} \qquad 0 \le I \le 1$$

</div>

- $I = 0$: **stable**. Many depend on it, it depends on nothing. Hard to change, with little reason to.
- $I = 1$: **unstable**. It depends on others, nothing depends on it. Easy to change.

<div class="thm"><span class="tag">Principle (stable dependencies)</span>

Depend in the direction of stability: a package should depend only on packages more stable than itself.

</div>

--

## Abstractness, and the main sequence

<div class="thm"><span class="tag">Formula</span>

$$A = \frac{\text{abstract classes and interfaces}}{\text{all types in the package}} \qquad D = |A + I - 1|$$

</div>

- a stable package should be **abstract**, so that it can be extended without being modified
- an unstable package can be **concrete**: nothing depends on it
- the line $A + I = 1$ is the **main sequence**; $D$ is the distance from it

| Corner | Name | Meaning |
| --- | --- | --- |
| $I = 0$, $A = 0$ | zone of pain | concrete, and many depend on it |
| $I = 1$, $A = 1$ | zone of uselessness | abstract, and nothing depends on it |

--

## The store's packages

<div><img src="../../topics/figures/structure/st-mainseq.svg" style="height:360px" alt="TeaStore's packages plotted with instability on the horizontal axis and abstractness on the vertical, with the main sequence as a diagonal line. Most packages are concrete, along the bottom edge. The entities package sits at instability 0 and abstractness 0 with 56 classes depending on it, in the zone of pain, near registryclient and its loadbalancers package. The webui.servlet and persistence.rest packages sit at instability 1, on the main sequence."></div>

--

## What the metric cannot see

`entities`: $I = 0.00$, $A = 0.00$, $D = 1.00$. Fifty-six classes in seven other modules depend on it.

Is that a defect?

- the metric measures how **costly** a change to `entities` would be: very
- it does not measure how **often** `entities` changes
- a package of data types that never changes is harmless in the pain corner (so is a language's string class)
- a package there that changes every month is the most expensive package in the system

$D$ is a prediction about the **cost** of change. The **frequency** comes from history.

