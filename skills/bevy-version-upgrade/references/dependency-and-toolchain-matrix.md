# Dependency and Toolchain Compatibility Matrix

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Cargo workspace baseline | rustc / cargo | Rust project | not re-read this session | Resolver behavior, duplicate crate detection, feature unification | Name-level only | 2026-12-18 |
| Bevy ecosystem compatibility | release notes | Bevy project and plugin authors | not re-read this session | Bevy release, Rust MSRV, wgpu/winit generation | Name-level only | 2026-12-18 |
| Project toolchain record | package fixture | 银橙AI | 2026-12-18 | Example matrix and duplicate resolution | Illustrative fixture | 2026-12-18 |

## 1. Fill the matrix before touching code

Before upgrading the engine version, record one row per layer: engine release, pinned Rust toolchain (including MSRV), renderer backend and graphics abstraction generation, windowing/input layer, audio and asset crates, third-party Bevy plugins, platform targets (desktop, web, mobile), CI runner OS and target linkers. For each row record current version, target version and owner. An empty cell is a risk, not a detail.

| Layer | Current | Target | Compatibility question |
|---|---|---|---|
| Bevy | workspace value | release under evaluation | Which APIs and schedules changed? |
| Rust toolchain | pinned in toolchain file | same or minimum required | Does every dependency compile on that toolchain? |
| Renderer / windowing | transitively pinned | may move with engine | Any backend feature flags removed or renamed? |
| Plugins | listed in Cargo manifest | latest compatible release | Loss of a plugin blocks the upgrade or needs a fork |
| Targets | desktop, web, mobile | same set | Does the new renderer path compile for each? |

## 2. Duplicate crate detection

Run a dependency tree scan after updating the manifest. Two majors of the same crate in the tree are not automatically fatal (some crates are designed for side-by-side majors), but duplicates of the renderer, windowing or ECS crates usually mean a plugin is pinned to the old engine generation. Resolve by updating or replacing the plugin; do not patch the lockfile by hand.

## 3. Feature flags and CI

Bevy feature sets differ by target. Build a CI matrix that covers the default desktop feature set, the minimal headless test feature set and at least one shipping target. Cache Cargo artifacts keyed by toolchain and lockfile hash. Keep the lockfile committed for applications; for libraries, test the minimum and latest compatible dependency versions.

## Worked Example

Matrix before upgrade: engine current to next, Rust toolchain pinned to one version, three plugins (save, UI, audio), four targets (Windows desktop, Linux CI, WebGL, Android). `cargo tree --duplicates` finds two versions of the windowing crate and two versions of the renderer wrapper: one plugin still depends on the previous engine generation. Updating that plugin removes both duplicates. CI matrix shows WebGL drops from the target set unless one feature flag is disabled; the owner records that as a product decision. Clean build time falls from 2 min 10 s to 1 min 48 s after the duplicate removal.

## Common Misjudgments

1. Bumping only the engine line in the manifest and letting Cargo choose everything else. The resolver may keep old transitive crates that compile but mismatch the renderer at runtime.
2. Reading the MSRV from a README instead of the release notes and CI. A stale badge or blog post can claim support for a toolchain that fails on a target-specific crate.
3. Ignoring duplicate core crates because `cargo check` succeeds. Duplicate renderer or windowing crates commonly surface as trait mismatches or runtime type panics later.
4. Testing only the default features. Minimal, headless and web builds use different feature combinations and are the usual places where the upgrade breaks.
5. Upgrading plugins, toolchain and engine in one unversioned branch. When something fails, there is no way to isolate whether the engine or a plugin caused it; upgrade in separate commits or worktrees.
6. Treating a lockfile conflict as a reason to delete the lockfile. A clean resolve may silently change dozens of transitive versions; resolve deliberately and review the lockfile diff.
7. Forgetting build scripts and proc macros. They execute at compile time, may require a newer toolchain, and on CI can fail before any game code is compiled.
