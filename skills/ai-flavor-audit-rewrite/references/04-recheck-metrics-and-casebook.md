# Reference 04 · Recheck Metrics and Rewrite Casebook

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's rewrite rubric | v1.0.1 | 银橙AI | 2026-12-18 | Post-rewrite scoring: five signals, pass ceiling, mandatory fails | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py | see skill | 银橙AI | 2026-12-18 | Field contract and blocking checks for rewrite deliveries | Verified (package internal) | 2026-12-18 |
| Typical AI-flavor thresholds | community practice | Editing references | not re-read this session | Working ranges for Chinese and English drafts | Name-level only | 2026-12-18 |

## 1. Five signals to count after rewriting

Metrics are for locating residue, not for proving a text "is human". Count them before and after on the same copy.

| Signal | How to count | Healthy direction | Red flag |
|---|---|---|---|
| Sentence-length spread | Split on sentence punctuation; record shortest, longest and standard deviation | Spread of 3x or more between median and longest; SD above 30% of mean | Almost every sentence sits within 6 characters of the mean |
| Template phrases | Count listed phrases per 1,000 characters | 0 to 1 per 1,000 | 4 or more, or clustered at openings |
| Connective density | Discourse markers per 100 sentences | Under 15 | 25 or more, especially `此外 / 其次 / 综上 / 由此可见` |
| Concrete anchors | Named numbers, dates, places, objects or actions per 500 characters | At least 2 where the genre allows | Zero in an allegedly "practical" piece |
| Voice markers | First/second person, judgments, admissions, direct address | Present in the register the platform allows | None in a first-person opinion piece |

All counts are computed on the body text only; strip titles, quotes, references and markdown syntax first.

## 2. Scoring and pass rule

Score each signal 0 (clean), 1 (residual), or 2 (unresolved), then sum: 0 to 3 is ready; 4 to 6 needs one more targeted pass; 7 or more returns to the rewrite stage. Two conditions override the score: invented facts or changed numbers fail immediately, and a conclusion that reverses the original claim fails immediately.

## 3. Three-pass recheck

1. **Mechanical pass**: run the five counts; highlight every phrase or sentence flagged.
2. **Diff pass**: compare against the preserved-constraints list; every number, name, quotation and logical direction must survive.
3. **Read-aloud pass**: read the opening three paragraphs and the ending at speaking pace; any sentence that sounds like a form letter gets one concrete rewrite.

## Worked Example

Illustrative fixture: a 436-character product note opened with three template phrases and ended with `综上所述，该方案意义重大，值得关注。`

| Signal | Draft | After rewrite | Action taken |
|---|---|---|---|
| Sentence length mean / SD | 48.4 / 4.1 | 37.5 / 15.8 | Split the 61-character middle sentence; added two 9-12 character sentences |
| Template phrases | 4 | 0 | Deleted two; replaced two with specific claims |
| Connective density | 33 per 100 sentences | 12 per 100 | Removed three stacked connectors |
| Concrete anchors | 0 | 5 | Pulled the two supplied dates, one price and two user actions from the source notes |
| Total score | 9 (rewrite) | 2 (ready) | Passed the diff check; no fact was added |

The numbers come from counting the fixture text by the rules above; they are an illustration, not a platform detection score.

## Common Misjudgments

1. Treating a low score as a guarantee of human authorship. The rubric detects template residue; it cannot certify provenance, and platform classifiers use signals outside the text.
2. Rewriting before counting. Without a baseline there is no evidence that the targeted defect moved, and the second pass tends to polish clean sentences while leaving the opening formula intact.
3. Adding vivid details that were not in the source to raise the "concrete anchor" count. That breaks the hard constraint against new facts; anchors must be pulled from supplied material or marked as hypotheses.
4. Cutting every long sentence. Uniform short sentences simply replace one rhythm with another; the target is mixed lengths, including at least one sentence long enough to carry a qualification.
5. Confusing discourse markers with logical connectives. Necessary `因为 / 但是` relations stay; the issue is stacked empty transitions such as `此外` and `综上所述` at paragraph starts.
6. Treating first-person pronouns as universally good. Formal notices and encyclopedic entries may forbid them; voice markers must follow the platform register guide.
7. Replacing a cliche with a near-synonym cliche (`具有重要意义` becomes `具有深远意义`). A template phrase needs deletion or replacement by a checkable statement, not a thesaurus swap.
8. Reporting the metric table without stating the sample basis. Always say which text was counted, how sentences were split, and that the figures describe this draft only.
