# Art Performance Budgets and Device Acceptance

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Performance budget rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Six budget layers, tiers, revert algorithm, compression | Verified (package internal) | 2026-12-18 |
| platform-export-matrix.md and handoff-acceptance-checklist.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Export matrix, acceptance gates | Verified (package internal) | 2026-12-18 |
| Budget fixture | package example | 银橙AI | 2026-12-18 | Mobile scene budget calculation | Illustrative fixture | 2026-12-18 |

## 1. Six budget layers

A complete budget covers: frame time (ms), triangle count per frame, draw calls per frame, texture memory, mesh memory and runtime audio/particle load. Missing any layer lets an asset pass locally while the scene misses frame rate. State the target device and frame rate (for example 60 fps on a 2022 mid-range phone) next to every budget.

## 2. Reference tiers and working backwards

Starting values for mobile 60 fps: frame 16.6 ms; total triangles 150k-300k visible; draw calls 80-150; texture memory 128-256 MB; mesh memory 40-80 MB. For lower-end devices halve draw calls and texture memory. Work backwards: a scene with 20 visible props at 3,000 triangles each is 60k before characters; a 30-character crowd at 2,000 is another 60k. If the sum exceeds the triangle budget, cut instance cost first (LOD, impostor) and reduce texture resolution for assets below the screen-size threshold.

## 3. Compression and draw calls

Match texture format to platform: ASTC 6x6 or ETC2 on mobile, BC7/BC5 on desktop, with color and normal imported under the right color space. Atlas small props to reduce material count; share materials across variants; avoid per-instance unique textures. Batch by material where the engine supports instancing. For draw calls, count after batching, not just mesh count.

## 4. Device acceptance and overrun causes

Acceptance is measured on the lowest supported device in a representative scene, not in the editor. Record average and p95 frame time over a fixed replay or scripted camera path, memory peak and package size. Common overruns: too many unique materials, 2K-4K textures on background props, transparent overdraw, unbatched particles, duplicated crates, unused assets still in build, and uncompressed audio or textures. When over budget, cut the largest contributor first and re-measure; do not optimize by intuition.

## Worked Example

Mobile scene target 60 fps, 180k triangles, 120 draw calls, 200 MB texture memory. Before: 240 draw calls, 320 MB textures, 260k triangles. Causes: 30 unique prop materials, six 2048 textures on background props, duplicated mesh variants. Fixes: merge props to 8 shared materials (120 draw calls), downscale four background textures from 2048 to 1024 (texture memory 180 MB), add LOD1 to six high-count props (210k triangles). Add impostors for 40 distant trees (195k). Device test on low-end phone: p95 frame time 17.2 ms, still above 16.6 ms; profile shows transparent particles overdraw; particle tier reduced, p95 drops to 15.9 ms. Budget met with actual numbers.

## Common Misjudgments

1. Setting only a triangle budget. Draw calls and texture memory often bottleneck mobile frames before triangle count does.
2. Measuring in the editor or on a desktop. Editor overhead hides mobile GPU cost; accept on the lowest supported device.
3. Optimizing many tiny contributors before the largest. Find the top three by profiling and cut them first; scattered micro-optimizations waste time.
4. Cropping texture sizes for hero assets first. Background props with high resolution usually offer larger memory savings with no visible loss.
5. Ignoring package size and load time. Texture memory and download size are separate budgets; a scene can run fine but take too long to load or exceed a store limit.
6. Assuming batching is automatic. Unique materials, different shader variants or runtime-modified colors break batching; count draw calls after batching.
7. Leaving unused assets in the project. Unreferenced textures and meshes still ship unless explicitly excluded; audit build output, not just the scene.
