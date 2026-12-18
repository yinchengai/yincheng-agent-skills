# Seven-Category Fidelity Checklist

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Fidelity checklist rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Seven categories, diff set, verification table | Verified (package internal) | 2026-12-18 |
| 02-disclosure-template.md, 03-math-units-and-terminology.md, 04-diff-log-and-reviewer-response.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Disclosure format, math/terms, diff log | Verified (package internal) | 2026-12-18 |
| Fidelity fixture | package example | 银橙AI | 2026-12-18 | Methods paragraph rewrite audit | Illustrative fixture | 2026-12-18 |

## 1. Seven categories

Check every rewrite against the source in this order: **(1) numbers**: values, dates, percentages, ranges, sample sizes; **(2) units and dimensions**: unit labels, conversions, per-time-period basis, currency; **(3) formulas and symbols**: equations, variable names, subscripts, signs, operators; **(4) technical terms**: terminology, acronyms, defined terms, proper nouns; **(5) citations and references**: author/year, page, DOI/URL, citation placement; **(6) figure/table numbering**: cross-references match exhibit numbers; **(7) conclusion direction**: claims, qualifiers, comparison direction and strength. For each item record `match`, `deviation` or `not applicable` with a short note; a deviation needs explanation and user decision.

## 2. Diff set and severity

List every changed item in the diff set: before, after, category, location and reason. Classify severity: critical (changes meaning, number, direction or citation identity), major (alters technical precision or quantifier), minor (stylistic wording with same meaning), note (punctuation). Critical and major must be resolved or explicitly approved before delivery; minor and note items may be summarized by count.

## 3. Verification table format

Use a table with columns: category, source item, rewritten item, status (`match`/`deviation`/`not applicable`), evidence/location, action. Do not mark a category as "match" without comparing the actual source and rewrite; "not applicable" must state why (for example, "no equations in source"). Run the checklist twice: once by the rewriter right after editing, once by a second reader or after a break, focusing on critical items.

## Worked Example

Source methods paragraph: "Samples were collected from 120 participants (60 per group) over 14 days; the response rate was 72.5%." Rewrite: "We recruited 120 participants (60 in each group) and collected responses over two weeks; 87 participants responded (72.5%)." Check: numbers 120, 60 per group, 72.5%, 87 (120 x 72.5% = 87) all match; unit "14 days" became "two weeks" (match); no formula; terms "participants", "groups" unchanged; no citation; no figure reference; conclusion direction unchanged ("collected"). One deviation: "we recruited" introduces first-person voice not present in source, classified minor style; user approved. Verification table has 7 rows: 5 match, 1 match with unit restatement, 1 minor deviation approved.

## Common Misjudgments

1. Checking only numbers and ignoring term precision. Replacing a technical term with a near-synonym can change meaning in medical, legal or engineering text.
2. Converting units silently. If 14 days becomes two weeks, note the conversion; if a rate changes basis, recalculate throughout.
3. Treating 87/120 = 72.5% as a new fact. Derived values should be labeled derived and checked against source; if they conflict, find the source of the discrepancy.
4. Marking a category "not applicable" without checking. A paragraph may contain a citation or table reference you missed; state why it is not applicable.
5. Summarizing deviations without locations. The user cannot verify or decide without the exact sentence; include section and paragraph/line.
6. Treating a qualifier change as stylistic. "May be associated with" to "causes" is a critical change in claim strength, not a minor edit.
7. Running the checklist only by the rewriter. Authors overlook their own changes; a second pass or reading against the source side-by-side catches more.
