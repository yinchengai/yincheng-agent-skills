# Reference 03 · Concurrency and Caching Governance

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's concurrency and caching rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Bottleneck diagnosis, concurrency choices, cache pitfalls, queue questions, retry budgets, load-test evidence | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 12 cases | 银橙AI | 2026-12-18 | Timeout scenario is required in the self-test record | Verified (selftest 12 pass) | 2026-12-18 |
| Cache pattern references (penetration, breakdown, avalanche) | current practice | industry references | not re-read this session | Countermeasure patterns | Name-level only | 2026-12-18 |

## 1 What to look at

Concurrency control and caching are not default answers; they are prescriptions after locating the bottleneck. Before prescribing, answer: **where is it slow (locks, slow query, downstream, network), what is the hotspot, how much inconsistency is tolerable?** No answers to these three, and adding a cache just covers the symptom.

## 2 Step 1: choosing a concurrency control

| Mechanism | When it fits | Cost |
|---|---|---|
| Pessimistic lock | High conflict rate, strong consistency required | Lower throughput, deadlock risk |
| Optimistic concurrency | Low conflict rate, retryable | Retry storms must be capped |
| Queue to absorb peaks | Can be async, delay acceptable | Message loss and duplicate consumption must be covered |

Record the choice together with "why not the other two" in a decision record.

## 3 Step 2: cache pitfalls and countermeasures

| Pitfall | Symptom | Countermeasure |
|---|---|---|
| Penetration | Queries for nonexistent keys keep hitting the database | Short-lived negative cache or entrance validation |
| Breakdown | A hot key expires and a burst goes back to the origin | Single-flight rebuild plus logical expiry |
| Avalanche | Large batches of keys expire at once | Expiry with random jitter |

Cache keys must have an invalidation policy and a capacity limit; "update the database first, then delete the cache" is the default consistency pattern, with its trade-off written down.

## 4 Step 3: queues and reliability

Introducing a queue must answer three questions: what if a message is lost (durability and acknowledgement), what if it is consumed twice (consumer idempotency), what if a backlog builds (monitoring and degradation). Answer all three before adding a queue. Timeouts and retries carry a budget: split the total timeout across hops, add backoff and a retry cap; never retry without limit.

## 5 Step 4: verification

Concurrency changes must be verified: hand the load-test setting to quality review; self-test duplicate submit and timeout retry scenarios and keep records. A concurrency optimization without load-test evidence is marked "unverified".

## 6 Hard constraints

1. Cache needs countermeasures for all three pitfalls, an invalidation policy and a capacity limit.
2. A queue is introduced only after loss, duplicate and backlog are answered.
3. Timeouts and retries carry a budget and backoff; infinite retries are forbidden.
4. Concurrency changes without load-test evidence are marked unverified.

## 7 Self-check list

- Bottleneck diagnosis is backed by data, not intuition
- Concurrency mechanism choice has a trade-off record
- Each cache pitfall has a countermeasure
- The three queue questions are answered
- The load-test setting has gone to quality review

## Worked Example

Product detail endpoint under peak traffic, 2026-12-18.

Diagnosis evidence: p95 latency 1.2 s at 300 RPS; slow-query log shows the product query takes 720 ms (about 60% of the request); the top 100 SKUs receive 40% of traffic; business tolerates product detail staleness up to 30 s.

Concurrency decision record for stock decrement:

| Option | Assessment | Decision |
|---|---|---|
| Pessimistic lock | Conflict rate measured at 2% on hot SKUs; locking cut throughput in a staging run | Rejected |
| Optimistic concurrency | Conflict rate low; version column with capped retries (3 attempts, 50 ms backoff) | Chosen |
| Queue | Checkout must answer synchronously; delay not acceptable | Rejected |

Cache design for product detail:

| Item | Decision |
|---|---|
| Key and TTL | `product:{id}`, 300 s with ±10% random jitter |
| Penetration | Missing ids cached as empty value for 60 s; entrance rejects malformed ids |
| Breakdown | Single-flight rebuild on miss plus logical expiry at 240 s |
| Avalanche | Jitter on TTL, pre-warm top 100 SKUs after deploy |
| Capacity and invalidation | 200,000 keys, eviction on capacity; update database then delete cache |

Queue for order events: loss covered by durable append and consumer acknowledgement; duplicate covered by consumer idempotency on event id; backlog covered by lag alert at 10,000 messages and a producer pause switch.

Timeout budget for checkout: total 1,500 ms split as gateway 100 ms, product lookup 300 ms, inventory call 800 ms, retry reserve 300 ms; one retry after 200 ms backoff.

Load-test result at 300 RPS after the change: p95 210 ms (before 1,200 ms), error rate 0.1%, no retry storm. The load-test setting was handed to quality review.

## Common Misjudgments

1. Adding a cache before diagnosing where the time goes: the slow query, lock wait or downstream call remains and the inconsistency is now added on top. Measure p95 and the slow-query breakdown first; state the hotspot and tolerable staleness.
2. Explaining the choice with only "cache is faster": the rejected options and their costs are never recorded, so the next reviewer cannot evaluate it. Write the decision record with why not the other two.
3. Caching a nonexistent id without a short negative TTL: random ids bypass the cache and hit the database every time. Use a short empty-value cache and reject malformed ids at the entrance.
4. Letting a hot key expire with a plain rebuild: hundreds of requests rebuild it at once. Use single-flight rebuild and logical expiry.
5. Giving every key the same fixed expiry: an entire batch falls out of cache at the same second. Add random jitter to TTL and pre-warm hot keys after deploy.
6. Introducing a queue to solve latency without answering loss and duplicate: the delay moves from the user to the message log, and side effects double. Answer the three questions before adding it.
7. Retrying a downstream timeout inside a loop with no cap: during an outage this multiplies traffic. Split the total budget per hop, add backoff and a hard attempt cap.
8. Presenting a concurrency optimization as done with no load-test numbers: the improvement may only hold at low traffic. Mark it unverified until a load-test setting is recorded and run.
9. Using "update cache then database" because it feels faster: a crash between the two leaves stale cache permanently. Default to update database then delete cache and state the trade-off.
