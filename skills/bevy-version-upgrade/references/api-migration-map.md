# API and Version Migration Map

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| API migration rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Runtime pairing, Rust changes, migration steps and regression | Verified (package internal) | 2026-12-18 |
| behavior-regression-and-save-compat.md and dependency-and-toolchain-matrix.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Save compatibility, replay gates, toolchain matrix | Verified (package internal) | 2026-12-18 |
| Bevy release migration notes | release documentation | Bevy project | not re-read this session | Version-specific API changes | Name-level only | 2026-12-18 |

## 1. Pair engine and runtime versions

Record the target engine release, the Rust toolchain pinned for the project and the graphics/windowing backend generation it expects. An engine upgrade is a coupled change: a plugin compiled against the previous engine generation can produce duplicate core crates even when the project code compiles. Before editing game code, make a table of project code, engine, plugins and platform target, and mark which entries must move.

## 2. Common Rust/Bevy change classes

| Class | Symptoms | Migration move |
|---|---|---|
| Renamed type or method | Compile errors pointing to old path | Update imports and call sites; check trait imports changed too |
| Query and component API change | Query accessors or bundle declarations fail | Rewrite query accessors; split bundles into components where the new API expects it |
| Schedule and system-set change | Code compiles but order or run condition differs | Express order with explicit system sets; add a deterministic replay test |
| Event/observer change | Trigger or reader semantics move | Map each event write/read to the new trigger path; verify delivery order |
| State/run-condition change | Game states start in a different condition or schedule | Run a boot-to-gameplay smoke test and assert initial state |
| Asset/render settings | Same asset loads differently or default changed | Re-import a golden asset and compare in a known scene |
| Feature flags and default features | Build fails only on some targets | Build default, minimal and one shipping target; record required feature list |

## 3. Migration execution

Work in this order: freeze features; create a branch; bump engine and toolchain; fix compile in small commits; run deterministic simulation and golden scene tests; scan behavior diffs; update save migration if the serialized schema changed; run platform builds; hold a rollback tag. Do not refactor unrelated code during the migration; each commit should map to one API class where possible.

## Worked Example

Upgrading a small game from one Bevy release to the next. `cargo check` reports 42 errors in 11 files: 30 import/method renames, 8 query accessor changes, 3 event-trigger conversions and 1 plugin version mismatch. After compile fixes, the deterministic replay shows two behavior differences: a startup schedule runs one frame later and a UI texture filter default changed. Save fixtures v3 load under the new migration; frame-time p95 moves from 16.2 ms to 17.4 ms against a 1.0 ms tolerance, traced to a new render pass and documented as a known cost. The branch carries one tag before the merge for rollback.

## Common Misjudgments

1. Copying migration steps from a blog post without checking them against the installed engine version. API changes are version-specific; the same rename may not exist or may already be removed.
2. Fixing compile errors by deleting functionality. A quick patch that disables a system hides a behavior regression and leaves a future bug.
3. Upgrading the engine and refactoring gameplay in the same branch. When something breaks there is no clean baseline to compare; separate the changes.
4. Ignoring trait imports and prelude changes. Method resolution errors often look like missing methods when the trait is simply no longer in scope.
5. Assuming all targets behave the same. Web builds, mobile builds and headless tests can fail on feature flags or platform-specific code paths that compile on desktop.
6. Refusing to adjust a save schema. If serialized data changed, old saves need an explicit migration; otherwise existing players lose progress.
7. Deleting the rollback tag once tests pass. Keep it until the release has survived at least one patch cycle and store telemetry is stable.
