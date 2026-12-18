# Reference 02 · Sections and Tag Tiers

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's tag rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Section maps by duration, structure tags, performance tags, placement rules | Verified (package internal) | 2026-12-18 |
| scripts/suno_prompt_lint.py | built-in self-check | 银橙AI | 2026-12-18 | Missing structure tag, missing chorus, too many performance tags, sentence-like tags | Verified (built-in sample) | 2026-12-18 |
| SUNO lyrics-field tag conventions | current practice | SUNO community references | not re-read this session | Bracket tag syntax, section names | Name-level only | 2026-12-18 |

## 1 What to look at

Two things happen at once in the lyrics field: writing words, and instructing the model. Bracketed tags separate them, and tags have two reliability tiers — **structure tags are mostly executed, performance tags are only referenced as suggestions.** Using the wrong tier produces "I wrote that it should explode but it stays flat".

| Tier | Type | Examples | Reliability |
|---|---|---|---|
| 1 | Structure tags | verse, chorus, bridge, instrumental break, outro | High; the section skeleton is followed |
| 2 | Performance tags | whispered, spoken, group vocal, pause, half-time | Medium to low; treated as suggestion, may be ignored |
| 3 | Descriptive sentences | "sing this part with a lot of emotion" | Low; often read out as lyrics or ignored |

## 2 Step 1: section map first, tags after

Pick the template by target duration; section count must match length. Do not use a three-and-a-half-minute structure for a 45-second clip.

| Target length | Section map | Note |
|---|---|---|
| 15 s | Hook section + tail | No verse; go straight to the catchiest four bars |
| 30 s | Intro + verse + chorus | Chorus lands around second 15 |
| 45 s | Intro + verse + pre-chorus + chorus | For speech beds, push the chorus after second 20 |
| 60 s | Verse + chorus + short bridge + chorus | Second chorus must add a layer or it feels static |
| 180 s | Intro + verse + pre-chorus + chorus + verse + chorus + bridge + final chorus + outro | A dip in energy is required before the third chorus |

## 3 Step 2: how to use structure tags

| Tag | Role | Writing notes |
|---|---|---|
| Intro | Establish atmosphere | Only when the opening has a clear job; state whether there are vocals |
| Verse | Narrative, low energy | Four to eight lines; long lines rush the diction |
| Pre-Chorus | Lift energy | At most four lines; last line leaves room for the chorus |
| Chorus | Theme line | High repetition, short lines, no new information |
| Bridge | Change of perspective | Must contrast clearly with the chorus, or it is just another verse |
| Instrumental Break | Give instruments room | Often used for length control in short-video cuts |
| Outro | Close | No new material in the outro, or the sense of ending breaks |

## 4 Step 3: performance tags go before the event

| Tag | When to use | Placement |
|---|---|---|
| Whispered | One line needing intimacy | Immediately before that line |
| Spoken | Spoken-word section | Before the whole section, not per line |
| Group Vocal | Chorus needing unison singing | After the chorus tag |
| Call and Response | Lead and backing alternate | Before the alternating section |
| Build-Up | Lift toward a landing | The section before the landing |
| Drop | Heavy beat drop | Right after the build-up section |
| Half-Time | Sudden widening | Start of the section |
| A Cappella | A clean vocal-only break | Its own line before the event |

## 5 Step 4: four placement rules

1. **One tag per line**; the tag owns its line and lyrics start on the next.
2. **Only short tags in brackets**; no sentences. Sentence-like tags get sung or ignored.
3. **Delete notes to yourself.** A remark like "no drums here yet" inside brackets is likely read out as lyrics.
4. **At most six performance tags.** Denser tagging makes the whole track stiff; fewer, placed at key events, works better.

## 6 Common misuse

| Symptom | Cause | Fix |
|---|---|---|
| Chorus does not lift | Chorus has the same lyric density as the verse, or no pre-chorus | Shorten the chorus, add repetition, insert a four-line pre-chorus |
| Tags sung out loud | Sentences or punctuation inside brackets | Replace with two- or three-word tags |
| Section order scrambled | The lyrics field is one unlabelled block | Add structure tags first, then generate |
| Ending is abrupt | An outro exists but contains new melody | Outro only subtracts: repeat the last line or end instrumentally |
| Whole track is flat | Performance tags on every line | Keep three to six key events only |

## Worked Example

45-second commercial beat-cut clip. Structure map: Intro (2 s) + Verse 1 (4 lines) + Pre-Chorus (2 lines) + Chorus (4 lines) + Outro (tail).

```
[Intro]
[Verse 1]
sample lyric line one
sample lyric line two
sample lyric line three
sample lyric line four
[Whispered]
sample lyric line five
[Pre-Chorus]
sample lift line one
sample lift line two
[Build-Up]
[Chorus]
short hook line
short hook line
short hook line again
short hook line again
[Outro]
hook line repeated
```

Structure tags: 5 (`Intro`, `Verse 1`, `Pre-Chorus`, `Chorus`, `Outro`). Performance tags: 2 (`Whispered` immediately before one verse line, `Build-Up` right before the chorus) — under the cap of six. All tags are single short words without punctuation; no notes remain in brackets. Chorus lines are shorter and more repetitive than verse lines; the outro repeats the hook rather than adding material.

## Common Misjudgments

1. Writing descriptive sentences in brackets ("sing this with deep emotion"): they get read aloud or ignored. Use two-word tags like `[Whispered]` or `[Build-Up]`.
2. Tagging every line with a performance tag: the track becomes stiff and the tags fight each other. Cap at six key events.
3. Using the same structure for a 45-second clip as for a three-minute song: later sections get cut mid-phrase. Match the section map to the target length.
4. Leaving the lyrics field as one unlabelled block: section order becomes uncontrolled. Add structure tags before generating.
5. Treating `[Build-Up]` as a reliable command to raise energy alone: structure tags carry the skeleton; put the pre-chorus and shorter lines in place too.
6. Adding new melody or lyrics in the `[Outro]`: the ending stops feeling like an ending. Only repeat or go instrumental.
7. Leaving personal notes inside brackets: the model may sing them. Put notes outside the generated field.
8. Writing the chorus longer and denser than the verse: it no longer reads as a chorus. Chorus is shorter and more repetitive.
