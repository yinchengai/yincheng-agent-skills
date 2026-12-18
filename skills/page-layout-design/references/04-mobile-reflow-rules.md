# Mobile Reflow and Touch Rules

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| page-archetypes.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | Page types and mobile reflow notes | Verified (package internal) | 2026-12-18 |
| Touch target and readable text guidance | accessibility guidance | WCAG / platform HIG | not re-read this session | Target size, body text, focus order | Name-level only | 2026-12-18 |
| Mobile reflow fixture | package example | 银橙AI | 2026-12-18 | 375 px landing page behavior | Illustrative fixture | 2026-12-18 |

## 1. Reflow priorities, not scaled-down desktop

On mobile, the content order follows user priority: value proposition, primary CTA, proof, secondary content, footer. A desktop two-column hero becomes a single column with text first and media second; a wide comparison table becomes stacked cards or a swipeable region with visible scroll hint. Reorder in the DOM, not only with CSS order, so screen readers and keyboard focus follow the visual sequence. Do not use horizontal page scrolling; only contained components like tables or carousels may scroll inside their own box.

## 2. Touch and type rules

Tap targets are at least 44 by 44 CSS pixels with at least 8 px between adjacent targets. Body text is 16 px or larger; line height 1.5-1.7; inputs use 16 px font so mobile browsers do not auto-zoom on focus. Fixed bottom bars must not cover the last form field or footer content; add padding-bottom equal to the bar height plus safe-area inset. Place the primary action within the thumb zone (lower half of the screen) where it does not conflict with browser controls, and keep nav in a top bar with a clearly labeled menu button.

## 3. Breakpoint behavior

Test at 320, 375, 390, 768 and landscape orientations. At 320 px, buttons go full width, font clamps stay readable, and no word is clipped. At 768 px, cards move from one to two columns and sidebars may become visible. Touching a field triggers the on-screen keyboard; confirm the focused field scrolls into view and the sticky CTA does not sit on top of it. Use dynamic viewport units for full-height sections and verify the layout after browser chrome expands or collapses.

## Worked Example

A pricing page on a 375 px screen: hero headline 32 px, body 16 px, CTA full width and 48 px tall. Three plan cards stack in order Free, Pro, Team; the recommended Pro card stays first only if the DOM order is changed for mobile so visual and reading order match. Annual/monthly toggle sits above the cards with 44 px targets. FAQ items are 48 px minimum row height. A sticky bottom CTA appears after the first plan card scrolls past, with 72 px bottom padding on the page so the final FAQ item is not hidden. Landscape at 667 x 375 keeps the header compact and the sticky bar disappears when the keyboard opens.

## Common Misjudgments

1. Shrinking desktop type and spacing to fit. Cramped text and tiny tap targets make the mobile page hard to read and use; reflow instead of scaling down.
2. Reordering only with CSS order. Keyboard and screen-reader users traverse the old DOM order and encounter a confusing mismatch.
3. Making the sticky CTA cover the final section or form button. Users cannot tap the covered control; reserve space for the fixed element.
4. Using hover-only menus on mobile. Touch devices have no hover state; use tap or disclosure buttons with clear open/closed labels.
5. Hiding key information in an accordion to shorten the page. Below-the-fold collapses can help, but pricing, proof and the primary action must remain visible without hunting.
6. Forgetting landscape. The keyboard plus landscape orientation often hides half the screen; test at 667 x 375 and 844 x 390.
7. Setting a fixed pixel width on inputs or selects. Wide form controls overflow 320 px screens; use width: 100% with box-sizing border-box.
