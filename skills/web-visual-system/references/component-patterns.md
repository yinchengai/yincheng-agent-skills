# Component Patterns and Dimension Rules

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Component rulebook | v1.0.2 | 银橙AI | 2026-12-18 | Button, card, form, nav, table, alert dimensions and states | Verified (package internal) | 2026-12-18 |
| visual-system.md, 03-grid-spacing-and-layout.md, 04-theming-motion-and-data-viz.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Scale, layout, theming, motion, charts | Verified (package internal) | 2026-12-18 |
| Component fixture | package example | 银橙AI | 2026-12-18 | Button and input token specs | Illustrative fixture | 2026-12-18 |

## 1. Buttons and actions

Sizes: small 32 px height (12 px inline padding), medium 40 px, large 48 px; minimum hit area 44 px on touch even if visual is smaller. Radius follows token (commonly 6-10 px) or pill for filters; label uses medium weight, sentence case. Variants: primary (filled brand), secondary (outline or tonal), ghost/text, destructive (danger color). States: default, hover, active, focus-visible (2 px ring + offset, 3:1 contrast), disabled (explicit token, not opacity reducing text below 4.5:1), loading (spinner plus preserved width). One primary button per viewport group; icon-only buttons carry accessible name.

## 2. Cards, forms and navigation

Cards: padding 16-24 px, radius token, border or subtle shadow, not both heavy; one clickable action, avoid whole-card clicks competing with inner links. Forms: label above input, 8 px gap, input height 40-44 px, 16 px text, helper/error line reserved (min 20 px) to avoid layout shift; error color plus icon/text; focus ring visible. Navigation: top bar height 56-72 px, logo left, 4-7 primary items, current item marked by weight/underline and `aria-current`; mobile menu button has label and 44 px target; dropdowns open on click and support Escape.

## 3. Tables and alerts

Tables: header row sticky for long tables, row height 40-48 px compact or 56 px comfortable, numeric columns right-aligned with tabular numerals, one primary action per row plus overflow menu. Use responsive strategy: horizontal scroll inside container with shadow hint, or stacked cards on mobile. Alerts: inline banner for page-level, toast for temporary feedback, inline field error for validation; each has icon plus text (never color only), actionable close/dismiss with accessible name, and auto-dismiss only for non-critical status (min 5 s, pause on hover/focus). Contrast of status colors on their background must meet 4.5:1 for text.

## Worked Example

Design tokens: `--space-4: 16px`, `--radius-md: 8px`, `--control-height-md: 40px`, color tokens from themes. Primary button: 40 px height, 16 px horizontal padding, radius 8 px, label 14 px/600; hover darker action token; focus 2 px ring + 2 px offset; disabled uses muted surface/text token at 4.6:1 contrast. Input: 40 px height, 16 px text, label 14 px/500 above with 8 px gap, error text 14 px below, ring 2 px on focus. Alert success: surface tint + dark text 7.1:1, icon check, close button 44 px hit area. Table: header 12 px uppercase muted, numeric right aligned, row height 44 px; at 375 px the table container scrolls horizontally with visible fade hint, page itself does not overflow.

## Common Misjudgments

1. Relying on opacity for disabled buttons. Text contrast drops below accessible thresholds; use a dedicated disabled token and keep it legible.
2. Making every card clickable while also containing links. Nested interactive targets confuse keyboard and touch users; choose one primary target.
3. Using placeholder text as input label. It disappears while typing and fails accessibility; labels stay visible above the field.
4. Designing only default/hover states. Focus, active, disabled, loading, error and empty states are where real products break; specify all.
5. Using color alone for error or success alerts. Add icon and text; color-blind users and grayscale screens lose the message.
6. Hiding horizontal overflow on tables so columns are clipped. Data disappears with no scroll; use a scroll container with a visible hint or stacked rows.
7. Inventing component dimensions per page. If a button is 40 px here and 44 px there with different radii, the system is not a system; bind to tokens.
