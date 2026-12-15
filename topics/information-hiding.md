<!--
  TOPIC · Information hiding and module depth.
  Teaches: maintainability as a scenario (a change, its cost); the change scenario as the unit of evaluation; Parnas's criterion and the KWIC comparison; module depth (interface against implementation); evaluating a decomposition by walking changes through it.
  Needs:   quality-attribute scenarios.
  Demos:   none
  Program: none
  Figures: st-kwic, st-deep (tools/gen-structure-figures.py)
  Budget:  ~15 min, 7 slides.
-->

### Information Hiding and Module Depth

> "We propose instead that one begins with a list of difficult design decisions or design decisions which are likely to change. Each module is then designed to hide such a decision from the others."

<small>D. L. Parnas, "On the Criteria To Be Used in Decomposing Systems into Modules", *Communications of the ACM*, 1972</small>

--

## Maintainability as a scenario

<div class="def"><span class="tag">Definition (maintainability)</span>

The cost of making a change: understanding what to change, changing it, and confirming nothing else broke.

</div>

A maintainability scenario names **the change**:

| Part | Example |
| --- | --- |
| Source | a developer new to the code |
| Stimulus | add a second payment provider |
| Artifact | the order service |
| Environment | at design time, the current release |
| Response | the change is made, tested and deployed |
| Response measure | at most 3 modules touched; 2 person-days |

--

## One system, two decompositions

Parnas's example is a small text-indexing program, decomposed two ways.

| | Decomposition 1 | Decomposition 2 |
| --- | --- | --- |
| Criterion | each module is a **step** in the processing | each module hides a **design decision** |
| Modules | input, circular shift, alphabetize, output, control | line storage, input, circular shifter, alphabetizer, output, control |
| Shared between modules | the layout of the data in memory | only procedure interfaces |

Both work. Both could be built by separate people. They differ in what a **change** costs.

--

## The same changes, walked through both

<div><img src="../../topics/figures/structure/st-kwic.svg" style="height:290px" alt="Four changes against two decompositions. Changing the input format touches one module in both. Changing how lines are stored touches all five modules of the first decomposition and one module of the second. Changing how characters are packed touches all five modules of the first and one of the second. Changing whether circular shifts are stored or indexed touches three modules of the first and one of the second."></div>

- in decomposition 1 the **data layout** is known to every module, so a change to it reaches every module
- in decomposition 2 the layout is known to **one** module; the others call it

--

## The criterion

<div class="def"><span class="tag">Definition (information hiding)</span>

Each module hides one design decision that is likely to change. Its interface reveals as little as possible about how the decision was made.

</div>

The **secret** of a module is the decision it hides:

- how the data is stored
- which algorithm is used
- which external service, device or library is behind it
- what format a file or message has

To evaluate a module, ask: **what is its secret, and does its interface keep it?**

--

## Deep and shallow modules

<div><img src="../../topics/figures/structure/st-deep.svg" style="height:250px" alt="Two modules drawn as rectangles, the top edge being the interface and the area the functionality. The deep module has a short top edge and a large area: a small interface over much functionality. The shallow module has a long top edge and a small area: a large interface over little functionality."></div>

- a module's **interface** is what a user must know: operations, parameters, order of calls, errors
- a **deep** module hides much behind a small interface; a **shallow** one hides little behind a large interface
- the interface is a **cost** to every user; the functionality is the **benefit**

--

## Evaluating a decomposition

1. list the **changes** that are likely: from the roadmap, the scenarios, and the history
2. for each, find the modules that must change
3. count them; note any that are owned by **different teams**
4. a change that touches many modules marks a decision that is **not hidden**

| Result for a change | Reading |
| --- | --- |
| one module | the decision is hidden |
| several modules, one team | a cost |
| several modules, several teams | a risk: coordination as well as code |

The metrics that follow are ways to do step 2 **without knowing the change in advance**.

