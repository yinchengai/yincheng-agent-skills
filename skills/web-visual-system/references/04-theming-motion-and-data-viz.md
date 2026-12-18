# Theming, Motion and Data Visualization Tokens

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| visual-system.md and component-patterns.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Color scale, semantic colors, component states | Verified (package internal) | 2026-12-18 |
| WCAG contrast and reduced-motion guidance | accessibility standard | W3C WCAG 2.2 | not re-read this session | Contrast ratios, focus appearance, motion preferences | Name-level only | 2026-12-18 |
| Theme and chart fixture | package example | 银橙AI | 2026-12-18 | Light/dark tokens and 6-series chart palette | Illustrative fixture | 2026-12-18 |

## 1. Semantic theme tokens

Define primitive ramps for neutral, brand, success, warning, danger and info; then map semantic tokens (surface, surface-raised, text-primary, text-muted, border, action, action-hover, focus-ring, status-*) for each theme. Components reference semantic tokens only. Dark theme is not an inverted light theme: elevated surfaces usually get lighter, shadows become less visible, and saturations are tuned down so status colors do not glow. Verify contrast per theme: body text 4.5:1, large text and UI boundaries 3:1, focus ring 3:1 against adjacent colors. Test disabled states for legibility and avoid using opacity alone to signal disabled if it drops text below contrast for information the user still needs.

## 2. Motion tokens

Define duration and easing tokens: `motion-fast: 120ms`, `motion-base: 200ms`, `motion-slow: 320ms`; easing `standard` (ease-out for entrance), `emphasized` (ease-in-out for larger movements). Use motion for state change, spatial continuity and feedback, not decoration on every hover. Under `prefers-reduced-motion: reduce`, remove parallax, auto-playing carousels, large slide transitions and looping background animation; keep instant state changes and optionally short opacity fades. Focus transitions should not animate longer than 200 ms, and never animate layout-triggering properties for common interactions.

## 3. Data visualization palette

Build chart palettes separately from brand UI colors: 6-8 categorical hues distinguishable in order, with a color-blind-safe check and a fallback using patterns or direct labels. Use sequential ramps for magnitude (single hue, light to dark) and diverging ramps for positive/negative around a meaningful midpoint. Do not use red/green alone for gains/losses; add shape, sign or label. Keep gridlines low contrast, label axes with units, and avoid dual y-axes unless unavoidable; when used, make each series' axis color-coded and labeled. Provide a table alternative or data download for complex charts.

## Worked Example

Light theme: surface `#ffffff`, text-primary `#16181d` (contrast 17.8:1), text-muted `#5b6472` (6.0:1), border `#d8dde6`, action `#1a5fd0` (5.9:1 against white). Dark theme: surface `#111418`, surface-raised `#1a1f26`, text-primary `#f2f4f7` (16.8:1), text-muted `#a3adbb` (8.1:1), action `#7aa7ff` (on dark, 7.7:1). Chart palette for six series: blue `#2a6fdb`, orange `#e07b39`, teal `#1f9d8b`, purple `#7b5cc7`, gold `#c79a1e`, gray-blue `#6b7f99`; checked for deuteranopia distinction and supplemented by direct end labels. Motion: dropdown 120 ms fade plus 4 px translate; modal 200 ms fade and scale from 0.98; reduced-motion mode uses opacity only.

## Common Misjudgments

1. Using the same hex values for text and icons on light and dark surfaces. A color that passes on white can fail badly on dark; define semantic roles per theme and test each pair.
2. Inverting every neutral to create dark mode. Pure inversion produces harsh contrast and gray-washed brand colors; adjust elevation and saturation separately.
3. Using status color alone to convey success or error. Color-blind users may not distinguish red from green; pair color with an icon and text.
4. Adding hover animation to every interactive element. Constant micro-motion distracts and can break under reduced-motion settings; reserve motion for meaningful feedback.
5. Reusing brand colors as a categorical chart palette. Brand sets often lack enough distinguishable hues; build a separate chart palette and test it in grayscale.
6. Using a diverging palette when the data has no meaningful midpoint. A red-white-blue scale implies positive and negative around zero; for pure magnitude use a sequential ramp.
7. Putting a dual-axis chart in a dashboard without labeling which series maps to which axis. Readers misattribute the lines; prefer indexed values or small multiples when scales differ.
