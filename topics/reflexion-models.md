<!--
  TOPIC · Conformance checking with reflexion models.
  Teaches: conformance as the comparison of an intended structure with the built one; the reflexion model (Murphy, Notkin, Sullivan 1995): high-level model, source model, mapping; convergences, divergences, absences; the reference store computed (7 boxes, 17 expected dependencies, 12 convergences, 3 divergences, 5 absences); reading divergences and absences (the model is wrong, the code is wrong, or the extractor is blind); iterating.
  Needs:   dependency graphs.
  Demos:   none
  Program: topics/code/continuous/fitness.py (part 1)
  Figures: ce-reflexion (tools/gen-continuous-figures.py)
  Budget:  ~12 min, 6 slides.
-->

### Does the code match the diagram?

> A Microsoft engineer used reflexion models to study the structure of Excel, a program of over a million lines of C, before an experimental restructuring.

<small>G. C. Murphy, D. Notkin and K. Sullivan, "Software Reflexion Models: Bridging the Gap between Source and High-Level Models", *ACM SIGSOFT Symposium on the Foundations of Software Engineering*, 1995</small>

--

## Three inputs

| Input | Is | Who makes it |
| --- | --- | --- |
| **high-level model** | boxes and the dependencies expected between them | the architect, from memory or documents |
| **source model** | the dependencies actually in the code | a tool: imports, calls, references |
| **mapping** | which source entities belong to which box | the architect, usually by name patterns |

- the high-level model can be a whiteboard sketch: it is a **hypothesis**
- the mapping can be partial; unmapped code is reported, not hidden
- the tool pushes each source dependency through the mapping and compares

--

## Three outcomes

<div class="def"><span class="tag">Definition (reflexion model)</span>

The high-level model, with each expected or found dependency classified as

- a **convergence**: expected, and found in the source
- a **divergence**: found in the source, and not expected
- an **absence**: expected, and not found

</div>

- each divergence and absence comes with the source dependencies behind it, so it can be inspected
- the architect then revises the model, the mapping, or the code, and computes again

--

## The reference store

<div><img src="../../topics/figures/continuous/ce-reflexion.svg" style="height:400px" alt="A reflexion model with seven boxes. Green convergences: WebUI to Auth with 2 uses, to Image 3, to Recommender 4, to Persistence 21; Auth, Image and Recommender to Persistence with 5, 5 and 6; and all five services to the Shared library. Red divergences: the Shared library to Auth with 8 uses, to Image 3, to Recommender 1. Amber dashed absences: each of the five services to the Registry."></div>

7 boxes, 17 expected dependencies: **12** convergences, **3** divergences, **5** absences.

--

## Reading the red and the amber

**Divergences**: Shared library → Auth, Image, Recommender

- the shared library holds client code for three specific services
- is the model wrong (a "client library" box is missing) or the code?

**Absences**: each service → Registry

- every service does register, by building a web address in text
- the extractor reads imports and typed calls: it **cannot see** this

For any mismatch: **the model is wrong, the code is wrong, or the extractor is blind**.

--

## From a study to a check

1. sketch the model; write the mapping; compute
2. investigate every divergence and absence
3. revise the model or mapping where the architect was wrong; file the rest as findings
4. repeat until what remains is agreed to be **violations**
5. keep the model, the mapping and the agreed exceptions in the repository
6. recompute on every change; a **new** divergence fails the build

- step 5 turns the diagram into a tested artifact
- the model in the repository is the architecture documentation that cannot go stale unnoticed

