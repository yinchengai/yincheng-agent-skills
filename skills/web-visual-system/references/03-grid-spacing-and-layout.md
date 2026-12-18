# Grid, Spacing, Density and Layout Tokens

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| visual-system.md and component-patterns.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Color scale, type scale, component dimensions and states | Verified (package internal) | 2026-12-18 |
| Layout grid practice | design systems practice | Design references | not re-read this session | Column grids, spacing scales, breakpoints | Name-level only | 2026-12-18 |
| Layout token fixture | package example | 银橙AI | 2026-12-18 | 8-point scale across three breakpoints | Illustrative fixture | 2026-12-18 |

## 1. Spacing scale

Use a base-8 scale with a 4-point half step for tight component internals: `space-0: 0`, `space-1: 4`, `space-2: 8`, `space-3: 12`, `space-4: 16`, `space-5: 24`, `space-6: 32`, `space-7: 48`, `space-8: 64`, `space-9: 96`. Name tokens by step, not by use, so a card and a modal can both reference `space-5`. Component internals use steps 1-4; component padding uses 3-5; section gaps use 6-9. If a spacing need cannot be met with the scale, question whether the layout grouping is wrong before adding `space-2.5`.

## 2. Grid and breakpoints

| Breakpoint | Viewport | Columns | Gutter | Outer margin | Container |
|---|---|---|---|---|---|
| xs | 0-479 px | 4 | 16 px | 16 px | Fluid |
| sm | 480-767 px | 4 | 16 px | 24 px | Fluid |
| md | 768-1023 px | 8 | 20 px | 32 px | Fluid to 960 px |
| lg | 1024-1279 px | 12 | 24 px | 40 px | 1200 px |
| xl | 1280 px and up | 12 | 24 px | 48 px | 1280 px max |

Columns are for structure, not for forcing every block into equal widths. A heading may span 6 of 12 columns while a hero media block spans 6; a card grid uses auto-fit minmax so it degrades gracefully between named breakpoints. Use `min(100%, ...)` in grid tracks to avoid overflow on narrow screens.

## 3. Density and alignment

Define two density modes where needed (`comfortable` for reads, `compact` for data tables and admin screens). Compact mode reduces vertical padding by one step and row height by 4-8 px, while keeping text size at accessible minimums. Align content to shared edges: headings, body copy and cards share the container's start edge; numbers in tables align right or by decimal; action cells align consistently. Optical alignment may adjust an icon by 1-2 px, never the whole grid.

## Worked Example

Design tokens: `--space-4: 16px`, `--space-5: 24px`, `--space-6: 32px`, `--space-8: 64px`, `--container-max: 1200px`. A marketing card uses padding 24 px (`space-5`), gap 16 px (`space-4`), radius 12 px, title-to-body gap 8 px. A data table in compact mode uses row padding 8 px vertical (`space-2`) and 12 px horizontal (`space-3`). At 768 px the 12-column grid becomes 8 columns with 20 px gutters, and the 3-card row collapses to 2 columns via auto-fit. At 375 px the card stack uses 16 px outer margin and 16 px gap. The audit finds one card with 22 px padding (off-scale) and replaces it with `space-5`; visual regression is negligible and token consistency improves.

## Common Misjudgments

1. Adding a new spacing value for every pixel adjustment. That turns the scale into arbitrary numbers and makes consistency impossible to audit.
2. Using columns as a rigid requirement for every section. Grids guide alignment; forcing a 12-column split on a simple text block creates awkward line lengths.
3. Changing breakpoints to match one popular device. Content-driven breakpoints age better; device widths change every year.
4. Forcing 100% width on cards or tables in the name of responsiveness. Tables need an overflow strategy; cards need a minmax track, not squeezed text.
5. Mixing density modes within the same view. A comfortable marketing card next to a compact admin table looks broken unless separated by a clear section boundary.
6. Centering long body copy. Centered text over three lines is hard to scan; reserve centering for short headings and CTAs.
7. Ignoring safe-area insets on mobile. Sticky bars and bottom navigation can overlap system gestures without inset padding, making buttons hard to tap.
