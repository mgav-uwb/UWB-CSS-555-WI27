<!--
  TOPIC · Defect clustering.
  Teaches: identifying fix commits from messages; fix density by module; concentration of fixes in few files; overlap with hotspots; the construct validity of "fix"; what a defect cluster says about a design.
  Needs:   hotspots; measurement validity.
  Demos:   none
  Program: topics/code/history/history.py (part 5)
  Figures: none
  Budget:  ~10 min, 5 slides.
-->

### Defect Clustering

> Herzig, Just and Zeller manually classified more than 7,000 issue reports from five open-source projects and found that about a third of those filed as bugs were not bugs.

<small>K. Herzig, S. Just and A. Zeller, "It's Not a Bug, It's a Feature: How Misclassification Impacts Bug Prediction", International Conference on Software Engineering, 2013</small>

--

## Finding the fixes

Two sources:

- an **issue tracker**: commits linked to issues labelled as defects
- the **commit message**: words such as fix, bug, defect, broken, crash

For the store (messages only): **62 of 459** commits are fixes, 14%.

| Threat | Direction |
| --- | --- |
| a fix whose message does not say so | undercount |
| "fix typo", "fix formatting" | overcount |
| a feature filed as a bug | overcount |
| one commit fixing several defects | undercount |

--

## Fixes by module

| Module | Lines | Commits | Fix commits | Fixes per 1,000 lines |
| --- | --- | --- | --- | --- |
| registryclient | 1,650 | 157 | 29 | 17.6 |
| recommender | 875 | 71 | 10 | 11.4 |
| webui | 1,065 | 87 | 9 | 8.5 |
| image | 2,249 | 113 | 16 | 7.1 |
| entities | 572 | 14 | 3 | 5.2 |
| persistence | 2,075 | 53 | 7 | 3.4 |

- normalize by **size**: a large module has more of everything
- `registryclient` has five times the fix density of `persistence`

--

## Fixes concentrate

- the 10 files with the most fixes (6% of files) receive **31%** of all fix changes
- **6 of those 10** are among the 10 hotspots

| Most fixed | Fix commits |
| --- | --- |
| SetupController | 9 |
| Tracing | 9 |
| RegistryClient | 6 |
| AbstractCache | 6 |
| LoadBalancedStoreOperations | 5 |

--

## From a cluster to the design

A cluster of fixes in one place is a symptom. Ask what in the **design** produces it:

| Pattern | Likely cause |
| --- | --- |
| fixes in one large class | several responsibilities interfering |
| fixes in a module **and** its dependents, together | an interface that leaks; a decision not hidden |
| fixes in a shared library | every user exercises it differently; change is risky |
| fixes following each feature in the same file | no tests around it; structure resists change |

Evidence to collect: read the fix commits. What was wrong, and what else changed in the same commit?

