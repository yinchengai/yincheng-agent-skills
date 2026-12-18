# PBR Textures, Channels and Material Parameters

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| PBR texture rulebook | v1.0.2 | 银橙AI | 2026-12-18 | Channel map, color space, resolution, packing, baking | Verified (package internal) | 2026-12-18 |
| export-and-handoff-validation.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Export gates and channel validation | Verified (package internal) | 2026-12-18 |
| Texture fixture | package example | 银橙AI | 2026-12-18 | Mobile prop texture set | Illustrative fixture | 2026-12-18 |

## 1. Channels and color space

Deliver only channels the material uses. Base color and emissive are sRGB; normal, roughness, metallic, ambient occlusion and height are linear. Do not bake lighting into base color. In a metallic-roughness workflow: base color RGB, normal RGB, and one packed mask (R = ambient occlusion, G = roughness, B = metallic) is a common mobile layout. Each texture must state its channel packing and color space on the manifest.

## 2. Resolution and texel density

Choose texture size from screen size and texel density, not from habit. Power-of-two textures: 256/512 for small props and UI icons, 1024 for standard props, 2048 for hero assets, 4096 only for hero close-ups with a written reason. Keep texel density consistent within a scene: a 2 m prop at 1024 px covers about 512 px/m on one axis before UV waste; if the UV layout uses 75% of the texture, effective density drops, so pack UVs efficiently and verify with a checker map.

## 3. Normal maps and material parameters

Agree on normal format (OpenGL vs DirectX) per engine and write it on the texture or manifest; flipping green channel on the wrong engine makes lighting look inverted. Do not mirror normal-map islands as text mirroring changes vector directions; mirrored UVs require normal-map baking with mirror handling. Material parameter ranges: roughness 0.04-0.95 to avoid mirror or flat extremes, metallic near 0 or 1 for dielectrics/metals, AO multiplied lightly (0.7-1.0) rather than used to paint shadows.

## 4. Baking and export

Bake from high-poly to low-poly with a cage that covers all detail; check ray distance, antialiasing and padding (at least 4-8 px dilation) to prevent seams. Export PNG/TGA for editing, and engine-specific compressed formats for runtime. Keep source PSD/TGA/EXR in the source archive, not the runtime folder.

## Worked Example

Metal ammo box prop, mobile: 1024 texture set. Packed mask R = AO, G = roughness, B = metallic; base color sRGB; normal linear, OpenGL. Texel density 500 px/m against 512 target (-2.3%). UV packing 82% coverage; one 1024 set instead of two 512 sets reduces material slots to one. Material: roughness 0.35 on painted metal, 0.7 on worn edges; metallic 0 on paint, 1 on scratches. Bake cage 1.5 mm, ray distance 2 mm, padding 8 px. Review passes; manifest lists channel packing and normal convention.

## Common Misjudgments

1. Putting roughness or metallic in an sRGB texture. Linear data read as sRGB produces a washed-out response; set import type to linear/mask.
2. Packing AO, roughness and metallic without documenting channel order. Another artist or engine unpacks the wrong channel; include the map in the manifest.
3. Using one texture size for every prop. Small props waste memory and hero assets look blurry; tie size to texel density.
4. Baking with too tight a cage or no padding. Rays miss detail or seams bleed; test the bake on a UV checker or seam view.
5. Assuming one normal-map convention works in every engine. Check green-channel direction and tangent basis before importing; flip only at import, not by repainting.
6. Painting baked lighting into base color to add depth. It conflicts with real-time lighting and shadows; use geometry, AO and material response instead.
7. Exporting 4K sources into the runtime package. It inflates download size and memory; keep source files in the archive and ship only runtime resolutions.
