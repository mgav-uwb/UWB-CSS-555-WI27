<!--
  TOPIC · API and developer-experience usability.
  Teaches: developers as users of an API; what the three usability measures mean for an API; inspecting an API with heuristics adapted to it; a walkthrough of a first task against an API; measurable developer-experience indicators (time to first successful call, errors recovered without help); the API as the interface that cannot be changed.
  Needs:   usability as a quality attribute; heuristic evaluation; cognitive walkthrough.
  Demos:   none
  Program: none
  Figures: none
  Budget:  ~12 min, 5 slides.
-->

### When the user is a developer

> "APIs should be easy to use and hard to misuse."

<small>J. Bloch, "Bumper-Sticker API Design", InfoQ, 2008</small>

--

## The same three measures

| Measure | For a screen | For an API |
| --- | --- | --- |
| **Effectiveness** | task completed correctly | working code, with no latent misuse |
| **Efficiency** | time on task | time to a first successful call; lines written; documents read |
| **Satisfaction** | questionnaire | questionnaire; would they choose it again |

<small>B. A. Myers and J. Stylos, "Improving API Usability", *Communications of the ACM*, 2016</small>

- **latent misuse** is the distinctive failure: the code runs, and is wrong
- an API that makes the wrong call as easy to write as the right one will be misused

--

## Inspecting an API

A reservation service's client library:

```
client.book(roomId, 3, 5, true, false)
client.cancel(bookingId)            // returns false on failure
client.setTimeout(30)               // seconds? milliseconds?
```

| Finding | Heuristic |
| --- | --- |
| five positional arguments, two of them booleans | recognition rather than recall |
| failure reported by a return value the caller can ignore | error prevention |
| a duration without a unit | match with the real world |
| `book` and `cancel` report failure in different ways | consistency and standards |

--

## A walkthrough for an API

User: a developer who knows the language and has never seen this library. Task: "reserve room 12 for three nights from the 5th."

| Step | Question that fails | Story |
| --- | --- | --- |
| find the entry point | notice | the package exports 40 classes; none is named for booking |
| create a client | associate | three factory methods, with no statement of which to use |
| call `book` | associate | which number is the nights, and which the date? |
| check the result | see progress | the call returns a number; nothing says it is a booking identifier |

- the same four questions; the "interface" is the names, the types, the documentation and the error messages

--

## Measuring developer experience

| Indicator | How it is measured |
| --- | --- |
| time to first successful call | observed, from opening the documentation |
| task success without help | a task given to developers new to the API |
| errors recovered from the message alone | inject a typical mistake; observe |
| misuse rate | review the code the participants wrote |

Once clients depend on an API, **it cannot be changed** without breaking them.

Evaluate it **before** it is published: inspect it, walk a first task through it, test it with developers.

