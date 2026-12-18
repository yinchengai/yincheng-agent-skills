# Prioritization Scoring and Operating Cadence

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| aarrr-framework.md and plan-template.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Constraint rules, action table, scoring fields | Verified (package internal) | 2026-12-18 |
| Prioritization practice | growth working convention | 银橙AI | 2026-12-18 | Impact x confidence / effort, WIP limits | Verified (package internal) | 2026-12-18 |
| Scoring fixture | computed example | 银橙AI | 2026-12-18 | Three candidate actions ranked | Illustrative fixture | 2026-12-18 |

## 1. Score actions, not ideas

For each candidate action, score three dimensions on a 1-5 scale with explicit anchors: **impact** (expected effect on the constrained stage: 5 = large, direct, measurable; 1 = marginal or indirect), **confidence** (5 = supported by own test or direct data; 1 = pure analogy) and **effort** (5 = low effort, under one week; 1 = multi-sprint). Priority score = `impact * confidence / (6 - effort)`; publish the anchors next to the table so scores are comparable. The score orders the conversation; it does not override a clear constraint or a compliance deadline.

## 2. Portfolio and capacity

Allocate roughly 70% of growth capacity to the primary constraint, 20% to the next-most-likely constraint or a bet that could become it, 10% to instrumentation and data gaps. Limit work in progress to two actions per owner; a plan with twelve parallel actions usually finishes none. Each action must have one accountable owner, a deadline, a leading indicator and a stop condition. If an action cannot name a leading indicator within one week, break it into a smaller step.

## 3. Cadence

Run a weekly 30-minute review: check leading indicators, remove blocked actions, decide continue/stop for actions that hit their checkpoint. A monthly review revisits the constraint diagnosis because the bottleneck moves: once activation improves, retention or monetization may become binding. Keep a one-page decision log with date, action, metric, result and next step.

## Worked Example

After the diagnosis identifies visitor-to-signup drop as one candidate and activation-to-payment as another, three actions are scored:

| Action | Impact | Confidence | Effort (5=low) | Score | Decision |
|---|---|---|---|---|---|
| Rewrite pricing page with usage calculator | 4 | 4 | 3 | 5.33 | Do first |
| Add in-app onboarding checklist | 5 | 3 | 2 | 3.75 | Second, after instrumentation |
| Launch affiliate program | 3 | 2 | 1 | 1.20 | Hold |

The first action starts Monday with a two-week checkpoint: signup rate from 6.0% to at least 6.6% or stop. Capacity split: 70% on pricing page, 20% on onboarding research, 10% on fixing the missing referral event.

## Common Misjudgments

1. Scoring impact and confidence on different scales for different people. Without written anchors, every owner rates their own idea high; calibrate with examples at 1, 3 and 5.
2. Treating effort as a reason to skip a high-impact action entirely. If impact is large and confidence high, sequence it after a smaller probe instead of discarding it.
3. Running five "quick wins" in parallel. Context switching and shared release windows delay all five; two active actions per owner is a useful ceiling.
4. Skipping the leading indicator. Waiting six weeks for revenue to tell whether an onboarding change works wastes a cycle; weekly activation is a leading signal.
5. Never revisiting the diagnosis. The constraint moves after a successful fix; an annual plan built on a January bottleneck misallocates Q3 capacity.
6. Letting stop conditions mean "stop when convenient". A checkpoint is a decision point with a date and threshold, not a status update.
7. Owning a plan by committee. One accountable owner per action beats a shared RACI grid where nobody can approve a change of course.
