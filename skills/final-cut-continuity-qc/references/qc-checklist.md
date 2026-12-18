# Six-Point Shot Check and QC Report

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Six-point QC checklist | v1.0.1 | 银橙AI | 2026-12-18 | Check execution, scoring, report format, sampling | Verified (package internal) | 2026-12-18 |
| defect-taxonomy.md, continuity-and-eyeline-rules.md, sampling-and-recheck-protocol.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Codes, severity, sampling, recheck | Verified (package internal) | 2026-12-18 |
| QC report fixture | package example | 银橙AI | 2026-12-18 | 42-minute cut, 612 shots, 24 defects | Illustrative fixture | 2026-12-18 |

## 1. Six checks per shot

| Check | Watch for | Evidence to record |
|---|---|---|
| 1 Eyeline and axis | Characters look at each other consistently; action stays on one side of the line | Shot IDs before/after; screen direction |
| 2 Props and set | Object position, fill level, open/closed state, count, furniture layout | Timecode and reference shot |
| 3 Wardrobe and makeup | Costume state, hair, accessories, injuries, dirt, sweat | Character state ID or comparison frame |
| 4 Light and color | Key direction, shadow shape, color temperature, day/night, grade match | Setup ID and color note |
| 5 Motion and VFX | Cut continuity of movement; effect timing/sync; animation pop or foot slide | Frame range and effect ID |
| 6 Titles, captions and audio sync | Spelling, numbers, legal text, subtitle timing, room tone at cuts | Timecode and text excerpt |

Each check is pass, fail with code, or not applicable (with reason). A shot can pass overall with minor notes, but a blocker or major in any check makes the shot fail.

## 2. Scoring and report format

Score each shot on a 0-2 scale for each failed check: 0 no issue, 1 minor/note, 2 major/blocker. Report totals as counts by severity and code, plus defect density per minute. The QC report contains: scope and cut version, runtime, total shots, sample and method, summary table by code and severity, list of blockers and majors with timecode and owner, accepted minors with reason, recheck plan and sign-off. The report ends with one of three verdicts: pass (no open blocker/major, all minors dispositioned), conditional pass (specific open items with owner and deadline before release), or fail (one or more blockers/majors unresolved).

## 3. Execution discipline

Watch the full cut at normal speed before pausing; write down the timecode of anything that pulls attention, then inspect frame by frame. Do not grade while scrubbing only; scrubbing hides rhythm and motion continuity errors. Use a calibrated monitor and consistent playback. For inserted fixes, rewatch at least 10 seconds before and after the change to check the new join.

## Worked Example

42-minute cut, 612 shots, 18 issues on first pass plus 6 on deep recheck = 24 defects. Breakdown: blockers 2 (misspelled client name; wrong episode number in title card), majors 5 (two eyeline reversals, one missing injury, one boom shadow, one prop hand swap), minors 11, notes 6. Total 24 / 42 = 0.57 defects per minute. Verdict conditional pass: both blockers and all five majors fixed and rechecked; two minors accepted with note (cup level, extra missing); four minor fixes scheduled before release; notes left for director. Signed by QC lead and post supervisor.

## Common Misjudgments

1. Scrubbing the timeline instead of watching in real time. Many continuity errors exist only in motion and rhythm; scrubbing sees frames, not cuts.
2. Reporting only a count of issues. Two blockers and twenty notes is a failing cut; the severity mix drives the verdict.
3. Checking a fixed shot in isolation. The neighboring cuts determine whether the fix works; watch the join in context.
4. Treating the checklist as a substitute for attention. The six checks direct attention; they do not replace watching for the unexpected.
5. Using one verdict for every stakeholder. Release gate and director notes are different audiences; the report can include notes but the verdict is based on blockers and majors.
6. Forgetting version and runtime metadata. Without them, a report cannot be matched to a cut and recheck cannot tell whether the right file was checked.
7. Letting the person who fixed the shot be the only rechecker. Independent recheck is the control; self-review misses the defects introduced by the fix.
