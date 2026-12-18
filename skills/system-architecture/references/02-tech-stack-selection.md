# Reference 02 · Tech Stack Selection

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's stack selection rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Four-question scorecard, fallback paths, dependency gate, version verification | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 15 cases | 银橙AI | 2026-12-18 | Every stack entry needs fallback or risk | Verified (selftest 15 pass) | 2026-12-18 |
| Official release pages of chosen stacks | vendor docs | vendors | checked per selection | Version numbers and platform field limits | Source and date recorded per choice | 2026-12-18 |

## 1 What to look at

Four questions, each answered with facts:

| Question | What to look at |
|---|---|
| Team familiarity | What the current people know, how steep the learning curve |
| Ecosystem maturity | Active maintainer activity, stock of answers for common problems |
| Ops cost | Deployment, upgrades, monitoring, troubleshooting effort |
| Exit cost | What it takes to replace it later |

## 2 Step 1: score the four questions and compare

For each candidate, record facts and a conclusion per question. The rejection reason for a dropped option must be concrete — say what is worse — never "not suitable". The selection and its rejection reasons both go into the decision record.

## 3 Step 2: every choice gets a fallback path

The fallback answers "what if it does not run": what it switches to, migration cost, how much existing work survives. When no fallback exists (a single-vendor hard dependency), mark the risk explicitly and have the owner confirm — never treat it as risk-free.

## 4 Step 3: dependency gate

Before adding any third-party library answer three questions: what does it solve; what would building it ourselves cost; what new trouble does it bring (license, upgrades, supply chain). No answer, no dependency; even with answers, prefer a thin wrapper that can be swapped.

## 5 Step 4: verify versions and limits

Version numbers and platform field limits written into a proposal note the official document source and check date. Writing version numbers from memory is a red line.

## 6 Hard constraints

1. No recommendation without the four questions; rejection reasons must be concrete.
2. Every selection accompanies a fallback path or an explicit risk note.
3. No dependency without all three gate answers.
4. Version numbers and field limits record their verification source and date.

## 7 Self-check list

- Four questions each have factual basis
- Rejected options have concrete rejection reasons
- Fallback paths exist or risks are explicitly marked and confirmed
- New dependencies passed the three-question gate
- Version numbers and limits were verified with a date

## Worked Example

Order platform stack choice, 2026-12-18.

| Candidate | Team familiarity | Ecosystem | Ops cost | Exit cost | Result |
|---|---|---|---|---|---|
| PostgreSQL 16 managed | High (2 of 3 engineers used it) | Mature; managed option exists | Low; daily backups and failover managed | Low; standard SQL, dump/restore path | Chosen for primary store |
| Document database B | Medium | Active | Medium; self-managed sharding not needed at 5M rows | Medium; schema rewrite for relational reports | Rejected: relational reporting needs outweigh flexible schema |
| Redis 7 | Medium | Mature | Low for a single cache instance | Low; cache is rebuildable | Chosen for product cache |
| Self-hosted message queue | Medium | Mature | High; needs a platform owner we do not have | High | Rejected: no dedicated platform team; async traffic under 5% |

Fallback lines: PostgreSQL — if the managed service changes terms, switch to self-hosted with the same schema (estimated 2 days); Redis — fall back to in-process cache with lower hit rate (risk accepted, cold-start latency); message queue — not adopted now; risk noted while async work stays under 5%.

Dependency gate for the CSV export library added on 2026-12-18: solves streaming CSV without loading all rows into memory; building it ourselves is about 2 days plus edge-case handling; new trouble — MIT license, no native deps, last release checked 2026-11-30 on the official release page. Gate passed; wrapped in a thin module so it can be swapped.

Version verification: PostgreSQL 16 (official release page, checked 2026-12-18); Redis 7 (official release page, checked 2026-12-18). Any field limit quoted in the proposal carries the document date alongside it.

## Common Misjudgments

1. Choosing a stack because "it is popular at conferences": team familiarity and ops cost are the two questions that bite later. Answer all four with the team's own facts.
2. Writing "not suitable" as the rejection reason: the next reviewer cannot tell whether the rejection was reasoned. Name the concrete dimension and fact that lost.
3. Omitting the fallback because "we are locked in anyway": an unstated lock-in is a risk nobody accepted. Write the risk and get the owner's confirmation.
4. Adding a small library without the three questions: a license conflict or abandoned maintainer surfaces months later. Ask what it solves, what doing without costs, and what it drags in.
5. Quoting version numbers from memory: field limits and defaults change between versions. Check the official page, and note the source and date.
6. Building a custom framework for standard needs: exit cost and maintenance fall on a small team. Prefer a thin wrapper over the standard stack; write only what is truly domain-specific.
7. Scoring only the new candidates and ignoring migration cost: the current stack is a candidate too, with zero migration cost. Score it alongside alternatives.
