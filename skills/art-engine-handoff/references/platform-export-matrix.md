# Platform Export Matrix

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| engine-import.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Engine-neutral import rules, 2D/3D/UI checklists | Verified (package internal) | 2026-12-18 |
| Engine import documentation | engine docs | Unity / Unreal / Godot / Cocos | not re-read this session | Format, axis, compression and audio conventions | Name-level only | 2026-12-18 |
| Mobile GPU texture format support | platform documentation | Apple / Google / Khronos | not re-read this session | ASTC, ETC2, BC format availability | Name-level only | 2026-12-18 |

## 1. Target matrix

Use this table to choose one export route per platform. Confirm the engine version's importer before batch exporting; values below are baseline conventions, not a substitute for the target project's import preset.

| Target | Mesh format | Unit / up axis | Normal map | Mobile texture | Desktop texture | Audio | UI / sprite |
|---|---|---|---|---|---|---|---|
| Unity | FBX (or glTF with verified importer) | 1 m, Y-up, forward -Z | OpenGL unless project overrides | ASTC 6x6, ETC2 fallback | BC7 color, BC5 normal | Vorbis for long, PCM for short | PNG atlas, 1x/2x variants |
| Unreal Engine | FBX | 1 cm display unit, Z-up, forward X | DirectX | ASTC on mobile, BC on desktop | BC7 / BC5 | MetaSounds or imported WAV | Texture2D with UI brush settings |
| Godot 4 | glTF 2.0 preferred | 1 m, Y-up, forward -Z | OpenGL | ETC2/ASTC via import preset | S3TC/BPTC | Ogg Vorbis | PNG + AtlasTexture |
| Cocos Creator | FBX or glTF for 3D; PNG for 2D | 1 m, Y-up | OpenGL | ASTC / ETC2 per platform build | per desktop target | Ogg / MP3 for BGM, WAV for SFX | Auto-atlas, PNG, power-of-two |

## 2. Texture and audio rules

Compress color textures in sRGB and normal/mask textures in linear; verify the engine's import flag rather than trusting the filename. Keep source PSD/TGA/EXR files out of the runtime folder. For mobile, 2048 atlases are the practical ceiling for a single screen's UI; a 4096 atlas is acceptable only when profiling shows it loads on the target device and does not push the package over budget. Use Vorbis at 96-128 kbps for music longer than 5 seconds, and uncompressed or ADPCM short effects under 1 second to avoid decode latency.

## 3. Axis and scale traps

A model authored Y-up imported into a Z-up engine should be rotated once at import or by the engine's conversion setting, not fixed by applying a 90-degree rotation in the source file. Check the bounding box after import: if a 1.8 m character reports 180 units in a centimeter engine, the export scale is wrong. Verify three assets per class (character, prop, environment tile) before importing a batch.

## Worked Example

A 2D mobile UI pack exported to three targets from one source set: 14 icons on a 2048 atlas, plus 6 panels packed on a second 1024 atlas. Unity build uses ASTC 6x6 with ETC2 fallback; Godot build imports the same PNGs and applies ETC2/ASTC in its import preset; Cocos build uses auto-atlas with PNG source. The normal-mapped 3D hero uses BC7 color and BC5 normal on desktop, ASTC 6x6 on mobile. After import, each target reports three validation checks: 1.8 m character height, open-GL normals lit from the expected side, and UI draw calls equal to 2 (one per atlas).

## Common Misjudgments

1. Using one FBX export for every engine with the same axis settings. Z-up targets then need a corrective rotation, which often gets applied inconsistently across assets.
2. Judging compression by file size alone. A BC7 texture can look better and load faster than a larger PNG while still fitting memory budgets; measure load time and memory, not just disk size.
3. Packing normal maps with sRGB enabled. The lighting looks washed out or inverted; set the texture import type to Normal Map and verify on a known test sphere.
4. Assuming mobile devices all support ASTC. Fall back to ETC2 for older targets, and confirm the store's required texture format for the selected graphics API.
5. Exporting audio at 320 kbps "for quality". Music and long ambience waste package space; Vorbis at 96-128 kbps is transparent enough for game playback in most cases.
6. Letting the importer create a material per asset. Shared materials must map to shared engine assets; otherwise draw calls multiply even when textures are atlased.
7. Skipping the three-asset smoke test before batch import. A wrong axis or scale caught on one asset costs minutes; caught after 200 assets it costs a re-export day.
