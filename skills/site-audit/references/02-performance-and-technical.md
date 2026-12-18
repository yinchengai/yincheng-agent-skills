# Performance and Technical Health Checks

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| audit-scorecard.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | Six-dimension scoring, check codes, report format | Verified (package internal) | 2026-12-18 |
| Web performance thresholds | Core Web Vitals guidance | Google / web.dev | not re-read this session | LCP, INP, CLS thresholds and diagnostics | Name-level only | 2026-12-18 |
| Technical audit fixture | package example | 银橙AI | 2026-12-18 | Homepage and pricing page measurements | Illustrative fixture | 2026-12-18 |

## 1. Measure field and lab separately

Field data (CrUX or RUM) shows what real users experienced over the last 28 days; lab data (Lighthouse or WebPageTest) shows reproducible conditions for one run. Record both and never mix them in one score. Core thresholds: LCP at or under 2.5 s, INP at or under 200 ms, CLS at or under 0.1, measured at the 75th percentile of page views on mobile and desktop separately. TTFB above 0.8 s usually points to server, caching or redirect issues and should be fixed before optimizing front-end details.

## 2. Technical checklist

| Area | Check | Fail signal |
|---|---|---|
| Delivery | HTTPS everywhere; HSTS; valid certificate chain | Mixed content, expired certificate, HTTP links in canonical tags |
| Caching | Static assets with long max-age and hashed names; HTML revalidation policy stated | Every asset re-downloaded on each visit |
| Compression | Brotli or gzip on text assets | HTML/CSS/JS served uncompressed |
| Images | Modern format with fallback, responsive sizes, width and height set | Multi-megabyte hero image or layout shift from missing dimensions |
| Fonts | Subset, preload only first-viewport fonts, font-display swap | Blocking font request or invisible text during load |
| CSS/JS | Critical CSS inlined or render-blocking files minimized; unused code measured | Large render-blocking bundle or third-party script in head |
| Third parties | Each script named with owner and purpose; loaded async or behind interaction | Unknown tags firing before content paints |
| Mobile | Viewport meta present; no horizontal scroll; tap targets sized | Fixed-width desktop layout squeezing content |
| Security headers | CSP, X-Content-Type-Options, Referrer-Policy, frame-ancestors as applicable | Missing headers flagged by browser console |

## 3. Triage order

Fix in this order: server response and redirects, render-blocking resources, LCP image and font delivery, layout-shift causes, third-party scripts, then micro-optimizations. Use the waterfall to find the largest gap before first byte and the longest main-thread task. A page with 40 KB of CSS and a 2 MB hero image does not need JavaScript tree-shaking first; it needs the image fixed.

## Worked Example

Homepage mobile, 75th percentile: LCP 4.1 s, CLS 0.18, INP 260 ms. Lab waterfall shows TTFB 1.4 s after two redirect hops, a 2.4 MB JPEG hero with no dimensions, and a chat widget blocking 420 ms on load. Fixes: collapse redirects to one hop (TTFB 0.5 s), serve a 120 KB AVIF/WebP hero with width and height, load the chat widget on first click or after idle. Re-measure after 28 days: LCP 2.1 s, CLS 0.03, INP 170 ms. The technical dimension score rises from 4/10 to 9/10; the report lists the measurement dates and the remaining third-party tag for the next review.

## Common Misjudgments

1. Optimizing only lab scores. A green Lighthouse run on a fast desktop says little about the 75th percentile on a mid-range phone.
2. Fixing JavaScript before the LCP image. The largest content element is often a hero image or heading; waterfall order shows what blocks it.
3. Assuming a CDN fixes TTFB. Redirect chains, slow origin queries and missing cache headers still add latency; measure each hop.
4. Adding width and height only on some images. One unsized image above the fold can push CLS over the threshold.
5. Loading every third-party script in the head because marketing wants it. Each tag needs an owner, a purpose and a load strategy; audit them quarterly.
6. Treating HTTPS as the whole security check. Headers, mixed content, dependency versions and admin path exposure belong in the same review.
7. Reporting one aggregate performance score without page-level data. Homepage, pricing and article templates can differ by several seconds; audit the templates users actually visit.
