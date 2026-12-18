# Animation Spec: Frames, Loops, Events and Rig Export

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Animation spec rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Frame budgets, timing, loops, events, export, review | Verified (package internal) | 2026-12-18 |
| state-machine-and-hit-feel.md in this skill | v1.1 | 银橙AI | 2026-12-18 | State contract, cancel windows, hit-feel timing | Verified (package internal) | 2026-12-18 |
| Animation fixture | package example | 银橙AI | 2026-12-18 | 30 fps three-hit attack and loop | Illustrative fixture | 2026-12-18 |

## 1. Frame rate and frame counts

Pick one project animation rate: 24 fps for stylized, 30 fps for action/mobile, 60 fps only when gameplay demands it. Keep gameplay frame logic on a fixed step (commonly 60 Hz) and retime animations to it. Starting budget at 30 fps: idle loop 24-40 frames; run cycle 16-24; light attack wind-up 4-7, active 2-4, recovery 8-14; hit reaction 8-14; death 20-40. Record frame counts as inclusive ranges and mark loops.

## 2. Timing and loops

Divide action clips into wind-up, active and recovery; the player should read the threat before impact, feel contact on the active frame and have enough recovery to feel weight without locking control too long. Loops must match the first and last pose (or omit the duplicate frame according to project convention) and keep foot contacts planted. Root motion is either in-place plus code displacement or root-motion baked in the clip; pick one per state.

## 3. Events, sprite sheets and skeletal export

Frame events (`anim_start`, `hit_open`, `hit_close`, `vfx_spawn`, `sfx_play`, `anim_end`) sit on exact frames and are listed in the animation table. Sprite sheets use a consistent grid or explicit atlas with padding, power-of-two size, consistent pivot and `name_state_frame` naming. Skeletal exports for Spine/DragonBones/engine rigs include named slots, attachment points, sprite pivots and animation clip names; test attachment swaps on at least two frames.

## 4. Review

Check silhouette readability, arc and spacing, contact and weight, loop seam, event alignment, sprite pivot, atlas size and draw calls per frame. A loop that pops at the seam or a hit event on the wind-up frame fails even if the poses look good individually.

## Worked Example

30 fps three-hit combo: attack A frames 0-20 (wind-up 0-6, active 7-10, recovery 11-20, cancel 14-20); attack B 0-18 (wind-up 0-5, active 6-9, recovery 10-18); finisher 0-34 (wind-up 0-9, active 10-14, recovery 15-34). Events: `hit_open` at 7/6/10, `hit_close` at 10/9/14, `vfx_spawn` at contact frames. Run cycle 20 frames loops at frame 20 to 0; first and last poses match. Sprite sheet: 8 frames x 4 frames, 256 px cells, 4 px padding, 1024 x 1024 atlas, one draw call. All events and pivots verified.

## Common Misjudgments

1. Animating at 30 fps but designing hit windows in seconds or percentages. Frame events drift; use frame numbers in the shared table.
2. Cutting recovery frames to speed up combat. Attacks feel weightless and cancel windows collapse; adjust cancel rules separately from clip length.
3. Having both root motion and code displacement active. The character slides or teleports; choose one mode per state and document it.
4. Forgetting duplication conventions at loop seams. Either first and last frames match exactly or the last duplicate is excluded; mixing conventions creates a hitch.
5. Exporting sprites with inconsistent pivots or no padding. Characters jump or bleed from neighboring cells; verify pivot and padding in an atlas.
6. Putting events only in the animation tool and not in the shared table. The logic programmer cannot reproduce or audit timing; export the event list.
7. Using 60 fps source clips for every action. Memory and export cost rise with limited visible gain; match fps to art style and platform budget.
