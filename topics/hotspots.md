<!--
  TOPIC · Change frequency and hotspots.
  Teaches: change frequency per file and its skew; the hotspot as size times change frequency; reading a hotspot chart; large-but-quiet and small-but-busy files; checking last lecture's structural hypothesis; what a hotspot does not prove.
  Needs:   the repository as data; class metrics.
  Demos:   none
  Program: topics/code/history/history.py (parts 2, 3, 7)
  Figures: hs-share, hs-hotspots (tools/gen-history-figures.py)
  Budget:  ~13 min, 7 slides.
-->

### Change Frequency and Hotspots

> Tornhill borrows the hotspot from geographic profiling of crime: offences cluster in a few places, and so do changes to code.

<small>A. Tornhill, *Your Code as a Crime Scene*, 2nd ed., Pragmatic Bookshelf, 2024</small>

--

## Changes are unevenly spread

<div><img src="../../topics/figures/history/hs-share.svg" style="height:330px" alt="A cumulative curve for TeaStore: share of all file changes against share of files, most changed first. The curve rises steeply: half of all changes fall on 23 percent of the files. A dashed diagonal shows the curve if every file changed equally."></div>

- commits per file: median **7**, 90th percentile **23**, most **68**
- half of all changes fall on **37 of 160 files**

--

## Hotspots

<div class="def"><span class="tag">Definition (hotspot)</span>

A file that is both **large or complex** and **changed often**.

$$\text{score} = \text{commits} \times \text{lines of code}$$

</div>

- size alone: costly to change, **if** it changes
- frequency alone: changes often, perhaps cheaply
- the product ranks where effort is **actually being spent** on hard code

The score is for **ranking** within one system. Its units mean nothing.

--

## The store's hotspots

<div><img src="../../topics/figures/history/hs-hotspots.svg" style="height:330px" alt="A scatter of TeaStore's 160 files: lines of code against commits. Most files are small and changed fewer than 20 times. SetupController stands alone at 548 lines and 68 commits. TrackingFilter has 116 lines and 43 commits. DataGenerator has 304 lines and 24 commits. PersistenceOrder has 166 lines and 5 commits."></div>

| File | Commits | Lines | Fix commits |
| --- | --- | --- | --- |
| SetupController (image) | 68 | 548 | 9 |
| DataGenerator (persistence) | 24 | 304 | 3 |
| TrackingFilter (registryclient) | 43 | 116 | 3 |
| PersistenceOrder (persistence) | 5 | 166 | 0 |

--

## One file, most of a module

| Module | Files | Mean lines | Largest | Share of the module's commits touching its largest file |
| --- | --- | --- | --- | --- |
| image | 38 | 59 | 548 | SetupController: **60%** |
| persistence | 26 | 80 | 304 | DataGenerator: 45% |
| registryclient | 25 | 66 | 202 | RegistryClient: 16% |
| webui | 18 | 59 | 175 | AbstractUIServlet: 28% |

- by its **mean**, `image` is a module of small classes
- by its history, six of every ten changes to `image` edit one 548-line class

--

## What a hotspot does and does not show

It shows:

- where changes **concentrate** on code that is hard to change
- where an improvement would be **used** most often

It does not show:

- **why**: a file may be hot because it is badly structured, or because it is where the product is being built
- that the changes were **difficult**: read some of the commits
- what will be hot **next year**

Follow-up for the top hotspot: what do its commits have in common, and what changes **with** it?

--

## Quick check: three files

| File | Lines | Commits in the last year |
| --- | --: | --: |
| X | 4,000 | 3 |
| Y | 600 | 70 |
| Z | 2,500 | 40 |

Rank them as hotspots. Which do you read first, and what do X and Y each tell you?

<details class="answer"><summary>Answer:</summary>

Commits × lines: **Z 100,000**, Y 42,000, X 12,000.

- **Z first**: large and changed often
- **Y**: small, and changed more than once a week. Ask why: configuration kept in code, or a file many features must touch
- **X**: the largest file and nearly untouched. Its complexity costs nothing while nobody changes it

</details>

