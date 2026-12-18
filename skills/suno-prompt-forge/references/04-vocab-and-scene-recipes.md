# Reference 04 · Vocabulary Bank and Scene Recipes

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's vocabulary rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Descriptor banks per slot, scene recipes, bilingual mixing rules | Verified (package internal) | 2026-12-18 |
| scripts/suno_prompt_lint.py regression suite | see skill | 银橙AI | 2026-12-18 | Slot completeness, BPM, word count, tag count, exclude conflict | Verified (package internal) | 2026-12-18 |
| Descriptor conventions in style prompts | current practice | SUNO community references | not re-read this session | Audible vs decorative descriptors, genre vocabulary | Name-level only | 2026-12-18 |

## 1 What to look at

A slot only accepts a descriptor that maps to an **audible feature**. If a listener cannot hear the difference between the word and its absence, the word is decoration and should be deleted.

## 2 Vocabulary banks by slot

**Slot 1 genre and subgenre** — one lane only:
`lo-fi hip-hop`, `ambient pop`, `modern roots reggae`, `cinematic hybrid orchestral`, `post-rock`, `funk`, `city pop`, `disco`, `acoustic folk`, `synthwave`, `bossa nova`, `boom-bap`.
Support words: `with tape texture`, `with dub echoes`, `with gospel backing vocals` — modifiers, never second lanes.

**Slot 2 mood and energy** — one or two words, never a synonym chain:
`melancholic`, `unhurried`, `uplifting`, `tense`, `playful`, `wistful`, `triumphant`, `bittersweet`, `hypnotic`, `stark`. Energy: `low-key`, `building`, `driving`, `explosive`.

**Slot 3 vocal traits** — say explicitly whether there are vocals:
`instrumental`, `breathy female vocal`, `close-mic female vocal`, `weathered baritone`, `spoken-word male vocal`, `group chant`, `wordless hum`.

**Slot 4 instruments and production texture** — name real instruments; avoid abstract flavor:
Instruments: `soft Rhodes piano`, `fingerpicked acoustic guitar`, `brushed drums`, `upright bass`, `pedal steel`, `muted trumpet`, `analog synth pad`, `koto`, `pizzicato strings`.
Texture: `tape saturation`, `vinyl crackle`, `intimate room mix`, `wide reverb`, `dry close drum booth`, `lo-fi compression`, `clean digital sheen`.

**Slot 5 tempo** — always a number:
`76 BPM`, `82 BPM`, `104 BPM`, `120 BPM`, `half-time feel`, `double-time hats`. Numbers beat words such as "slow".

## 3 Bilingual mixing rules

| Situation | Do | Avoid |
|---|---|---|
| Lyrics in Chinese, style in English | Keep Style descriptors in English; put Chinese only in the lyrics field | Chinese adjectives in Style (`温暖的`, `不要太吵`) |
| User speaks Chinese | Translate the intent into English descriptors; quote the chosen terms | Pinyin genre names or mixed-language style strings |
| Instrument names with no standard English term | Use the closest standard English instrument plus a texture word | Invented transliterations |

## 4 Scene recipes

Use these as starting points; fill the five slots and state which default was used.

| Scene | Lane | Tempo | Vocal | Texture | Representative prompt |
|---|---|---|---|---|---|
| Talking-head bed | lo-fi hip-hop / ambient pop | 70-90 BPM | instrumental | mid-range space, vocal-forward mix | `ambient lo-fi hip-hop, calm and unobtrusive, instrumental, soft Rhodes chords, brushed drums, upright bass, intimate mix, 82 BPM` |
| Emotional short film | cinematic / post-rock | 60-80 BPM | instrumental or wordless hum | wide reverb, gradual build | `cinematic post-rock, wistful and building, instrumental with wordless hum, clean tremolo guitar, warm strings, wide reverb, 72 BPM` |
| Commerce beat-cut | funk / city pop / disco | 100-120 BPM | short vocal phrases allowed | clean, drums forward | `modern disco-funk, playful and driving, short female vocal hooks, slap bass, tight horn stabs, punchy live drums, clean mix, 112 BPM` |
| Brand ident | cinematic hybrid orchestral | any, hook in first 4 s | instrumental | strong low end, tight ending | `cinematic hybrid orchestral, triumphant and tense, instrumental, staccato strings, deep synth bass, taiko hits, studio sheen, 96 BPM` |

## Worked Example

Scene: 15-second commerce beat-cut clip for a phone-case product video. User said "有节奏感、别太吵、带点复古".

| Slot | Chosen words | Why |
|---|---|---|
| 1 Genre | `disco-funk` | One lane; "retro" maps to the 1970s disco-funk vocabulary |
| 2 Mood | `playful and driving` | Two words, no synonym chain |
| 3 Vocal | `short female vocal hooks` | Short hooks fit a 15-second cut |
| 4 Instruments | `slap bass, tight horn stabs, punchy live drums` | Three named instruments; no decorative adjectives |
| 5 Tempo | `112 BPM` | In the 100-120 commerce band; numeric |

Final Style: `disco-funk, playful and driving, short female vocal hooks, slap bass, tight horn stabs, punchy live drums, clean mix, 112 BPM` — 21 words, five slots, one BPM, no excluded words. The "别太吵" requirement is expressed as `clean mix` (audible), not "not too loud" (a negation the model cannot map). The word "retro" is not written at all because slot 1 already carries it; writing both would be synonym stacking.

## Common Misjudgments

1. Putting negation phrases like "not too loud" in Style: the model reads the descriptive noun, not the negation. Express the target positively as `clean mix` or `low-key`.
2. Stacking synonyms for mood (sad, melancholic, sorrowful): they are one instruction said three times and each occupies weight. Keep one.
3. Writing Chinese descriptors inside an English Style string: the style field expects consistent English vocabulary; mixed-language adjectives are weakly mapped. Translate to English descriptors.
4. Naming abstract timbres such as "warm sound" or "professional quality": neither maps to an audible instrument. Use `soft Rhodes piano`, `tape saturation`, `intimate mix`.
5. Copying a full song structure into a 15-second clip: unused sections snip mid-phrase. Match the recipe to the cut length; structure belongs in the lyrics field.
6. Writing the genre twice as a modifier ("retro disco-funk retro"): it is one lane expressed once. Remove the duplicate.
7. Omitting the word instrumental while asking for no vocals: the model may add them. State `instrumental` explicitly.
8. Changing the scene recipe defaults without saying so: the user cannot tell which assumption produced the prompt. State the chosen default in the reply.
