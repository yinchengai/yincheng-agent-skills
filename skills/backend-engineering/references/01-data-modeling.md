# Reference 01 · Data Modeling and Migrations

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's data-modeling rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Business action to entity, indexes, reversible migrations, impact list | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 12 cases | 银橙AI | 2026-12-18 | Every migration entry must carry apply and rollback | Verified (selftest 12 pass) | 2026-12-18 |
| Relational schema and migration practice | current docs | database vendors | not re-read this session | Index ordering, online DDL, lock behaviour | Name-level only | 2026-12-18 |

## 1 What to look at

Modeling does not start with tables; it starts with **business actions**: what happens in the system, what each action records, and how it will be queried afterwards. Building tables straight from page fields is a common source of errors — when the page changes, the tables break with it.

## 2 Step 1: from business action to entity

List the business actions (place order, refund, approve), and for each identify participating entities and relations. Each entity must be explainable in one sentence: "what it represents, when it is created, whether it updates". An entity that cannot answer is not yet thought through.

## 3 Step 2: indexes follow real queries

Indexes serve queries: first list high-frequency queries (what they filter by, sort by, range over), then build indexes for them. A composite index orders columns by leftmost prefix. Do not pre-build indexes "because they may be useful" — every index is a tax on writes.

## 4 Step 3: every migration is reversible

Every migration script pairs an "apply" with a "rollback". Rehearse both on staging with a production-scale sample, recording duration and result. For large-table changes, assess lock impact and batch the work when needed. A migration without rehearsal does not go to production.

## 5 Step 4: model changes carry an impact list

Before altering the schema, list the impact: which queries slow down, which code references the fields, which downstream sync is affected. The impact list goes to architecture review, and quality review adds regression points.

## 6 Hard constraints

1. No table for an entity that cannot state what it represents, when it is created and whether it updates.
2. Indexes follow real high-frequency queries; never pre-build.
3. Migrations are reversible and rehearsed on staging; large-table changes are batched.
4. Every model change comes with an impact list.

## 7 Self-check list

- Every entity can be stated in one sentence
- The index list maps to real queries
- Migration scripts carry rollback and rehearsal records
- Large-table changes have a lock-impact assessment
- The impact list has gone to review

## Worked Example

Order service, 2026-12-18. Business actions: place order, cancel order, refund.

| Entity | What it represents | Created when | Updates? |
|---|---|---|---|
| orders | One customer purchase in one checkout | Checkout submit | Yes — status changes on pay, cancel, refund |
| order_items | One line of an order | With the order | No — immutable snapshot of price and quantity |
| order_events | One state transition of an order | Each status change | No — append-only audit trail |

Queries and resulting indexes:

| Query | Filter / sort | Index |
|---|---|---|
| Customer's recent orders | `customer_id = ?`, order by `created_at desc` | `(customer_id, created_at)` |
| Idempotency lookup | `idempotency_key = ?` | Unique `(idempotency_key)` |
| Ops daily sales | `status = 'paid'` and `paid_at` range | `(status, paid_at)` |

Migration pair for `idempotency_key`:

```
apply:
  ALTER TABLE orders ADD COLUMN idempotency_key VARCHAR(64) NULL;
  CREATE UNIQUE INDEX ux_orders_idempotency_key ON orders (idempotency_key);
rollback:
  DROP INDEX ux_orders_idempotency_key ON orders;
  ALTER TABLE orders DROP COLUMN idempotency_key;
```

Rehearsal on staging with 2,000,000 order rows: apply took 38 s and the table stayed readable; rollback took 12 s and the column was gone. Lock impact assessed: adding a nullable column and building the index did not block writes on the staging configuration; batched in 2 passes for production.

Impact list handed to review: idempotency lookup adds one unique index on a table written about 20 times per minute; no existing query slows down by estimate; the order export job selects explicit columns and is unaffected; the reporting sync selects explicit columns and needs no change.

## Common Misjudgments

1. Building tables by copying page fields: a page redesign forces a schema redesign. List business actions and entities first, then derive fields from what each action records.
2. Pre-building indexes "just in case": every extra index slows writes and is rarely used. Tie each index to a named high-frequency query; delete indexes with no query owner.
3. Creating a composite index in the wrong column order: equality columns first, then the range or sort column. Check against the actual query pattern and the leftmost-prefix rule.
4. Writing only an apply script and calling rollback "easy to add later": at 2 a.m. during an incident it is not. Write and rehearse the rollback pair with the apply script.
5. Adding a column to a huge table without checking locks: the migration blocks traffic at deploy. Assess lock impact on a production-scale copy and batch when required.
6. Letting an entity answer "what is it" vaguely (a "record" table holding several kinds): queries and constraints become guesswork. Split into entities that each have one sentence and one lifecycle.
7. Skipping the impact list because "only a column was added": downstream sync jobs and explicit-column selects are the usual casualties. List them and pass the list to review.
