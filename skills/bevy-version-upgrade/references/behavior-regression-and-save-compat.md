# Behavior Regression and Save Compatibility

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| upgrade-assessment.md and api-migration-map.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Support window, impact scan, API mapping | Verified (package internal) | 2026-12-18 |
| Bevy release notes and migration guides | release notes | Bevy project | not re-read this session | Per-version breaking changes and scheduling changes | Name-level only | 2026-12-18 |
| Save-format versioning practice | package policy | 银橙AI | 2026-12-18 | Versioned serde migration, golden files | Verified (package internal) | 2026-12-18 |

## 1. Three kinds of upgrade breakage

Classify every issue into one bucket before fixing anything: **compile break** (renamed API, moved type, trait bound, removed method), **behavior break** (same code compiles but order, timing or default changes) or **data break** (scene, asset or save format no longer loads). A migration plan that lists only compile breaks will pass `cargo check` and still change gameplay.

## 2. Save compatibility contract

Saves carry an explicit `schema_version`. On load, run an ordered chain of migrations from the stored version to the current version, then validate invariants: non-negative currencies, known entity IDs, unlocked flags referencing existing content. Never deserialize a newer save with an older build; show a clear refusal instead of silently dropping fields. Keep one golden save per released version in the test fixtures, and assert that loading each golden save succeeds after migration.

## 3. Behavior regression gate

For each upgrade, define three test layers: deterministic simulation test (fixed seed, scripted inputs, hashed end state), golden scene test (entity count, transform snapshot, UI state) and performance smoke test (frame-time percentile over a fixed replay). Compare against the pre-upgrade baseline. A change beyond the agreed tolerance in any layer blocks merge until explained. Schedule-dependent systems are the usual source of silent change: run the simulation with a fixed schedule order or record the step order explicitly.

## Worked Example

Upgrade from a prior Bevy release to the next one. `cargo check` reports 42 call sites across 11 files; 38 are mechanical API renames, 4 need ownership restructure. The golden replay uncovers three behavior differences: the system order changed for two chained systems, and one UI layout default changed from stretch to a different alignment. Save fixtures from schema v3 load after a v3 to v4 migration, and the v4 round-trip hash matches. Performance baseline p95 frame time goes from 16.2 ms to 17.8 ms on the reference scene; the tolerance is 1.0 ms, so the change is flagged and attributed to one new render pass rather than accepted as upgrade noise.

## Common Misjudgments

1. Stopping at a clean `cargo check`. Compilation proves the API surface moved; it says nothing about system ordering, default values or rendering differences.
2. Deleting old save fixtures once a new version ships. Those fixtures are exactly what proves the migration chain still works two versions later.
3. Writing a migration that edits the save file in place without a backup. A failed migration then destroys the player's progress; write to a temporary file and replace only after validation.
4. Adding a new save field with a non-optional type and no default. Old saves fail to deserialize and players lose progress on first launch after the patch.
5. Treating frame-time changes under 5% as noise without checking variance. On a stable replay, a 1.6 ms regression is detectable; measure several runs and compare p95, not one average.
6. Fixing behavior regressions by reordering systems ad hoc without documenting the contract. The next upgrade repeats the same investigation; encode the required ordering as an explicit system set.
7. Testing on one platform and assuming the schedule behaves identically on another. Run the deterministic replay on at least the minimum and target platforms, or explain why that target is out of scope.
