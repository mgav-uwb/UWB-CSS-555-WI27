<!--
  TOPIC · Quality models.
  Teaches: what a quality model is for; ISO/IEC 25010:2011's eight product-quality characteristics and their sub-characteristics; where the course's five dimensions sit in it; the 2023 revision's changes; the lineage (McCall 1977, ISO/IEC 9126); what a quality model does not supply (a measure, a threshold, a priority).
  Needs:   what is being evaluated.
  Demos:   none
  Program: none
  Budget:  ~12 min, 6 slides.
-->

### Quality models

> A 1984 survey of the word "quality" found five definitions in use: transcendent, product-based, user-based, manufacturing-based and value-based.

<small>D. A. Garvin, "What Does 'Product Quality' Really Mean?", *Sloan Management Review*, 1984</small>

--

## What a quality model is

<div class="def"><span class="tag">Definition (quality model)</span>

A fixed list of quality **characteristics**, each divided into **sub-characteristics**, that together are meant to cover every way a product can be good or bad.

</div>

It is used as

- a **checklist**: which qualities has nobody asked about?
- a **vocabulary**: "availability" means the same thing in two teams' reports

The current standard is ISO/IEC 25010, from the International Organization for Standardization (ISO) and the International Electrotechnical Commission (IEC).

--

## ISO/IEC 25010 (2011)

| Characteristic | Sub-characteristics |
| --- | --- |
| Functional suitability | completeness, correctness, appropriateness |
| **Performance efficiency** | time behaviour, resource utilization, capacity |
| Compatibility | co-existence, interoperability |
| **Usability** | recognizability, learnability, operability, error protection, aesthetics, accessibility |
| **Reliability** | maturity, availability, fault tolerance, recoverability |
| **Security** | confidentiality, integrity, non-repudiation, accountability, authenticity |
| **Maintainability** | modularity, reusability, analysability, modifiability, testability |
| Portability | adaptability, installability, replaceability |

--

## The five dimensions

| Catalog dimension | In ISO/IEC 25010:2011 |
| --- | --- |
| Performance | performance efficiency: time behaviour, resource utilization |
| Scalability | performance efficiency: capacity |
| Maintainability | maintainability, all five sub-characteristics |
| Usability | usability; quality in use |
| Security | security, all five sub-characteristics |

Resilience, in the performance part of the course, is reliability: availability, fault tolerance, recoverability.

--

## The 2023 revision

ISO/IEC 25010:2023 has nine characteristics. The changes:

- **usability** is renamed **interaction capability**
- **portability** is renamed **flexibility**, and gains **scalability** as a sub-characteristic
- **safety** is added as a characteristic

The lineage:

- McCall, Richards and Walters (1977): 11 quality factors, for the United States Air Force
- ISO/IEC 9126 (1991): 6 characteristics
- ISO/IEC 25010 (2011, revised 2023)

--

## What a quality model leaves out

"The system shall be modifiable" passes the checklist. It still lacks:

- a **measure**: modifiable how? Hours to add a payment provider?
- a **threshold**: how many hours is good enough?
- a **condition**: which change, made by whom?
- a **priority**: against response time, when the two conflict?

A quality model names what to ask about. The answers come from **scenarios** and **measurements**.

