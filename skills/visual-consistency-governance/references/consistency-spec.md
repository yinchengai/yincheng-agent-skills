# Consistency Spec: Six Dimensions and Lock Points

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Consistency rulebook | v1.0.2 | 银橙AI | 2026-12-18 | Six weighted dimensions, asset lock points, delivery interface | Verified (package internal) | 2026-12-18 |
| rework-threshold.md, color-and-lighting-continuity.md, character-and-camera-continuity.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Thresholds, color/lighting, character/camera rules | Verified (package internal) | 2026-12-18 |
| Consistency fixture | package example | 银橙AI | 2026-12-18 | Four-shot sequence review | Illustrative fixture | 2026-12-18 |

## 1. Six dimensions and weights

| ID | Dimension | What is judged | Weight |
|---|---|---|---|
| C1 | Character identity | Face, proportions, age, hairstyle, distinctive marks | 25% |
| C2 | Costume and props | Costume states, accessories, carried items, injury/status marks | 15% |
| C3 | Color and lighting | Palette, key/fill direction, color temperature, grade, exposure | 15% |
| C4 | Environment and set | Layout, architecture, time of day, weather, background action | 15% |
| C5 | Camera and screen direction | Axis, eyeline, shot size, lens/height, movement direction | 15% |
| C6 | Style and rendering | Line weight, shading, texture, UI/VFX language, finish | 15% |

Scores per dimension 0-4 (0 broken, 4 fully consistent); weighted total maps to pass / conditional / rework. Weights can be adjusted per production with written approval, and the chosen weights appear on every report.

## 2. Asset lock points

Lock reference sheets before shot production: character model/state sheet at script lock; costume/prop states at storyboard lock; environment layout and color script at set lock; style guide and render samples at pipeline lock. A lock is a dated artifact with an owner and version. Changes after lock need a change request that lists affected shots and cost; urgent fixes are still allowed but logged. Shot lists reference state IDs and setup IDs, not prose descriptions.

## 3. Delivery interface and cross-discipline handoff

Each department delivers a consistency package: design state sheets (character, costume, props, color script), shot list with setup logs, camera map with axis and eyeline notes, light log per setup, and a change log. 2D, 3D, VFX and UI teams compare against the same locked references at the same pipeline stage (raw/pre-grade/final). Mixed-media productions define how 2D, 3D and live plates are matched: shared color script, same grade stage, shared lens/scale reference. Any deliberate deviation is recorded with narrative reason and approved by the director or supervisor.

## Worked Example

Four-shot dialogue scene, weights as above. Review: C1 character identity 4 (same face/hair model, no drift); C2 costume 3 (cuff unbuttoned in shot 3, deviation); C3 color/light 2 (key light flips screen side in shot 2, shadow direction inconsistent); C4 environment 4; C5 camera 3 (eyeline matches, one 20-degree cut below 30-degree rule); C6 style 4. Weighted: 4x.25 + 3x.15 + 2x.15 + 4x.15 + 3x.15 + 4x.15 = 1.0+0.45+0.30+0.60+0.45+0.60 = 3.40/4 = 85%. C3 is below acceptable threshold (score 2 = major inconsistency) so verdict conditional/rework for C3 and C2; shot 2 is re-lit or regraded, cuff fixed before final.

## Common Misjudgments

1. Treating consistency as a feeling rather than a scored decision. Without dimension-level scores, feedback becomes taste arguments; use the sheet and weights.
2. Locking character sheets before the script is stable. Late design changes invalidate every approved shot; lock at the stated milestone and version artifacts.
3. Applying one weight set silently for a stylized show vs realistic show. Make weights explicit and approved; do not change them retroactively to pass a shot.
4. Comparing departments at different pipeline stages. VFX graded before plate LUT will drift; define the shared stage for all comparisons.
5. Flagging deliberate narrative changes as errors. Record approved deviations with reason; unreviewed deviation is a defect.
6. Using only average score to pass a shot. A very low dimension score (for example C1 = 1) triggers rework even if total is high; use both threshold and average.
7. Forgetting to update references after an approved change. The old sheet keeps causing false defects; version the reference pack and notify all teams.
