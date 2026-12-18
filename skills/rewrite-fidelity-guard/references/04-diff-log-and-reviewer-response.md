# Diff Log, Reviewer Response and Version Record

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| 01-fidelity-checklist.md and 02-disclosure-template.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | Seven-category checklist, four-part disclosure | Verified (package internal) | 2026-12-18 |
| Revision tracking practice | editorial workflow | 银橙AI | 2026-12-18 | Change log fields, response labels, version tags | Verified (package internal) | 2026-12-18 |
| Diff log fixture | package example | 银橙AI | 2026-12-18 | Methods paragraph rewrite with three reviewer comments | Illustrative fixture | 2026-12-18 |

## 1. Change log structure

Every rewrite delivers a change log with one row per substantive edit: location (section and paragraph or line), before excerpt, after excerpt, category (clarity, structure, terminology, equation, citation, other) and reason. Copy edits that do not change meaning can be grouped into a single row per section, but numerical, equation, citation and conclusion changes always get their own row. Trivial punctuation sweeps do not need line-by-line rows; say "punctuation normalized" with the scope.

## 2. Reviewer response matrix

When a reviewer (advisor, editor, client) returns comments, answer each in a table: comment ID, comment summary, response label (`accepted`, `partially accepted`, `declined`, `clarification needed`), change made and location. A declined comment states the reason with reference to the source or constraint, not a preference. A partially accepted comment separates what changed from what did not. Never leave a comment unaddressed; if it is out of scope, say so and record the scope boundary.

## 3. Version record and unresolved items

Each delivered version carries a version tag, date, author, source version it was based on and a one-line summary of changes. Keep prior versions accessible; do not overwrite the file the reviewer already annotated. The final section lists unresolved items: facts the author could not verify, citations missing page numbers, terminology decisions awaiting confirmation, and any deliberate departures from the source. Each item names an owner and what evidence would close it.

## Worked Example

Rewrite of a methods section receives three reviewer comments. Comment 1: "Define SNR at first use" -> accepted; added definition and acronym expansion, logged at section 2.4 paragraph 1. Comment 2: "Why change 'significant' to 'substantial' in the results?" -> declined; the source reported a 0.4% difference with no statistical test, so "significant" was unsupported and "substantial" is also too strong; final wording is "a 0.4 percentage point difference" with a note that no significance test was reported. Comment 3: "Can you also rewrite the conclusion?" -> clarification needed; the brief covered methods only, so the response asks whether to extend scope and notes it in unresolved items. The version tag moves from v1 to v2 and the change log has four rows.

## Common Misjudgments

1. Returning only the clean rewrite without a change log. Reviewers cannot see what moved, and trust drops on a document with equations or numbers.
2. Marking a reviewer comment "done" without saying where. The reviewer has to search the document; include the section and paragraph or line.
3. Accepting every comment to keep the peace, including ones that introduce errors. Reviewer comments can be wrong; decline with a reason tied to the source.
4. Overwriting the reviewer's annotated file. Keep a separate working copy and version the output; annotated originals are part of the audit trail.
5. Grouping a changed number under "minor edits". Numerical changes need their own row with before and after values and an explanation.
6. Leaving unresolved items out of the delivery because they look unfinished. Hiding them damages credibility more than naming them with an owner.
7. Using dates or "final" in file names as the version system. Use a sequential version and link each to its source version and date.
