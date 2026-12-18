# Reference 01 · Extending and Stitching

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's extend-and-stitch rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Re-paste before extend, section-by-section map, stitching steps, success checks, long-track strategy | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py | selftest 9 cases | 银橙AI | 2026-12-18 | Delivery JSON contract | Verified (selftest 9 pass) | 2026-12-18 |
| SUNO extend behaviour notes | current practice | SUNO community references | not re-read this session | Style carry-over on extend, section boundaries | Name-level only | 2026-12-18 |

## 1 What to look at

There is one root cause behind extension problems: **a new segment does not automatically inherit the previous segment's style.** When the style field is empty, the model falls back on its prior and re-decides genre, tempo, timbre and vocal — the two halves sound like two different people made them.

| Symptom | Root layer | Test |
|---|---|---|
| Second half changes genre or tempo | Style field empty or only half pasted on extend | Compare BPM and lead timbre across the boundary |
| Second half vocal sounds like a different singer | Vocal trait words not re-pasted | Compare timbre and diction placement |
| Sounds cut off where it joins | Cut point lands mid-phrase | Are there complete bars before and after the cut |
| Each extend gets messier, sections pile up | Too many sections extended at once; the model invents structure | One section per extend |

## 2 Step 1: fix three things before extending

| Thing to fix | How | If missed |
|---|---|---|
| Style words | Paste the original Style text back verbatim; shorter is fine, empty is not | Genre and tempo drift |
| Vocal traits | State the vocal form explicitly, identical to the first segment | Voice changes mid-song |
| Section intent | State only what this segment should do, not the whole-song plan | The model invents extra sections |

## 3 Step 2: extend one section at a time, in map order

| Currently generated | Next extension | Note |
|---|---|---|
| Intro + verse | Pre-chorus | Lift energy, but not to chorus intensity |
| Pre-chorus | Chorus | Fewer chorus words, more repetition |
| Chorus | Verse 2 | Energy drops back; instruments may thin by one layer |
| Verse 2 | Bridge or final chorus | Bridge must contrast with the chorus |
| Final chorus | Outro | No new material in the outro |

Never skip a section. Jumping from verse straight to chorus makes the chorus feel flat; joining two choruses lets the second one go weak by itself.

## 4 Step 3: stitching steps

| Step | Action | Criterion |
|---|---|---|
| Choose cut point | Cut on a bar line at a section boundary | Complete bars on both sides |
| Align energy | If the next segment starts louder than the previous ends, duck its first two bars | No sudden volume jump at the seam |
| Crossfade | 30 to 80 ms crossfade; shorter rather than longer | No audible overlap and no audible gap |
| Unify loudness | Process the whole track to the platform loudness target, not segment by segment | Whole-track loudness variation under 3 dB |

## 5 Step 4: check whether it really worked

| Check | Pass standard |
|---|---|
| Tempo consistency | BPM feels identical across the boundary; the beat can be counted continuously |
| Timbre consistency | The lead instrument is the same in both parts |
| Vocal consistency | No sense of a singer change |
| Section function | Every section can state what it does; no redundant section |
| Sense of ending | The last three seconds close clearly; not cut off |

## 6 Step 5: long-track strategy

For tracks over three minutes, extend in four to six segments, each no longer than 40 seconds. The more segments, the higher the drift risk: re-paste style on every segment and run the step 4 checks right after each one. Waiting until the whole track is assembled multiplies rework several times over.

## 7 Common misuse

| Symptom | Cause | Fix |
|---|---|---|
| Assuming extend remembers the style | Treating extend as a continuation of the same session | Re-paste style words on every extend |
| Trying to extend the whole song at once | Too many sections; the model invents structure | One section per extend |
| Pop or dropout at the seam | Cut mid-phrase, zero crossfade | Move cut to the bar line; add a 30 ms crossfade |
| Later half much louder | Loudness processed per segment | Process the whole track together |
| Discovering the first half was wasted | No consistency check before continuing | Check tempo, timbre and vocal right after each extend |

## Worked Example

Song at 82 BPM (4/4): one bar = 240 ÷ 82 ≈ 2.93 s; a 12-bar segment ≈ 35.1 s. Plan for a 2:55 target: five segments of 12 bars each (about 175 s).

| Segment | Bars | Extend intent | Re-pasted style |
|---|---|---|---|
| 1 | 12 | Intro + verse 1 | Original Style text |
| 2 | 12 | Pre-chorus + chorus | Same text, pasted verbatim |
| 3 | 12 | Verse 2 + pre-chorus | Same text |
| 4 | 12 | Final chorus (added backing vocal) | Same text |
| 5 | 12 | Outro: repeat last hook, instrumental tail | Same text |

Stitching: cut at bar 12 (about 0:35.1), bar 24 (1:10.2), bar 36 (1:45.3) and bar 48 (2:20.4); each on the bar line. Duck the first two bars of segments 2 and 4 by about 2 dB before the 50 ms crossfade; finally bring the whole track to the platform target (about −14 LUFS for short video) with variation under 3 dB. After each extend run the five checks before starting the next segment.

## Common Misjudgments

1. Assuming extend inherits the style: it does not; an empty style field makes the model re-decide genre and tempo. Paste the full Style text on every extend.
2. Extending several sections in one request: the model invents structure and sections pile up. One segment per extend.
3. Placing the cut mid-phrase because it sounds close enough: the seam pops or dips. Cut on the bar line at a section boundary.
4. Using a long crossfade to hide a bad cut (over 200 ms): it smears the phrase instead of fixing it. Move the cut; keep the crossfade at 30 to 80 ms.
5. Normalizing loudness segment by segment: levels drift between parts. Process the whole track against one target.
6. Skipping the five consistency checks until the end: rework multiplies. Check tempo, timbre, vocal, section function and ending right after each extend.
7. Skipping the pre-chorus when extending from verse to chorus: the chorus lands without a lift. Follow the section map order.
8. Adding new melodic material in the outro: it stops feeling like an ending. Repeat the final line or go instrumental.
