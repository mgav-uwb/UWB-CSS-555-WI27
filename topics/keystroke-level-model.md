<!--
  TOPIC · Predictive models: the keystroke-level model, Fitts's law, Hick's law.
  Teaches: the model (operators K, P, B, H, M, R and their times); encoding a task; two checkout designs compared; sensitivity to the parameters; what the model assumes (practiced user, no errors, fixed method); Fitts's law and target size; Hick's law and choices.
  Needs:   usability as a quality attribute.
  Demos:   none
  Program: topics/code/usability/klm.py
  Figures: us-klm, us-fitts (tools/gen-usability-figures.py)
  Budget:  ~17 min, 7 slides.
-->

### Predictive models

> The keystroke-level model predicts the time an expert takes to perform a routine task without error, from a list of the keystroke-level actions the task requires.

<small>S. K. Card, T. P. Moran and A. Newell, "The Keystroke-Level Model for User Performance Time with Interactive Systems", *Communications of the ACM*, 1980</small>

--

## The operators

| Operator | Action | Time |
| --- | --- | --- |
| **K** | press a key | 0.28 s (average typist) |
| **P** | point with the mouse at a target | 1.10 s |
| **B** | press or release the mouse button | 0.10 s |
| **H** | move the hands between keyboard and mouse | 0.40 s |
| **M** | mentally prepare | 1.35 s |
| **R** | wait for the system | measured, or from a performance scenario |

<div class="thm"><span class="tag">Formula (keystroke-level model)</span>

$$T = n\_K t\_K + n\_P t\_P + n\_B t\_B + n\_H t\_H + n\_M t\_M + \sum R$$

</div>

--

## Encoding a task

"Click the first-name field and type a six-letter name":

| Step | Operators | Time |
| --- | --- | --- |
| decide, point at the field, click | M P B B | 1.35 + 1.10 + 0.20 |
| hands to the keyboard | H | 0.40 |
| type six letters | K × 6 | 1.68 |
| | | **4.73 s** |

Where the **M** goes:

- before a step the user has to **decide** on or **recall**
- not before steps that are part of one practiced unit (the letters of a known word)

--

## Two designs for checkout

<div><img src="../../topics/figures/usability/us-klm.svg" style="height:230px" alt="Predicted checkout time for two designs as stacked bars. Design A, fill in the form: 42.6 seconds, of which keying 20.4, thinking 9.4, pointing 7.7, and the rest homing, clicking and waiting. Design B, stored details: 12.6 seconds, of which thinking 6.8, pointing 3.3, and the rest clicking and waiting."></div>

| | Operators | Predicted |
| --- | --- | --- |
| **A**: the customer fills in address and card | 73 K, 7 P, 14 B, 4 H, 7 M, 3 R | **42.6 s** |
| **B**: details stored from an earlier order | 3 P, 6 B, 5 M, 3 R | **12.6 s** |

Design B saves 29.9 s per order, 70%.

--

## How far to trust the number

| Change | Design A |
| --- | --- |
| K = 0.12 s (good typist) | 30.9 s |
| K = 0.28 s (average) | 42.6 s |
| K = 0.50 s (slow) | 58.7 s |
| M = 0.60 s instead of 1.35 s | 37.3 s |

The model assumes:

- a **practiced** user who knows the method
- **no errors**, and no recovery from them
- one **fixed method**, nothing explored

Use it to **compare** designs for the same user. The absolute time is the weaker claim.

--

## Fitts's law: pointing

<div class="thm"><span class="tag">Law (Fitts, 1954; Shannon form)</span>

$$T = a + b \log\_2\left(\frac{D}{W} + 1\right)$$

$D$: distance to the target; $W$: its width; $a$, $b$: fitted to the device and user

</div>

<div><img src="../../topics/figures/usability/us-fitts.svg" style="height:220px" alt="Predicted pointing time against the index of difficulty, a straight line. A target 100 pixels away and 100 wide has 1 bit and takes 0.25 seconds. 400 away and 100 wide: 2.3 bits, 0.45 seconds. 400 away and 25 wide: 4.1 bits, 0.71 seconds. 800 away and 12 wide: 6.1 bits, 1.01 seconds."></div>

- a target twice as far costs the same as a target half as wide

--

## Hick's law: choosing

<div class="thm"><span class="tag">Law (Hick, 1952; Hyman, 1953)</span>

$$T = b \log\_2(n + 1)$$

the time to choose among $n$ equally likely, familiar alternatives

</div>

| Alternatives | 2 | 4 | 8 | 16 | 32 |
| --- | --- | --- | --- | --- | --- |
| Time ($b = 0.15$ s) | 0.24 s | 0.35 s | 0.48 s | 0.61 s | 0.76 s |

- choice time grows with the **logarithm** of the number of options
- one menu of 32 items: 0.76 s; two levels of 6 and 6: 0.84 s, plus a second pointing action
- it describes choosing among **known** options; a user reading an unfamiliar list scans it linearly

