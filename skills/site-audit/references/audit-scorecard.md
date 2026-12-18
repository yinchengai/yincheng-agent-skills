# Site Audit Scorecard and Check Codes

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Scorecard rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Six dimensions, scoring formula, check codes, report template | Verified (package internal) | 2026-12-18 |
| 02-performance-and-technical.md, 03-accessibility-and-seo.md, 04-conversion-and-trust.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Performance, accessibility/SEO, conversion/trust checks | Verified (package internal) | 2026-12-18 |
| Score fixture | package example | 银橙AI | 2026-12-18 | Six-dimension scoring example | Illustrative fixture | 2026-12-18 |

## 1. Six dimensions and weights

| Dimension | Weight | Example checks |
|---|---|---|
| SEO | 20% | Indexability, titles, canonicals, sitemap, structured data, internal links |
| Accessibility | 20% | Landmarks, keyboard path, focus, labels, alt text, contrast, motion |
| Responsiveness | 15% | Viewport, no horizontal scroll at 320 px, touch targets, reflow, 200% zoom |
| Performance | 20% | LCP <= 2.5 s, CLS <= 0.1, INP <= 200 ms, caching, compression, image/font weight |
| Visual consistency | 10% | Tokens, spacing, type scale, component states, cross-page alignment |
| Structure / document quality | 15% | Valid HTML semantics, heading order, meta/language, broken links, legal/trust pages |

Weights are defaults; adjust to engagement type only in the plan and state the change. Each dimension is scored 0-10 from individual checks, then total = sum(score x weight), scaled to 100.

## 2. Check codes and severity

Use stable codes such as `SEO-01` (noindex on key page), `SEO-05` (duplicate title), `A11Y-02` (missing form label), `A11Y-04` (low contrast), `RESP-03` (horizontal overflow), `PERF-02` (LCP over threshold), `VIS-01` (off-token color), `STR-02` (skipped heading level). Severity: **P0 blocker** (blocks task, legal/accessibility gate, sitewide SEO loss); **P1 major** (measurable harm across templates, causes abandonment or ranking loss); **P2 minor** (local annoyance, polish). Each check record includes URL or template, measured value, evidence, affected scope and recommended fix.

## 3. Scoring and report format

Dimension score starts at 10; each P0 subtracts 3, P1 subtracts 1.5, P2 subtracts 0.5, floor at 0, with a per-check cap (for example no single check drops a dimension more than 3 points). Report structure: scope, method, sample list, dimension score table with weights, total score, P0/P1/P2 fix list ordered by impact, before/after comparison plan, and explicit script boundary (automated checks vs manual review). Never give a green total when a P0 remains; show a gate status separately.

## Worked Example

Sample of 10 pages across four templates. Scores: SEO 6.0 (two P1, two P2), Accessibility 5.0 (one P0 form label), Responsiveness 8.5 (one P2 tap target), Performance 6.5 (two P1 LCP/CLS), Visual 8.0 (two P2), Structure 7.5 (one P1). Total = 6.0x0.20 + 5.0x0.20 + 8.5x0.15 + 6.5x0.20 + 8.0x0.10 + 7.5x0.15 = 1.20+1.00+1.275+1.30+0.80+1.125 = 6.70 -> 67/100. Gate status: blocked by one P0 (form label on signup template). P0 fix first, then P1 items: two template SEO fixes (duplicate title, missing canonical), LCP hero optimization, CLS dimension fix. Re-audit after fixes targets 80+ with P0 = 0.

## Common Misjudgments

1. Blending a P0 blocker into a green score. A signup form inaccessible to keyboard users cannot be offset by good performance; gate status is separate.
2. Counting issues without weighting by template scope. One template fix on 400 pages is worth more than 20 one-off page issues; report affected URLs/templates.
3. Scoring every check equally. A missing lang attribute and an imperfect meta description are not equal; use stated weights and severity.
4. Comparing scores across sites without identical methods. Different sample sizes and check sets make totals incomparable; publish the method.
5. Presenting automated scan output as the full audit. Automated tools cover only part of accessibility, visual consistency and content quality; manual checks are required.
6. Giving fixes without evidence or URLs. Developers cannot verify or reproduce; each recommendation needs page, selector or URL, measured value and expected result.
7. Re-auditing different pages after fixes. Use the same sample plus changed templates, so before/after numbers compare like with like.
