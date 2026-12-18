# Animation State Machine, Events and Hit Feel

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| animation-spec.md and vfx-spec.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Frame budgets, event frames, effect layering | Verified (package internal) | 2026-12-18 |
| Action-game cancel-window and hitstop conventions | genre practice | Action game references | not re-read this session | Interrupt priority, hit pause, buffering | Name-level only | 2026-12-18 |
| Engine animation-event interfaces | engine documentation | Unity / Godot / Unreal | not re-read this session | Event and transition callbacks | Name-level only | 2026-12-18 |

## 1. State contract

Every action state declares: state name, animation clip, enter condition, exit conditions, interruptible frames, movement lock, invulnerability frames, root motion mode and events. The idle, run and jump loop states are interruptible from frame 0. Attack states are not interruptible before the active frame unless the designer explicitly buys a cancel window.

| Event | Frame placement | Consumer | Rule |
|---|---|---|---|
| `anim_start` | First frame | Logic layer | Emits once; used for cooldown and input lock |
| `hit_open` | First active frame | Combat | Enables hit detection; must pair with `hit_close` |
| `hit_close` | Last active frame | Combat | Disables hit detection even if the clip is interrupted |
| `vfx_spawn` | Contact frame or wind-up | Effects | Carries socket name and facing |
| `sfx_play` | Same frame as `vfx_spawn` or one frame earlier | Audio | No delayed playback through the clip |
| `anim_end` | Last frame | Logic layer | Only fires if not interrupted; use state exit for cleanup |

## 2. Cancel windows and input buffering

A cancel window is a frame range after the active frames in which another action may interrupt the current one. Record it as `[start_frame, end_frame]` and state which actions are allowed. Input buffering stores the last pressed action for a short window, typically 6 to 10 frames at 60 fps, so a second press near the end of recovery still chains. Do not combine long buffering with wide cancel windows: the player sees an unintended attack fire after release.

## 3. Hit-feel stack and timing at 60 fps

| Layer | Typical value | Too little | Too much |
|---|---|---|---|
| Hitstop | 2-4 frames on light hit, 5-8 on heavy | No contact weight | Game feels frozen and input drops |
| Hit flash | 1-2 frames, white or additive | Impact goes unnoticed | Seizure risk and washed-out silhouettes |
| Screen shake | 0.08-0.18 s, 2-6 px, decays | Flat feedback | Motion sickness and lost aim |
| Knockback | 1-4 body-widths depending on weight | No spatial consequence | Target leaves combo range |
| VFX/SFX lead | VFX at contact frame; SFX within 1 frame | Impact reads late | Desync with animation |

## Worked Example

30 fps three-hit combo. Attack A: wind-up frames 0-6, active 7-10, recovery 11-20, cancel window 14-20. Attack B: wind-up 0-5, active 6-9, recovery 10-18, cancel 12-18. Finisher: wind-up 0-9, active 10-14, recovery 15-34, no cancel. Hitstop is 3, 4 and 7 frames; the finisher adds 0.12 s shake at 4 px. Events: `hit_open` at 7, 6 and 10; `vfx_spawn` on the weapon socket at the same frames. A player pressing B at frame 11 of Attack A gets buffered input and fires B at frame 14.

## Common Misjudgments

1. Placing the hit event on the wind-up frame. Damage lands before the weapon visually connects and the hit feels disconnected from the swing.
2. Adding hitstop by pausing the whole game clock. That also freezes UI, particles and input handling; pause only the actor and its combat timers, or scale time for the relevant systems.
3. Defining cancel windows as percentages of clip length. A 10% window is 6 frames on a 60-frame clip and 36 frames on a 360-frame clip; use frame numbers.
4. Letting a death or hit reaction be interrupted by every light attack. Assign interrupt priority; higher-priority reactions must complete their reaction frames before lower-priority actions resume.
5. Forgetting to disable hit detection on interrupt. A cancelled attack with an open hit window can deal damage after the animation has ended.
6. Treating root motion and in-place animation as interchangeable. Root motion drives collision and camera consistently; in-place needs code-driven displacement and its own stop conditions. Pick one per state and record it.
7. Stacking screen shake, hitstop and radial blur at maximum on every hit. The strongest feedback must be reserved for the heaviest hits, or the scale flattens.
8. Leaving event calls inside the clip without a state-machine owner. If the logic layer does not consume `hit_close` on exit, the next state inherits an open hit window.
