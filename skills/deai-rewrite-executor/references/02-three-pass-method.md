# Reference 02 · The Three-Pass Method

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's three-pass rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Pass division, actions, noise budget, metric thresholds, round discipline | Verified (package internal) | 2026-12-18 |
| scripts/scan_ai_signals.py regression suite | 13 assertions | 银橙AI | 2026-12-18 | Metric computation and score buckets | Verified (selftest 13 pass) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 17 cases | 银橙AI | 2026-12-18 | Scores must drop; three passes present; fidelity checklist present | Verified (selftest 17 pass) | 2026-12-18 |

## 1 Division of the three passes

Separate passes work better than one all-at-once rewrite: three concerns interfere (adding detail while tuning sentence length leaves both half-done). **Each pass edits only paragraphs still flagged; passed paragraphs stay locked.**

| Pass | Goal | Typical actions | Expected metric change |
|---|---|---|---|
| 1 | Raise information density | Delete boilerplate, add measured conditions, restore compressed detail | Words slightly down; five-check score up |
| 2 | Break sentence-length uniformity | Split short sentences, close long ones, vary paragraph lengths | SD and burstiness up |
| 3 | Break structural symmetry | Merge, split, reorder | Paragraph CV up |

## 2 Pass 1: delete and concretize

Actions: delete information-free connectors ("in summary", "it follows that", "it should be noted", "overall"); replace abstract assertions with concrete facts in the draft or supplied by the author; restore compressed qualifiers; add causal links only where the author's content supports them.

Hard stop: never invent data the draft does not contain. **This is the one non-negotiable red line.** When data is missing, mark "author to supply a measured value here" and hand the ball back.

Acceptance: five-check score rises by at least 2; every added number traces to the draft or author-supplied material.

## 3 Pass 2: burstiness injection

Actions: split a short sentence out of a run of long ones, especially at conclusion points; vary adjacent paragraph lengths; short sentences at turns, long sentences in argument; allow one clause-only paragraph, at most two in the whole text.

Noise budget, per 1,000 words:

| Item | Budget | When exceeded |
|---|---|---|
| Colloquial insertions | At most 2 | Cut back to 2 |
| Rhetorical questions | At most 1 | Turn into statements |
| Very short sentences (6 words or fewer) share | 5% to 15% | Below 5% add; above 15% merge |
| Longest/shortest paragraph word ratio | At least 2x | Adjust paragraph lengths |

Budget's purpose: "sounds human" must not mean "sounds casual". Academic human-ness lives in rhythm variation, not in colloquialism.

## 4 Pass 3: structural restructuring

Actions: merge fragments by argument, one claim per paragraph; split paragraphs over about 600 words into phenomenon / mechanism / boundary; adjust order — prefer phenomenon → mechanism, use general-specific-general sparingly (it is itself a high-symmetry structure); turn strictly parallel items into ranked ones.

Forbidden: changing the conclusion direction; deleting unfavourable data; swapping cause and effect; ordering paragraphs by word count.

## 5 Metric thresholds

The three counts computed by the scanner are compared with this table. Ranges are empirical, not platform thresholds; they only say whether the rewrite is "there yet".

| Metric | High-risk zone | Target zone | Over-rewritten zone |
|---|---|---|---|
| Sentence-length SD (words) | below 3.5 | 5 to 12 | above 16 |
| Burstiness | below 0.35 | 0.45 to 0.75 | above 0.90 |
| Paragraph-length CV | below 0.25 | 0.30 to 0.55 | above 0.70 |

When all three sit in target and the five-check score passes, stop. In the over-rewritten zone, roll back to the previous version and redo.

## 6 Round discipline

| Situation | Handling |
|---|---|
| A paragraph still in the same band after two rounds | Stop tuning wording; decide whether it lacks content or should be dropped |
| Metrics on target but the user's platform score is still high | Likely a whole-chapter issue or a different platform definition; return to diagnosis and re-rank |
| Reads awkwardly after rewriting | Roll back unconditionally; better a higher score than an unreadable draft |
| User asks to rewrite the whole text in one go | Decline; follow the passes, otherwise you cannot tell which pass did what |

## Worked Example

Paragraph pair from the education analytics draft (see reference 04 for full numbers).

Pass 1: "In today's fast-paced world, it is important to note that learning analytics plays a crucial role..." becomes "The problem is not that schools collect no data. It is that the data arrives as monthly exam scores..." — deleted the era opener and three connectives; added the module name, two classes, twelve weeks from the author.

Pass 2: split the 30-word "Furthermore, these systems can collect data from online platforms, and therefore they can improve learning outcomes." into short sentences around the judgment "Why a day, not a lesson?"; short sentence share moved from 0.0% to 13.3%, inside the 5–15% budget.

Pass 3: the original single five-sentence paragraph (mean 15.6 words, SD 2.5) became four paragraphs of 27, 42, 34 and 44 words; paragraph CV moved from 0.00 to 0.29; order changed to problem → mechanism → trial → trade-off.

Measured result: risk score 100 → 28 (high → low); sentence SD 2.5 → 4.3 (still below target 5, noted as a remaining gap); burstiness 0.19 → 0.52; phrase density 128.2 → 0.0; connective density 89.7 → 6.8.

## Common Misjudgments

1. Rewriting everything in one pass: you cannot tell which change helped and concerns interfere. Run three passes on flagged paragraphs only.
2. Inventing numbers to satisfy pass 1: that is fabrication and a red line. Mark the gap for the author instead.
3. Rewriting already-passed paragraphs in pass 2: the change adds risk without need. Lock paragraphs that cleared the check.
4. Blowing the noise budget with colloquial insertions: "sounds human" turns into "sounds sloppy". Keep at most 2 colloquialisms per 1,000 words and one rhetorical question.
5. Chasing every metric into the target at all costs: some metrics are already in range; do not touch them. Only fix what is in a high-risk zone.
6. Editing metrics by feel: estimates drift; thresholds are compared with scanner output only. Run `scan_ai_signals.py --compare`.
7. Continuing after over-rewriting: over the 0.70 paragraph CV or 0.90 burstiness zone means too choppy. Roll back to the prior draft and redo the pass.
8. Doing a fourth pass on a paragraph stuck after two rounds: further wording changes rarely help. Diagnose missing content or drop the paragraph.
9. Changing the conclusion direction to make sentences flow better: that is a new paper. Fidelity checks forbid it; reorder within the argument only.
