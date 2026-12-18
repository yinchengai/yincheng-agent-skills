# Information Architecture and Navigation

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| site-blueprint-playbook.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | Positioning questions, site type patterns, URL and nav rules | Verified (package internal) | 2026-12-18 |
| Information architecture practice | UX practice | IA references | not re-read this session | Hierarchy, labeling, navigation patterns, card sorting | Name-level only | 2026-12-18 |
| Sitemap fixture | package example | 银橙AI | 2026-12-18 | 38-page site with depth limits | Illustrative fixture | 2026-12-18 |

## 1. Hierarchy and depth

Build a content inventory first: every page, its purpose, owner, template and primary audience. Group pages by user task, not by internal department. Every important page should be reachable within three clicks from the homepage; an important page buried at depth five is effectively invisible. Top navigation holds 4-7 items; if the org wants twelve, move secondary items to footer or a hub page. Navigation labels use the visitor's words, checked against search queries and support tickets, not internal project codenames.

## 2. URL and navigation rules

| Element | Rule | Example pattern |
|---|---|---|
| URL path | Lowercase, hyphen-separated, stable, readable; no dates or IDs when avoidable | `/pricing/`, `/blog/seo-audit/` |
| Breadcrumbs | Show hierarchy on detail pages; link each ancestor; current page plain text | Home > Blog > SEO audit |
| Primary navigation | One level visible; dropdowns keyed by task, open on click and keyboard | Product, Solutions, Pricing, Resources |
| Utility navigation | Login, docs, status and contact in consistent top-right area | Separate from primary nav |
| Footer | Company, legal, social, contact and major site links | Every important page reachable |
| Search | Present when content exceeds roughly 50 pages; results grouped by type | Useful on large blogs and docs |
| Facets and filters | Only if content has real variation; canonical strategy defined | Avoid duplicate indexable combinations |

## 3. Labels and user testing

Run a tree test with 5-10 representative users before launch: give them three real tasks and ask where they would click. If fewer than 70% choose the right branch for a task, rename the label or move the item. Card sorting works when creating a taxonomy from scratch; tree testing validates a proposed hierarchy. Keep the sitemap as a shared diagram with page status (new, keep, merge, retire) and owner.

## Worked Example

A 38-page site for a B2B service business: primary nav has Services, Industries, Work (case studies), Resources, Pricing, About. Services lists four service pages; Industries lists three; Resources contains blog index, guides hub and FAQ. All 12 money pages sit at depth 2. A tree test with six users on "I need help preparing for an audit" sends 2/6 directly to Audit service, 3/6 to Resources, 1/6 to Pricing. The label "Services" is changed to "What we do" and the audit service card is added to the Resources hub; the next tree test routes 5/6 to the right page. URL paths stay category-based (`/services/audit-prep/`); the navigation label change does not require a URL change.

## Common Misjudgments

1. Organizing the site around the company's internal departments. Visitors search by problem or task; internal names like "Solutions" and "Capabilities" are too vague to route them.
2. Hiding pages under a "Resources" catch-all with no sub-navigation. A hub that mixes blog posts, guides, FAQs and announcements without grouping makes users hunt.
3. Changing URLs during a label revision. A nav label change does not require a URL change; changing live URLs breaks links and rankings unless redirects are planned.
4. Using dropdown menus that open only on hover. Keyboard and touch users cannot reach the submenu reliably; use clickable disclosure buttons with keyboard support.
5. Adding a site search engine to a 20-page site. Without enough content, search returns thin results and costs more than clear navigation.
6. Indexing every filter combination. Faceted navigation can create thousands of near-duplicate URLs; define which combinations are indexable and canonicalize the rest.
7. Approving a sitemap without a content inventory. A pretty diagram can omit orphaned legacy pages and duplicate pages that compete for the same query.
