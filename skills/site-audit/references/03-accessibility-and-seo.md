# Accessibility and SEO Audit Checks

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| audit-scorecard.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | Six dimensions, check codes, scoring | Verified (package internal) | 2026-12-18 |
| WCAG 2.2 and Search Essentials | standards and guidance | W3C / Google Search Central | not re-read this session | POUR criteria, crawl and index rules, helpful content | Name-level only | 2026-12-18 |
| Accessibility and SEO fixture | package example | 银橙AI | 2026-12-18 | 10-page audit sample | Illustrative fixture | 2026-12-18 |

## 1. Accessibility spot-check

Automated tools catch perhaps a third of issues; the audit combines a scan with manual checks on three templates (home, content page, form page).

| Check | Pass condition | Severity if failed |
|---|---|---|
| Document language | html lang matches primary language | Major on all pages |
| Page title and H1 | One descriptive title and one H1 per page | Major |
| Heading order | No skipped levels; headings used structurally | Minor to major |
| Keyboard path | All controls reachable in logical order; focus visible | Blocker on interactive flows |
| Forms | Visible labels, errors linked to fields, focus moved to error | Blocker |
| Images | Informative images have meaningful alt; decorative have empty alt | Major |
| Contrast | Text 4.5:1, large text and essential icons 3:1 | Major |
| Motion | Reduced-motion respected; no auto-playing sound or unstoppable motion | Major |
| Zoom/reflow | 200% zoom and 320 px width usable without horizontal scroll | Major |
| Dialogs and menus | Focus trapped and restored; Escape closes | Blocker if broken |

## 2. SEO spot-check

Verify indexability first: status 200, no noindex, canonical resolves to the page itself or a clearly intended master, robots.txt allows the path, sitemap includes it. Then check title (unique, 30-60 characters or clear within pixel width), meta description (unique, useful, under roughly 160 characters), one H1, descriptive URLs, crawlable internal links, image alt, and structured data validity where used. Check for duplicate title tags and thin pages in the crawl sample; a site-wide template issue is worth more than isolated page fixes.

## 3. Scoring and reporting

Accessibility and SEO are two distinct dimensions in the scorecard; do not average a blocker form issue into a green overall score. Report blockers first with a page URL, the failed check, evidence (screenshot or console output) and the fix with owner. Separate template-level issues (fix once in the component) from content-level issues (fix in CMS). Re-audit the same pages after fixes and show before and after check results.

## Worked Example

Ten-page sample: 7 pages fail color contrast on muted gray body text (3.6:1 on white); the signup form has placeholder-only fields and no error association (blocker); two article pages share the same title tag; one page returns 200 but is noindexed due to a staging flag; three images have filename alt text such as `IMG_2041`. Fixes: darken the muted token to reach 4.6:1 in the design system, add labels and error linkage to the form component, rewrite the two duplicate titles and the three alts, remove the noindex flag. Re-audit passes 10/10 sampled pages on these checks; the report notes automated scan still flags two low-contrast icon colors for design review.

## Common Misjudgments

1. Treating an automated accessibility score as complete. Scanners miss focus order, dialog traps and meaningful alt quality; manual keyboard and screen-reader checks are required.
2. Averaging a blocker into the overall score. A broken signup form cannot be offset by good image alt coverage; blockers are pass/fail gates.
3. Fixing the same template issue page by page. If seven pages share a muted-text token, fix the token once and re-test all instances.
4. Checking SEO only on the homepage. Duplicate titles, thin content and canonical errors often cluster in article or filter templates.
5. Adding alt text that repeats the filename or says "image of". Alt should describe the information the image conveys in context, or be empty if decorative.
6. Forgetting staging noindex flags after launch. A site-wide noindex left on a template removes it from search; include it in launch checks.
7. Reporting issues without URLs, evidence or reproduction steps. Developers cannot fix "contrast is poor" without the page, selector and measured ratio.
