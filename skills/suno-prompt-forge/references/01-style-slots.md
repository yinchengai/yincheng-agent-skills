# Reference 01 · The Five Style Prompt Slots

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's slot rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Slot order, word-count bands, words to delete, scene defaults | Verified (package internal) | 2026-12-18 |
| scripts/suno_prompt_lint.py | built-in self-check | 银橙AI | 2026-12-18 | Slot completeness, word count, BPM, vocal conflict checks | Verified (positive sample zero hard failures, two negatives rejected) | 2026-12-18 |
| Descriptor conventions in style prompts | current practice | SUNO community references | not re-read this session | Audible descriptors vs decorative words | Name-level only | 2026-12-18 |

## 1 What to look at

The Style field is not a wish list; it is a **specification ordered by weight**. The model is more sensitive to words near the front, so order itself carries information.

| Order | Slot | Question it answers | Typical wording |
|---|---|---|---|
| 1 | Genre and subgenre | What song is this | `warm lo-fi hip-hop`, `modern roots reggae` |
| 2 | Mood and energy | How it feels, how energetic | `melancholic and unhurried`, `uplifting chorus` |
| 3 | Vocal traits | Who sings, how, and whether anyone sings | `breathy female vocal`, `weathered baritone`, `instrumental` |
| 4 | Core instruments and production texture | What holds it up, what the mix sounds like | `soft Rhodes piano`, `brushed drums`, `tape saturation` |
| 5 | Tempo | How fast | `82 BPM`, `mid-tempo`, `half-time` |

## 2 Step 1: lock the main lane first

One main genre plus two or three modifiers. Modifiers colour the lane; they are not a second parallel genre.

| Wording | Result |
|---|---|
| `reggae, pop, trap, gospel, cinematic, epic, catchy` | Six directions in parallel; the model picks any; genre drift guaranteed |
| `modern roots reggae with hip-hop drums and gospel backing vocals` | One main lane, modifiers in their places |

Criterion: if you cannot say "this song is mainly which one", the main lane is not set — set it before writing.

## 3 Step 2: fill the slots in order

- **Genre** first: it sets the interpretive frame for every word after it.
- **Mood** in one or two words, never a synonym chain: `melancholic`, `sad`, `sorrowful`, `downbeat` is one instruction said four times.
- **Vocal** must state vocals or instrumental explicitly: write `instrumental`, because leaving it out lets the model add vocals by default.
- **Instruments** two to four named instruments or timbres; named beats abstract: `brushed drums` over `soft percussion`, `pedal steel` over `country flavour`.
- **Tempo** last; a number beats a feeling. BPM is one of the strongest constraints.

## 4 Step 3: control word count

| Word count | Result | Action |
|---|---|---|
| Under 8 | Most decisions go back to the model; results vary each time | Add slots, especially tempo and instruments |
| 10 to 30 | Enough constraint without dilution | Target range |
| Over 30 | Later words are diluted by earlier ones | Cut duplicated adjectives and decorative jargon |

## 5 Step 4: delete three kinds of words

| Kind | Example | Why delete |
|---|---|---|
| Synonym stacking | `sad, sorrowful, downbeat` | One instruction repeated three times, taking weight |
| Decorative jargon | `professional`, `high quality`, `masterpiece` | Maps to no audible feature |
| Adjectives fighting the lane | `sparse minimal` mixed with `dense wall of sound` | The model picks either side at random |

## 6 Step 5: scene defaults

Use these when the user is vague, and state which default was used.

| Scene | Genre bias | Tempo | Vocal | Production texture |
|---|---|---|---|---|
| Talking-head bed | lo-fi, ambient pop | 70-90 BPM | instrumental | mid-range space, music yields to speech |
| Emotional short film | cinematic, post-rock | 60-80 BPM | instrumental or wordless hum | wide reverb, gradual layering |
| Commerce beat-cut | funk, city pop, disco | 100-120 BPM | short vocal phrases allowed | clean, drums forward |
| Brand ident | cinematic, orchestral hybrid | any; hook in first four seconds | instrumental | strong low end, tight ending |

## 7 What weak and strong look like

| Version | Text | Problem |
|---|---|---|
| Weak | `a warm song with guitar, not too loud` | Six decisions handed back to the model; neither `warm` nor `not too loud` maps to an audible feature |
| Strong | `warm lo-fi folk, intimate and unhurried, soft fingerpicked guitar, brushed shaker, close-mic female vocal, tape hiss, 76 BPM` | Five slots filled, named instruments, numeric tempo, one clear main lane |

## Worked Example

User asks: "想给播客配个垫乐，别抢话，温暖一点" (podcast bed, must not fight speech, warm).

| Slot | Filled with | Why |
|---|---|---|
| 1 Genre | `ambient lo-fi hip-hop` | Fits the talking-head scene table; one lane |
| 2 Mood | `calm and unobtrusive` | Two words; no synonym chain |
| 3 Vocal | `instrumental` | Stated explicitly so vocals are not added |
| 4 Instruments | `soft Rhodes chords, brushed drums, upright bass, intimate room mix` | Three named instruments plus a texture |
| 5 Tempo | `82 BPM` | Inside the 70-90 band for speech beds |

Final Style: `ambient lo-fi hip-hop, calm and unobtrusive, instrumental, soft Rhodes chords, brushed drums, upright bass, intimate room mix, 82 BPM` — 18 words, five slots, numeric BPM, no decorative words. Run `python scripts/suno_prompt_lint.py` on it: slots complete, BPM present, word count in range.

## Common Misjudgments

1. Putting two main genres in parallel (`reggae, pop, trap, gospel`): the model picks one at random per generation. Keep one lane and write the rest as modifiers.
2. Using "not too loud" or "别太吵": negation does not map to a sound. Write the positive target (`intimate room mix`, `calm`, `low-key`).
3. Stacking mood synonyms (`sad, sorrowful, downbeat`): they occupy weight and say one thing. Keep one word.
4. Using abstract timbres (`soft percussion`, `country flavour`): they map to nothing audible. Use named instruments (`brushed drums`, `pedal steel`).
5. Leaving the vocal slot empty for an instrumental request: the model may add vocals by default. Write `instrumental`.
6. Writing speed as a word (`slow`, `fast`) instead of a number: BPM is the stronger constraint. Give a number.
7. Mixing structure tags into the Style field: sections and performance belong in the lyrics field. Style describes only how it sounds.
8. Letting the prompt grow to 35+ words with decorations: later words are diluted and do nothing. Cut duplicate adjectives and jargon back into 10-30.
