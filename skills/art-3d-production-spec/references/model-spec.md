# 3D Model Spec: Budgets, Topology, UV and Transforms

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Model spec rulebook | v1.0.2 | 银橙AI | 2026-12-18 | Triangle budgets, topology, UV, units, LOD, review | Verified (package internal) | 2026-12-18 |
| lod-and-collision.md and export-and-handoff-validation.md in this skill | v1.1 | 银橙AI | 2026-12-18 | LOD chain, collision proxies, export gates | Verified (package internal) | 2026-12-18 |
| Budget fixture | package example | 银橙AI | 2026-12-18 | Mobile hero and prop budgets | Illustrative fixture | 2026-12-18 |

## 1. Triangle budgets by asset class

Set the budget from platform tier and expected on-screen count before modeling. A usable starting table for mobile 3D: hero character 8,000-15,000 triangles; standard enemy 3,000-6,000; interactive prop 1,500-4,000; background prop 300-1,200; foliage card 20-80 per instance. PC/console tiers scale roughly 2-4x. If the scene shows 20 enemies, total enemy count must fit the frame budget, not just each asset's individual limit.

## 2. Topology and normals

Use quads and clean loops on deforming characters; triangles are fine on rigid props. Avoid n-gons, zero-area faces, duplicate vertices, internal faces, non-manifold edges and flipped normals. Normals must point outward; hard edges only where a real crease exists. Weighted normals are allowed on hard-surface assets if the engine supports them; otherwise bake bevels and set smoothing groups explicitly. LODs preserve UV seams and silhouette.

## 3. UV, units and pivot

Keep UV0 within 0-1 with non-overlapping shells; mirror UVs only for textures without text or asymmetry. Lightmap UVs are a separate non-overlapping set when baked lighting is used. Record texel density target (commonly 512 px/m on mobile hero, 256-512 px/m on props) and allow 15% variance. Units: 1 unit = 1 meter, scale applied (1,1,1), axis declared (Y-up or Z-up), pivot at feet for characters, base center for props, at the mount point for attachments.

## 4. Naming and review

Use `SM_` for static meshes, `SK_` for skeletal meshes, `SM_<Name>_LOD<n>`, `COL_<Name>_<nn>` for collision. Review dimensions: silhouette, topology, UV, texel density, transforms, budget and material slots. A model passes only when every dimension is checked; a low-poly model with bad shading or flipped normals fails.

## Worked Example

Mobile hero `SK_Hero_A`: budget 12,000 triangles, measured 11,840; LOD chain 12,000 / 6,000 / 3,000 / 900; one 2048 texture set plus 1024 normal; texel density 540 px/m against 512 target (+5.6%, within 15%); scale applied, pivot at feet, Y-up. Prop `SM_Crate_A`: budget 4,000, measured 3,980; texel 290 px/m on 1024 map. Both accepted with measured values logged.

## Common Misjudgments

1. Budgeting per asset without multiplying by on-screen count. Twenty "small" 4,000-triangle props become 80,000 triangles and blow the frame budget.
2. Leaving non-uniform scale or unapplied rotation on export. Physics, animations and LOD distances then behave differently across engines.
3. Using overlapping UVs for a texture with text or unique markings. Mirrored text appears reversed and lightmap baking produces artifacts.
4. Flipping normals on double-sided mesh to hide backface issues. That breaks lighting and shadows; fix topology or add a proper backface plan.
5. Deleting edge loops on deforming joints to meet the budget. The knees and elbows collapse; reduce hidden areas or texture detail instead.
6. Treating "looks fine in viewport" as acceptance. Check budget, UV, transforms and naming against the sheet; visual impression alone misses handoff failures.
