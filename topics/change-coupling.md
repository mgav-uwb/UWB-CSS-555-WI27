<!--
  TOPIC · Change coupling.
  Teaches: change coupling between files and its degree; module-level co-change; expected against unexpected coupling, by comparison with structure; TeaStore's cross-service startup classes as coupling without any import; the partners of the top hotspot.
  Needs:   hotspots; coupling by change; dependency structure.
  Demos:   none
  Program: topics/code/history/history.py (part 4)
  Figures: none
  Budget:  ~13 min, 6 slides.
-->

### Change Coupling

> Gall, Hajek and Jazayeri examined twenty releases of a telecommunications switching system and found modules that changed together release after release with no dependency between them in the code. They called it logical coupling.

<small>H. Gall, K. Hajek and M. Jazayeri, "Detection of Logical Coupling Based on Product Release History", International Conference on Software Maintenance, 1998</small>

--

## Measuring it

<div class="def"><span class="tag">Definition (change coupling)</span>

Two files are change-coupled when they are changed **in the same commits** more often than chance would give.

$$\text{degree}(A, B) = \frac{\text{commits changing both}}{\text{commits changing the less-changed of the two}}$$

</div>

- require a **minimum** number of shared commits (here 5), or two files changed once together score 100%
- leave out **mass commits** (here, over 30 files)
- compute it for files, and again for **modules**

--

## Expected and unexpected

| | Structure says coupled | Structure says independent |
| --- | --- | --- |
| **History says coupled** | expected: a class and its helper | **unexpected: the finding** |
| **History says independent** | a dependency on something stable: fine | expected |

- change coupling **inside** a module is cohesion: good
- change coupling **across** modules is the cost the decomposition was meant to avoid
- change coupling **with no dependency in the code** is a hidden decision shared by both

The store: 146 file pairs with 5 or more shared commits inside one module, **16 across modules**.

--

## Coupling across the store's services

| Files (in different services) | Changed together | Degree |
| --- | --- | --- |
| AuthStartup + WebuiStartup | 10 times | 67% |
| AuthStartup + RecommenderStartup | 10 times | 67% |
| InitialDataGenerationDaemon + WebuiStartup | 7 times | 58% |
| RegistryStartup + WebuiStartup | 5 times | 71% |

- no service imports another: the dependency matrix showed them **independent**
- each service has its own start-up class, and they are **edited together**
- the same start-up logic exists in several copies: one decision, written five times

--

## Between modules

| Modules | Commits together | Share of the smaller one's commits |
| --- | --- | --- |
| auth + webui | 13 | 59% |
| auth + persistence | 11 | 50% |
| entities + webui | 5 | 45% |
| entities + image | 5 | 45% |

- **16%** of commits touch more than one module
- more than half of the commits to `auth` also change `webui`: can `auth` be changed, tested and released alone?
- a change to `entities` reaches the services nearly half the time, as its 56 dependents predicted

--

## The partners of a hotspot

What changes with SetupController (61 commits of at most 30 files)?

| File | Module | Together | Share of its commits |
| --- | --- | --- | --- |
| ImageProvider | image | 12 | 20% |
| ImageProviderEndpoint | image | 11 | 18% |
| ImageProviderStartup | image | 7 | 11% |
| CreatorRunner | image | 7 | 11% |
| StatusServlet | **webui** | 6 | 10% |

- most of its changes are **alone**: the class is changed for its own many reasons
- one partner is in **another service**: the status page knows about image set-up

