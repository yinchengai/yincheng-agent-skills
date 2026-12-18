# Reference 04 · Build Configuration and Compatibility

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's compatibility rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Matrix, build audit, adaptation, release checklist, defect records | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 11 cases | 银橙AI | 2026-12-18 | Matrix must be non-empty | Verified (selftest 11 pass) | 2026-12-18 |
| MDN browser compatibility data | current | Mozilla and contributors | not re-read this session | Feature support and fallback patterns | Name-level only | 2026-12-18 |

The matrix rows and audit results in the worked example are illustrative fixtures; confirm the real target list with the requester before quoting compatibility.

## 1 What to look at

Compatibility work starts with a **compatibility matrix**: target browsers and versions, target devices and resolutions, input methods (touch, mouse, keyboard). The requester confirms the matrix; promising compatibility without a confirmed matrix is empty talk. Build-config checks and release verification both run against this matrix.

## 2 Step 1: build-config audit

Checklist: environment variables separated (dev, test and production never mixed); artifact source map (which large dependencies make up the bundle); build output can be previewed and verified locally; cache policy for deployed artifacts (hashed files long-cached, entry files not cached).

## 3 Step 2: adapt per the matrix

Write styles with fallbacks down to the lowest supported version in the matrix; adapt interaction per input method (touch has no hover — use pressed state instead); check key pages at the minimum supported width. Each adaptation records what changed and on which target it was verified.

## 4 Step 3: pre-release item-by-item check

Release checklist: walk key flows once per matrix row; no dead resource links; error monitoring connected and able to receive a test report; version number matches the changelog. Any item failing holds the release.

## 5 Step 4: reproduce and record compatibility defects

Every compatibility defect carries the three environment facts: device and OS version, browser and version, reproduction steps. After the fix, mark the matrix cell as verified; update the matrix with the release — it is the team's single external promise.

## 6 Hard constraints

1. No compatibility promise without a confirmed matrix.
2. Newer features must have a fallback; the degraded path is stated.
3. Any failing item in the release checklist holds the release.
4. Compatibility defects record the three environment facts; update the matrix after the fix.

## 7 Self-check list

- The compatibility matrix is confirmed and on file
- Build-config audit passed with no mixed environments
- Key pages checked at the minimum supported width
- The release checklist is ticked item by item
- Compatibility defects carry the three environment facts and the matrix was updated

## Worked Example

Matrix confirmed by the requester on 2026-12-18:

| Row | Target | Key adaptation | Verified |
|---|---|---|---|
| 1 | Chrome 120+ on Windows 11, mouse and keyboard | Baseline; no fallback needed | Checkout flow passed |
| 2 | Safari 16+ on iOS 17, touch | `:active` payment styles replace hover tooltips | Checkout flow passed |
| 3 | 360 px wide viewport, touch | Two-column summary collapses to one column below 420 px | Order summary legible, no horizontal scroll |

Build-config audit result: dev, test and production env files separated — pass; bundle report identifies the order table library as the largest chunk (212 KB); production build preview works locally; hashed assets cached long, `index.html` no-cache — pass. One earlier issue was fixed before this run: the test build had been reading the production API base URL, which the audit flagged as mixed environments.

Release checklist on 2026-12-18: matrix rows walked for the checkout flow — pass (3/3); resource links checked — pass; error monitoring able to receive a test report — pass; version number `2.4.0` matches changelog — pass. Release allowed.

Defect record: on row 2 (Safari 16 on iOS 17, touch), the coupon remove button did not respond to tap. Steps: open checkout with one coupon, tap Remove. Cause: hover-only event handler. Fix: add tap handler and restore the same pressed state; re-verified on row 2, matrix cell marked verified.

## Common Misjudgments

1. Promising "works in all browsers" with no matrix: nobody can test "all", and regressions have no defined boundary. Have the requester confirm the rows and test those rows only.
2. Leaving the hover-only handler on touch devices: taps do nothing and the defect is filed late. Verify the flow on a touch row of the matrix, not just on desktop.
3. Mixing environments in the build: a test build pointed at production data is the kind of defect that ships silently. Run the environment audit before release and fix the env files first.
4. Caching the entry HTML: users keep loading old asset URLs after a release. Cache hashed files long and keep the entry file uncached.
5. Skipping the matrix walk because a unit test passed: unit tests do not cover layout, safe areas or input method. Walk the key flow once per matrix row before release.
6. Recording a compatibility defect as "does not work on some phones": without device, OS and browser it cannot be reproduced. Store the three environment facts plus reproduction steps.
7. Adding a newer CSS or JS feature with no fallback: the page breaks down to a blank area on older rows. Provide the fallback and record the degraded path in the adaptation row.
8. Letting one failing release item slide: one broken link or stale version number is exactly what the checklist exists for. Any failure holds the release and is re-checked after the fix.
