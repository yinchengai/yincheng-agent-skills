# Reference 03 · Negative Constraints and the Exclude List

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's exclude rulebook | v1.0.1 | 银橙AI | 2026-12-18 | When to exclude, audible wording, scene defaults, clash check, one change at a time | Verified (package internal) | 2026-12-18 |
| scripts/suno_prompt_lint.py | built-in self-check | 银橙AI | 2026-12-18 | Exclude clash hard failure, exclude length warning, exclude word clash | Verified (built-in sample) | 2026-12-18 |
| Prompt negative-constraint practice | current practice | SUNO community references | not re-read this session | Negative wording behaviour | Name-level only | 2026-12-18 |

## 1 What to look at

The Exclude field has one job: **block the few most likely wrong directions.** It is not an exhaustive list and not "everything I do not want". Too many entries dilute the main lane; entries that fight Style create direct conflicts.

| Judgement | Conclusion |
|---|---|
| An element would certainly ruin this song | Write it into Exclude |
| An element is merely disliked | Leave it out; let version picking handle it |
| An element contradicts the main lane | Write it into Exclude, then check Style for opposite words |
| More than eight things to exclude | The main lane in Style is not set; fix Style first |

## 2 Step 1: fix Style before adding excludes

Exclude is a patch, not the engine. If an unwanted element keeps appearing, some word in Style is inviting it.

| Symptom | Check Style first | Then add Exclude |
|---|---|---|
| Wanted instrumental, keeps getting hummed vocals | Is `instrumental` written | `vocals`, `choir` |
| Wanted clean, keeps sounding distorted | Are `clean`, `polished`-type texture words present | `distorted guitars`, `lo-fi demo` |
| Wanted restrained, keeps getting drops | Are `explosive`, `anthemic`-type words present | `edm drop`, `big build` |

## 3 Step 2: write audible features, not evaluations

| Weak wording | Strong wording | Why |
|---|---|---|
| `bad quality` | `muffled lo-fi demo` | Evaluation maps to no sound; a concrete texture does |
| `no rap` | `rap verse`, `spoken rap` | Negative formulations get activated in reverse; name the element |
| `not too loud` | `loud wall of sound`, `compressed master` | Same reason; use a concrete feature instead of a degree word |

## 4 Step 3: default excludes by scene

When the user is vague, take three to five from here; never copy the whole list.

| Scene | Default excludes |
|---|---|
| Talking-head bed | lead vocal, dense drum fills, sudden loud hits, crowd noise |
| Emotional short film | electronic drop, metal guitar, comedy sound effects, live applause |
| Commerce beat-cut | long instrumental intro, slow dragging tempo, ambient noise |
| Brand ident | long fading tail, free-time rhythm, dialect vocals |

## 5 Step 4: check for conflicts

Put Style and the Exclude list side by side and look for the same word or the same family of features appearing in both. **When both sides carry it, the model chooses arbitrarily and behaviour becomes unstable** — that is a hard conflict, one side must go.

| Conflict form | Example | Fix |
|---|---|---|
| Same word | Style says `warm analog tape`; Exclude says `analog` | Delete `analog` from Exclude |
| Same family | Style says `dense layered production`; Exclude says `wall of sound` | Keep one, usually the Style wording |
| Implied opposition | Style says `minimal sparse`; Exclude says `reverb wash` | Not strictly contradictory, but they pull against each other; delete one |

## 6 Step 5: change one thing at a time

If you change Exclude and Style together, a better result cannot be attributed. Rule: **one variable per round, keep the previous version as control.** Judge on the trend after three to four rounds, not on one take.

## 7 Common misuse

| Symptom | Cause | Fix |
|---|---|---|
| Fifteen excludes and still wrong | The main lane is not set | Go back to Style and cut parallel genres |
| The excluded element appears more often | Negative wording was read as an invitation | Name the concrete element instead of negating it |
| Every take differs wildly | Multiple variables changed at once | Change one thing per round and keep a control |
| Exclude fights Style | The opposite requirement written in both fields | Delete one; keep the main-lane wording |

## Worked Example

Request: a clean talking-head bed with nothing that fights speech.

Step 1: check Style first — `ambient lo-fi hip-hop, calm and unobtrusive, instrumental, soft Rhodes chords, brushed drums, upright bass, intimate room mix, 82 BPM`. It already says `instrumental` and `intimate room mix`, so no invitation to loud vocals or dense drums is present.

Step 2, Exclude list: `lead vocal, dense drum fills, sudden loud hits, crowd noise` — four entries, each an audible feature, no negation wording ("no ...") used.

Step 3, conflict check: compare with Style word by word — no shared words; no same-family clash (`brushed drums` is not `dense drum fills`). Run `python scripts/suno_prompt_lint.py` on the JSON with this style and exclude: no `EXCLUDE_CLASH` hard failure, exclude count inside 3 to 8 (four is fine).

Contrast case: Style `warm analog tape lo-fi`, exclude `analog, distorted guitars`. The word `analog` appears on both sides → hard failure `EXCLUDE_CLASH`. Fix: remove `analog` from Exclude and keep `tape saturation` in Style.

## Common Misjudgments

1. Treating Exclude as a dumping ground: ten-plus entries dilute the main lane. Cap at 3 to 8; over eight, fix Style first.
2. Writing negations (`no rap`, `not too loud`): the model activates the named feature. Name the unwanted element directly (`spoken rap`, `compressed master`).
3. Writing evaluations (`bad quality`, `amateur`): they map to no sound. Use audible features (`muffled lo-fi demo`).
4. Leaving the same word on both sides (Style `analog`, Exclude `analog`): the model picks either side at random. Delete it from Exclude; this is a hard failure.
5. Trying to solve everything by adding more excludes: version picking handles residual drift; excludes only block the most likely wrong paths.
6. Changing Style and Exclude in the same round: improvement cannot be attributed. One variable per round with a control version.
7. Using an entire default list verbatim: the list is a menu; copying six items from another scene adds restrictions the song does not need.
8. Excluding a feature that is central to the main lane (`drum break` in a beat-cut scene): the result fights the genre. Check each exclude against the scene's essential elements.
