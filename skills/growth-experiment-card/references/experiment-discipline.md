# Experiment Discipline and Review Rules

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Experiment discipline rulebook | v1.0.2 | 银橙AI | 2026-12-18 | Eight pre-commitments, anti-peeking, guardrails, review | Verified (package internal) | 2026-12-18 |
| experiment-card-template.md, stats-for-practitioners.md, decision-rules-and-rollout.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Card fields, statistical reading, decision rules | Verified (package internal) | 2026-12-18 |
| Experiment review fixture | package example | 银橙AI | 2026-12-18 | Review with one invalid test and one valid win | Illustrative fixture | 2026-12-18 |

## 1. Eight pre-commitments

Before a test goes live, write: (1) hypothesis and expected direction; (2) primary metric and exact formula/window; (3) guardrail metrics and tolerances; (4) unit of assignment and audience/exclusions; (5) arms and traffic split; (6) baseline, MDE, sample size and minimum duration; (7) stopping rule; (8) decision rule for ship/iterate/stop. Missing any one of the eight makes the test unapproved. Store the card where the team actually works, not in a private note.

## 2. Anti-peeking and mismatch checks

Do not read the primary metric repeatedly and stop when it crosses significance; either fix the end date from the sample-size plan or use a pre-registered sequential method. Run a sample ratio mismatch check; if observed allocation differs from planned with p < 0.01, stop and diagnose logging, randomization or bot traffic before reading the result. Check for instrumentation errors: duplicate events, missing variants, timezone drift, test traffic leaking into control. Do not delete users to fix a ratio after looking at outcomes.

## 3. Statistical applicability and qualitative corroboration

Use a two-proportion test for conversion rates under independent assignment; use bootstrap or delta method for ratio metrics; cluster by team/account when users influence each other. Check pre-registered segments only as confirmatory; label everything else exploratory. If the primary metric is flat, use session recordings, support tickets or five quick user interviews to understand mechanism, but do not promote a qualitative observation to a win. Review the result on the same caliber as before launch: same metric definition, same window, same exclusions.

## Worked Example

Team reviews two tests. Test A: primary metric improved +0.8 pp, but sample ratio observed 47/53 against planned 50/50 (p = 0.004) and the variant's submit event fires twice on refresh. Verdict: invalid, fix tracking and rerun; do not ship. Test B: card pre-committed ship if lift ≥ 0.4 pp with guardrail refunds within +0.3 pp; result +0.6 pp, 95% CI +0.2 to +1.0 pp, refunds +0.1 pp. Verdict: the point estimate clears the threshold but the interval includes values below it, so decision is iterate/confirm with a larger sample rather than ship. Both decisions are written into the experiment archive with the next step.

## Common Misjudgments

1. Writing the card after launch from memory. Pre-commitment loses its purpose; the card becomes a story written around whatever happened.
2. Peeking daily and celebrating the first significant day. That turns a 5% false-positive test into a much higher one; use the fixed horizon or sequential design.
3. Calling a sample ratio mismatch "close enough". An SRM means randomization or logging is broken; the comparison is not trustworthy.
4. Switching the primary metric to a segment that won. Confirmatory segments must be in the card; others are exploratory and need replication.
5. Treating qualitative feedback as decisive evidence. Interviews explain mechanisms and generate hypotheses; they do not replace the measured effect.
6. Reviewing with a looser standard than the pre-registration. Moving thresholds or ignoring guardrails after seeing data turns analysis into advocacy.
7. Archiving only wins. Failed and invalid tests are the most useful record for preventing repeats and for calibrating future MDEs.
