# Reference 01 · Architecture Style Selection

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's architecture style rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Four facts, style comparison, split triggers, failure conditions | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 15 cases | 银橙AI | 2026-12-18 | Style must be named; failure condition is required | Verified (selftest 15 pass) | 2026-12-18 |
| Software architecture patterns (market pattern references) | current | industry references | not re-read this session | Monolith, service-based, event-driven trade-offs | Name-level only | 2026-12-18 |

## 1 What to look at

The input to style selection is not technical taste; it is four facts: **how many people maintain it, how strong operations are, expected data and concurrency scale, delivery timeline.** Recommend nothing until all four are known.

## 2 Step 1: default to a modular monolith

| Style | Fits scale | Ops cost | Cost of splitting |
|---|---|---|---|
| Modular monolith | Small team, boundaries not yet stable | Low | Leaves a path for later splits |
| Service-oriented split | Multiple teams in parallel, clear stable boundaries | High (deploy, monitoring, tracing) | Paid up front for parallelism |
| Event-driven | Modules mostly notify each other asynchronously | Medium to high | Debugging and consistency get harder |

The default recommendation is the modular monolith: clear module boundaries inside, with direct cross-module table reads forbidden. It turns "to split or not" from a launch-day gamble into a question answered by observing operations.

## 3 Step 2: split triggers

Only when one of these holds is a split discussed, and it goes into the decision record:

1. One module's release cadence already holds other modules back (shipping A forces regression-testing B).
2. One module's resource profile differs sharply from the rest (one is CPU-bound, another memory-bound, fighting each other).
3. The team has actually split into groups by module and they no longer wait on each other.

"Because the technology is more advanced" is not a trigger. Without a trigger, stay on the monolith and spend effort on module boundaries and tests.

## 4 Step 3: every choice gets a failure condition

A recommendation must state when it stops holding. Example: "when module count passes eight and two cross-module direct table reads appear, the boundaries are rotting — fix boundaries first, not split into services."

## 5 Hard constraints

1. No style recommendation before the four facts are known.
2. Modular monolith by default; no split without a trigger condition.
3. A split proposal carries triggers and migration cost and is recorded in the decision record.
4. Direct cross-module table reads are forbidden during the monolith stage.

## 6 Self-check list

- Team size, ops capability, expected scale and timeline each have numbers
- The recommendation carries a failure condition
- Split advice is backed by triggers and recorded in the decision record
- Module boundaries and data access rules are written down

## Worked Example

Order platform architecture review, 2026-12-18.

| Fact | Measured value |
|---|---|
| Team | 3 engineers, 1 shared release train |
| Ops capability | One part-time on-call; no dedicated platform team; managed database preferred |
| Expected scale | 80 QPS peak now, 120k order rows added per month |
| Delivery timeline | MVP in 8 weeks; mobile client starts next sprint |

Decision: modular monolith with two modules (orders, inventory); inventory accessed only through its module API, never by direct table joins from orders. The four facts do not trigger any split condition: release cadence is shared, resource profiles are similar, and the team is not divided.

Failure condition recorded: "If one module's release cadence blocks another, or module count passes 8 with cross-module table reads, revisit the split and write a new decision record." Boundary rule recorded: schema per module, cross-module reads through the module's public interface only.

Rejected: service split. Rejection reason: 3-person team with one shared release train; ops cost of separately deployed services is not covered; no trigger from any of the three conditions. Rejected: event-driven core. Reason: current flows are request/response; async work is under 5% of traffic.

## Common Misjudgments

1. Recommending microservices because "the business will grow": no fact in the four supports it, and the ops bill starts on day one. Start with a modular monolith and wait for a trigger.
2. Treating "we may get acquired" or "the tech is advanced" as a split trigger: neither is in the list. Use the three operational triggers only.
3. Writing a recommendation with no failure condition: nobody knows when to revisit it, and it silently outlives its assumptions. Add one measurable "if X happens, revisit" sentence.
4. Allowing cross-module table joins in the monolith "while it is simple": boundaries rot and the later split becomes a rewrite. Route cross-module reads through the owning module's interface.
5. Splitting by layer (UI service, business service, data service): every request hops three services and ownership of a feature is unclear. Split by business capability, never by technical layer.
6. Deciding without the fourth fact (delivery timeline): an architecture that is right for 3 years can miss an 8-week MVP. State the timeline and let it constrain the choice.
7. Leaving the rejected options out of the decision record: the same debate restarts next quarter. Write each rejected option with its concrete rejection reason.
