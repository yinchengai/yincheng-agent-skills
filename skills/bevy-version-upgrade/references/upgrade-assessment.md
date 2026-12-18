# Upgrade Assessment, Staging and Rollback

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Upgrade assessment rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Support window, benefit cases, impact scan, staged rollout | Verified (package internal) | 2026-12-18 |
| api-migration-map.md, behavior-regression-and-save-compat.md, dependency-and-toolchain-matrix.md in this skill | v1.1 | 银橙AI | 2026-12-18 | API changes, replay gates, toolchain matrix | Verified (package internal) | 2026-12-18 |
| Upgrade plan fixture | package example | 银橙AI | 2026-12-18 | Three-stage rollout with exit criteria | Illustrative fixture | 2026-12-18 |

## 1. Support-window check

Before valuing an upgrade, check whether the current version is outside security or maintenance support, whether a dependency or platform target has dropped it, and whether a required plugin release exists for the target version. Write the current version's end-of-support status and date; "it still runs" is not a support plan. If the project is within support and no required feature demands the new version, schedule the upgrade for a maintenance window rather than mid-milestone.

## 2. Quantify benefits and impact

List at most three concrete benefits: a bug fix that blocks release, a performance improvement with a measured target, a required platform or dependency version, or a feature needed by the roadmap. Each benefit gets a metric and a source: issue number, benchmark, release note. Then scan impact: number of files and call sites touched, third-party plugin compatibility, save schema changes, build time, binary size and target platform support. If the benefit cannot be tied to a release or maintenance cost, it is not a reason to upgrade now.

## 3. Three-stage rollout and rollback

Stage 1: local branch, compile and deterministic replay on desktop. Stage 2: CI matrix (default, minimal feature set, shipping targets) plus golden scenes and performance baseline. Stage 3: internal build or limited beta on the lowest supported device; monitor crash-free sessions, save loading and frame time for one patch cycle. Define rollback trigger before Stage 3: for example, crash-free sessions below 99.5% or save migration failure above 0.5%; rollback means revert merge and restore the previous save schema, with a migration path for saves created on the new build.

## Worked Example

A project on a Bevy release approaching maintenance end evaluates two releases. Benefit 1: renderer fix for a flicker on mobile reported in 3 player tickets; benefit 2: plugin dependency requires the newer windowing crate. Impact scan: 27 files, 14 call sites, 2 third-party plugins with compatible versions, save schema unchanged, build time +18 s on CI. Rollout: local compile 3 days; CI matrix reveals web build needs one feature flag disabled (owner: build engineer); internal beta on 20 devices shows crash-free 99.7% and p95 frame time 17.4 ms against a 18.0 ms budget. Rollback trigger set at crash-free below 99.5% or save load failure above 0.5%; tag kept through the next patch. The upgrade proceeds after the feature flag issue is resolved.

## Common Misjudgments

1. Upgrading because "a new version is out". Without a concrete benefit tied to a release or support requirement, the migration cost buys little and risks regressions.
2. Measuring only the happy path build. The cost often hides in CI targets, plugins and platform-specific failures; scan those before committing.
3. Skipping the deterministic replay because compilation succeeded. Schedule and default changes pass compile checks and alter gameplay silently.
4. Defining rollback as "revert and hope". Saves created on the new version may not load on the old build; define the data path before rollout.
5. Upgrading in the middle of a feature milestone. Interleaving migration and feature work makes regressions hard to attribute; choose a maintenance window.
6. Ignoring build-time and binary-size changes. A renderer or dependency update can add minutes to CI or exceed a store size threshold; track them in the plan.
7. Leaving the old version's branch unmaintained during rollout. If a critical bug appears, the team may need a hotfix on the old line while the upgrade stabilizes; plan for it.
