# Character, Prop and Camera Continuity

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| consistency-spec.md and rework-threshold.md in this skill | v1.0.2 | 银橙AI | 2026-12-18 | Six dimensions, asset lock points, rework thresholds | Verified (package internal) | 2026-12-18 |
| Continuity practice for animation and film | production practice | Animation / film references | not re-read this session | Model sheets, costume states, camera and eyeline rules | Name-level only | 2026-12-18 |
| Character and camera fixture | package example | 银橙AI | 2026-12-18 | Two scenes across a costume change | Illustrative fixture | 2026-12-18 |

## 1. Character state sheet

Each recurring character has a state sheet with: body proportions (head-to-body ratio, height relative to props), face and eye shape, hair silhouette, default costume, alternate costumes and when each is valid, accessories, inventory props and injury/status marks with the scene they first appear. Define states as explicit IDs (for example `HERO-COSTUME-A`, `HERO-INJURY-L`, `PROP-SWORD-01`). A shot request references a state ID; an artist cannot invent a new state without adding it to the sheet and getting approval. For 3D, the sheet maps to mesh, texture and rig variants; for 2D, to model sheets and expression charts.

## 2. Props and environment continuity

Track hero props with an ID, size relative to a known object, wear or damage state, and which hand carries it. A prop that changes state (a cracked cup, a lit candle) needs a state timeline by scene. Environment sets lock major layout, exit signs, window positions, furniture and color notes at the asset-lock milestone; changes after lock trigger a re-check of every shot in that set. Cross-scene consistency checks include costume damage, wetness, dirt, hair length and carried items.

## 3. Camera continuity rules

For each shot log camera height (eye level, low, high), lens or field of view, screen direction of character movement, eyeline direction and whether the shot is on the action axis. Consecutive shots in a dialogue scene should stay on one side of the 180-degree line unless a neutral shot bridges the crossing. Match eyelines and head heights: if A looks up at B in the wide, A should look up in the close-up at a matching angle. For animation, check that screen direction and camera side are preserved across cuts; a mirror flip of a character between shots changes handedness and costume details.

## Worked Example

Two-scene sequence: hero in costume A in scene 3, then costume B with a left-shoulder injury in scene 4. State sheet records `HERO-COSTUME-A`, `HERO-COSTUME-B`, `HERO-INJURY-L` (bandage on left shoulder, visible from scene 4 onward) and `PROP-SWORD-01` (notched blade after scene 2). Scene 3 shot list logs the sword in the right hand in three shots. In scene 4 the storyboard shows the sword in the left hand in one shot; the camera log flags it, and the shot is redrawn to right hand before animation. A later close-up omits the bandage; the state check catches it at asset-lock review, one rework notice, fixed before compositing.

## Common Misjudgments

1. Relying on memory of the character design instead of a state sheet. Small details such as a hair clip, sleeve length or eye color drift across episodes and are hard to fix after compositing.
2. Letting an injury or costume change appear before its story beat. State changes need an explicit first-appearance scene; otherwise the audience sees a mistake or a spoiler.
3. Mirroring a character to save drawing time. A mirror flip swaps handedness, costume asymmetry and props; if a mirror is unavoidable, define which details must be redrawn.
4. Crossing the action axis for coverage without a neutral shot. The eyeline and screen direction break even when each individual shot looks fine.
5. Locking the environment layout before storyboards are approved. Late set changes invalidate every shot already boarded or animated; lock after board approval or track changes as a costed change request.
6. Checking only character front views. Back, three-quarter and silhouette views carry costume and prop details that front-only sheets miss.
7. Recording camera notes without lens or height values. "Low angle" means different things to different artists; record numeric height and focal length when available.
