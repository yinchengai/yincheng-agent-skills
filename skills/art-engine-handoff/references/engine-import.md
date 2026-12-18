# Cross-Engine Import Reference

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Engine import rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Engine-neutral rules, 2D/3D/UI/animation import, checklists | Verified (package internal) | 2026-12-18 |
| platform-export-matrix.md and handoff-acceptance-checklist.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Format/compression matrix, acceptance gates | Verified (package internal) | 2026-12-18 |
| Import fixture | package example | 银橙AI | 2026-12-18 | Character export to Unity and Godot | Illustrative fixture | 2026-12-18 |

## 1. Three engine-neutral rules first

Before any engine-specific switch, enforce three things: source units and axis are recorded, scale and rotation are applied in the DCC file, and material/texture names follow the project convention. Engine differences are handled at import or by an import preset, not by fixing the source differently for each engine. A model that leaves the DCC with unapplied transforms cannot be validated across targets.

## 2. 2D and UI import

For 2D sprites, agree on pixels-per-unit, pivot, filter (point or bilinear), compression format and atlas padding. Keep UI source art at 1x and 2x sizes; generate platform mipmaps only where needed. Fonts: include license, character set, size and fallback font; test missing glyphs for non-Latin text. Nine-slice or sliced sprites record border insets in the import sheet so padding is not compressed by atlas packing.

## 3. 3D, animation and materials

3D model format depends on engine: FBX for Unity/Unreal, glTF preferred for Godot 4. Check axis and unit conversion on import; verify normal map convention; map material slots to shared engine materials rather than creating a new material per asset. Animations: keep clip names, frame rate, loop flag and events; root motion either enabled or disabled consistently. On import, test a character, a static prop and an environment tile before batching. For mobile/mini-game targets, also test package size and texture memory limits; some platforms cap per-package size or disallow runtime shader compilation.

## Worked Example

Character `SK_Hero_A` exported once from the DCC as FBX (1 unit = 1 m, Y-up, scale applied) and glTF 2.0 for Godot 4. Unity imports FBX with OpenGL normals, one shared material `M_Hero_A`, clips `idle`, `run`, `attack_a` with events intact. Godot imports glTF with the same units and clip names; its import preset applies ETC2/ASTC. Unreal import uses the same FBX with Z-up conversion at import, no source rotation. Three-asset smoke test checks height 1.8 m, normal lighting direction, material slots and clip event names on all targets before batch import.

## Common Misjudgments

1. Exporting a rotated model to fix a Z-up engine. The 90-degree rotation gets baked into source data and breaks re-import elsewhere.
2. Letting the importer auto-create one material per mesh. Shared materials become duplicated; draw calls grow even with atlased textures.
3. Using pixel units without a pixels-per-unit convention for 2D. Sprites import at wildly different scales and pivots land off-center.
4. Testing only on the primary engine. A second target reveals axis, compression or shader differences late; run the three-asset smoke test on every target.
5. Forgetting font licensing and glyph coverage. A missing font or character set breaks the UI after handoff and can create legal exposure.
6. Packing sliced UI sprites without preserving borders. Nine-slice edges distort when the atlas compresses or pads; record insets and use uncompressed or lossless for UI where needed.
7. Assuming animation events survive every importer. Some pipelines drop or rename events; verify the event list after import and re-map if necessary.
