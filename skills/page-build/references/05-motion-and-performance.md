# Motion, Loading and Core Web Vitals

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| frontend-contract.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | Skeleton, CSS rules, image and font constraints | Verified (package internal) | 2026-12-18 |
| Web performance thresholds | Core Web Vitals guidance | Google / web.dev | not re-read this session | LCP, INP, CLS thresholds | Name-level only | 2026-12-18 |
| Motion and loading fixture | package example | 银橙AI | 2026-12-18 | Budget table for a landing page | Illustrative fixture | 2026-12-18 |

## 1. Motion rules

Animate only transform and opacity for performance; animating width, height, top or left forces layout. Entrance animations run once on first view, last 200-350 ms and never block reading. Hover feedback runs 100-150 ms. Use one or two easing curves (standard ease-out, entrance ease-in-out) and avoid bounce for functional UI. Every non-essential animation sits inside `@media (prefers-reduced-motion: no-preference)` or is disabled under `reduce`. Do not use scroll-jacking; parallax layers must not carry text.

## 2. Loading and layout stability

Reserve space for images and embeds with width and height or aspect-ratio; lazy-load images below the fold, but never the LCP hero image. Use `font-display: swap` and preload only the one or two fonts used in the first viewport; subset fonts where licensing allows. Inline critical CSS or keep the stylesheet small enough to avoid render-blocking; defer non-critical scripts. Third-party embeds load after user interaction or via a facade; a chat widget should not execute before the main content paints.

## 3. Budget and acceptance

Set numeric budgets before building: LCP under 2.5 s on a mid-range mobile profile, CLS under 0.1, INP under 200 ms, total initial JavaScript under an agreed kilobyte cap, hero image optimized and served in a modern format with fallback. Check with a throttled mobile profile, not only desktop broadband. The preview skeleton is not production; record measured numbers and note what remains to be optimized in the real app.

## Worked Example

Landing page initial load: LCP hero image 1600 px wide in AVIF/WebP with a JPEG fallback, explicit width/height, fetchpriority high and no lazy loading; below-fold gallery images use loading lazy. One variable font subset at 28 KB preloaded; no icon font, inline SVG icons instead. Animation: hero headline fades and translates 12 px over 280 ms once; cards appear with 60 ms stagger, disabled under reduced motion. Measured on a throttled mid-tier mobile profile over three runs: LCP 2.2 to 2.4 s, CLS 0.02, INP under 150 ms, initial JS 38 KB gzipped. Budget met.

## Common Misjudgments

1. Lazy-loading the hero image. It delays the largest contentful paint and usually makes LCP worse; reserve lazy loading for below-fold media.
2. Serving a 3 MB hero image with CSS resizing. The browser still downloads the original; generate responsive sizes and use srcset or picture.
3. Importing a whole icon library or utility framework for a few classes. Unused bytes delay parse and execution; include only what the page uses or generate a minimal set.
4. Animating box-shadow or top/left on scroll. Those trigger paint and layout; use transform, opacity and a static shadow.
5. Adding `will-change` to many elements by default. It consumes memory and can hurt performance; apply it only during a known heavy animation and remove it after.
6. Treating the lab score as the goal. Field metrics from real users differ by device and network; use both and fix the slowest real segment.
7. Forgetting reduced-motion handling. Users who request reduced motion can experience dizziness; wrap motion and disable auto-play carousels or parallax.
