# Frontend Skeleton and Implementation Contract

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Frontend contract rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Landmark skeleton, CSS layers, breakpoints, defect fixes | Verified (package internal) | 2026-12-18 |
| 03-accessibility-patterns.md, 04-css-architecture-and-responsive.md, 05-motion-and-performance.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Accessibility, CSS architecture, motion and performance | Verified (package internal) | 2026-12-18 |
| Skeleton fixture | package example | 银橙AI | 2026-12-18 | Landing page skeleton at 375 and 1280 px | Illustrative fixture | 2026-12-18 |

## 1. Skeleton template

Start every page from a semantic skeleton, not a div grid:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Page purpose - Site name</title>
</head>
<body>
  <a class="skip-link" href="#main">Skip to main content</a>
  <header><nav aria-label="Primary">...</nav></header>
  <main id="main">
    <h1>...</h1>
    <section aria-labelledby="section-a"><h2 id="section-a">...</h2></section>
  </main>
  <footer>...</footer>
</body>
</html>
```

Exactly one `main` and one `h1`; `header`, `nav`, `main`, `footer` and meaningful `section` landmarks; heading levels contiguous; buttons for actions and anchors for navigation. All copy and placeholders must be real enough to test hierarchy; if no copy is supplied, mark placeholder text clearly in the preview notes.

## 2. CSS layers and tokens

Declare layers in this order: reset, tokens, base, layout, components, utilities. Components reference tokens for color, type, spacing, radius and shadow; no raw hex or magic spacing inside component rules. Base body font size 16-20 px, line-height 1.5-1.7, content max line length 45-75 characters. Layout uses mobile-first rules with two or three content-driven breakpoints (typically near 768 px and 1024-1280 px); container width via max-width and inline auto margins; card grids via `repeat(auto-fit, minmax(min(260px, 100%), 1fr))`.

## 3. Common defects and fixes

| Defect | Fix |
|---|---|
| Missing viewport meta | Add width=device-width, initial-scale=1 |
| Fixed pixel widths causing horizontal scroll at 320 px | Use max-width, width 100%, minmax tracks and responsive images |
| Heading levels skip or multiple h1 | One h1; use h2/h3 structurally |
| Placeholder used as label | Visible label above input; placeholder only for format example |
| Focus outline removed | Add visible focus ring with offset; never bare outline none |
| Image causes layout shift | Set width and height or aspect-ratio; lazy-load only below the fold |
| Hard-coded colors ignore theme | Replace with semantic tokens and test light/dark if offered |

## Worked Example

Landing page skeleton: header 64 px, hero with headline, subhead, primary button and product image; three feature cards; proof band; pricing preview; FAQ; footer. Copy notes mark `[placeholder copy]` where the user supplied none. Tokens define `--space-4: 16px`, `--space-5: 24px`, `--space-8: 64px`, colors and type clamp. At 375 px, hero stacks text then image, cards become one column, nav collapses to a labeled menu button, body is 16 px and primary button 100% wide at 48 px tall. At 1280 px, hero is two columns on a 12-column grid within a 1200 px container. Validation: no horizontal scroll at 320 px, contrast 5.8:1 for body text, visible focus ring, reduced-motion respected; preview opens from disk without a build step.

## Common Misjudgments

1. Building from a div soup first and adding semantics later. Retrofitting landmarks and heading order costs more than starting with semantic HTML.
2. Copying a completed site's CSS without its tokens. Hard-coded values drift from the design system and make theme changes expensive.
3. Designing only at 1440 px. The skeleton is not acceptable until 320-375 px and 768 px are checked for overflow and readability.
4. Using font-size scaling to fit more on mobile. Text below 16 px hurts readability and triggers zoom on form focus; reflow content instead.
5. Adding scroll animations before the content exists. Motion hides hierarchy problems and delays the first render; get the static skeleton right first.
6. Delivering without a self-check note. The preview must state what was tested (widths, keyboard, contrast) and what placeholder copy remains.
7. Treating the skeleton as production-ready. It is a reference implementation for alignment and review; production still needs content, integration and testing.
