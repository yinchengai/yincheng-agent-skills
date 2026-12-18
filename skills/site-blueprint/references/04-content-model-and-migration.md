# Content Model, Templates and Migration

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| site-blueprint-playbook.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | Site types, page inventory, URL and nav conventions | Verified (package internal) | 2026-12-18 |
| Content modeling practice | content strategy | CMS references | not re-read this session | Content types, fields, template mapping, redirects | Name-level only | 2026-12-18 |
| Migration fixture | package example | 银橙AI | 2026-12-18 | 64 legacy URLs mapped to 41 new URLs | Illustrative fixture | 2026-12-18 |

## 1. Define content types and fields

Each content type has a purpose, required fields, optional fields, relationships and validation rules. Example types: Page (title, slug, meta description, hero heading, body blocks, CTA reference), Case Study (client, industry, challenge, outcome metrics, quote, logo, services used), Article (title, slug, author, reviewer, publish date, updated date, topic, body), Person (name, role, bio, credentials, photo alt). Fields hold structured data the template needs; do not create a generic "body HTML" field for pages that need reusable cards or structured data. Use references for CTAs and authors so one change propagates.

## 2. Template mapping

Map every legacy page or URL to a new URL and template before writing content. The migration table has: old URL, old page type, action (keep, redirect, merge, retire), new URL, template, owner, status. One new page may absorb three old pages; record the merge and redirect each old URL to the new canonical. Never redirect a group of URLs to the homepage as a shortcut; it wastes link equity and confuses users.

## 3. Migration QA

Before launch, crawl the staging site and the old site: every old URL must resolve to a 200 new page or a single-hop 301 to the new URL; no redirect chains or loops; internal links point to final URLs; canonical tags, sitemaps and robots are updated; analytics and conversion events fire on the new templates; forms route to the right inbox or CRM; structured data validates. After launch, monitor 404 reports, Search Console coverage and organic entrances by template for 4-6 weeks. Keep the redirect map for at least two years.

## Worked Example

Legacy site has 64 URLs: 41 kept with new templates, 14 merged into 6 new pages, 6 retired (404) because they had no traffic and no legal need, 3 old landing pages redirected to campaign pages. Every changed URL gets a single-hop 301 in the redirect table. Staging crawl finds five internal links still pointing to old `/services.html` URLs; they are updated to the new paths. After launch, the 404 report shows two broken image paths from a retired page; both fixed within a day. At six weeks, organic entrances are 9% above the pre-migration baseline after adjusting for seasonality, with no template losing more than its share of the merged pages.

## Common Misjudgments

1. Modeling pages as a single free-form HTML blob. Templates then cannot render cards, authors or schema consistently, and editors copy layout markup by hand.
2. Mapping only pages with traffic. Low-traffic pages may still be linked from external sites or contain legal records; at minimum redirect them or mark them retired explicitly.
3. Redirecting everything to the homepage. Users and search engines lose the destination context; redirect to the closest equivalent page or a relevant hub.
4. Launching before forms and analytics are tested. A new template can look fine while its form posts to an old inbox or its conversion event never fires.
5. Forgetting redirects for PDFs and images. Old documents and images linked externally are common 404 sources; include all file types in the redirect map.
6. Deleting old content before the redirect map is validated. Keep a temporary archive until the crawl confirms every URL resolves.
7. Never re-auditing after launch. Redirect chains, 404s and canonical errors can surface weeks later; schedule a 30-day and 90-day check.
