# Page Archetypes and Block Sequences

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Page archetype rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Nine page types, block order, mobile reflow | Verified (package internal) | 2026-12-18 |
| 02-wireframe-and-grid-rules.md, 03-message-and-cta-hierarchy.md, 04-mobile-reflow-rules.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Grid, message hierarchy, mobile reflow | Verified (package internal) | 2026-12-18 |
| Archetype fixture | package example | 银橙AI | 2026-12-18 | Pricing page and mobile order | Illustrative fixture | 2026-12-18 |

## 1. Nine page archetypes

| Page type | Required blocks in order | Primary goal | Mobile reflow |
|---|---|---|---|
| Home | Hero (outcome + CTA) -> proof -> problem/use cases -> how it works -> features/outcomes -> testimonial -> pricing preview -> final CTA | Route visitors to the right next step | Hero text first, CTA before media; sections stack; proof stays near hero |
| Landing | Hero matched to campaign -> proof -> problem/agitation -> solution steps -> benefits -> objections/FAQ -> offer -> final CTA | One conversion action | One column; CTA repeated after proof; sticky CTA optional |
| List | Intro/heading -> filters -> item cards -> pagination/load more -> related links | Help users scan and select | Filters in drawer; cards one column; preserve scroll position |
| Detail | Breadcrumb -> title + key facts -> media -> description/specs -> proof/reviews -> related -> CTA | Answer whether this item fits the need | Key facts above fold, CTA reachable, specs as accordion if long |
| Pricing | Headline + billing toggle -> plan cards -> feature comparison -> FAQ -> guarantee/CTA | Help buyer choose a plan | Plan cards stacked with recommended first or clear labels; comparison in scrollable region |
| About | Mission/positioning -> story -> team -> credentials/proof -> CTA | Build trust | Story before team photos; credentials high |
| Contact | Expectation + form -> direct contact/channels -> location/service area -> response-time promise | Reduce uncertainty and collect valid route | Form first; tap-friendly channels; no dead map overlay |
| Article | Title/meta -> summary/answer -> body sections -> examples -> author/reviewer -> related -> CTA | Satisfy informational intent and next step | Readable line length, TOC optional, related links not noise |
| Error | Clear error statement -> likely causes -> recovery actions -> search/popular links | Recover user in one click | Buttons full width; search near top |

## 2. Layout rules per block

Every block needs a job and one dominant element. A hero has one headline, one subhead and one primary CTA; a pricing table must state billing unit and total cost; a detail page must place price/availability and CTA where they are visible without hunting. Avoid stacking two full-width card grids back to back with no visual break; use section spacing, alignment or a text band to separate. Mobile order must be decided at wireframe stage, not by CSS order on a desktop layout.

## 3. Cross-page consistency

Across a site, reuse the same header, footer, typography scale, card radius, button hierarchy and section spacing. The primary CTA wording should be consistent for the same action. Navigation highlights the current section. Error and empty states use the same layout language as content pages. Any deviation from the system (a full-bleed campaign band, a custom pricing table) needs a comment with rationale.

## Worked Example

Pricing page for a SaaS with three plans. Desktop sequence: headline and monthly/annual toggle, three plan cards with Pro marked "Most popular", comparison table (8 rows), FAQ (6 questions), guarantee band and CTA. Grid: 12 columns, each card 4 columns, 24 px gutter, 1200 px container. Hero padding 96 px desktop, 64 px mobile. Mobile at 375 px: toggle above cards; cards stack full width; comparison table becomes three grouped per-plan cards or a horizontal comparison with visible scroll hint; CTA appears after plan cards and again after FAQ; footer below. User test with 5 prospects: 5/5 find the plan with SSO; 4/5 understand annual discount; one confusion about per-seat billing adds a "per user/month, billed annually" line under each price.

## Common Misjudgments

1. Using the same block sequence for every page type. A pricing page and an article need different structures; the archetype guides the blocks.
2. Putting a carousel or video at the top of a landing page. It delays the value proposition and hides the CTA; the hero must communicate without interaction.
3. Letting the pricing table overflow on mobile without a plan. Horizontal page scroll breaks the layout; use stacked cards or a contained scroll region.
4. Treating the footer as a link dump. Group links by user task and keep legal/contact reachable; an overloaded footer competes with the main CTA.
5. Hiding pricing behind "contact us" on a self-serve page. Buyers who cannot estimate cost leave; show the tier range or starting price.
6. Changing CTA labels from page to page for the same action. Inconsistent labels make visitors wonder whether they lead to different outcomes.
7. Ignoring error and empty states until launch. They are pages too; users hit 404, no-results and permission errors and need a way back.
