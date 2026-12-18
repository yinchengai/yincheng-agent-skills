# Exhibit Catalog, Appendix Templates and QA

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| 01-report-structure.md and 02-chart-and-layout.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | Section order, chart formatting, layout | Verified (package internal) | 2026-12-18 |
| Exhibit and source-note conventions | reporting practice | Financial reporting references | not re-read this session | Numbering, units, footnotes, version control | Name-level only | 2026-12-18 |
| Exhibit QA fixture | package example | 银橙AI | 2026-12-18 | 14-exhibit catalog and defect log | Illustrative fixture | 2026-12-18 |

## 1. Standard exhibit catalog

Number exhibits in order of first mention. A workable catalog for an equity valuation report:

| No. | Exhibit | Type | Source line |
|---|---|---|---|
| 1 | Company snapshot and share data | Table | Registry, filings, market data as of valuation date |
| 2 | Historical financials, 3 years | Table | Audited statements |
| 3 | Revenue bridge by segment | Waterfall | Management accounts |
| 4 | Peer set and trading multiples | Table | Market data, consensus where used |
| 5 | Selected multiple and implied EV | Table | Analyst selection |
| 6 | DCF assumptions and FCFF | Table | Model |
| 7 | WACC build-up | Table | Market inputs and peer beta |
| 8 | Sensitivity matrix | Heat table | Model |
| 9 | Enterprise-to-equity bridge | Table | Balance sheet and cap table |
| 10 | Scenario summary | Table | Model |
| 11 | Share price history | Line chart | Market data |
| 12 | Peer multiple scatter or bar | Chart | Exhibit 4 |
| 13 | Historical margin trend | Chart | Exhibit 2 |
| 14 | Cap table summary | Table | Registry and option ledger |

Every exhibit gets a title, a unit line ("USD millions unless stated"), a source note, and a note date. Charts show units on the axis and label the last data point; do not rely on the caption for units.

## 2. Appendix contents

The appendix holds: full financial statements; assumption register with basis and falsifier; peer company list with selection rationale; DCF calculation detail; sensitivity tables; cap table and option details; data sources with access dates; qualifications and limiting conditions. The main body cites the appendix by exhibit number rather than duplicating the whole table.

## 3. QA before delivery

Check that every number in the text appears in an exhibit or the appendix; every exhibit is referenced in the text; share counts and dates match across text, tables and model; units and currencies are consistent; acronyms are defined at first use; the table of contents page numbers match after the final layout; the file name carries the version and date. Run one independent reviewer through the "numbers only" pass, then a second through the "narrative only" pass.

## Worked Example

A draft with 14 exhibits fails QA on four items: Exhibit 7 WACC is cited in the text as 9.6% while the model outputs 10.0%; Exhibit 9's cash line is three days older than the valuation date; Exhibit 11 has no unit or date on the axis; the appendix peer list contains 7 companies while Exhibit 4 shows 6. All four are fixed before release, and the QA log records the check, the correction and the reviewer initials. The final PDF file name includes the valuation date and version.

## Common Misjudgments

1. Treating exhibits as decoration and putting unique numbers only in the prose. If a number is not in an exhibit or appendix, a reviewer cannot trace it.
2. Using screenshots of spreadsheets with gridlines, truncated headers and hidden rows. Rebuild the exhibit as a clean table; screenshots leak formula errors and look unfinished.
3. Letting auto-numbering break after inserting a new exhibit. Update all cross-references and re-check the table of contents and in-text citations.
4. Omitting source dates for market data. A share price or peer multiple without a timestamp is not reproducible and can differ materially across dates.
5. Putting a negative number in parentheses without a legend. State whether parentheses mean negative or a note reference, and keep one convention throughout.
6. Mixing units in one column (thousands in one row, millions in another). Units belong in the column header or exhibit title, and every row follows it.
7. Circulating a PDF without a version in the file name. Recipients cannot tell which draft they reviewed; include date and version and retire old files.
