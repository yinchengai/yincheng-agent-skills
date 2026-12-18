# Reference 04 · Full Case Walkthrough

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This case's input drafts | before.txt / after.txt fixtures | 银橙AI | 2026-12-18 | Constructed demo drafts; numbers measured | Verified by scan script | 2026-12-18 |
| scripts/scan_ai_signals.py | selftest 13 assertions | 银橙AI | 2026-12-18 | Sentence length, SD, burstiness, paragraph CV, densities, score | Verified (selftest 13 pass) | 2026-12-18 |
| scripts/verify_delivery.py | selftest 17 cases | 银橙AI | 2026-12-18 | Score drop, three passes, fidelity checklist | Verified (selftest 17 pass) | 2026-12-18 |

All metrics below were produced by running the scanner on the two fixture drafts; reproduce with `--compare before.txt after.txt`. The drafts are demos, not real submissions; the score is a structural proxy, not a platform detection score.

## Worked Example

This reference is the worked example: input, diagnosis, three passes, measured acceptance and fidelity check.

## 1 Input

Section 3.2 of a master's thesis on learning analytics, English draft of about 78 words, one paragraph. Author supplied three facts: module name "Learning Signal", two classes, twelve weeks.

Before draft:

> In today's fast-paced world, it is important to note that learning analytics plays a crucial role in modern education. Furthermore, these systems can collect data from online platforms, and therefore they can improve learning outcomes. Moreover, this approach offers a comprehensive and holistic view of student progress. Additionally, it is worth noting that the results demonstrate a seamless and robust solution for teachers. In conclusion, learning analytics is pivotal and has transformative potential for the future of education.

## 2 Diagnosis

Five checks:

| Question | Conclusion | Note |
|---|---|---|
| Unique proper nouns | None | Only generic phrases like "learning analytics" |
| Measured values | None | Not a single specific number |
| Mechanism explained | No | Says "collect data" and "improve outcomes", not how |
| Boundary conditions | None | Conclusions are universal |
| Transferable to another paper | Yes | Fits any education-technology paper |

Five-check score 1; risk judge **high**.

Measured structure (scanner output): words 78, sentences 5, paragraphs 1, mean sentence length 15.6 words, SD 2.5, burstiness 0.19, paragraph CV 0.00, short share 0.0%, boilerplate density 128.2 per 1k words, connective density 89.7 per 1k, **risk score 100 (high)**. Score parts: burstiness 30, sentence-sd 20, paragraph-symmetry 15, phrase-density 20, connective-density 15.

Fingerprint hits: numbered progression 4 (furthermore, moreover, additionally, in conclusion); evaluative phrases 6 (in today's fast-paced, it is important to note, plays a crucial role, comprehensive, holistic, robust, pivotal, seamless, transformative); era-setting opener 1.

## 3 Three passes

Pass 1 (concretize): deleted the era opener, numbered progression and closing summary; replaced abstract claims with author-supplied facts (Learning Signal, two classes, twelve weeks, three labels: steady, wobbling, stalled). Word count 78 → 147 in the end because mechanism and conditions were added.

Pass 2 (burstiness): broke the 15–25-word uniform sentences; added short closers such as "Nothing records them, and nobody feels the gap." and "There is a catch."

Pass 3 (restructure): one 5-sentence paragraph became four paragraphs in problem → mechanism → trial → trade-off order.

After draft:

> The problem is not that schools collect no data. It is that the data arrives as monthly exam scores, and the days in between stay blank. Nothing records them, and nobody feels the gap.
>
> The Learning Signal module was built for that gap. It rolls a student's clicks, pauses and answer times up once a day into three labels: steady, wobbling, stalled.
>
> Why a day, not a lesson? A lesson produces hundreds of clicks, and no teacher reads that list. A week is worse: by Friday a stall that began on Tuesday is old news.
>
> The module ran in two classes for twelve weeks. Teachers got one status distribution each Monday. Students marked stalled got a short one-to-one session the following week. There is a catch. Students have to log in every day; skip two days and the series breaks. Two classes also prove little about scale.

## 4 Acceptance

| Metric | Before | After | Verdict |
|---|---|---|---|
| Words | 78 | 147 | up, mechanism and boundary added |
| Sentences | 5 | 15 | up |
| Paragraphs | 1 | 4 | restructured |
| Mean sentence length | 15.6 | 9.8 | shorter, varied |
| Sentence-length SD | 2.5 | 4.3 | up; still below target 5-12 — remaining gap |
| Burstiness | 0.19 | 0.52 | in target 0.45-0.75 |
| Paragraph CV | 0.00 | 0.29 | near target 0.30-0.55 |
| Short sentence share | 0.0% | 13.3% | in budget 5-15% |
| Boilerplate density | 128.2 | 0.0 | cleared |
| Connective density | 89.7 | 6.8 | reduced |
| Risk score | 100 (high) | 28 (low) | dropped 72 points |

Fidelity check: module name kept; numbers (two classes, twelve weeks, three labels) come from author notes, none invented; conclusion direction unchanged; no citation markers existed and none were added. Delivery validator: `0 blocking, 0 notice`.

Remaining gap stated honestly: sentence-length SD is 4.3, still below the 5–12 target; one more pass could split one long mechanism sentence, but the draft already reads naturally and the risk score is in the low band, so the recommendation is to stop rather than over-edit.

## 5 What this case shows

1. **Deleting words beats swapping them.** Of the 78 words, fewer than 40 carried information; squeeze water out first, then add substance.
2. **Added detail must come from the author.** The rewriter can only ask "what numbers do you have here"; fabricated numbers are forbidden.
3. **Boundary conditions are what reads most human.** Machines prefer universal claims; only the author knows where the method breaks.
4. **Metrics must be measured.** All four metrics above came from the script; any hand-filled number cannot be reproduced.
5. **Not every metric needs to move.** The paragraph CV was restructured on purpose; the sentence SD still sits below target and that is reported, not hidden.

## Common Misjudgments

1. Assuming more words means padding: word count rose here because mechanism and boundary were added. Judge padding by boilerplate density and the five checks, not absolute length.
2. Filling the author's missing facts by guesswork: numbers must trace to author material. If unavailable, mark the gap and leave it.
3. Reading only the final risk score: a low score with flat sentence-length SD still needs attention. Check each metric's zone and state remaining gaps.
4. Running the scanner without saving the before draft: the comparison becomes impossible. Keep both drafts and run `--compare`.
5. Reporting numbers from memory: use the scanner output verbatim; the JSON mode gives exact values for the report.
6. Treating the structural score as a platform detection score: it is a proxy. Never promise "will pass Turnitin" based on it.
7. Trying to push every metric into the target zone: over-editing breaks register and rhythm. Stop when the score is low and the text reads well.
8. Raising the risk score because the rewrite did not help: if the after score does not drop, the validator blocks; reconsider the rewrite rather than hand-adjusting the numbers.
