<!--
  TOPIC · Security design principles.
  Teaches: Saltzer and Schroeder's eight principles; each as a question to ask of a design; a design inspected against them (the bike-share service: five findings); principles as heuristics, with the same limits as usability heuristics.
  Needs:   security as a quality attribute.
  Demos:   none
  Program: none
  Figures: none
  Budget:  ~12 min, 5 slides.
-->

### Design principles

> Saltzer and Schroeder set out eight design principles for protection mechanisms in 1975, drawing on Multics and other systems of the time. All eight are still taught.

<small>J. H. Saltzer and M. D. Schroeder, "The Protection of Information in Computer Systems", *Proceedings of the IEEE*, 1975</small>

--

## The eight principles (1 to 4)

| Principle | Ask of the design |
| --- | --- |
| **Economy of mechanism** | is the protection small and simple enough to be examined? |
| **Fail-safe defaults** | when nothing is said, or something breaks, is access **denied**? |
| **Complete mediation** | is **every** access checked, on every path? |
| **Open design** | does the protection depend on the design staying secret? |

- complete mediation is the one most often broken by performance work: a cache or a second entry point that skips the check
- open design: the secret is a **key**, which can be changed; a design cannot

--

## The eight principles (5 to 8)

| Principle | Ask of the design |
| --- | --- |
| **Separation of privilege** | does a sensitive action need two independent conditions? |
| **Least privilege** | does each component have only the access its job needs? |
| **Least common mechanism** | what is shared between users of different trust, and could carry information or failure between them? |
| **Psychological acceptability** | will people use the protection correctly, routinely? |

- least privilege limits the **damage** of a compromise that the other principles failed to prevent
- psychological acceptability is the usability of the security mechanism: a control people work around protects nothing

--

## The bike-share design, inspected

| Finding | Principle |
| --- | --- |
| every lock holds the **same** secret key | least common mechanism |
| the ride service's database account can read and write **all** tables, including accounts | least privilege |
| an operator can issue a refund of any amount **alone** | separation of privilege |
| if the accounts store cannot be reached, the gateway **accepts** the cached token indefinitely | fail-safe defaults |
| the admin console reaches the ride service by a path that **skips** the gateway's checks | complete mediation |

Each finding names a place in the design and the principle it breaks.

--

## What principles can and cannot do

- they are **heuristics**: prompts for looking, with findings that depend on the inspector
- several inspectors, working alone and then merging, find more than one
- they do not say **which** finding matters: that needs a threat and its impact
- they do not find threats that are not violations of a principle: a flood of requests, a stolen phone

The next two topics supply what is missing: a **systematic** enumeration of what can go wrong, element by element.

