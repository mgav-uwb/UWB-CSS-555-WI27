<!--
  TOPIC · Generating load with k6.
  Teaches: what a load generator does; the anatomy of a k6 script (options, executor, the request function, checks); open load with the constant-arrival-rate executor; thresholds as the scenario's response measure in executable form; reading a run's output, including dropped iterations; the generator as part of the experiment.
  Needs:   the method of a load test.
  Demos:   none
  Program: labs/lab1/product-page.js, labs/lab1/run-test.py
  Budget:  ~10 min, 5 slides.
-->

### Generating load

> k6 is an open-source load generator: the test is a JavaScript program, run by an engine written in Go. Its "constant-arrival-rate" executor produces open load.

<small>Grafana Labs, k6 documentation, "Executors: Constant arrival rate"</small>

--

## A load script

```js
export const options = {
  scenarios: { product_page: {
    executor: 'constant-arrival-rate',                // open load
    rate: 20, timeUnit: '1s', duration: '60s',        // 20 pages per second for a minute
    preAllocatedVUs: 50, maxVUs: 1000,                // workers for requests in flight
  } },
};

function statusIs200(response) {                      // what counts as a correct answer
  return response.status === 200;
}
export default function () {                          // runs once per arrival
  const id = 7 + Math.floor(Math.random() * 500);     // a product chosen at random
  const res = http.get(`${BASE}/product?id=${id}`);   // one product page
  check(res, { 'status is 200': statusIs200 });       // anything else counts as failed
}
```

--

## The arrival model, in the script

| Executor | Load | Use when |
| --- | --- | --- |
| `constant-vus` | closed: a fixed number of users | the scenario names a fixed population |
| `constant-arrival-rate` | open: a fixed rate | the scenario names a rate, or the public internet |
| `ramping-arrival-rate` | open, with a rate that changes | finding where the curve bends |

- an open executor needs a worker for every request in flight
- if the system is slow and the workers run out, k6 **drops** requests and counts them as `dropped_iterations`
- a run with dropped iterations did not deliver the load it claims: report the number

--

## The scenario as a threshold

The response measure of a scenario, written so that the tool decides pass or fail:

```js
export const options = {
  thresholds: {
    http_req_duration: ['p(99) < 50'],   // 99% of pages within 50 ms
    http_req_failed:   ['rate < 0.001'], // fewer than 0.1% errors
  },
};
```

- the run exits with an error when a threshold is missed, so it can gate a build
- the scenario's stimulus and environment are the rest of the script and the test setup
- a threshold on a percentile needs enough requests: the 99th percentile of 100 requests is one request

--

## The generator is part of the experiment

- it uses a processor too: on one laptop it competes with the system under test
- it measures time at **its** end: network, and its own delays, are included
- its random choices are part of the workload: which products, in what order
- its limits become the experiment's limits: too few workers, and the load is not what was asked for

Report it with the environment: tool, version, where it ran, the script.

