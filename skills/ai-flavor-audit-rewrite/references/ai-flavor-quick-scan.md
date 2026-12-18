# AI-Flavor Quick Scan

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Quick-scan rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Seven defect classes, scan route, three-level grading | Verified (package internal) | 2026-12-18 |
| humanization-playbook.md and platform-voice-guide.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | Rewrite actions and platform registers | Verified (package internal) | 2026-12-18 |
| Draft grading fixture | package example | 银橙AI | 2026-12-18 | Issues per 1,000 characters, light/medium/heavy split | Illustrative fixture | 2026-12-18 |

## 1. Seven high-frequency defects

| Code | Defect | Typical signal | What to mark |
|---|---|---|---|
| D1 | Template transitions | `值得一提的是`, `综上所述`, `由此可见`, `此外` stacked at paragraph starts | Phrase and paragraph number |
| D2 | Forced triad | Three parallel nouns or adjectives with no information gap (`创新、高效、安全`) | Whole span |
| D3 | Empty adjective | `极具潜力`, `意义重大`, `效果显著` with no number or fact | Span plus missing evidence |
| D4 | Vague attribution | `据悉`, `有专家指出`, `业内人士认为` with no named source | Span plus source status |
| D5 | Uniform sentence length | Every sentence within 6 characters of the mean; no short punch line | Sentence range |
| D6 | Zero person | No first/second person or stance in a genre that expects voice | Opening and closing paragraphs |
| D7 | Pseudo-contrast | Repeated `不是……而是……` / `不仅……更……` frames | Count and locations |

## 2. Scan route

Scan in reading order, not by keyword search alone: title and first two paragraphs, first sentence of every paragraph, all transitions, final two paragraphs, then full-body rhythm. Count issues per 1,000 characters so drafts of different lengths are comparable. Mark each issue with code, paragraph, exact excerpt and why it weakens the reader's trust.

## 3. Grading rule

| Grade | Condition | Action |
|---|---|---|
| Light | 3 or fewer issues and not clustered | Delete template phrases and inject voice in one pass |
| Medium | 4 to 8 issues, or clustered in opening/closing | Template removal, rhythm rebuild and concrete anchors in two passes |
| Heavy | More than 8 issues, or body rhythm is uniform throughout | Heavy process: outline rebuild first, or hand off to a deeper rewrite; label the risk |

Grade is based on density and location, not on a feeling that "it reads like AI". A long report with four issues spread across 3,000 characters is light; four issues stacked in the first 200 characters is medium.

## Worked Example

A 620-character product note has: D1 at paragraph 1 and 4 (2), D2 once ("fast, stable, secure"), D3 twice ("significant value", "broad prospects"), D4 once ("experts say"), D5 across six consecutive sentences of 21-24 characters, and D7 twice. Total 9 issues in 620 characters = 14.5 per 1,000, with D1 clustered at the opening and closing. Grade: heavy (more than 8 issues, rhythm uniform). The scan output lists each issue with paragraph number and recommends outline rebuild before sentence-level edits, because deleting phrases alone would leave the uniform rhythm and the unsupported claims.

## Common Misjudgments

1. Grading by total count without density. A 5,000-character report with eight issues is lighter than a 400-character social post with five.
2. Searching only for listed phrases. Uniform rhythm, zero person and stacked pseudo-contrast often survive a keyword-only scan.
3. Flagging every long sentence as AI-flavor. One long sentence that carries a qualification is healthy; the defect is uniform length, not length itself.
4. Treating vague attribution as a style issue only. It is also an evidence gap; mark it for source or deletion, not for a prettier paraphrase.
5. Deleting all connectives. Logical relations such as cause, contrast and condition still need words; the defect is empty transitions stacked at paragraph starts.
6. Skipping the title and closing. Those are the highest-visibility positions and the most common homes for template phrasing; always include them in the scan.
