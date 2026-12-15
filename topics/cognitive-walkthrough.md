<!--
  TOPIC · Cognitive walkthrough.
  Teaches: the method (a task, a user description, the correct action sequence, four questions per step); a worked walkthrough of a first-time checkout on the reference app; success and failure stories; how it differs from heuristic evaluation (task-bound, about learnability).
  Needs:   usability as a quality attribute; heuristic evaluation.
  Demos:   none
  Program: none
  Figures: none
  Budget:  ~12 min, 5 slides.
-->

### Cognitive walkthrough

> The cognitive walkthrough evaluates ease of learning by exploration: evaluators step through a task as a first-time user would, asking at each step whether that user would know what to do.

<small>C. Wharton, J. Rieman, C. Lewis and P. Polson, "The Cognitive Walkthrough Method: A Practitioner's Guide", in J. Nielsen and R. Mack (eds.), *Usability Inspection Methods*, Wiley, 1994</small>

--

## The inputs

- **who** the users are, and what they already know
- **one task**, stated as a goal
- the **correct sequence of actions** for that task
- the interface: a prototype, a paper sketch, or the running system

Example:

- user: a first-time customer who has used other web stores
- task: "order the two items already in your cart, delivered to your home"
- actions: open the cart; proceed to checkout; sign in; fill in address and card; confirm

--

## Four questions per step

<div class="def"><span class="tag">Method (cognitive walkthrough)</span>

At every step of the correct sequence, ask:

1. will the user **try to achieve** the right effect?
2. will the user **notice** that the correct action is available?
3. will the user **associate** the correct action with the effect they want?
4. after the action, will the user **see progress** toward the goal?

</div>

A "no" is a **failure story**: write down why. A "yes" needs a reason too.

--

## The checkout, walked through

| Step | Outcome | Story |
| --- | --- | --- |
| open the cart | fails 2 | the cart is an unlabeled icon; the same icon style is used for the profile |
| proceed to checkout | passes | a button labeled "Proceed to Checkout" under the items |
| sign in | fails 1 | the user wanted to pay, and is shown a sign-in page with no explanation and no way to register |
| fill in address and card | fails 3 | the fields are already filled in; the user does not connect "replace this sample data" with ordering |
| confirm | fails 4 | the user lands on the home page; a line of text says the order is confirmed, and nothing shows what was ordered |

Four of five steps have a failure story.

--

## Walkthrough and heuristic evaluation

| | Heuristic evaluation | Cognitive walkthrough |
| --- | --- | --- |
| Unit | the whole interface | one task, one kind of user |
| Asks | does this element break a principle? | would a newcomer know what to do here? |
| Finds | many problems, of all kinds | problems of learnability along the path |
| Misses | problems that arise only in a sequence | everything off the chosen path |
| Cost | hours per evaluator | grows with tasks × steps |

Both are predictions. Use the walkthrough on the few tasks a first-time user **must** get through.

