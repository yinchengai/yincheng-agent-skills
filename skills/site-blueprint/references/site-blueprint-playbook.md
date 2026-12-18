# Site Blueprint Playbook

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Blueprint rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Positioning questions, five site types, URL rules, inventory, mistakes | Verified (package internal) | 2026-12-18 |
| 02-information-architecture.md, 03-positioning-and-messaging.md, 04-content-model-and-migration.md in this skill | v1.1 | 银橙AI | 2026-12-18 | IA, messaging, content model and migration | Verified (package internal) | 2026-12-18 |
| Blueprint fixture | package example | 银橙AI | 2026-12-18 | 38-page B2B service site blueprint | Illustrative fixture | 2026-12-18 |

## 1. Eight positioning questions

Before drawing pages, answer: (1) What do you sell and for whom? (2) What job or outcome does the buyer want? (3) What alternative do they use today? (4) Why choose you over that alternative? (5) What proof supports the difference? (6) What is the single conversion action? (7) What must visitors believe before acting? (8) What pages already exist or must be migrated? Unanswered questions become assumptions; do not design navigation around guesses.

## 2. Five site types and page patterns

| Site type | Primary goal | Typical pages | Key pattern |
|---|---|---|---|
| Company/service site | Qualified inquiries | Home, services, industry/case proof, about, contact | Proof before pricing/CTA |
| SaaS/product site | Trial or demo | Home, product/features, pricing, docs, customers, login | Pricing transparent, feature-to-outcome |
| E-commerce / catalog | Purchase or quote | Home, category, product, cart/checkout, policy pages | Filters, product data, trust |
| Content/media | Read and subscribe | Home, article, topic hub, author, subscribe | Topic clusters and internal links |
| Docs / help center | Task completion | Home, guides, reference, search, status | Search-first, versioned content |

Mix patterns only when a site genuinely serves two audiences; separate paths help but avoid duplicating whole sections.

## 3. Sitemap, URLs and content inventory

Every important page reachable within 3 clicks; navigation labels in visitor language; URL paths lowercase, hyphenated, stable, without dates or random IDs. Content inventory lists every page with URL, title, purpose, audience, template, owner, action (keep/merge/redirect/retire) and status. Include legal pages (privacy, terms), error pages and utility pages. One primary conversion action per site or campaign; secondary actions are lower emphasis.

## Worked Example

B2B service site: positioning questions answered; site type company/service. Sitemap: Home; Services (4 service pages); Industries (3); Work (case study index + 6 cases); Resources (guides hub + blog); About; Contact. 38 URLs total, all money pages at depth 2. Content inventory identifies 14 legacy pages: 9 keep, 4 merge into 2 service pages, 1 retire with redirect. Conversion action: book a 20-minute audit call, shown as primary CTA in header, hero and after case proof. Tree test with 6 users routes 5/6 to the right service page after one label change from "Services" to "What we do".

## Common Misjudgments

1. Designing the sitemap before answering positioning questions. The site becomes a list of pages with no reason to exist; every page should serve a buyer question or task.
2. Copying a competitor's navigation. Their audience, pricing and funnel differ; use your own task tests.
3. Hiding all conversion paths in a single contact page. Repeat the primary action at natural decision points; keep one primary action.
4. Using a content/media structure for a service site. Blog categories and article pages do not replace service pages and proof; mix only where the business needs it.
5. Skipping the content inventory. Legacy pages, duplicates and redirects surface after launch and break links; inventory before design.
6. Creating categories with only one page. Empty or thin categories confuse navigation; merge until a category has enough depth.
7. Treating mobile as a smaller desktop. Plan mobile order and CTA placement in the blueprint; reflow is a structure decision, not a CSS afterthought.
