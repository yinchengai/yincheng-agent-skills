# Sampling Plan, Defect Metrics and Recheck

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| qc-checklist.md and defect-taxonomy.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Six checks, defect codes, severity and rework | Verified (package internal) | 2026-12-18 |
| Sampling and escape-rate practice | QA working convention | 银橙AI | 2026-12-18 | Pass depth by runtime, stratified recheck | Verified (package internal) | 2026-12-18 |
| Sampling arithmetic fixture | computed example | 银橙AI | 2026-12-18 | 42-minute cut, 612 shots, 25% deep recheck | Illustrative fixture | 2026-12-18 |

## 1. Coverage by runtime

| Runtime | Full pass | Deep recheck | Notes |
|---|---|---|---|
| Under 3 minutes | 100% of shots at normal speed | 100% of cuts, 0.5x speed | Short-form defects hide in fast cuts |
| 3 to 15 minutes | 100% at normal speed | 30% of shots, stratified by scene | At least one shot per 30 seconds |
| 15 to 60 minutes | 100% first pass with checklist | 20-25% random plus all flagged scenes | Include opening, act breaks, climax, ending |
| Series / episodic | 100% per episode | 15-20% plus every recurring asset change | Track defect patterns across episodes |

A full pass means watching in real time with the checklist in hand; a deep recheck pauses frame by frame on flagged categories. Do not substitute a fast-forward skim for the full pass.

## 2. Sampling method

Generate a random shot list with a fixed seed and record the seed in the report. Stratify so each scene, location and VFX-heavy section is represented. Add every shot that had a previous defect, every shot adjacent to a cut, and every insert to the deep sample. If a sampled shot exposes a systematic defect (for example, all reverse angles from one camera setup have the wrong eyeline), widen the sample to the entire setup instead of counting isolated instances.

## 3. Metrics and recheck loop

Report: shots checked / total, defects found by code, defect density per minute, severity mix, fix rate, reopen rate and escape count found after lock. A recheck after fixes covers 100% of changed shots plus a fresh random 10% sample. The cut passes only when no open blocker or major defect remains and every minor defect has an accepted disposition.

## Worked Example

42-minute cut, 612 shots. First pass finds 18 defects: 4 major (two eyeline reversals, one missing prop, one boom shadow), 9 minor, 5 notes. Deep recheck sample is 25% = 153 shots, stratified across 9 scenes; it finds 5 additional defects, including a costume continuity issue in a reverse angle. Fixing the two eyeline reversals reveals one more shot from the same setup, so the sample is widened to all 7 shots in that setup and one more defect is found. Final defect density: 24 defects / 42 minutes = 0.57 per minute; all 7 major defects fixed; recheck of changed shots clean; one minor glass-level mismatch accepted with a note because the cut hides it at speed.

## Common Misjudgments

1. Calling a fast-forward view a full pass. Speed skimming misses eyeline and prop mismatches that last only a few frames.
2. Sampling by taking the first 20% of the timeline. That misses act breaks and the ending where continuity errors often cluster; use a random or stratified list.
3. Treating each defect as isolated and skipping the wider setup check. A wrong eyeline usually affects every reverse angle from the same camera position.
4. Reporting a single defect count without severity mix. Ten minor notes and one missing actor injury are not equivalent quality states.
5. Rechecking only the fixed shot. The fix may introduce a new continuity break with the adjacent cut; check both sides of the edit.
6. Stopping after the sample passes while known blockers remain open. Metrics describe coverage; the pass gate is about open blockers and majors.
7. Forgetting to record the sample seed, timecodes and checklist version. Without them the QC report cannot be reproduced or compared across versions.
