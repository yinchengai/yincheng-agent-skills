# Rework Thresholds, Tickets and Recheck

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Rework threshold rulebook | v1.0.2 | 银橙AI | 2026-12-18 | Difference grading, scores, rework ticket fields, recheck rules | Verified (package internal) | 2026-12-18 |
| consistency-spec.md, color-and-lighting-continuity.md, character-and-camera-continuity.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Dimensions, weights, continuity rules | Verified (package internal) | 2026-12-18 |
| Rework fixture | package example | 银橙AI | 2026-12-18 | Two defect tickets and recheck | Illustrative fixture | 2026-12-18 |

## 1. Difference grading

Grade each dimension difference: **D0 match** (no visible difference within tolerance); **D1 minor** (visible on pause or side-by-side, not on normal playback); **D2 major** (noticeable on normal viewing, breaks immersion); **D3 critical** (character identity, story logic, legal/rating issue). Map to 0-4 consistency score: D0=4, D1=3, D2=2, D3=0-1. Rework triggers: any D3 on any dimension; any D2 in C1 (identity); weighted total below 3.2/4 (80%); or two or more D2 scores. A single D2 in other dimensions may be conditional if a fix is scheduled before lock and the total stays >= 3.2.

## 2. Rework ticket fields

Each ticket: ID; shot ID and timecode/frame; dimension and state/setup ID; difference grade; reference artifact (version); actual vs expected description; affected downstream shots; owner; due date; status (`open`, `fixed-pending-recheck`, `closed`, `deferred-approved`, `rejected`); fix notes and recheck result. Include a side-by-side or overlay reference image for visual defects where possible. One ticket per defect, but link tickets caused by the same root asset change.

## 3. Recheck and sign-off

Recheck covers 100% of changed shots plus every shot sharing the changed asset/setup, and the cuts immediately before and after. The rechecker is independent of the fixer. A shot passes recheck only when the defect grade drops to D0/D1 and no new defect appears in the same or adjacent dimension. Final sign-off report includes: dimensions and weights used; number of shots; score distribution; open D2/D3 count; deferred D1 items with reason; reference pack versions; signer names. A deferred D2 needs written director/supervisor approval and a date before it can count as closed.

## Worked Example

Shot 12: C1 difference D2 (character face too round compared with model sheet v3); ticket CT-012 status open, owner lead 2D artist, due before animation lock. Shot 18: C3 D2 (key light from screen-right in wide, screen-left in close-up); ticket CT-018. Shot 22: C2 D1 (belt buckle missing on pause); deferred with note, acceptable on playback. Weighted scores after fixes: shot 12 C1 improves to D0; recheck covers shots 12-15 that share the model and adjacent cuts 11/16; no new defect. Shot 18 is regraded with fill light; recheck passes. Final: 42 shots, 39 pass, 3 deferred D1, 0 open D2/D3; signed by consistency supervisor and director; reference pack v3.1 archived.

## Common Misjudgments

1. Using one overall score to hide a D3 identity break. Automatic rework triggers exist for a reason; a high average cannot cancel a critical defect.
2. Deferring major issues without an approval and a date. "We will fix later" becomes never; deferred D2 requires named approver and deadline.
3. Self-rechecking a fix. The artist who fixed it often repeats the same interpretation; independent recheck is required.
4. Checking only the changed shot. Shared assets and adjacent cuts can inherit the change or reveal a new mismatch; widen to all affected.
5. Closing a ticket when "fixed" is marked but before the recheck. Status `fixed-pending-recheck` stays open until independent verification.
6. Redefining weights or thresholds after seeing a failing shot. This destroys the honesty of the gate; changes apply to future projects or with written approval.
7. Losing reference versions. Without knowing which model sheet or LUT was approved, a "fix" may target the wrong reference; archive the pack per version.
