# Reference 04 · Capacity and Bottleneck Estimation

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's capacity rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Capacity three questions, symptom table, mitigation triggers, load-test handoff | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 15 cases | 银橙AI | 2026-12-18 | Capacity must contain measured numbers or formula results | Verified (selftest 15 pass) | 2026-12-18 |
| Performance and capacity planning references | current | vendor and SRE references | not re-read this session | Back-of-the-envelope estimation, queueing basics | Name-level only | 2026-12-18 |

## 1 What to look at

The inputs to estimation are real numbers: current data volume, row width, growth rate, read/write ratio, peak QPS. When a real value is unavailable, use a conservative estimate and label it **assumption**. Output three things: **capacity numbers, the first three bottlenecks to fall over, and the first mitigation for each.**

## 2 Step 1: the three capacity questions

| Question | What to compute |
|---|---|
| Will it fit | Rows × row width × growth factor, plus index overhead |
| Will it hold | Peak QPS ÷ per-instance capacity = instance count |
| How long until the next order of magnitude | Time to the next 10x based on growth rate |

Show the formula and assumptions at each step; never answer "should be enough".

## 3 Step 2: locate bottlenecks by symptom

| Symptom | What to check first |
|---|---|
| List pages get slower over time | Slow queries, missing index, N+1 queries |
| The whole system slows at peak | Connection pool exhausted, long synchronous chain, lock waits |
| Collapses under a traffic burst | No cache, no peak absorption, downstream has no timeout budget |
| Occasional timeouts | Long tail of slow queries and external calls |

## 4 Step 3: mitigations carry trigger conditions

Mitigations are not pre-spent: read replicas only when read pressure actually appears; cache only when hit-rate benefit is computable; async only when the user need not wait synchronously. Each states its trigger and cost (consistency impact, ops burden). The cache three pitfalls — penetration, breakdown, avalanche — are handled by the backend engineering skill; here it is enough to note "adding cache requires the pitfall countermeasures".

## 5 Step 4: verifying the estimate

An estimate is not a conclusion but a hypothesis to be tested: hand a load-test scope to quality (scenario, data volume, metric). Until the load test runs, mark every estimate conclusion **unverified**.

## 6 Hard constraints

1. All three capacity questions carry formulas and assumptions; no numberless conclusion accepted.
2. The first three bottlenecks are named, each with its first mitigation.
3. Every mitigation carries a trigger condition; no pre-spent architecture.
4. Estimates stay marked unverified until a load test runs.

## 7 Self-check list

- Inputs are real numbers or labelled assumptions
- The capacity three questions have formulas
- Three bottlenecks named, each with a first mitigation
- Mitigations carry trigger conditions and costs
- The load-test scope has gone to quality

## Worked Example

Order platform capacity review, 2026-12-18.

Inputs: orders table 4.2M rows, +120k rows/month; average row width 0.8 KB (sampled); peak 80 QPS measured at the gateway; app instance benchmark 200 QPS; Redis not yet in place.

| Question | Formula | Result |
|---|---|---|
| Will it fit | (4.2M + 120k × 12) × 0.8 KB = 5.64M × 0.8 KB; plus 40% for indexes and overhead | 4.5 GB data, 6.3 GB with indexes at 12 months; single managed instance with 32 GB disk holds about 4 years |
| Will it hold | 80 QPS ÷ 200 QPS per instance | 0.4 instance; one instance with 60% headroom; second instance at about 250 QPS |
| Time to next 10x | 800 QPS ÷ growth of current peak (no clear trend, assume +20% per quarter) | about 12 to 14 quarters by peak growth; storage reaches 10x in about 10 years — peak traffic is the binding constraint |

Three bottlenecks in order together with first mitigation and trigger:

| Bottleneck | Why first | First mitigation | Trigger |
|---|---|---|---|
| Database connection pool at peak | Peak bursts queue on a 20-connection pool | Raise pool size with a cap, then add a read replica for list queries | Pool utilisation over 80% for 5 minutes |
| Slow order list query once rows exceed 10M | Query plan shifts around that size | Add composite (customer_id, created_at) index; paginate by cursor | p95 list latency over 300 ms |
| Product detail read burst | Top 100 SKUs take 40% of traffic | Add cache with penetration, breakdown and avalanche countermeasures | p95 above 200 ms or database CPU above 70% |

Replicas and cache are marked not-yet-enabled; each waits for its trigger. Load-test scope handed to quality: 300 RPS steady for 30 minutes plus a 3x spike for 2 minutes on staging with 5.6M order rows; watch p95 latency, error rate and pool utilisation. The whole estimate is marked unverified until that run completes.

## Common Misjudgments

1. Answering "should be enough for now": no formula means nobody can tell when it stops being enough. Write the three capacity formulas with their inputs.
2. Using a growth rate from imagination: it drives both the timeline and the bottleneck list. Use measured monthly additions and label any guess as an assumption.
3. Turning on replicas and cache on day one: cost and consistency issues arrive before the pressure does. Tie each mitigation to a measured trigger.
4. Confusing storage growth with traffic growth: they hit their limits at very different times. Compute both timelines and say which binds first.
5. Treating the estimate as a proven result: it is a hypothesis. Hand a load-test scope to quality and mark the estimate unverified until the run exists.
6. Listing five bottlenecks without naming the first three: nobody knows what to watch. Rank by expected time-to-failure and pick three with mitigations.
7. Forgetting index overhead in the storage estimate: real disk use runs well above raw row size. Multiply by a stated overhead factor (for example 40%) and show it.
8. Adding cache without the pitfall countermeasures: it becomes a new failure source. Note the requirement and route the design to the backend engineering practice.
