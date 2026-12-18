# Reference 04 · Triage and Evidence Collection

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's triage rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Layer classification, evidence set, symptom questions, boundary handling | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | see skill | 银橙AI | 2026-12-18 | Delivery fields for layer classification and two-version fixes | Verified (package internal) | 2026-12-18 |
| SUNO generation workflow notes | current practice | SUNO community references | not re-read this session | Extend behaviour, style carry-over, version variance | Name-level only | 2026-12-18 |

## 1 What to look at

Before changing anything, decide which layer holds the problem. Fixing the wrong layer wastes every later attempt.

| Layer | Signature | Test question |
|---|---|---|
| Prompt layer | Wrong every time, on every take and every version | "If you regenerate the same prompt twice, is the same thing wrong again?" |
| Extension layer | First part right, later part wrong | "Does the problem begin after the point where you extended?" |
| Version-picking layer | Single take looks fine; only clear when compared | "Does it look acceptable when heard alone, and weak only next to other takes?" |
| Model boundary | Same defect after several prompt variants, or a feature the model cannot hit reliably | "Did three different wordings fail the same exact way?" |

## 2 Evidence to collect before diagnosing

| Evidence | Why it matters | If missing |
|---|---|---|
| Style field text, verbatim | Half of prompt-layer issues are visible in the text itself | Ask for the exact text; do not infer from the song |
| Lyrics with structure tags | Missing sections, same density in verse and chorus, wrong line length | Ask for the lyrics |
| Time position of the defect (mm:ss) | Separates extension-layer from prompt-layer | Ask "which second or which section" |
| Take id or generation order | Needed for version comparison | Ask which take is which |
| Settings that changed between takes | Without this, one-variable changes cannot be attributed | Ask what changed last time |
| Target duration and use | Explains whether "short ending" is actually a defect | Assume from use, state the assumption |

When only a finished audio link is available and none of the above exists, give one verification method per likely layer instead of guessing: e.g. "re-paste the Style text and extend once — if the change starts there, it is extension layer".

## 3 Symptom-to-layer quick table

| Symptom | First question | Likely layer |
|---|---|---|
| Vocal muddy from the first verse | Does Style name vocal traits and how many instruments? | Prompt layer |
| Voice changes after extending | Was the Style text re-pasted on the extend? | Extension layer |
| Chorus weak, verses fine | Is there a pre-chorus or lift before the chorus? | Prompt layer |
| Ending feels rushed | Was an outro section included or was the clip cut? | Prompt layer or cut decision |
| Overall energy flat | Were energy events placed at specific points? | Prompt layer |
| Nothing sounds right among 6 takes | Were the five scoring criteria fixed before listening? | Version-picking layer |
| Same exotic instrument never appears | Did three wordings fail identically? | Model boundary |

## 4 Worked Example

Report, 2026-12-18: "The chorus at 1:05 is weak, and after the extend at 1:30 the female voice turns into a male voice."

| Evidence item | What the user supplied | Reading |
|---|---|---|
| Style text | `dreamy synth-pop, mellow, soft synth pads, gentle drums, 96 BPM` | Vocal slot missing; no named vocal traits |
| Lyrics | Verse 1 / Chorus / Verse 2 (no pre-chorus) | No lift before the chorus |
| Time positions | 1:05 chorus; 1:30 extend boundary | Two problems at two positions |
| Re-pasted style on extend | No | Extension-layer drift explained |

Triage: problem A (chorus weak at 1:05) = prompt layer, no pre-chorus and no vocal trait; problem B (voice changes after 1:30) = extension layer, style not re-pasted.

Fix, one variable per round:

| Round | Change | Expected |
|---|---|---|
| 1 | Add `breathy female vocal` to the Style slot (prompt layer) | Voice stays female in each fresh take; chorus unchanged |
| 2 | Add a pre-chorus of two lines and a `[Pre-Chorus]` tag (prompt layer) | Chorus lift noticed |
| 3 | Re-paste the full Style text on the extend (extension layer) | No voice change across 1:30 |

Two versions for each prompt-layer defect: conservative (add the missing slot and pre-chorus only) and aggressive (restructure to hook-first with the chorus at the front). The extension fix is mandatory, not optional: an empty Style on extend is a hard error.

## Common Misjudgments

1. Diagnosing from a single take: one bad draw can be variance, not a prompt defect. Compare at least three to four takes for a trend before changing words.
2. Skipping the verbatim Style text: the defect may be visible in the text (missing vocal slot, no BPM); diagnosing from the audio alone invites guesswork.
3. Treating extension drift as a prompt problem: if the first part was right, the prompt worked; the extend call lost the style. Fix the extend first.
4. Changing two variables at once: the next take improves and nobody knows which change did it. One variable per round, keep a control version.
5. No timestamps: "the chorus" can mean any section; without mm:ss the layer cannot be separated. Ask for the second or section name.
6. Not recording the settings changed between takes: the comparison loses attribution. Keep a one-line change log per take.
7. Asking for "the audio" when no link can be shared instead of giving a verification method: offer at least one concrete experiment per likely layer.
8. Ignoring the model-boundary pattern: three identical failures across different wordings mean change the route (instrument substitute, split the track, simplify), not rewrite the prompt a fourth time.
