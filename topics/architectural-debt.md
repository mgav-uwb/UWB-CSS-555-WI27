<!--
  TOPIC · Architectural debt.
  Teaches: the debt metaphor made operational: principal, interest, and the rate at which interest is paid; structure and history combined on one chart; three TeaStore cases (a risk, a non-risk, a hotspot); prioritizing debt; reporting a debt item.
  Needs:   package metrics; hotspots; change coupling; defect clustering.
  Demos:   none
  Program: topics/code/history/history.py (part 6); topics/code/structure/structure.py (part 3)
  Figures: hs-debt, hs-quadrant (tools/gen-history-figures.py)
  Budget:  ~14 min, 6 slides.
-->

### Architectural Debt

> "Shipping first time code is like going into debt. A little debt speeds development so long as it is paid back promptly with a rewrite."

<small>W. Cunningham, "The WyCash Portfolio Management System", OOPSLA Experience Report, 1992</small>

--

## The metaphor, made countable

<div><img src="../../topics/figures/history/hs-debt.svg" style="height:230px" alt="Three boxes. Principal: the cost of fixing the structure, once; from structure. Interest: the extra cost of each change until fixed; from structure and history. Change rate: how often the interest is paid; from history. Rule: pay down a debt when interest times change rate, over the planning horizon, exceeds the principal."></div>

<div class="def"><span class="tag">Definition (architectural debt)</span>

A structure that makes changes cost more than they would under a known alternative. The extra cost is paid **each time** a change passes through it.

</div>

--

## Structure against history

<div><img src="../../topics/figures/history/hs-quadrant.svg" style="height:350px" alt="TeaStore's packages plotted by the number of classes that depend on each (horizontal) against commits per file (vertical). The entities package has 56 dependents and 5.9 commits per file, in the region marked many dependents, rarely changes: harmless. The registryclient packages have 18 to 30 dependents and 7.8 to 17.0 commits per file, in or at the edge of the region marked many dependents, changes often: costly."></div>

--

## Three cases

| Package | Structure | History | Verdict |
| --- | --- | --- | --- |
| `entities` | 56 dependents, concrete, $D = 1.00$ | 5.9 commits per file (median 8.0); last changed 2018 | **non-risk**: record it |
| `registryclient` and its sub-packages | 18 to 30 dependents each, concrete | 7.8 to 17.0 commits per file; 29 fix commits in the module; changed to 2021 | **debt**: every service is exposed to its changes |
| `image.setup` (SetupController) | few dependents | 16.2 commits per file; 11 fix commits; 60% of the module's commits | **debt**, local to one service |

--

## Which debt to pay first

Rank by interest paid per unit of principal:

| Item | Principal (to fix) | Interest (per change) | Rate |
| --- | --- | --- | --- |
| split SetupController by concern | days; one service | each image change edits a 548-line class | highest |
| stabilize the registry client's interface | weeks; all services rebuild | each change risks every service | high |
| break the `persistence` package cycle | hours: move five classes | small | moderate |
| make `entities` abstract | weeks | none observed | near zero |

- cheap fixes with steady interest come **first**
- an expensive fix needs evidence that the interest will continue

--

## Reporting a debt item

| Field | Content |
| --- | --- |
| **Where** | the files or packages |
| **Structure** | the smell and its numbers |
| **History** | commits, fix commits, what it changes with; the period covered |
| **Scenario** | the change it makes costly |
| **Interest** | the observed extra cost: files touched per change, fixes |
| **Principal** | what the fix involves, as an estimate |
| **Threats** | what the data cannot show |

Xiao and colleagues' debts are **groups** of connected files; report the group, since fixing one file of it pays nothing.

