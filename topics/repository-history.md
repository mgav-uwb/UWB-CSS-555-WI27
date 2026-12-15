<!--
  TOPIC · The repository as measurement data.
  Teaches: what a commit records and what it does not; the history as a record of the changes that actually happened; cleaning (merges, renames, mass commits, files that no longer exist); threats to validity of history data.
  Needs:   maintainability from structure; measurement validity.
  Demos:   none
  Program: topics/code/history/history.py (part 1)
  Figures: hs-years (tools/gen-history-figures.py)
  Budget:  ~10 min, 5 slides.
-->

### The Repository as Measurement Data

> Git was written in April 2005 to manage the Linux kernel's source. Its first commit, made by Linus Torvalds, describes it as "the information manager from hell".

<small>git.git, commit e83c5163 ("Initial revision of 'git', the information manager from hell"), April 7, 2005</small>

--

## What a commit records

| Recorded | Use |
| --- | --- |
| which **files** changed, lines added and removed | change frequency, co-change |
| **when** | trends, activity |
| **who** | ownership, coordination |
| a **message** | intent: a fix, a feature, a cleanup |

Not recorded:

- **why** these files had to change together
- how long the change **took**
- what was tried and abandoned

--

## The store's history

<div><img src="../../topics/figures/history/hs-years.svg" style="height:250px" alt="Commits per year for TeaStore up to release 1.4.2: 520 in 2017, 545 in 2018, 71 in 2019, 158 in 2020, 113 in 2021 and 55 in 2022."></div>

- 1,462 commits by 24 authors over six years
- **459** of them change a Java source file that still exists
- the rest touch build files, configuration, documentation, tests, or code since deleted

--

## Cleaning the data

| Problem | Effect if ignored | Treatment |
| --- | --- | --- |
| **renames and moves** | a file's history stops at the move | follow renames |
| **mass commits** (license headers, reformatting) | every file appears coupled to every other | drop commits over a size limit |
| **merge commits** | changes counted twice | leave merges out |
| **deleted files** | noise from code that no longer exists | count only files alive now |
| generated and vendored code | large, churning, not designed | exclude by path |

For the store: without following renames, the analysis sees **167** commits; with it, **459**.

--

## Threats to validity

| Threat | Kind |
| --- | --- |
| commit size is a team habit: one team commits hourly, another squashes a week into one | construct |
| "fix" in a message is a label typed by a tired person | construct |
| activity follows the roadmap: a hot file may simply be where the features were | internal |
| the history describes **past** changes; next year's may differ | external |
| a rewritten or imported history is missing | internal |

- compare files **within one repository**, where the habits are shared
- state the period, the filters, and the number of commits used

