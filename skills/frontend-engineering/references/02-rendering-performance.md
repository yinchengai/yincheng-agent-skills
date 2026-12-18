# Reference 02 · Rendering and Load Performance

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's performance rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Budget, baseline, ranked optimizations, re-measurement, frozen budgets | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 11 cases | 银橙AI | 2026-12-18 | Baseline must contain measured digits | Verified (selftest 11 pass) | 2026-12-18 |
| Web performance metrics (TTI / LCP / bundle size) | current docs | browser vendors and web.dev | not re-read this session | Metric definitions and measurement conditions | Name-level only | 2026-12-18 |

The worked example numbers below are illustrative fixtures, not a benchmark of any product; replace them with measurements from the user's own device and network.

## 1 What to look at

The order is fixed: **set the budget, measure, change, re-measure.** Optimization without a budget has no finish line; optimization without measurement is guesswork. The requester confirms the budget: seconds to interactive on the first screen, bundle size ceiling, scrolling frame rate on long lists.

## 2 Step 1: measure the baseline

On the same device and the same network profile, measure three things: time to interactive for the first screen, bundle size, and interaction jank points. Keep the baseline numbers on file — they are the only basis for every later "it got faster".

## 3 Step 2: rank optimizations by yield

| Measure | Trigger condition | Watch out |
|---|---|---|
| Code splitting | A single bundle exceeds the budget and routes are clear | Do not split away first-screen dependencies |
| Lazy-load images and heavy components | Resources outside the first screen dominate | Fix placeholder dimensions first to prevent layout shift |
| Request batching and caching | Many requests, many duplicates | Write the invalidation rule explicitly |
| List virtualization | Long list scrolling drops frames | Row height fixed or measurable |

Before each change answer "how much is expected and on what basis"; items with no estimable yield go last.

## 4 Step 3: re-measure and publish the comparison

After the change, re-measure with the same settings as step 1, and report only "what increased, what decreased": which metric moved from what to what, and whether untouched areas got worse. No re-measurement means "optimized" may not be said.

## 5 Step 4: freeze the budget

Passed budgets go into the build check: exceeding the limit fails the build. Performance is not a one-off campaign but a standing constraint.

## 6 Hard constraints

1. No optimization without a baseline measurement.
2. Each optimization has an expected yield and basis, ranked by yield.
3. Re-measurement uses the same settings as the baseline; no before/after data, no "faster".
4. Budgets are written into the build check; exceeding them fails the build.

## 7 Self-check list

- Budget confirmed by the requester and on file
- Baseline numbers for all three metrics on file
- Each optimization has an expected yield and basis
- Re-measurement done with the same settings; comparison written up
- Budget frozen into the build check

## Worked Example

Checkout page, mobile device, throttled network profile fixed for both runs.

Budget (confirmed by the requester): first screen interactive ≤ 2.5 s, initial bundle ≤ 600 KB, long-list scroll ≥ 50 fps.

| Metric | Baseline | Re-test (same profile) | Change |
|---|---|---|---|
| First screen interactive | 3.4 s | 2.1 s | −1.3 s |
| Initial bundle | 812 KB | 540 KB | −272 KB |
| Long-list scroll | 38 fps | 52 fps | +14 fps |

Ranked measures and expected yield before implementation:

| Measure | Trigger observed | Expected yield | Basis |
|---|---|---|---|
| Route-level code split for below-fold pages | Single bundle over budget; routes clear | ~180 KB off initial bundle | Bundle report lists checkout-success and help pages in the entry graph |
| Lazy-load below-fold images with fixed dimensions | 5 images outside first screen | ~0.6 s off interactive | Baseline waterfall shows images queued before first interaction |
| List virtualization for the 200-row order table | Scroll at 38 fps | Scroll above budget | Baseline trace shows 200 DOM rows reflowing |

Re-test confirmed the numbers; untouched help page bundle stayed at 96 KB, so nothing regressed there. A first attempt measured on an office network showed 1.6 s and was discarded — different network profile, not comparable. The three measures above replaced it and were re-run on the baseline profile.

## Common Misjudgments

1. Calling something optimized after editing code without measuring again: the change may move work elsewhere. Re-run the same three metrics on the same profile and report the deltas.
2. Comparing numbers from different devices or network profiles: a faster laptop makes any change look good. Freeze device, throttling and cache state for both runs.
3. Setting no budget and chasing "as fast as possible": the work never ends and regressions have no trigger. Have the requester confirm three numeric limits before optimizing.
4. Splitting code without checking the entry graph: the first screen pulls the lazy chunk anyway or the split moves a needed module behind a click. Inspect the bundle graph and confirm the chunk is not on the initial path.
5. Lazy-loading images without reserving dimensions: layout shift replaces one performance problem with another. Set width and height (or aspect ratio) before loading.
6. Adding caching without an invalidation rule: stale data is reported as a rendering bug later. State the expiry or invalidation trigger in the change description.
7. Optimizing by estimate only and skipping measurement for the small items: small items can sum to a regression in an untouched area. Even if they stay as-is, measure the untouched path once.
8. Leaving the budget as a sentence in a document: the next iteration quietly grows past it. Put thresholds into the build check so exceeding them fails.
