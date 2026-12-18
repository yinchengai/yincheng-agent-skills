# Reference 04 · Logging and Observability

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's logging and observability rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Log levels and fields, trace threading, metric classes, alerts and silence, troubleshooting path | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 12 cases | 银橙AI | 2026-12-18 | Observability text must name a trace identifier | Verified (selftest 12 pass) | 2026-12-18 |
| Distributed tracing and alerting practice | current practice | OpenTelemetry and SRE references | not re-read this session | Trace context propagation, percentile latency, alert fatigue | Name-level only | 2026-12-18 |

## 1 What to look at

Observability answers one question: **when something happens, can the cause be found without reproducing it?** It has three parts: logs (what happened), metrics (is it healthy), alerts (when a human must look). Launching with none of the three connected is driving blindfolded.

## 2 Step 1: log levels and field standard

Four levels: error (a human must act), warning (may be a problem), info (key business actions), debug (only when troubleshooting). Every log line carries unified fields: time, level, trace identifier, module, event name and key parameters. The standard is set once and followed by all services. Never log sensitive fields (secrets, passphrases, ID numbers).

## 3 Step 2: trace identifier end to end

A request receives a unique trace identifier at the entrance, which runs through all services and logs; cross-service calls pass it along. Logs without a trace identifier are fragments during an incident — this is the one non-negotiable rule in the logging standard.

## 4 Step 3: three classes of key metrics

Define metrics in three classes: latency (quantiles, not averages), error volume by error code, and resource saturation (connection pool, queue depth, memory); name the collection point for each class. The metric list goes to architecture review for capacity assumptions.

## 5 Step 4: alert thresholds and silencing

Alerts must be actionable: when one fires, a human knows what to do. Set threshold and duration so a single jitter does not page anyone. Alerts must support registered silence: a pause can be registered with an expiry and auto-restores when it lapses. An alert that causes fatigue gets ignored, which equals no alert.

## 6 Step 5: write the troubleshooting path

Delivery includes a "where to look first for this kind of failure" path: a table by symptom, each row reading "symptom → first thing to check → common causes". Its value is paid out on the next night of an incident.

## 7 Hard constraints

1. The trace identifier runs from the entrance to the end without compromise.
2. Logs never contain sensitive fields.
3. Metrics use quantiles, never averages.
4. Alerts are actionable, with registered silence and an auto-restore expiry.
5. No "online complete" without observability wired.

## 8 Self-check list

- Log levels and unified fields are in place
- Trace identifiers can be followed across services
- Collection points for the three metric classes are named
- Alerts have thresholds, registered silence and auto-restore
- The troubleshooting path document is delivered

## Worked Example

Order service production readiness, 2026-12-18.

Log field standard:

| Field | Example | Notes |
|---|---|---|
| time | 2026-12-18T20:05:11.243Z | UTC, millisecond precision |
| level | info | error / warn / info / debug |
| trace_id | `4f1c9a0e7b2d48c1` | Generated at the gateway, passed on every call |
| module | `orders.create` | Module plus action |
| event | `order_created` | Event name, stable across versions |
| params | `order_id=10231, item_count=2, amount=19900` | No secrets, no ID numbers, no card data |

Alert rule: 5xx rate above 5% for 5 minutes → page on-call. Registered silence: allowed only with an expiry, default 30 minutes, auto-restores at expiry; an entry records who registered it and why. Latency metrics reported as p95 and p99 (no average), error counts grouped by error code, saturation for the database connection pool (in use / max) and queue depth.

Troubleshooting path table:

| Symptom | First thing to check | Common causes |
|---|---|---|
| 5xx spike on POST /orders | Trace a failed request's trace_id, check database pool saturation | Connection pool exhausted by slow inventory call |
| p95 latency doubled | Slow-query log and queue depth | Missing index after a schema change; backlog on order events |
| Duplicate orders reported | Idempotency log by key | Retry without idempotency key from an old client version |
| Alerts silent while users complain | Alert rule duration and silence register | Silence not expired or threshold set too high |

## Common Misjudgments

1. Logging only an error message without a trace identifier: the line cannot be joined to the request that caused it. Generate the trace id at the entrance and carry it everywhere, including downstream calls.
2. Logging the request body "for debugging": passwords, ID numbers and payment details land in the log store. Log stable field names and non-sensitive values; debug-level detail stays out of production logs.
3. Reporting average latency: a few slow requests hide behind a fast majority. Use p95 and p99, and name where they are collected.
4. Setting an alert with no action attached: the on-call looks at it and does not know what to do. Write "when this fires, check X first" into the alert description.
5. Adding a mute button or an unlimited silence: the alert is forgotten and never restored. Register every silence with an expiry and auto-restore.
6. Paging on a single spike: transient jitter wakes people up until they ignore alerts. Require threshold plus duration (for example 5% for 5 minutes).
7. Treating observability as a post-launch task: the first incident happens before the dashboards exist. Wire logs, metrics and alerts before calling the release complete.
8. Writing the troubleshooting path only after the first incident: then the 2 a.m. searcher is the one writing it from memory. Deliver the symptom table with the release and update it after every incident.
