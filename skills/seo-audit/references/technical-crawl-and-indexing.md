# Technical Crawlability and Indexing

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| title-tags.md and local-seo.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Title and description rules, local signals | Verified (package internal) | 2026-12-18 |
| Search Essentials and crawling guidance | search documentation | Google Search Central | not re-read this session | Indexing, robots, canonical, sitemaps, JS rendering | Name-level only | 2026-12-18 |
| Crawl audit fixture | package example | 银橙AI | 2026-12-18 | 1,200-URL site with 86 duplicate variants | Illustrative fixture | 2026-12-18 |

## 1. Indexability gate

A URL can rank only if it is crawlable and indexable. Check in this order: robots.txt does not disallow the path; the page returns 200; no meta robots or X-Robots-Tag noindex; a canonical points to a URL that returns 200 and is itself indexable; the page is linked from at least one crawlable internal link; the sitemap lists the canonical URL, not redirects or blocked variants. Fix the gate before optimizing content: a perfect title on a noindexed page earns nothing.

## 2. Technical inventory

| Element | Pass condition | Common failure |
|---|---|---|
| robots.txt | Allows key templates and assets; sitemap location declared | Blocks CSS/JS or an entire section by accident |
| XML sitemap | Only 200, canonical, indexable URLs; under 50k URLs and 50 MB uncompressed per file | Contains redirects, 404s and noindex pages |
| Canonicals | Self-referencing on unique pages; one absolute canonical per page | Parameter variants canonicalize to each other in a loop |
| Redirects | 301 or 308 for permanent moves; one hop; chain under 3 hops | Mixed 302s, redirect chains, redirect loops |
| Status codes | Unknown URLs return 404 or 410 consistently | Soft 404 returns 200 with "not found" content |
| JS rendering | Main content and links exist in server HTML or render reliably | Infinite scroll with no crawlable pagination or links |
| hreflang | Reciprocal language-region pairs, self-inclusive, absolute URLs | Missing return tags; x-default absent or inconsistent |
| Pagination | Sequence of URLs with self-canonical or planned canonical | Page 2 canonicalized to page 1 and dropped from index |

## 3. Diagnosis sequence

Start with Search Console page indexing report and sitemap status, then run a crawl of a representative template sample, then compare server log hits for Googlebot against the sitemap. Segment by template: one template with 200 wasted URLs explains a site-level "discovered, not indexed" warning better than a global claim. Check Core Web Vitals and mobile usability only after indexability is clean; they help ranking and experience but cannot compensate for pages that cannot be indexed.

## Worked Example

A 1,200-URL site has 860 indexed pages, 240 "crawled, not indexed" and 100 excluded by noindex or redirect directives. Crawl finds 86 parameter variants (`?sort=`, `?utm=`) returning 200 with self-canonical, an XML sitemap listing 1,380 URLs including 180 redirects, and one template blocked in robots.txt while its CSS is also blocked. Fixes: canonical parameter variants to the clean URL, regenerate the sitemap from indexable canonicals only, unblock the CSS, and reduce the pagination canonical to self. Two weeks after deploy, indexable URLs settle at 1,040 and "crawled, not indexed" falls to 54; the remaining 54 are thin location pages queued for content enrichment.

## Common Misjudgments

1. Starting with keyword optimization before checking noindex and canonical tags. Traffic cannot recover from a title rewrite if the page is not indexable.
2. Canonicalizing pagination page 2 and beyond to page 1. That can remove deep listings from the index and hide long-tail items.
3. Blocking CSS or JS to "save crawl budget". Search engines need them to render the page and may evaluate a different layout from users.
4. Adding hreflang tags without return links. Non-reciprocal annotations are ignored; each language version must reference all others and itself.
5. Using robots.txt to remove a page already indexed. Blocking stops crawling, not indexing; use noindex or a redirect, then remove the block after deindexing if needed.
6. Treating a 302 as a permanent redirect. Signals and URLs may consolidate differently; use 301/308 for permanent moves and confirm.
7. Relying on an XML sitemap to fix discovery for orphan pages. A sitemap helps, but internal links are the stronger discovery signal; link important pages from the site architecture.
