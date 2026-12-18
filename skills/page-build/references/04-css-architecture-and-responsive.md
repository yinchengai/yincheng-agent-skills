# CSS Architecture, Tokens and Responsive Layout

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| frontend-contract.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | CSS layer order, token usage, breakpoint rules | Verified (package internal) | 2026-12-18 |
| Cascade layers and container queries | CSS specification | W3C / MDN | not re-read this session | Layer ordering, logical properties, container size queries | Name-level only | 2026-12-18 |
| Responsive fixture | package example | 银橙AI | 2026-12-18 | 320 to 1440 px layout behavior | Illustrative fixture | 2026-12-18 |

## 1. File and layer order

Use cascade layers to make source order explicit: `reset`, `tokens`, `base`, `layout`, `components`, `utilities`. Unlayered styles override layered ones, so keep only intentional overrides outside layers. Do not mix layer imports and unlayered resets in the same file; define `@layer` order once at the top. Components read tokens through custom properties and never hard-code brand colors, spacing or radii. Use logical properties (`margin-inline`, `padding-block`, `inset-inline-start`) so left-to-right and right-to-left layouts share rules.

## 2. Fluid typography and spacing

Define type sizes with `clamp(min, preferred, max)` using viewport-relative units for the preferred value, then cap the maximum so headings remain readable on ultra-wide screens. A display heading might run `clamp(2rem, 1.2rem + 3.2vw, 4rem)`; body copy stays between 16 and 20 px. Limit line length to 45-75 characters with a max inline size. The spacing scale uses a consistent ratio (4, 8, 12, 16, 24, 32, 48, 64, 96) and section padding switches at two or three breakpoints rather than changing on every viewport.

## 3. Layout primitives

Use a small set of reusable layout patterns: container (max width plus inline auto margins), stack (vertical rhythm via gap), cluster (wrapping inline group with gap), grid (auto-fit minmax cards), sidebar (fixed aside plus fluid main). Avoid layout hacks with absolute positioning for normal document flow. Breakpoints should follow content: start mobile-first, add a rule when the layout stops working, typically around 640-768 px for tablet and 1024-1280 px for desktop. Test at 320, 375, 768, 1024, 1440 and with 200% browser zoom.

## Worked Example

Product page grid: `.grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(260px, 100%), 1fr)); gap: var(--space-5); }`. At 375 px one card per row with 16 px page padding; at 768 px two cards; at 1280 px three cards within a 1200 px container. Type scale steps from 32 px mobile to 48 px desktop for h1 using clamp. In a 200% zoom check at 1280 px, the grid falls back to two columns and no horizontal scroll appears; the nav collapses to a button at 900 px because the links stop fitting, not because a device list says so.

## Common Misjudgments

1. Hard-coding pixel values inside components while tokens exist. The component looks right in the prototype but ignores theme and density changes.
2. Using a fixed set of device breakpoints borrowed from a framework. Content breaks at the width where it breaks; inspect and add rules there.
3. Letting the browser shrink body text below 16 px on mobile. Small body copy fails readability and triggers zoom on iOS inputs; keep inputs at 16 px or larger.
4. Using `100vh` for full-screen mobile sections. Mobile browser chrome changes the visible height; prefer dynamic viewport units with a fallback.
5. Writing max-width media queries only. Mobile-first min-width rules layer upward; max-width rules easily conflict and override in unexpected order.
6. Creating z-index values like 9999 in components. Define a small z-index scale in tokens and fix stacking contexts at the layout level.
7. Overriding a component's styles with a longer selector from a page instead of adding a component variant. Specificity grows and the next change needs an even longer selector.
