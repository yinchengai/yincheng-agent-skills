# VFX Budget, Overdraw and Pooling

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| vfx-spec.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Effect classes, texture rules, particle starting values | Verified (package internal) | 2026-12-18 |
| Mobile GPU fill-rate guidance | engine documentation | Unity / Godot mobile guides | not re-read this session | Overdraw, transparency cost, compression | Name-level only | 2026-12-18 |
| Project effect budget table | package fixture | 银橙AI | 2026-12-18 | S/A/B/C tier limits for particles and draw calls | Verified (package internal) | 2026-12-18 |

## 1. Tier definitions and hard ceilings

Classify every effect by gameplay importance before authoring. The tier determines particle count, draw calls, texture size and lifetime.

| Tier | Use | Max live particles | Max draw calls | Atlas | Default life | Pool per scene |
|---|---|---|---|---|---|---|
| S | Skill hit, pickup, spawn | 32 | 1 | 512 | 0.35 s | 8 |
| A | Ability impact, explosion, level-up | 96 | 2 | 1024 | 0.9 s | 4 |
| B | Combo flourish, projectile trail | 64 | 2 | 1024 | 0.6 s | 6 |
| C | Ambient, looping weather | 160 total | 1 | 1024 | loop | 2 |

Any effect exceeding its tier needs a written exception naming the scene and the measured frame cost.

## 2. Overdraw and material rules

Keep additive particles small and overlapping no more than three deep; measure worst-case screen coverage, not average. A full-screen additive flash at 1080p may cost more than a 5,000-particle burst confined to 8% of the screen. Use one material per effect where possible, pack alpha/emission/mask into one RGBA texture, and avoid per-particle lights, depth write and soft-particle shaders on low-end mobile. Particles that stay under 32 px should use a shared low-resolution atlas rather than separate textures.

## 3. Pooling and lifecycle

Preallocate each pool during scene load; do not instantiate effects on the first hit. Every pooled object resets particle system time, trails, material properties and transform on spawn. Releasing an effect returns it to its own pool, not to a generic pool, unless the pool key includes tier and material layout. Keep a hard cap per pool: once the cap is reached, expire the oldest low-priority instance instead of growing the pool.

## Worked Example

Mobile action scene with tier S hit spark: 24 particles, 1 draw call, 512 atlas, lifetime 0.25 s, pool 8. Tier A ultimate burst: 92 particles, 2 draw calls, 1024 atlas, lifetime 1.1 s, pool 4. During a stress test with 12 simultaneous hits and two ultimates, live particles total 12 x 24 + 2 x 92 = 472, draw calls peak at 16, all served from prewarmed pools with zero runtime instantiations. If the same scene added four more ultimates, the A pool cap of 4 would recycle the oldest burst instead of allocating eight more.

## Common Misjudgments

1. Budgeting by particle count only. A 40-particle effect using a full-screen soft shader can cost more fill rate than a 300-particle effect confined to a small area.
2. Using one global particle pool. Effects with different materials and sim modules overwrite each other's state on reset; pool by effect key or material layout.
3. Prewarming nothing and relying on first-use instantiation. The first ultimate in a boss fight causes a frame spike exactly when the player notices it most.
4. Marking VFX materials to write depth or cast shadows by default. Transparent particles with depth write create sorting artifacts and double the cost.
5. Keeping 4K source textures in the runtime atlas because "it looks sharper". Runtime size must follow the tier table; keep the 4K source in the source folder.
6. Forgetting to stop emission when an effect is returned to the pool. A pooled system that resumes with leftover particles looks like a ghost effect on the next spawn.
7. Judging performance on the editor or PC only. Test on the lowest supported device in a combat scene with the target number of simultaneous effects.
