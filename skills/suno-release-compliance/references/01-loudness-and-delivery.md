# Reference 01 · Loudness and Delivery Specs

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's delivery-spec rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Format, loudness by scene, cutting, bar-length math, stems, pre-export check | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py | selftest 9 cases | 银橙AI | 2026-12-18 | Delivery JSON contract | Verified (selftest 9 pass) | 2026-12-18 |
| Streaming loudness guidance (LUFS, true peak) | current practice | streaming and broadcast references | not re-read this session | Loudness normalisation targets, true-peak ceiling | Name-level only | 2026-12-18 |

## 1 What to look at

The same song exported with wrong parameters sounds muffled and quiet on the platform. This layer gives **numbers you can type into the export panel**, not "make it sound better".

| Item | Conclusion | Note |
|---|---|---|
| Format | Keep the master as WAV; upload MP3 or the platform-required format | Keep WAV for archive; avoid stacked lossy compression |
| Sample rate | 44.1 kHz or 48 kHz, matching the project | Video projects usually 48 kHz |
| Bit depth | 16-bit is enough; 24-bit for later work | Archive at 24-bit |
| Loudness | See the table by use | Industry-common targets, not platform-published mandates |
| True peak | Not above −1 dB | Leaves headroom for platform re-encoding |
| Head and tail | Remove leading silence and trailing reverb tail | Leading silence can be treated as a blank start |

## 2 Step 1: set loudness by scene

| Scene | Loudness target | Peak ceiling | Note |
|---|---|---|---|
| Short-video bed | −14 to −16 LUFS | −1 dB | Take the quieter end when a voice-over sits on top; leave the midrange |
| Emotional short film | −14 LUFS | −1 dB | Dynamics may stay wider |
| Podcast and voice-over | −16 LUFS | −1 dB | Voice leads; music sits underneath |
| Music platform release | −14 LUFS | −1 dB | Platforms normalise loudness; over-compression loses |
| Broadcast use | −23 LUFS | −1 dB | TV and broadcast have their own standards |

## 3 Step 2: cut by target length

| Target | Cutting rule | Ending treatment |
|---|---|---|
| 15 s | Keep only the hook section | 200 ms fade-out at the end; no hard cut |
| 30 s | Intro under two seconds; full chorus | Let the final chord of the chorus ring its full value |
| 45 s | Chorus lands after second 20 | End on a phrase boundary; no half phrase |
| 60 s | Two choruses; second one adds a layer | Short outro after the final chorus |
| Full song | Follow the section map; no extra cutting | Natural decay of the outro |

Prefer bar lines as cut points. A hard cut mid-phrase sounds chopped off.

## 4 Step 3: beat alignment from BPM

In 4/4, one bar equals 240 ÷ BPM seconds. For beat-cut videos, align to bars, not seconds.

| BPM | One bar (s) | Eight bars (s) |
|---|---|---|
| 70 | 3.43 | 27.4 |
| 80 | 3.00 | 24.0 |
| 90 | 2.67 | 21.3 |
| 100 | 2.40 | 19.2 |
| 110 | 2.18 | 17.5 |
| 120 | 2.00 | 16.0 |

Usage: to cut a picture every eight bars, set the shot length to eight bars; for a 45-second clip, divide 45 by one bar length, take whole bars, back-calculate the actual length, then fine-tune BPM.

## 5 Step 4: decide whether stems are needed

| Situation | Stems needed | Reason |
|---|---|---|
| Directly usable | No | Recombining stems adds phase and level problems |
| Need to duck vocal to leave speech room | Yes | Compressing the vocal stem alone is cleaner than EQ on the mix |
| Need to lengthen or shorten a section | Yes | Section-level editing is more flexible after stem separation |
| Need to align with existing footage | Maybe | Separate only when needed, not by default |

## 6 Step 5: pre-export four checks

| Check | Criterion |
|---|---|
| Clean head and tail | No leading silence; no residual tail |
| No clipping | True peak not above −1 dB |
| Loudness on target | Within 1 dB of the scene target |
| Length accurate | Within 0.5 s of the target length |

## 7 Common errors

| Symptom | Cause | Fix |
|---|---|---|
| Quieter after upload | Master too loud; platform re-encoding compresses harder | Re-export at the target loudness; do not compress more |
| Playback seems to stutter at start | Leading silence at the head | Trim the head silence |
| Ending sounds cut off | Hard cut mid-phrase or fade too short | Cut to the bar line; 200 ms fade-out |
| Muddy on a phone | Too much low end and a scooped midrange | Lower the bass, lift the midrange, re-export |
| Beat-cut always half a beat off | Aligned by seconds instead of bars | Back-calculate with the bar-length formula |

## Worked Example

45-second commerce beat-cut, BPM 90: one bar = 240 ÷ 90 = 2.67 s. 45 ÷ 2.67 = 16.9 bars → choose 17 bars (45.3 s) or 16 bars (42.7 s). Choose 16 bars to leave 0.5 s for the 200 ms tail fade, final duration about 42.7 s. Loudness target −14 LUFS (short-video bed end of the band), true peak ≤ −1 dB. Format: archive WAV 48 kHz / 24-bit; upload MP4 with AAC or platform-required format after preview. Beat alignment: cut picture every 4 bars (10.7 s) with the chorus landing at bar 9 (about 21.3 s), matching the 45-second template's "chorus after second 20". Stems: not needed; the clip is directly usable. Pre-export check: head trimmed to 0 s, tail fade 200 ms, peak −1.0 dB, loudness −14.2 LUFS, length 42.7 s — all four pass.

## Common Misjudgments

1. Quoting loudness without saying it is an industry-common target: users take it as a platform mandate. Always add "industry target, platform page prevails".
2. Cutting by seconds for a beat-cut video: cuts drift against the music. Compute bar length (240 ÷ BPM) and cut on bars.
3. Leaving a leading silence of half a second: the platform may treat the start as blank. Trim the head to zero.
4. Hard-cutting the ending without a fade: it sounds chopped. Cut on the bar line plus a 200 ms fade-out.
5. Re-compressing an already compressed upload file: artefacts stack. Keep the WAV master and export the upload copy from it.
6. Turning on stems by default: phase and level issues get introduced for no reason. Only when vocal ducking or section edits are actually needed.
7. Exporting 32-bit float WAV to a consumer platform: it may be rejected or converted unexpectedly. Use 48 kHz / 24-bit WAV master and export the platform format from it.
8. Trying to make it "as loud as possible": louder masters get turned down and lose dynamics. Export at the scene target.
