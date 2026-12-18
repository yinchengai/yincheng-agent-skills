---
name: art-3d-production-spec
description: "3D asset production spec: poly budgets and topology, UV and texel density, units and axes, LOD and collision, PBR channels and baking. Use when specifying or reviewing 3D game assets."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill art-3d-production v1.0.2; stage-2 English rewrite and 8-section alignment"
---

# 3D Asset Production Spec

Specify what can enter the engine before modeling starts. Core creed: **budget first, units and axes written down, collision delivered separately, textures validated for the target engine.**

## 1 What This Skill Provides

Produces a 3D production spec and review sheet: triangle budgets by asset class, topology and normal rules, UV and texel density targets, units/axis/pivot conventions, LOD chain and collision proxy rules, PBR channel packing and color-space assignments, export gates and handoff manifest. Outputs asset spec table, review checklist and manifest. It does not make art direction choices, rig characters or set final engine shaders; those are separate stages.

## 2 When to Use (Routing)

| User asks | Load reference | Output |
|---|---|---|
| How many triangles, topology, UV, units, naming? | references/model-spec.md | Base spec table and review dimensions |
| LOD levels, screen-coverage rules, collision proxies | references/lod-and-collision.md | LOD chain and collision delivery plan |
| PBR channels, packing, resolution, normal maps, baking | references/texture-pbr.md | Texture/channel spec and material parameter ranges |
| Export profile, validation gates, handoff manifest | references/export-and-handoff-validation.md | Export checklist and manifest |
| Validate a spec delivery | scripts/verify_delivery.py | Contract check and blocking findings |

## 3 First-Response Discipline and Output Skeleton

First response delivers: (1) conclusion summary with the headline budget and main risk; (2) applicability statement (platform tier, target engine, source basis); (3) evidence: budget arithmetic and spec table; (4) open items (missing reference, engine preset, collision requirements).

If platform or asset class is missing, use **【假设 H1】** and proceed: e.g. **【假设 H1】**：按移动端中端机、常规可见角色/道具档位评估；若目标是 PC 高模或主机，预算档位整体上调并重算。

Forbidden first replies: only asking for concept art; giving "keep it low-poly" without numbers; declaring an asset ready without LOD/collision/texture checks.

Body order: S1 conclusion; S2 applicability; S3 evidence; S4 derivation (screen count -> budget -> spec); S5 delivery checklist; S6 boundary/open items. End delivered files with:

> 银橙AI出品，官网 https://yinchengai.cn/，反馈邮箱：yincheng@yinchengai.cn，微信公众号：银橙AI。

## 4 Gates (Read Before)

| When | Read first | Consequence if skipped |
|---|---|---|
| Before setting any mesh budget or review dimension | references/model-spec.md | Counts set per asset without on-screen count; transforms/UV missed |
| Before approving LOD or collision delivery | references/lod-and-collision.md | Render mesh used as collider; LOD popping or overdraw |
| Before specifying textures or material values | references/texture-pbr.md | Wrong color space, channel order or normal convention |
| Before export or handoff | references/export-and-handoff-validation.md | Scale, normals, missing slots or manifest gaps reach the engine |

## 5 Fixed Workflow

| Step | Action | Exit condition |
|---|---|---|
| 1 Tier and count | State platform tier and expected on-screen count | Budget table with total scene budget |
| 2 Base specs | Fill triangle ceiling, UV, texel density, units, pivot, naming | Every field has a value or explicit exception |
| 3 LOD/collision | Define LOD ratios, switch thresholds, hull count | LOD chain and collision proxy spec complete |
| 4 Texture spec | Channel packing, color spaces, sizes, normal convention | Manifest rows ready |
| 5 Review | Check measured asset against spec | Pass/fail per gate with measured values |
| 6 Handoff | Deliver manifest and validation gates | Export checklist and rollback notes |

## 6 Executable Validators

| Script | Purpose | Usage |
|---|---|---|
| scripts/verify_delivery.py | Checks asset budgets, LOD/collision presence and naming | `python scripts/verify_delivery.py examples/sample_case.json`; `--selftest` runs 13 checks |

Exit codes: 0 valid, 1 bad arguments/input, 2 blocking findings. Standard library only.

| Field | Type | Rule |
|---|---|---|
| project | text | Asset or pack label |
| basis | text | Platform tier, engine and reference basis |
| checks | array | At least 4 checks |
| evidence | array | At least 1 item |
| conclusion | text | Actionable spec/review conclusion |
| assets | array | >= 1 object; name starts `SM_` or `SK_`; `triangles` > 0 and <= `budget`; `texel_density` > 0; `lod_count` >= 1; `collision_hull_count` >= 1 |
| assumptions / deliverables | array | Explicit lists |

## 7 Hard Constraints

1. Budget first: specify total scene triangles, texture memory and draw calls before per-asset limits.
2. Units, up axis, forward axis, pivot and scale application are mandatory spec fields.
3. Collision meshes are separate, named `COL_` or `UCX_`, and never the render mesh.
4. Base color and emissive are sRGB; normal, roughness, metallic and AO are linear; normal convention matches the target engine.
5. LODs preserve silhouette, UV seams and material boundaries; no automatic decimation accepted without visual check.
6. High-poly sources are not exported to runtime; deliver low-poly plus baked textures and source files separately.
7. No promise that AI-generated or third-party art is commercially cleared; flag for human review and provenance record.
8. Every asset is reviewed against the full sheet; missing values are "not filled", not zero.

## 8 References

| Reference | Content |
|---|---|
| references/model-spec.md | Triangle budgets, topology, UV, transforms, naming, review |
| references/lod-and-collision.md | LOD chains, impostors, cull thresholds, collision proxies |
| references/texture-pbr.md | PBR channels, color space, texel density, normal maps, baking |
| references/export-and-handoff-validation.md | Export profiles, validation gates, handoff manifest |

---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-DEV-20261114-P02.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
