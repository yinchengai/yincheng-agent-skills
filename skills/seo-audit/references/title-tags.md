# Title and Meta Description Rules

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Title and description rulebook | v1.0.2 | 银橙AI | 2026-12-18 | Length, keyword placement, uniqueness, snippet rules | Verified (package internal) | 2026-12-18 |
| local-seo.md, technical-crawl-and-indexing.md, content-intent-and-internal-links.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Local signals, crawlability, content intent | Verified (package internal) | 2026-12-18 |
| Tag audit fixture | package example | 银橙AI | 2026-12-18 | 120-page template and tag audit | Illustrative fixture | 2026-12-18 |

## 1. Title tag rules

Each indexable page has one unique title. Target roughly 50-60 characters or about 580 pixels so it is not truncated on common desktop results; put the primary topic and differentiator first, brand last if space allows. Match search intent: use the wording users search and the page answers, not a slogan. Avoid keyword stuffing, repeated brand names, all caps, clickbait and the same title across template pages. Template pattern: `Primary Keyword | Qualifier | Brand`; for location pages include the location name naturally; for product/category pages include category plus key attribute.

## 2. Meta description rules

Descriptions are not a ranking factor but affect click-through. Aim for roughly 120-160 characters (about 920 pixels), write a human summary with the page's promise and a soft call to action, include the primary phrase naturally, and keep each description unique. Do not duplicate the title; explain why the page is worth clicking. For product pages mention price range, key feature or benefit if true; for guides state what the reader will learn. Search engines may rewrite snippets, so the visible page must deliver what the description promises.

## 3. Headings and duplicates

One H1 per page that reflects the page topic; H2/H3 structure supports scanning. Priorities from audit: duplicate titles across many pages, missing titles, title-template bugs on pagination/filter pages, descriptions auto-generated from the same paragraph. For paginated pages, keep page 1 title clean and distinguish deeper pages with "Page 2" only if indexable; for filter pages, decide canonical/noindex rather than creating thousands of near-duplicate titles.

## Worked Example

A 120-page site audit finds: 22 blog pages share the default title "Blog | Acme"; 9 location pages use "Location | Acme"; meta descriptions absent on 60 product pages; one page title is 91 characters and truncated; H1 on pricing page is "Plans" while title is "Pricing". Fixes: template `{Topic} - {Category} | Acme` for blog with article-specific topic; location template `{Service} in {City} | Acme`; unique 140-character descriptions generated from each product's actual differentiator and checked manually; shorten long title; change pricing H1 to "Pricing and plans". Re-crawl shows 0 duplicate titles in the sample, titles within 60 characters for 93% of pages, descriptions unique for 96%. Click-through rate for pricing page rises from 3.1% to 4.0% over 8 weeks with impression volume stable; other factors not isolated, so marked as directional.

## Common Misjudgments

1. Writing titles for search engines with keyword lists. "Best cheap SEO services company India 2026" reads as spam and lowers trust; write for the searcher with keywords natural.
2. Using the same title template for every location or category page. Duplicate titles compete with each other; include the unique service/topic/location.
3. Judging length by character count only. Search results truncate by pixel width; Asian characters and wide glyphs differ; check in a snippet preview tool.
4. Treating meta descriptions as a ranking-optimization field. They influence click-through when shown; focus on accuracy and benefit, not keyword repetition.
5. Rewriting titles without checking the actual page content. A title that promises something the page lacks increases bounce and can be treated as misleading.
6. Ignoring search-intent shifts. A page titled "What is X" while the results are "best X tools" may rank poorly; align title and format with intent.
7. Changing titles and descriptions all at once and attributing CTR change to one factor. Record baseline and isolate template vs individual changes when possible.
