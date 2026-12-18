# Defect Codes, Severity and Rework Loop

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Defect taxonomy rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Codes, severity, rework tickets, recheck rules | Verified (package internal) | 2026-12-18 |
| continuity-and-eyeline-rules.md and sampling-and-recheck-protocol.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Continuity rules, sampling, metrics | Verified (package internal) | 2026-12-18 |
| Defect log fixture | package example | 银橙AI | 2026-12-18 | Mixed defect set with severity and rework | Illustrative fixture | 2026-12-18 |

## 1. Code system

Use one short code per defect family, with a second field for location and timecode. Recommended families: `CONT-EYE` (eyeline or axis), `CONT-PROP` (object position/state), `CONT-WARD` (wardrobe/hair/makeup/injury), `CONT-LIGHT` (light direction, color temperature, shadow), `CONT-BG` (background action, extras, clock), `CONT-SOUND` (room tone, foley mismatch), `EDIT-JUMP` (unmotivated jump cut), `VFX-SYNC` (effect out of sync with action), `TITLE-TXT` (spelling or number error in titles/captions). Do not invent a new code when a family code plus a note works; code consistency makes trend analysis possible.

## 2. Severity levels

| Level | Definition | Examples | Disposition |
|---|---|---|---|
| Blocker | Continuity error visibly breaks story logic or a legal/broadcast requirement | Character in two places, dead character visible, wrong subtitle on broadcast | Must fix before lock |
| Major | Most viewers notice on a normal viewing; damages immersion | Eyeline reversal in dialogue, missing injury, boom shadow, prop swaps hands | Must fix before release |
| Minor | Noticeable on rewatch or careful view; small distraction | Glass fill level slightly changes, background extra missing | Fix if schedule allows, or accepted with note |
| Note | Cosmetic preference or possible improvement, not a continuity error | Color could be warmer, cut could be 2 frames earlier | Log only; no rework required |

## 3. Rework ticket and recheck

Each ticket contains: defect ID, timecode in/out, shot ID, code, severity, description, reference frame or previous shot, assigned editor/artist, fix due date, status (`open`, `fixed`, `accepted-with-note`, `rejected`). When a fix is marked fixed, it returns to QC; recheck verifies the corrected shot and both adjacent cuts. A fix that introduces a new defect creates a linked child ticket. Close the batch only when zero blockers and zero majors are open and every minor has a disposition.

## Worked Example

Log from a 42-minute cut: `CONT-EYE-014` at 00:12:41 (major, reverse angle on character B looks screen-right while A looks screen-right; fixed by re-cropping/reversing to alternate take); `CONT-PROP-021` at 00:18:05 (minor, coffee cup level higher in cut 2; accepted-with-note because cut is fast and cup is out of focus); `TITLE-TXT-003` at 00:01:12 (blocker, misspelled company name in lower third; fixed and rechecked); `CONT-LIGHT-008` at 00:31:20 (major, key light switches from screen-left to right across reverse; regraded with shadow fill and rechecked). Blocker and majors open count drops from 3 to 0; defect density 4 logged defects / 42 minutes = 0.095 per minute in this sample.

## Common Misjudgments

1. Rating every defect as major. Severity inflation makes triage useless and delays release for minor continuity that no viewer notices.
2. Logging a defect without in/out timecodes or shot IDs. The editor cannot locate it, and recheck cannot prove it was addressed.
3. Fixing a shot and closing the ticket without rechecking adjacent cuts. The new crop or take can create a new eyeline or prop mismatch at the cut.
4. Using severity to describe how hard the fix is. Severity describes viewer/story impact; effort is a separate field for scheduling.
5. Deleting accepted minor defects from the log. They are evidence of a conscious decision and help during final review or director sign-off.
6. Mixing editorial preferences with continuity defects. "I would cut slower" is a note unless it violates a stated creative requirement; keep it out of the blocker count.
7. Treating a repeated defect as many unrelated tickets. Five instances of the same wrong eyeline from one camera setup are one root cause; link them and widen the check.
