<!--
  CSS 555 · Winter 2027 · Lecture 9, closing: In-Class Activity 9, recap, this week.
  Session logistics only.
-->

### Activity and wrap

<small>(~45 min)</small>

--

## In-Class Activity 9

**Read a dependency structure.**

- teams of 3 or 4; the handout is <a href="ica09/ICA.html">In-Class Activity 9</a>
- a small design is given as a list of types and what each depends on
- build the matrix, find the cycle, compute the package metrics
- walk two changes through the design and count what they touch
- write one finding in the strong form
- submit on Canvas by 11:59 PM tonight, one per team

--

## Recap

- a maintainability scenario names **the change**
- **information hiding**: one decision likely to change, one module
- **coupling** and **cohesion** are statements about what changes together
- class metrics **rank** where to look; class size explains much of what they predict
- **instability** and **abstractness** place a package; distance from the main sequence is a cost, not a frequency
- the **matrix** shows layers and cycles; **propagation cost** is how far a change can reach
- imports miss **run-time** coupling between services
- a **smell** is a hypothesis; a **finding** names the change it makes costly

--

## This week

- **E1** (performance, scalability, resilience on your project system): due **Sun Feb 7, 11:59 PM**
- **Reading quiz 9**: due at the start of Lecture 10
- bring a laptop with your project system's repository cloned: **Lab 4** mines its history
