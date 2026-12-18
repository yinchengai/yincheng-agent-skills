# Reference 03 · Typical Defects and Two-Version Fixes

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's defect playbook | v1.0.1 | 银橙AI | 2026-12-18 | Defect-to-layer mapping, two fixes per defect, one variable per round, boundary cases | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py | selftest 9 cases | 银橙AI | 2026-12-18 | Delivery JSON contract | Verified (selftest 9 pass) | 2026-12-18 |
| SUNO defect repair practice | current practice | SUNO community references | not re-read this session | Vocal clarity, chorus lift, song endings, model limits | Name-level only | 2026-12-18 |

## 1 What to look at

The same defect can come from three different layers. Confirm the layer first: **wrong every time is prompt layer, right then wrong is extension layer, only visible across takes is version-picking layer.** Fix the wrong layer and you can edit ten times for nothing.

| Defect | Prompt-layer cause | Extension-layer cause |
|---|---|---|
| Vocal muddy | Vocal trait words missing, or backing too dense | Vocal traits not re-pasted on extend |
| Chorus flat | Chorus lyric density same as verse | Pre-chorus lift missing |
| Genre drift | Two parallel main genres | Style field empty on extend |
| Rushed ending | No outro section | Outro joined at an uncertain second |

## 2 Give two fixes for each defect

| Defect | Conservative fix | Aggressive fix | When no fix is needed |
|---|---|---|---|
| Vocal muddy, buried | Add a named vocal trait (`breathy female vocal`) to the vocal slot; change texture word to `intimate mix` | Reduce instruments from four to two, move vocal forward, drop wide reverb | The user wanted atmosphere; vocal was not meant to be clear |
| Unclear diction | Cut each verse line to seven words or fewer; remove long mid-sentence modifiers | Rewrite as short lines with pauses, stress words on strong beats | Fast rap delivery is the point |
| Pitch unstable, sounds off-key | Lower melodic density; reduce the interval span inside one line | Change vocal form or deliver an instrumental version first | A strongly stylised delivery naturally glides |
| Chorus does not lift | Fewer chorus lines, add repetition, insert a four-line pre-chorus | Hook-first restructure: move the chorus to the very front | The whole song is static, e.g. an ambient bed |
| Ending rushed | Add an outro: repeat the last line or end instrumentally | Shorten target length; cut straight to the closure point for short video | Short-video cut intended to end abruptly |
| Intro too long | Remove the intro; start at the verse | Hook-first structure: most memorable part in the first four seconds | Brand ident needs atmosphere |
| One energy level throughout | Mark two energy events (pre-chorus, bridge) | Rewrite the section map, insert one dip then a lift | A bed track is supposed to stay steady |
| Timbre wrong | Swap the instrument slot to a named timbre; delete decorative jargon | Change the main lane; fix the genre first, then talk timbre | Timbre missing from the model library: model boundary |
| Chinese diction clashes with melody | Shorten lines; avoid colloquial elision; put stressed syllables on strong beats | Rewrite as instrumental or English and retry | The lyrics' tone conflicts with melody: adjust on the lyric side |
| Missing section | Add the structure tag in the lyrics and fill enough lines | Re-map the section layout; re-extend to the target length | The short-video length cannot fit a full structure |

## 3 Change one thing at a time

Keep a control version after each change. Change two things at once and even a better take cannot be attributed.

| Round | Change | Watch |
|---|---|---|
| 1 | Fill only the most missing slot | Is the defect lighter |
| 2 | Change only the section structure | Has the defect disappeared |
| 3 | Change only one adjective | Is the direction right |
| 4 | Swap only one named instrument | Is the timbre right |

After three or four rounds look at the trend, not one result; one good take may be luck.

## 4 When to admit it is a model boundary

| Situation | Judgement | Handling |
|---|---|---|
| Rare instrument solo, precise technique | The model library has no stable expression of that timbre | Say boundary; substitute a nearby timbre or record externally |
| Exact key modulation, specified chord progression | Text cannot control to note level | Offer an approximation or post-process stems |
| Fast Chinese rap with multi-syllable runs | Diction and rhythm conflict | Shorter lines or convert to spoken-word |
| Complete narrative over four minutes | Section count inevitably drifts | Produce in segments then stitch, or compress under three minutes |
| Must align strictly to an existing melody | No instrument-level control | State it is not feasible; give an alternative route |

Admitting a boundary is not a loss; retrying is the waste. **Six rounds max on one problem**: at the cap, stop, state whether it is a wording problem or a model boundary, and offer two routes with costs.

## Worked Example

Defect report: "The chorus at 1:05 is flat and the vocal turns muddy after the extend at 1:30."

| Step | Finding | Layer |
|---|---|---|
| Check Style text | `dreamy synth-pop, mellow, soft synth pads, gentle drums, 96 BPM` — no vocal traits | Prompt layer |
| Check lyrics | Verse 1 / Chorus / Verse 2 — no pre-chorus | Prompt layer |
| Check extend | Style was not re-pasted on extend | Extension layer |

Fix rounds: round 1 adds `breathy female vocal` (conservative) or restructures hook-first (aggressive) for the vocal; round 2 adds `[Pre-Chorus]` with two lines for the lift; on the extend, re-paste the full Style text verbatim (mandatory, not optional — empty style is a hard error). After three rounds the chorus lift is audible and the voice no longer changes at 1:30; the delivery note states the three changes and the control take kept for comparison.

## Common Misjudgments

1. Giving one fix only: with no alternative, a failed attempt tells nothing. Provide conservative and aggressive options with costs.
2. Changing the vocal word and the section structure in the same round: any improvement is unattributable. One variable per round, keep a control.
3. Retrying the same prompt a seventh time: after six rounds it is either wording or boundary. Stop and offer two routes.
4. Treating a model-boundary defect as a wording problem: no prompt produces an absent timbre. Name the boundary and substitute.
5. Fixing a defect without keeping the previous take: there is no comparison to prove it improved. Keep the control version on every round.
6. Judging from one round's single result: one good take may be variance. Judge the trend after three or four rounds.
7. Deleting the parameter or melody line to make the chorus flow: that is a fidelity loss, not a fix. Shorten lines and keep the melody's key words.
8. Ignoring the user's intended style when choosing the aggressive fix: the aggressive fix must stay in the requested lane. State what was traded off.
