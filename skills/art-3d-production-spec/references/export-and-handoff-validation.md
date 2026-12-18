# Export Settings and Handoff Validation

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| model-spec.md and texture-pbr.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Naming, topology, channel and color-space rules | Verified (package internal) | 2026-12-18 |
| FBX and glTF export option conventions | format documentation | Autodesk / Khronos | not re-read this session | Axis, scale, tangent and animation export switches | Name-level only | 2026-12-18 |
| Game engine import conventions | engine documentation | Unity / Unreal / Godot | not re-read this session | Units, axis, normal-map convention, material import | Name-level only | 2026-12-18 |

## 1. Freeze the export profile before modeling starts

Write one export profile per target engine and commit it next to the asset. The profile fixes: unit scale, up axis, forward axis, normal-map convention, tangent space, smoothing method, material naming, texture packing, LOD suffix and collision naming. Changing the profile mid-production invalidates every asset exported before the change.

Baseline profile for a Y-up engine: 1 unit = 1 meter, scale applied (`1,1,1`), rotation applied, origin at the specified pivot, forward axis recorded, tangents exported, triangulation on export, no cameras or lights. For a Z-up engine, rotate only at export or via a wrapper root; never bake a 90-degree rotation into mesh data.

## 2. Export validation gates

| Gate | Check | Fail action |
|---|---|---|
| Geometry | Triangle count within LOD ceiling; no non-manifold edges; normals face outward; no loose vertices | Return to artist with the count sheet |
| Transform | Scale and rotation applied; origin at feet or center as specified; dimensions in meters | Fix in the DCC file, re-export, re-check |
| UV | UV0 inside 0-1 for unique textures; no overlapping lightmap UVs; texel density within 15% of target | Unwrap before handoff |
| Materials | Material slots named `M_<Asset>_<Part>`; no missing slot; albedo/emissive in sRGB; mask/normal in linear | Reassign in DCC, not in engine |
| Textures | Packed to the approved channel map; size power-of-two; normal convention matches engine | Repack and rename |
| Package | Manifest lists render mesh, LODs, collision and textures; each file has an owner and version | Reject package until the manifest balances |

## 3. Handoff manifest

The manifest is a one-row-per-asset table: asset name, class, LOD triangle list, texture list and dimensions, collision hull count, pivot description, export preset version, source file path, reviewer and status. Status uses `accepted`, `accepted-with-note` or `returned`. A returned row names the failed gate and the exact rework.

## Worked Example

Asset `SM_CrateSupplies_A`, mobile tier, LOD budgets 4,000 / 2,000 / 900. Export check records 3,980 triangles at LOD0, 1,940 at LOD1 and 860 at LOD2; scale `1,1,1`; pivot at base center; one 1024 albedo and one 1024 packed mask/normal; two convex hulls. All six gates pass, status `accepted`. A second asset returns at the UV gate because texel density is 19% below target and the lightmap UVs overlap in the lid region.

## Common Misjudgments

1. Checking only the triangle count and treating the asset as ready. Count passes while unapplied scale, flipped normals or an empty material slot still break import.
2. Exporting with embedded media on every asset. It multiplies package size and blocks shared material batching; export material references and ship textures once.
3. Letting the engine auto-fix normals or tangents. Silent engine fixes differ across targets and make the DCC file non-reproducible.
4. Naming LODs `_lod1`, `_LOD1` and `_Lod1` across teams. Pick one suffix and enforce it; import scripts are case-sensitive.
5. Packing textures before deciding the target shader. A channel map that looks efficient in one engine may leave the roughness channel unused in another.
6. Treating a returned asset as accepted-with-note because the deadline is close. Status must reflect the gate result; schedule pressure is a separate field.
7. Forgetting source files. A handoff without the DCC source cannot answer a retexture request; list it in the manifest even when it is delivered separately.
