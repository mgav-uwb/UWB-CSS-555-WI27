<!--
  TOPIC · Architecture rules as tests.
  Teaches: structural rules written as executable tests (the ArchUnit style); the kinds of rule (layering, cycles, naming and placement, size limits); five rules run on the reference store (3 fail on first run: 4 cycles, 1 domain-to-repository use, 2 classes over 300 lines); the ratchet: freeze existing violations, fail only on a rise, lower the baseline when one is fixed; what rules cannot express.
  Needs:   reflexion models; structural metrics.
  Demos:   none
  Program: topics/code/continuous/fitness.py (part 2)
  Figures: none
  Budget:  ~9 min, 5 slides.
-->

### Architecture rules as tests

> ArchUnit checks the architecture of Java code from ordinary unit tests: dependencies between packages and classes, layers, and cycles.

<small>ArchUnit user guide, archunit.org</small>

--

## A rule is a test

In words:

- "no class in a service's `rest` package is used from outside that package"
- "packages take part in no dependency cycle"
- "`persistence.domain` does not depend on `persistence.repository`"

As a test, in the style of ArchUnit:

```java
@ArchTest                                           // run with the unit tests
static final ArchRule domain_ignores_repository =
    noClasses().that().resideInAPackage("..persistence.domain..")    // no class of the domain
        .should().dependOnClassesThat()                              // may depend on a class
        .resideInAPackage("..persistence.repository..");             // of the repository
```

- it runs with the unit tests; a violation fails the build and names the classes

--

## Kinds of rule

| Kind | Example |
| --- | --- |
| **dependency direction** | the domain does not depend on the web layer |
| **layering** | each layer uses only the layer below |
| **cycles** | no cycle among packages, or among modules |
| **isolation** | service modules share no code except through the common library |
| **naming and placement** | classes named `*Repository` live in a `repository` package |
| **size and complexity limits** | no class over 300 lines; no method over 15 decision points |

Each rule should trace to a quality: cycles and direction to **modifiability**, isolation to **independent deployment**, size limits to **the cost of understanding**.

--

## Five rules on the reference store

| Rule | Violations | First run |
| --- | --- | --- |
| no cycles among packages | 4 | **fail** |
| service modules do not depend on each other | 0 | pass |
| nothing depends on a service's `rest` package | 0 | pass |
| `persistence.domain` does not use `persistence.repository` | 1 | **fail** |
| no class longer than 300 lines | 2 | **fail** |

- three of five fail on the day they are introduced
- a build that is red from the first day is ignored or switched off
- nobody will stop feature work to remove four cycles this week

--

## The ratchet

<div class="def"><span class="tag">Definition (ratchet)</span>

Record the current violations as a **baseline**. The check fails only when a rule's violations **rise above** its baseline. When a violation is fixed, the baseline is lowered and cannot rise again.

</div>

| Change | Result |
| --- | --- |
| a WebUI servlet imports a Persistence domain class | **fail**: service independence 1, baseline 0 |
| `persistence.domain` stops using `persistence.repository` | pass: cycles 3 (baseline 4 → 3); domain rule 0 (baseline 1 → 0) |

- existing debt is tolerated and visible; **new** debt is refused
- the baseline file's history is a measure of the debt over time

What rules cannot express: whether the boxes are the right boxes.

