<!--
  TOPIC · Data-flow diagrams and trust boundaries.
  Teaches: the four element types (external entity, process, data store, data flow) and the trust boundary; drawing one for a system (the bike-share service: 4 + 4 + 3 elements, 11 flows, 5 zones); which flows cross a boundary (5 of 11); the level of detail that is useful; the diagram as the answer to "what are we working on".
  Needs:   security as a quality attribute.
  Demos:   none
  Program: topics/code/security/threats.py (part 1)
  Figures: se-dfd (tools/gen-security-figures.py)
  Budget:  ~10 min, 4 slides.
-->

### What are we working on?

> "All models are wrong, but some are useful."

<small>G. E. P. Box, "Robustness in the Strategy of Scientific Model Building", in *Robustness in Statistics*, Academic Press, 1979</small>

--

## Five symbols

| Element | Drawn as | Is |
| --- | --- | --- |
| **external entity** | rectangle | a person or system outside our control |
| **process** | rounded shape | code we run that transforms or routes data |
| **data store** | two parallel lines | data at rest: a database, a file, a queue, a log |
| **data flow** | arrow | data moving between two of the above |
| **trust boundary** | dashed line | where the level of trust changes |

- a trust boundary is where one side should **not believe** what the other side says without checking
- typical boundaries: the internet, a device in the user's hands, another organization, a network segment, a change of privilege

--

## The bike-share service

<div><img src="../../topics/figures/security/se-dfd.svg" style="height:400px" alt="A data-flow diagram. Outside a dashed trust boundary labelled the service network: the Rider's phone app on the internet, the Operator on the staff network, the Bike lock among the devices, and the Payment provider, a third party. Inside: four processes, the API gateway, Ride service, Billing service and Admin console, and three data stores, the Accounts store, Rides store and Audit log. Eleven flows, F1 to F11. Five cross the boundary and are drawn in red: F1 rider to gateway, F4 ride service to lock, F5 lock to ride service, F8 billing to payment provider, F9 operator to admin console."></div>

--

## Reading the diagram

Flows that cross a trust boundary, 5 of 11:

| Flow | From, to | Carries |
| --- | --- | --- |
| F1 | rider's phone to gateway | sign-in; unlock and end-ride requests |
| F4 | ride service to bike lock | the unlock command |
| F5 | bike lock to ride service | lock status and position |
| F8 | billing to payment provider | the charge |
| F9 | operator to admin console | sign-in; overrides and refunds |

- **start at the boundaries**: that is where an adversary can reach the system
- the right level of detail: every boundary crossing visible; anything finer is noise
- a diagram that the team disagrees about has found its first problem

