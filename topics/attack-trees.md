<!--
  TOPIC · Attack trees.
  Teaches: a tree rooted at the attacker's goal with OR and AND nodes; leaf costs and the cheapest attack (OR: minimum; AND: sum); the bike-share tree ($20 before, $40 after three mitigations); mitigations move the cheapest attack; what the numbers mean and do not; other annotations (skill, detection); trees against STRIDE.
  Needs:   STRIDE.
  Demos:   none
  Program: topics/code/security/threats.py (parts 4, 5)
  Figures: se-tree (tools/gen-security-figures.py)
  Budget:  ~11 min, 5 slides.
-->

### Attack trees

> "Attack trees provide a formal, methodical way of describing the security of systems, based on varying attacks."

<small>B. Schneier, "Attack Trees", *Dr. Dobb's Journal*, December 1999</small>

--

## Goal, OR, AND

<div class="def"><span class="tag">Definition (attack tree)</span>

- the **root** is the attacker's goal
- an **OR** node is achieved by **any one** of its children
- an **AND** node needs **all** of its children
- a **leaf** is a single action, annotated: cost, skill, chance of detection

</div>

The cheapest attack:

$$\text{cost}(\text{OR}) = \min\_{\text{children}}, \qquad \text{cost}(\text{AND}) = \sum\_{\text{children}}$$

--

## Ride without paying

<div><img src="../../topics/figures/security/se-tree.svg" style="height:380px" alt="An attack tree with the root goal ride without paying. Six branches: use another rider's account, by trying leaked passwords for 20 dollars or phishing for 50; replay an unlock command, by recording the radio message for 100 and sending it again for 5; forge an unlock command, by working out the format for 200 and extracting the shared key for 500; abuse the operator's override, by bribery for 300 or a stolen session for 400; sign up with a stolen card for 30; cut the lock for 40. The cheapest attack costs 20 dollars before mitigations and 40 after. After mitigations the account branch costs 600, the replay is impossible, and the stolen card costs 400."></div>

--

## Mitigations move the cheapest attack

| After adding | Cheapest attack | Cost |
| --- | --- | --- |
| nothing | try passwords leaked from other sites | $20 |
| rate limiting and a second sign-in factor | sign up with a stolen card number | $30 |
| a counter in every unlock command | sign up with a stolen card number | $30 |
| card verification at sign-up | cut the lock | $40 |

- the first control moved the attacker **ten dollars**
- the second did **nothing** to the cheapest attack: it closed a path that was not the cheapest
- three controls later, the cheapest attack is a pair of bolt cutters

--

## Reading the numbers

- leaf costs are **estimates**; the tree is as good as its cheapest wrong leaf
- cost is one annotation; others change the ranking:

| Attack | Cost | Scales? | Detected? |
| --- | --- | --- | --- |
| leaked passwords | $20 | to every account, from anywhere | only if someone looks |
| cut the lock | $40 | one bike, in person | visibly |

- use the tree to **compare** designs and to find the path a mitigation leaves open
- STRIDE (the six threat categories, asked of each element) asks "what can go wrong at this element?"; a tree asks "how would someone get this?"; a threat on neither list is still possible

