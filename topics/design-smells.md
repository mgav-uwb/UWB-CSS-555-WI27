<!--
  TOPIC · Design smells.
  Teaches: a smell as a hypothesis about change cost; five structural smells with how each is detected and what it predicts; thresholds; from smell to finding (scenario, evidence, cost); what structure alone cannot conclude.
  Needs:   class metrics, package metrics, dependency structure.
  Demos:   none
  Program: topics/code/structure/structure.py (all parts)
  Figures: none
  Budget:  ~10 min, 5 slides.
-->

### Design Smells

> Kent Beck and Martin Fowler introduced "bad smells in code" as signs that suggest a problem and call for a closer look, and declined to give precise criteria for them.

<small>M. Fowler, *Refactoring: Improving the Design of Existing Code*, Addison-Wesley, 1999, chapter 3</small>

--

## A smell is a hypothesis

<div class="def"><span class="tag">Definition (design smell)</span>

A structure that **suggests** some changes will be costly. It is evidence to follow up, and proves nothing alone.

</div>

| Smell | Detected by | Predicts |
| --- | --- | --- |
| **god class** | size, decisions and fan-out all in the top few | many unrelated changes meet in one file |
| **cyclic dependency** | a strongly connected component | parts cannot change or be tested separately |
| **hub** | very high fan-in **and** fan-out | everything passes through it |
| **unstable dependency** | a package depends on one less stable than itself | changes to volatile code force changes to stable code |
| **shallow module** | interface as large as the implementation | users pay for an abstraction that hides nothing |

--

## Thresholds

- "a class over 500 lines is a god class": the number is a **convention**
- a fixed threshold treats an ordinal judgment as if it had a true cut point
- systems differ: generated code, data classes and test fixtures are large for good reasons

Prefer:

- **relative** position: the top 5% of this system
- **several** measures agreeing: large **and** branching **and** highly coupled
- **trend**: larger and more coupled than last release

--

## From smell to finding

A finding states what the smell costs:

| | Weak | Strong |
| --- | --- | --- |
| Statement | "SetupController is a god class" | "any change to image storage, caching or generation edits SetupController" |
| Evidence | 548 lines | 548 lines, 84 decision points, 33 dependencies; contains all three concerns |
| Scenario | none | "add a second image store within 2 person-days" |
| Still needed | | how often it changes, and with what |

- name the **change scenario** the smell threatens
- give the **numbers** and what was read
- say what further **evidence** would confirm or refute it

--

## What structure alone cannot say

| Question | Structure | Needed |
| --- | --- | --- |
| where would a change be costly? | yes | |
| where **do** changes happen? | no | history |
| which costly places are changed often? | no | both |
| is the cost worth paying down? | no | both, and the roadmap |
| are two services coupled through data or timing? | no | run-time evidence |

Structural analysis ranks where to look. It **predicts**; the repository's history **measures**.

