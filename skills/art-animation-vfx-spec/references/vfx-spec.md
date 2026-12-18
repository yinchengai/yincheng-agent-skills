# VFX Spec: Layers, Timing, Brightness and Performance

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| VFX spec rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Effect classes, texture rules, layers, timing, budgets | Verified (package internal) | 2026-12-18 |
| vfx-budget-and-pooling.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Tier limits, overdraw, pooling | Verified (package internal) | 2026-12-18 |
| VFX fixture | package example | 银橙AI | 2026-12-18 | Hit spark and ultimate burst budgets | Illustrative fixture | 2026-12-18 |

## 1. Layer structure

Build an effect from four layers: anticipation or charge, core impact, debris or particles, and dissipation. Each layer has a job and a timing window. Hit effects align the core impact with the active frame and the sound within one frame. UI/readability layers (target ring, damage number) stay separate from combat VFX so they can be disabled for performance or reduced-motion.

## 2. Texture and blend rules

Use one shared atlas per effect family, power-of-two (512 for small hits, 1024 for major effects). Pack RGB for color and alpha or mask into RGBA; additive blending uses black background, alpha blending uses transparent pixels and avoids halos. Avoid per-particle lights, depth-writing transparency and soft-particle shaders on low-end mobile. Do not rely on brightness alone to distinguish friendly and enemy effects; shape and color both differ.

## 3. Timing, brightness and occlusion

A hit spark typically lasts 0.2-0.4 s; a heavy impact 0.6-1.1 s; a ground telegraph must appear early enough to read (at least 0.5 s on mobile). Keep the brightest frame brief; a full-screen white flash causes discomfort and hides the action. Effects should not cover the hitbox or the player's character for more than a few frames; check readability from the gameplay camera. Limit screen coverage and additive overlap to the tier budget.

## 4. Interface with animation and code

Effects are spawned by frame events with named sockets (weapon tip, ground, impact point) and inherit orientation. If an effect depends on hit direction, record the direction vector and test all four cardinal directions. VFX required by gameplay (telegraph, target lock, invulnerability) must never be pooled away or skipped; decorative particles can be scaled down on low tiers.

## Worked Example

Mobile hit spark S: 24 particles, 1 draw call, 512 atlas, lifetime 0.25 s, additive, pool 8. Ultimate A: 92 particles, 2 draw calls, 1024 atlas, lifetime 1.1 s, pool 4; charge telegraph 0.6 s with ground ring visible from camera. Stress test: 12 hits + 2 ultimates live = 472 particles, peak 16 draw calls, all pooled. One issue found: the ultimate core flash covers 45% of screen for 0.2 s and hides the boss wind-up; brightness and size are reduced to 25% coverage and 0.12 s.

## Common Misjudgments

1. Making every effect brighter and larger to feel impressive. Stacked flashes hide combat telegraphs and increase fill-rate cost; reserve strongest feedback for the heaviest actions.
2. Building one layer with many timed sub-effects that cannot be reused. Split anticipation, impact and dissipation so timing changes do not require rebuilding the whole effect.
3. Separating friendly and enemy effects by hue alone. Color-blind players miss the difference; use distinct shape and motion plus color.
4. Putting gameplay-critical telegraphs in the same pool as decorative sparks. Under pressure the pool recycles the telegraph away; keep gameplay VFX non-recyclable or higher priority.
5. Using additive blending with a non-black background or alpha halos. The quad edge becomes visible; check source textures on a dark and light background.
6. Forgetting to spawn by socket/rotation. Effects point the wrong way when characters turn; test all directions and movement states.
7. Ignoring camera framing. An effect that looks right in the editor close-up can fill the screen in gameplay; validate in the actual camera and on the lowest device.
