# Color, Lighting and Grade Continuity

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| consistency-spec.md and rework-threshold.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Six consistency dimensions, thresholds, rework flow | Verified (package internal) | 2026-12-18 |
| Color script and lighting continuity practice | production practice | Cinematography and animation references | not re-read this session | Palette, key direction, color temperature, grading match | Name-level only | 2026-12-18 |
| Lighting continuity fixture | package example | 银橙AI | 2026-12-18 | Four-shot sequence in two locations | Illustrative fixture | 2026-12-18 |

## 1. Color script and palette limits

Before shots are produced, define a color script: one swatch strip per scene or emotion beat, with 3-5 dominant colors and their roles (base, accent, highlight, shadow). Limit the recurring palette to a defined set per arc; a new color enters only when it carries narrative meaning (danger, magic, a new faction). Record values as hex or calibrated swatches so 2D, 3D, UI and VFX teams share the same reference. Check chroma as well as hue: a muted scene and a saturated scene can share hue yet read as different worlds.

## 2. Lighting direction and color temperature

For each setup record: key light side (screen left/right, front/back), fill ratio, color temperature (tungsten around 3200 K, daylight around 5600 K, mixed practicals noted), time of day, weather and shadow hardness. Across reverse cuts, the key side must stay consistent relative to the scene, not relative to the camera; if the camera crosses the axis, the key side flips on screen only if the physical light also flips, which needs a motivation. Day/night changes require a transition shot or explicit time cut, otherwise the audience reads it as a continuity error.

## 3. Grade and skin-tone check

Grade each shot against a reference still from the scene, not from memory. Compare black level, white balance, midtone exposure and skin-tone hue across cuts. Keep a neutral reference object (white card, gray wall) in the scene when possible. Animated and VFX shots are compared with the live-action or 2D plate at the same signal stage: raw, pre-grade or final. If a shot intentionally shifts palette, log the narrative reason in the scene notes so reviewers do not flag it as drift.

## Worked Example

Four-shot dialogue sequence in an office, late afternoon. Shot 1 wide: key from window screen-right, 5200 K, shadows soft. Shot 2 reverse on B: key still from screen-right (window behind B's shoulder), matched at 5200 K. Shot 3 close-up A: a practical desk lamp adds 3000 K warmth on A's screen-left; the colorist keeps the lamp motivation visible in frame. Shot 4 insert of a document: graded to the same white balance; the paper neutral reads 6500 K in the raw file but matches the 5200 K scene after grade. The lighting log records key side, temperatures and shadow softness per setup; the close-up's warm lamp is logged as intentional. No shot fails consistency review; the colorist notes one shot where the shadow direction flipped because the window light was moved between takes, which is sent back for a reshoot.

## Common Misjudgments

1. Comparing shots by eye without a calibrated monitor. Memory adapts to color; a side-by-side on a calibrated display catches casts that look fine in isolation.
2. Keeping the key light on the camera's left for every angle. That flips the physical light between reverse shots and makes shadows jump across the cut.
3. Treating a deliberate palette shift as continuity error. Log intentional shifts with the narrative reason; uncritical consistency can flatten a designed reveal.
4. Matching only hue and ignoring saturation and contrast. Two shots can share the same blue cast but differ in saturation or shadow density, making the cut feel uneven.
5. Grading VFX and live-action at different stages. If VFX is graded before the plate's final LUT, the composite will drift when the plate is graded; define the shared stage.
6. Ignoring skin-tone consistency under mixed lighting. Skin is the most sensitive reference; check it first when comparing day, tungsten and mixed-light setups.
7. Letting each vendor keep their own palette file. Shared swatches and a central color script prevent drift across outsourced episodes or levels.
