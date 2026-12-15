<!--
  TOPIC · Attack-surface measurement.
  Teaches: the attack surface as the resources an attacker can use (entry and exit points, channels, untrusted data); weighting by damage potential over effort; the measure as a triple, compared between versions of one system; a worked comparison (29.0 / 8.0 / 9.5 against 20.2 / 3.8 / 5.8); simple counts that work in practice; limits.
  Needs:   data-flow diagrams.
  Demos:   none
  Program: topics/code/security/surface.py (part 1)
  Figures: sv-surface (tools/gen-security-figures.py)
  Budget:  ~11 min, 5 slides.
-->

### The attack surface

> Manadhata and Wing define a system's attack surface in terms of the resources an attacker can use against it, its methods, channels and data, and measure it so that two versions of a system can be compared.

<small>P. K. Manadhata and J. M. Wing, "An Attack Surface Metric", *IEEE Transactions on Software Engineering*, 2011</small>

--

## Three kinds of resource

| Resource | Is | In the bike-share service |
| --- | --- | --- |
| **entry and exit points** | methods through which data enters or leaves | every endpoint of the gateway and the admin console; the lock's status report |
| **channels** | the means of connecting | open ports; the radio link to the locks |
| **untrusted data** | persistent data an attacker can write and the system reads | profile fields; an uploaded import file |

- a resource is on the surface if someone **outside** can reach it
- the data-flow diagram's boundary crossings are where to look

--

## Not every resource counts the same

<div class="def"><span class="tag">Definition (contribution of a resource)</span>

$$\text{contribution} = \frac{\text{damage potential}}{\text{effort}}$$

- **damage potential** rises with the privilege of the code behind the resource
- **effort** rises with the access rights an attacker needs to reach it

</div>

| Entry point | Privilege (damage) | Access needed (effort) | Contribution |
| --- | --- | --- | --- |
| `GET /debug/config` | admin: 5 | anonymous: 1 | 5.0 |
| `POST /signin` | service: 3 | anonymous: 1 | 3.0 |
| `POST /admin/refund` | admin: 5 | operator: 4 | 1.25 |

--

## Two versions compared

<div><img src="../../topics/figures/security/sv-surface.svg" style="height:250px" alt="Attack surface of two versions in three parts. Entry points: 11 with a value of 29.0 in version 1, 10 with 20.2 in version 2. Channels: 5 with 8.0, then 4 with 3.8. Untrusted data: 3 with 9.5, then 3 with 5.8."></div>

Version 2: the debug endpoint and its port removed; the import requires an operator; the admin console and database reachable from inside only.

- entry points fell from 11 to 10, and their **value** from 29.0 to 20.2
- entry points open to anyone: 6, then 4

--

## Using it

A count that needs no weights, and can be taken from a running system:

| Count | How |
| --- | --- |
| ports published to the outside | the deployment's configuration |
| endpoints that answer without sign-in | request each in a fresh session |
| of those, the ones that change state | POST, PUT or DELETE accepted |
| admin functions reachable from outside | the same, for admin paths |

- compare **versions of one system** only
- fewer places to defend, not better defended
- a surface that grows without a decision is a finding

