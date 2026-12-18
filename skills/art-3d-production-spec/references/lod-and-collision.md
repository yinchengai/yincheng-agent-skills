# LOD Chains, Impostors and Collision Proxies

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| model-spec.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Base budgets, topology, unit rules and naming | Verified (package internal) | 2026-12-18 |
| LODGroup and visibility-range practice | engine documentation | Unity / Godot / Unreal docs | not re-read this session | Screen-coverage switching and culling conventions | Name-level only | 2026-12-18 |
| Mobile asset budgets | project table in this package | 银橙AI | 2026-12-18 | Tier-based triangle and collider allowances | Verified (package internal) | 2026-12-18 |

## 1. LOD chain ratios

Start from the approved LOD0 triangle count. Do not invent a second budget for lower levels.

| Level | Triangle target | Switch rule (mobile) | What may disappear |
|---|---|---|---|
| LOD0 | 100% | Full detail within close camera range | Nothing |
| LOD1 | 45-55% | Below 50% screen height | Subdivided curvature, hidden bolts, interior faces |
| LOD2 | 20-28% | Below 20% screen height | Small silhouettes under 2% of object height, secondary folds |
| LOD3 | 8-12% or impostor | Below 6% screen height | All geometry except silhouette and major planes |
| Cull | 0% | Below 3-4% screen height | Everything; shadow proxy may remain if shadows are baked |

Use voxel or quadric decimation first, then hand-fix the silhouette. Preserve UV seams and material boundaries; an automatic 50% reduction that produces 20% of the visual quality is a failed LOD, not a pass.

## 2. Impostors and billboards

A billboard is acceptable for distant props, foliage and crowd instances when the camera never orbits close to the object. Bake albedo plus normal or a sphere-map lookup, store it in one atlas shared across the prop family, and switch only when the object is smaller than 6% of view height. Do not use a billboard for the hero weapon, a character seen in dialogue, or anything that casts a dynamic shadow within 10 meters.

## 3. Collision delivery rules

- Deliver collision as separate named meshes: `COL_<Asset>_<NN>` for simple primitives and `UCX_<Asset>_<NN>` for UE convex hulls. Never leave the render mesh assigned as the collider.
- Characters use a capsule plus at most one extra sphere or box for the head or shield. Do not build capsule collision from a concave mesh.
- Static props use boxes or convex hulls with at most 3 hulls per asset; a hull with more than 24 vertices needs a written reason.
- Mark collision meshes as non-renderable, disable shadows, remove UVs and materials, and keep pivot identical to the render asset.
- Leave walkable gaps at least 4 cm wider than the character capsule radius on each side; artistic trim must not narrow a path below the navigation budget.

## Worked Example

Mobile hero character, LOD0 budget 12,000 triangles. The approved chain is 12,000 / 6,000 / 3,000 / 900, with culling below 3.5% of screen height. Collision is one 34 cm radius capsule plus one 18 cm head sphere. The render mesh has 12,000 triangles; collision has 32 triangles. A team that instead ships the render mesh as collision raises the physics cost roughly 375 times on that object and still misses the walkable-gap rule.

## Common Misjudgments

1. Treating LOD percentages as exact triangle quotas and failing a 6,200-triangle LOD1 that otherwise looks identical at 45% screen height. Treat them as ceilings with tolerance, not exact counts.
2. Switching LODs by distance alone. Camera FOV and resolution change apparent size, so screen coverage is the stable trigger.
3. Using one global LOD bias for all prop classes. A 3 cm coin and a 12 m tower cannot share a 40% switch threshold.
4. Deleting UVs or smoothing data from LOD1 before checking that lightmaps or material blends still work. Baking and vertex color need their channels retained.
5. Letting collision hulls inherit scale from a parent with non-uniform scale. Physics engines dislike non-uniform scale on convex hulls; apply scale before export and confirm the hull count.
6. Counting impostor billboards as free. They still consume overdraw, alpha-test cost and atlas memory, so report their quad count and blend mode in the budget.
7. Accepting automatic decimation when the silhouette collapses at 8% view height. Silhouette preservation outranks hitting the exact triangle number.
