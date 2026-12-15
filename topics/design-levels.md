<!--
  TOPIC · What is being evaluated: design at three levels.
  Teaches: a design as a set of decisions; the three levels (architecture, module and interface, code structure) with one decision at each in the reference app; "good" as good for a stated need; what the course leaves to testing.
  Needs:   nothing.
  Demos:   none
  Program: none
  Figures: ev-teastore (tools/gen-evidence-figures.py)
  Budget:  ~12 min, 7 slides.
-->

### What is being evaluated

> “I will contend that conceptual integrity is the most important consideration in system design.”

<small>F. P. Brooks, Jr., *The Mythical Man-Month*, Addison-Wesley, 1975, chapter 4</small>

--

## A design is a set of decisions

- a **design decision** picks one option where several would work
- the code that results is the **implementation** of those decisions
- evaluating a design means judging the decisions, using whatever they produced as evidence:
  - the documents that record them
  - the code and its structure
  - the running system
  - the history of changes and defects

--

## The reference app: TeaStore

<div><img src="../../topics/figures/evidence/ev-teastore.svg" style="height:355px" alt="TeaStore. A browser calls WebUI over HTTP. WebUI calls Auth, Image Provider, Recommender and Persistence over REST. Auth, Image Provider and Recommender call Persistence. Persistence reads and writes MariaDB over SQL. Every service registers with the Registry and looks up the others there."></div>

A web store for tea, built as a benchmark: five services, a registry, one database.

<small>J. von Kistowski et al., "TeaStore: A Micro-Service Reference Application for Benchmarking, Modeling and Resource Management Research", MASCOTS 2018</small>

--

## Three levels of design

| Level | A decision in TeaStore | Who meets its consequences |
| --- | --- | --- |
| **Architecture** | five services that call each other over HTTP | operators, every team |
| **Module and interface** | all data access goes through Persistence's REST interface | developers of the calling services |
| **Code structure** | how the Recommender's classes depend on each other | developers inside that service |

A decision at one level limits the choices below it.

--

## Good for what?

One decision, two verdicts:

| The need | Five services over HTTP is |
| --- | --- |
| scale image serving without scaling login | **good**: each service is deployed and scaled alone |
| show a product page in under 100 ms | **costly**: one page needs several network calls |

- a design has no quality on its own
- it has a quality **against a stated need**
- an evaluation that names no need cannot be checked

--

## Your turn: name the level

A team reports three problems. At which level was each decided?

1. Every change to the price format requires editing four services.
2. The checkout function is 400 lines long.
3. One slow image request delays the whole product page.

<details class="answer"><summary>Answer:</summary>

1. **Module and interface**: the price format leaked through the interfaces instead of being hidden behind one.
2. **Code structure**: one function inside one module.
3. **Architecture**: the page waits on a synchronous call to another service.

</details>

--

## Outside the scope

- **Correctness**: whether the code does what was specified. Finding bugs is testing.
- **Process**: how the team planned, estimated and met.

Defects still appear in this course, as **data about the design**:

- where bug fixes cluster says something about the modules they touch
- which failures spread says something about the architecture

