<!--
  TOPIC · Prediction against measurement.
  Teaches: measuring service demands with the utilization law; the Lecture 5 assumptions checked against measured demands; a load sweep with repeated runs; the predicted curve against the measured one; explaining a gap by naming the failed assumption with evidence; what one disturbed run does to a mean.
  Needs:   operational laws, queueing; benchmarking method; the resource view.
  Demos:   none
  Program: labs/lab1/run-test.py, labs/lab1/predict.py (data: labs/lab1/data/sweep.csv, 27 runs)
  Figures: pm-demands, pm-sweep (tools/gen-perfmeasure-figures.py)
  Budget:  ~16 min, 7 slides.
-->

### Prediction Against Measurement

> "The great tragedy of Science: the slaying of a beautiful hypothesis by an ugly fact."

<small>T. H. Huxley, "Biogenesis and Abiogenesis", presidential address to the British Association, 1870</small>

--

## Measuring a demand

The utilization law, read backwards:

<div class="thm"><span class="tag">Formula</span>

$$D = \frac{U}{X} = \frac{\text{processor time the service used}}{\text{pages completed}}$$

</div>

- run a **light**, steady load for a minute
- read each container's processor time before and after
- subtract what the container uses when **idle**
- divide by the pages completed

At 20 pages per second: WebUI used 0.232 of one processor, so $D = 0.232 / 20 = 11.6$ ms before the idle correction and **10.5 ms** after it.

--

## The assumptions, checked

<div><img src="../../topics/figures/perfmeasure/pm-demands.svg" style="height:270px" alt="Assumed and measured processor demand per product page for six services. WebUI: assumed 4 ms, measured 10.5. Auth: 1 and 0.6. Persistence: 3 and 6.2. Database: 6 and 0.1. Image Provider: 2 and 2.9. Recommender: not in the prediction, measured 0.8."></div>

- predicted bottleneck: the **database**, bound 167 pages per second
- measured bottleneck: **WebUI**, bound $1000 / 10.5 = 96$ pages per second
- the database does almost nothing: Persistence answers product reads from its **cache**

--

## The sweep

<div><img src="../../topics/figures/perfmeasure/pm-sweep.svg" style="height:340px" alt="Response time against load from 10 to 90 pages per second. The measured mean stays between 16 and 19 ms up to 60 per second, is 38 ms at 70, 426 ms at 80 and 1745 ms at 90. The measured 99th percentile stays under 45 ms up to 50 per second, then 142 ms at 60 and 178 ms at 70. The mean predicted from measured demands rises smoothly from 23 ms at 10 per second to 82 ms at 80, toward a bound of 96 per second."></div>

--

## Three gaps

| | Predicted | Measured |
| --- | --- | --- |
| mean at 50 pages per second | 35.8 ms | 16.5 ms |
| mean at 80 pages per second | 81.9 ms | 426 ms |
| largest throughput | 96 per second | 86 per second |

The measured curve is **flat, then a wall**. The model's curve bends gradually.

- below the wall the model is **pessimistic**: it has requests waiting that do not wait
- at the wall it is **optimistic**: it has the service coping at a load that overwhelms it

--

## Naming the failed assumptions

| Assumption of the model | Evidence against it |
| --- | --- |
| each service is **one server**: one request at a time | a container runs many threads on a 16-core machine; its limit is a **quota** of processor time per 100 ms, and requests run side by side until the quota is spent |
| the demand is **constant** | WebUI's demand is 10.5 ms at 20 per second and 12.3 ms at 80 |
| stages are visited **one after another** | the demands sum to 21.0 ms; the measured response time is 18.2 ms |

At 80 pages per second WebUI's threads were **held back** by the quota for a total of 359 thread-seconds in a 60-second run.

--

## One run in twenty-seven

At 30 pages per second, three runs:

| Run | Mean | 99th percentile |
| --- | --- | --- |
| 1 | 18.1 ms | 39 ms |
| 2 | 18.0 ms | 29 ms |
| 3 | **179.6 ms** | **3,329 ms** |

- the load, the system and the script were the same
- the **mean of the three** is 71.9 ms; the **median** is 18.1 ms
- a single run would have been right two times in three

Report the runs, the median, and the disturbed run as a finding of its own: something on this machine stalls the store for seconds.

