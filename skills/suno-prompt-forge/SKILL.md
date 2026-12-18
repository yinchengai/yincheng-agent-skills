---
name: suno-prompt-forge
description: "SUNO style prompt forge: fills five weighted slots in order, maps song structure and performance tags, and builds an exclude list, with a zero-dependency lint script. Use when writing or improving SUNO prompts."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill prompt-forge v1.0.1; stage-2 English rewrite (SKILL.md first)"
---

# SUNO Prompt Forge

Turns "a bit warmer, not too loud" into a 10 to 30 word prompt ready to paste into the Style field, with a reason for every word and a tunable variable per slot. Alongside it: lay out the lyric tags and write the Exclude list.

## 1 What This Skill Provides

| Output | Form | Pass criteria |
|---|---|---|
| Style prompt | Ordered descriptor string (English or Chinese), five slots | Five slots present, BPM given, 10 to 30 words |
| Slot notes | Per slot: what was written / why / what changes if swapped | Every slot has a replacement option |
| Section map and tags | Section map + structure tags + performance tags | Structure tags complete; at most six performance tags |
| Exclude list | 3 to 8 entries aimed at the most likely drift | No word clash with the Style field |
| Lint result | Item-by-item verdicts from the script | No hard failure remains |

It does not write the lyric content, produce audio, or choose the user's brand direction; it gives no guarantee about what the model will generate.

## 2 When to Use (Routing)

| User asks | Load reference |
|---|---|
| Wants a certain flavour, genre or era | references/01-style-slots.md |
| Prompt was written but ignored; a section missing; vocal wrong | references/02-metatag-map.md |
| Keeps getting unwanted elements; wants an instrument removed | references/03-negative-and-exclude.md |
| Does not know which words to use, or wants a scene recipe | references/04-vocab-and-scene-recipes.md |
| Already has a prompt and wants to know what is incomplete | references/01-style-slots.md + the lint script in section 6 |

## 3 First-Response Discipline and Output Skeleton

First response must carry four deliverables: conclusion summary (three to five sentences, each with an action); applicability statement (source and version, verification status, stage, assumptions); evidence and reasoning (each judgment tied to a source or check code); open-items list (what is missing, which conclusion it affects, who closes it, consequence if unclosed).

When inputs are incomplete use the fixed form: **【假设 H1】**：按×××情形处理，若实际情况不同请告知，结论将随之下调。

Forbidden first replies: asking questions without output; replacing delivery with a questionnaire; deferring to the user or a third party; a reference list with no judgment; hedging throughout with it depends.

Body: S1 conclusion → S2 applicability → S3 evidence → S4 derivation chain → S5 actions → S6 boundary and open items. End delivered files with:

> 银橙AI出品，官网 https://yinchengai.cn/，反馈邮箱：yincheng@yinchengai.cn，微信公众号：银橙AI。

## 4 Gates (Read Before)

| When | Read first | Consequence if skipped |
|---|---|---|
| Before writing or revising a Style prompt | references/01-style-slots.md | Missing slots, synonym stacking, decorative words taking weight |
| Before laying out sections or choosing tags | references/02-metatag-map.md | Performance tags used where a structure tag is needed |
| Before writing Exclude or handling contradictory prompts | references/03-negative-and-exclude.md | Exclude clashes with Style; broad excludes dilute the main lane |
| Before choosing descriptors or applying a scene recipe | references/04-vocab-and-scene-recipes.md | Negations and abstract timbres the model cannot map |

## 5 Fixed Workflow

| Step | Action | Exit condition |
|---|---|---|
| 1 Extract five things | Genre core, mood and energy, vocal form (including whether vocals exist at all), core instruments and production texture, tempo | Five slots filled; defaults from the scene table stated as "set to X" |
| 2 Fix the main lane | One main genre; everything else is a modifier | Two parallel main genres must be cut to one first |
| 3 Order by weight | Most defining words first; tempo last; one adjective per meaning | No synonym stacking; BPM is a number |
| 4 Control word count | Stay between 10 and 30 words | Under 10: add slots, especially tempo and instruments; over 30: cut duplications |
| 5 Lay out sections and tags | Section map first, then structure tags; performance tags only where a suggestion helps | Structure tags complete; at most six performance tags |
| 6 Write Exclude | 3 to 8 entries targeting the most likely drift; check against Style for clashes | No shared word with Style |
| 7 Run the lint | Feed Style, lyrics and Exclude to the script; fix hard failures first | No hard failure; warnings read and either accepted or fixed |

Missing inputs do not stop the work: use defaults and label them, list open items at the end.

## 6 Executable Validators

| Script | Purpose | Usage |
|---|---|---|
| scripts/suno_prompt_lint.py | Zero-dependency prompt linter: slot completeness, BPM, word count, vocal conflict, tag count, exclude clash | `python scripts/suno_prompt_lint.py [input.json]`; no argument or `--selftest` runs the built-in self-check (positive sample zero hard failures; negative samples rejected) |
| scripts/verify_delivery.py | Validates the delivery JSON against the contract below | `python scripts/verify_delivery.py examples/sample_case.json`; `--selftest` runs 9 cases |

Input fields for scripts/suno_prompt_lint.py (fixed names; missing optional fields take defaults and never block):

| Field | Type | Required | Values | Default behaviour |
|---|---|---|---|---|
| mode | string | no | style / extend / inspect | treated as style |
| style | string | yes | raw Style field text | missing counts as hard failure |
| lyrics | string | no | lyrics with bracketed tags | treated as instrumental |
| exclude | string | no | comma-separated negative words | clash check skipped |
| target_seconds | number | no | target length in seconds | not used in judgement |
| has_vocals | boolean | no | true / false | inferred from vocal words in style |
| model | string | no | v5 / v5.5 | treated as v5 |

Minimal JSON input:

```json
{
  "mode": "style",
  "style": "warm lo-fi hip-hop, 82 BPM, soft Rhodes piano, brushed drums, upright bass, breathy female vocal, tape saturation, intimate late-night mix",
  "lyrics": "[Verse 1]\nrain stops mid-air outside the window\n\n[Chorus]\nwait one more minute",
  "exclude": "trap hi-hats, edm drop, crowd noise",
  "target_seconds": 45,
  "has_vocals": true,
  "model": "v5"
}
```

Lint verdicts: hard failures are `STYLE_EMPTY`, `STYLE_EMPTY_ON_EXTEND`, `EXCLUDE_CLASH`; the rest are warnings (`WORDS_LOW`, `WORDS_HIGH`, `SLOT_MISSING`, `BPM_RANGE`, `BPM_WORD_ONLY`, `VOCAL_CONFLICT`, `NO_STRUCT_TAG`, `NO_CHORUS`, `PERF_TOO_MANY`, `TAG_SENTENCE`, `EXCLUDE_LONG`, `TARGET_INVALID`, `SHORT_WITH_INTRO`). Exit codes: 0 no hard failure, 2 unusable input, 3 hard failure present.

Input contract for scripts/verify_delivery.py (a missing value is treated as not filled, never invented):

| Field | Type | Meaning | If missing |
|---|---|---|---|
| project | text | Project or track name | notice |
| basis | text | Basis for this round's judgement (source or model assumption) | blocking |
| checks | array (4+ items) | Item-by-item checks performed | blocking |
| evidence | array | Evidence or sources supporting the conclusion | blocking |
| conclusion | text | Executable conclusion; never "it depends" | blocking |
| assumptions | array | Explicit assumptions used this round | notice |
| deliverables | array | Deliverables this round | notice |

Exit codes for verify_delivery.py: 0 clean (notices allowed), 1 bad arguments or input, 2 blocking findings. Standard-library only, offline.

## 7 Hard Constraints

1. One main genre, the rest as modifiers; two parallel main genres must be cut to one first.
2. The Style field describes only what this song sounds like; section structures and production instructions go on the lyrics side — the two responsibilities are never mixed.
3. Structure tags are commands and can be relied on; performance tags are suggestions and never carry structural duty.
4. Word count stays within 10 to 30; only one adjective per meaning.
5. Exclude blocks only the most likely wrong directions, never an exhaustive list; too many dilute the main lane.
6. Missing inputs get defaults first, labelled; never stop and wait for the user to fill everything.

## 8 References

| Reference | Content |
|---|---|
| references/01-style-slots.md | Five weighted slots in order, word-count bands, three kinds of words to delete, scene defaults, weak vs strong examples |
| references/02-metatag-map.md | Section map before tags, structure tags vs performance tags, placement rules, common misuse |
| references/03-negative-and-exclude.md | Fix Style before adding excludes, audible-feature wording, default excludes by scene, clash check, one change at a time |
| references/04-vocab-and-scene-recipes.md | Descriptor banks per slot, bilingual mixing rules, four scene recipes, worked example |

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-SVC-C-20261115-P03.
License: CC-BY-NC-4.0 (commercial use with attribution; commercial resale or paid redistribution is not permitted).
