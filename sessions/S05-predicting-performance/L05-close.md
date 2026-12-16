<!--
  CSS 555 · Winter 2027 · Lecture 5, closing: in-class activity, recap, this week.
  Session logistics only.
-->

### In-class activity and wrap

<small>(~43 min)</small>

--

## In-class activity 5

**Predict the sign-in request at twice the load.**

- teams of 3 or 4; the handout is <a href="ica05/ICA.html">In-Class Activity 5</a>
- a different request of the reference app, with its estimated demands
- find the bottleneck and the throughput bound
- predict the response time at today's load and at twice the load
- say which assumption you trust least
- one submission per team on Canvas by 11:59 PM tonight
- the activity predicts the sign-in request; Lab 1 applies the same method to the product page

--

## Recap

- **latency** is a distribution; state a percentile, under a stated load
- **utilization law**: $U = X \times S$
- **Little's Law**: $N = X \times R$, for any system in steady state
- **bottleneck bound**: $X \le 1 / D\_{\max}$
- one server, random arrivals: $R = S / (1 - U)$; waiting comes from variability
- fan-out makes rare slow calls common: $1 - 0.99^n$
- a prediction is a record: load, value, model, assumptions

--

## This week

- **Reading quiz 5**: due at the start of Lecture 6
- **Lab 1** is in Lecture 6: bring a laptop on which the reference app runs
- bring your prediction from today's activity
- **Two findings on your assigned team's E0**: due **Sun Jan 24, 11:59 PM**
