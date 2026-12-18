# Charts, Tables and Document Layout

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Chart and layout rulebook | v1.0.2 | 银橙AI | 2026-12-18 | Chart selection, formatting, document layout | Verified (package internal) | 2026-12-18 |
| 01-report-structure.md, 03-valuation-bridge-and-assumptions.md, 04-exhibits-and-appendix-templates.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Report chapters, bridge, exhibits | Verified (package internal) | 2026-12-18 |
| Layout fixture | package example | 银橙AI | 2026-12-18 | Four exhibits with formatting notes | Illustrative fixture | 2026-12-18 |

## 1. Choose chart by question

| Question | Chart | Avoid |
|---|---|---|
| How has revenue changed over years? | Column or line with values labeled | 3D charts, truncated y-axis without note |
| What drives revenue change? | Waterfall or stacked bars | Pie chart with many slices |
| How does the company compare with peers? | Scatter (growth vs margin) or ranked bar | Unlabeled bubble sizes |
| How sensitive is value to two inputs? | Heat table / matrix | Rainbow colors with no legend |
| How does enterprise value become per share? | Waterfall or bridge table | Sankey diagram for simple arithmetic |
| What is the range of outcomes? | Range bar with base marker | Single point on an axis without range |

## 2. Formatting rules

Every exhibit has a number, title, unit line, source note and date. Label axes and units; do not rely on the caption for units. Label the last data point or key data points directly on line charts; show zero baseline for bar charts. Limit series to 4-6 per chart; use direct labels and consistent colors across the document. Tables: right-align numeric columns, align decimals, bold the base case cell in sensitivity tables, keep one unit and currency per column.

## 3. Page layout

Use a single column for narrative, generous margins (2.0-2.5 cm), 11-12 pt body text and a clear hierarchy: chapter title, section heading, body, exhibit. Keep tables and their titles on the same page; repeat table headers on page breaks. Page numbers, footer with report title/version and a table of contents with accurate page references. Use consistent spacing; do not shrink fonts to force content onto a page.

## Worked Example

Report with four exhibits: Exhibit 2 revenue by segment (stacked columns 2024-2028, USD millions, segments 4 colors plus direct labels); Exhibit 5 peer scatter (x = revenue growth 8-25%, y = EBITDA margin 10-30%, six peers, company highlighted, axis labels with units); Exhibit 8 sensitivity matrix (5 x 5 heat table, base cell bold, legend shows EV in USD millions); Exhibit 9 EV-to-equity bridge table (waterfall-like rows from EV 542.7 to per-share 26.1). All charts use the same color assignments per segment; table headers repeat on the appendix page break.

## Common Misjudgments

1. Using 3D or decorative charts. They distort values and add no information; use flat charts with clear axes.
2. Starting a bar chart's y-axis above zero without a break symbol. Differences look exaggerated; either start at zero or mark the truncation clearly.
3. Putting a 12-slice pie chart in a report. Readers cannot compare similar slices; use a sorted bar chart or group small slices.
4. Changing color meaning between exhibits. Segment A is blue on one chart and orange on the next; keep one palette legend throughout.
5. Putting units only in the paragraph above. Each exhibit needs its own unit line; appendix exhibits are read out of context.
6. Mixing too many fonts or font sizes. A clean hierarchy of two or three text levels reads better than decorative headings.
7. Forgetting table-of-contents and design pagination after edits. Page numbers drift when charts move; regenerate and check the TOC before exporting.
