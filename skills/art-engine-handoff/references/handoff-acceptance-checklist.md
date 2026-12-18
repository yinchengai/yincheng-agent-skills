# Handoff Acceptance and Provenance Checklist

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| performance-budget.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Budget tiers, revert formulas, device measurement | Verified (package internal) | 2026-12-18 |
| Provenance and license disclosure rules | package policy | 银橙AI | 2026-12-18 | Source declaration, AI-generated asset flags, third-party licenses | Verified (package internal) | 2026-12-18 |
| Platform asset review requirements | store guidelines | Apple / Google / Steam | not re-read this session | Disclosure of generated assets, rights clearance | Name-level only | 2026-12-18 |

## 1. Package manifest fields

Every handoff package carries a manifest table with: asset ID, class, source file, exporter preset version, runtime files, triangle counts per LOD, texture list with dimensions and color space, collider list, animation clips, audio files, license or provenance note, owner, date and status. Missing fields make the package incomplete; do not accept a package on the promise that the manifest will follow.

## 2. Acceptance sequence

1. **Manifest balance**: every runtime file is listed, every listed file exists, naming matches the project convention.
2. **Budget comparison**: measured triangle, texture memory, draw call and audio duration against the tier table. Record actual and limit, not just pass/fail.
3. **Import smoke test**: import into the target engine and open one representative scene; check units, axis, normals, materials, collider visibility and animation events.
4. **Device smoke test**: run the target device or lowest supported tier; capture frame time and memory before and after the package is loaded.
5. **Rights and provenance check**: third-party assets have a license record; AI-generated or AI-edited assets carry the project's disclosure flag and have been reviewed by a human before shipping.

## 3. Status definitions

`accepted`: all gates pass, numbers recorded. `accepted-with-note`: passes now, one non-blocking follow-up is listed with an owner and due date. `returned`: at least one gate fails; the manifest names the gate, the measured value and the required fix. A returned package re-enters at gate 1, not at the failed gate.

## Worked Example

A 12-asset environment pack arrives with 9 props, 2 modular wall pieces and 1 decal sheet. Budget check: 11 meshes within their tier ceilings; one wall piece is 7% over its triangle ceiling and has 3 collision hulls instead of the allowed 2. Status `returned`, two lines in the manifest, due in 2 working days. After decimation and hull merge, the resubmission reports 5,980 triangles against a 6,000 ceiling and 2 hulls; status becomes `accepted-with-note` because the decal sheet still lacks a provenance record.

## Common Misjudgments

1. Accepting a package because screenshots look right. Acceptance is about the manifest, measured budgets and reproducible import, not a beauty shot.
2. Recording only pass/fail without actual values. Without actual-versus-limit numbers the next artist cannot see how much headroom remains.
3. Treating a provenance gap as a documentation task for later. Missing rights records can block a store submission or force asset replacement after marketing material is already published.
4. Counting source files against the runtime budget. Budgets apply to what ships; source files belong in the source archive and are tracked separately.
5. Letting the artist choose the tier after seeing the asset. Tier follows the asset class and usage in the scene; otherwise every hero prop is declared "tier S".
6. Re-running only the failed gate on resubmission. A changed mesh can break UVs, material slots or colliders; the whole sequence runs again.
7. Using "final", "final2" or dates in filenames as the version control. Use the manifest version and source repository revision so the runtime file can be traced back.
