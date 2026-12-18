# Visual System: Color, Type, Spacing and Breakpoints

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Visual system rulebook | v1.0.2 | 银橙AI | 2026-12-18 | Color scale, semantic roles, type, spacing, grid, themes, contrast | Verified (package internal) | 2026-12-18 |
| component-patterns.md, 03-grid-spacing-and-layout.md, 04-theming-motion-and-data-viz.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Components, layout, theming, motion, data viz | Verified (package internal) | 2026-12-18 |
| Token fixture | package example | 银橙AI | 2026-12-18 | Ten-step primary ramp and semantic contrast checks | Illustrative fixture | 2026-12-18 |

## 1. Color scales and semantic roles

Derive a 10-step ramp (50-900) from the brand primary in a perceptual color space (for example OKLCH) so lightness steps are even and hue stays stable. Keep neutrals slightly tinted toward brand hue for cohesion; add success, warning, danger and info ramps. Semantic tokens map roles: `surface`, `surface-raised`, `text-primary`, `text-muted`, `border`, `action`, `action-hover`, `focus-ring`, and status backgrounds/foregrounds. Components reference semantic tokens only; dark theme remaps semantic tokens, not component CSS.

## 2. Type and spacing scales

Type: use a modular scale (for example 1.125-1.25 ratio) with named steps caption 12, small 14, body 16, lead 20, h3 24, h2 30, h1 36-40, display clamp up to 56-64; line heights: body 1.5-1.6, headings 1.15-1.25. Limit to one or two font families; body 16 px minimum, line length 45-75 characters. Spacing: base 4/8 scale (`space-1` 4, `space-2` 8, `space-3` 12, `space-4` 16, `space-5` 24, `space-6` 32, `space-7` 48, `space-8` 64, `space-9` 96). Grid/breakpoints: mobile 4 columns 16 px margins; tablet 8 columns 20-24 px gutters; desktop 12 columns 24 px gutters, container 1200-1280 px.

## 3. Contrast and theme mapping

Check every foreground/background pair: body text >= 4.5:1, large text (>= 24 px regular or 18.66 px bold) and UI boundaries/focus >= 3:1. Do not assume a ramp step works on both light and dark: map explicit light/dark semantic pairs and test with a contrast function, not visually. Focus ring 2 px with 2 px offset and >= 3:1 against adjacent colors. Test status colors, disabled text, link vs body distinction (not color only in body copy; underline links or add weight).

## Worked Example

Primary #1F6FEB -> ramp 50 #EEF5FF, 100 #D9E8FF, 200 #B5D1FF, 300 #84B2FF, 400 #4F8EFF, 500 #1F6FEB, 600 #1658C4, 700 #10459C, 800 #0C3578, 900 #082454. Generated in OKLCH with lightness steps; verify contrast: body text neutral 900 #111827 on surface #FFFFFF = 17.7:1; muted #4B5563 on white = 7.6:1; action #1658C4 on white = 6.9:1, white text on action = 6.9:1. Dark theme: surface #0B1220, raised #152033, text #E5EAF2 (contrast 15.2:1), muted #A8B3C7 (8.1:1), action #84B2FF with dark text #082454 (7.2:1). Type scale: 12/14/16/20/24/30/38/48; spacing 4-96; breakpoints 480, 768, 1024, 1280. Automated contrast check passes 48/48 tested token pairs; manual focus review passes 6/6.

## Common Misjudgments

1. Generating a color ramp by simply lightening/darkening HSL. Perceived brightness and saturation shift unpredictably; use OKLCH or LCH and check contrast steps.
2. Using the same brand blue for text and filled buttons on dark themes. Contrast fails in one direction; define separate action and on-action pairs per theme.
3. Letting teams use ramp values directly in components. Ramp token changes ripple unpredictably; components should use semantic tokens.
4. Too many type sizes. Eight steps cover most marketing/product pages; 15 arbitrary sizes create inconsistent rhythm.
5. Skipping focus and status colors in the token set. Teams invent ad hoc values; include focus-ring, disabled, error/success/warning backgrounds and foregrounds.
6. Assuming 16 px body is readable with 1.2 line height. Dense leading hurts readability; use 1.5+ for body and 1.15-1.25 for headings.
7. Claiming "accessible palette" without testing actual pairs. Check text on tinted surfaces, buttons, alerts and both themes with measured contrast ratios.
