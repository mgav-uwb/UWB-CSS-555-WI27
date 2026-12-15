<!--
  TOPIC · Security as a quality attribute.
  Teaches: confidentiality, integrity, availability; asset, threat, vulnerability, risk; an adversary chooses, a fault does not; a security scenario with a measurable response; the four questions of threat modeling; predict (model the threats) against measure (verify and scan).
  Needs:   quality-attribute scenarios.
  Demos:   none
  Program: none
  Figures: none
  Budget:  ~9 min, 4 slides.
-->

### Security as a quality attribute

> The four questions of threat modeling: What are we working on? What can go wrong? What are we going to do about it? Did we do a good job?

<small>A. Shostack, *Threat Modeling: Designing for Security*, Wiley, 2014</small>

--

## Three properties, four words

| Property | A violation |
| --- | --- |
| **Confidentiality** | someone reads what they should not |
| **Integrity** | someone changes what they should not |
| **Availability** | someone prevents legitimate use |

| Word | Meaning |
| --- | --- |
| **asset** | what is worth protecting: data, money, a capability |
| **threat** | something that could go wrong, with someone who would cause it |
| **vulnerability** | a weakness that lets a threat succeed |
| **risk** | likelihood of the threat succeeding, combined with its impact |

--

## An adversary chooses

| | Reliability | Security |
| --- | --- | --- |
| Cause | faults, at random | an adversary, on purpose |
| Where it strikes | anywhere, in proportion to exposure | the **weakest** point |
| Rare input | rarely matters | is the one sent, repeatedly |
| Average-case measures | informative | misleading |
| After a fix | the fault is gone | the adversary moves to the next weakness |

- availability arithmetic multiplies independent probabilities; an attacker makes failures **correlated**
- security of a design is set by its cheapest attack, not by its average strength

--

## A security scenario

| Part | Example |
| --- | --- |
| Source | a person outside the organization, with a list of passwords leaked from another site |
| Stimulus | tries them against rider accounts |
| Artifact | the sign-in service of a bike-share system |
| Environment | normal operation |
| Response | attempts are slowed and blocked; affected riders are told; the event is logged |
| Response measure | fewer than 1 in 10,000 targeted accounts entered; detected within 10 minutes |

- **predict**: is there a control in the design for each part of the response?
- **measure**: does the running system do it?

