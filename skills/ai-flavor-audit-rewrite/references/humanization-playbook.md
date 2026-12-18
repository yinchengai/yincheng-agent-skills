# Humanization Playbook

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Rewrite playbook | v1.0.1 | 银橙AI | 2026-12-18 | Three-level treatment, four editing moves, anchor rules | Verified (package internal) | 2026-12-18 |
| ai-flavor-quick-scan.md and platform-voice-guide.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | Defect grading and platform register | Verified (package internal) | 2026-12-18 |
| Rewrite fixture | package example | 银橙AI | 2026-12-18 | Light/medium edits with before/after counts | Illustrative fixture | 2026-12-18 |

## 1. Treatment by grade

- **Light**: one pass. Delete template phrases, replace empty adjectives with supplied facts, add one natural first- or second-person sentence where the platform allows.
- **Medium**: two passes. Pass 1 handles wording and transitions; pass 2 reorders sentences for rhythm, adds concrete anchors from the source and checks the ending.
- **Heavy**: do not start at sentence level. Rebuild the outline first (what the reader needs to know first, second, last), then run the medium process and re-grade. If the source lacks enough facts to anchor the body, say so instead of inventing detail.

## 2. Four editing moves

| Move | Use when | Example |
|---|---|---|
| Delete | Phrase fills space without adding a fact or relation | Remove `值得一提的是` and start with the fact |
| Split or merge | Every sentence has similar length or a sentence carries two unrelated claims | Split a 48-character sentence into 30 + 11; merge two choppy lines when they make one thought |
| Replace with concrete | Empty adjective or vague claim has a supplied fact behind it | `效果显著` becomes `复核用时从 3 天降到 1 天` only if that figure is in the source |
| Add or shift person | Genre expects voice and the draft has none | Add `我建议` in an opinion column; keep third person in a neutral notice |

## 3. Anchor and convergence rules

Concrete anchors come only from the user's material: numbers, dates, names, places, actions, quoted phrases. Each replacement must keep the original claim's strength; do not upgrade `可能` to `必然`. Stop after the grade drops to light or the remaining issues are acceptable; do not polish clean sentences for style pleasure.

## Worked Example

Light draft (430 characters): one D1 at the opening, one D3 (`优势明显`), one D6 (no person in a personal-brand article). Move 1 deletes the opening phrase; move 3 replaces `优势明显` with the supplied fact "same-day dispatch for orders before 4 pm"; move 4 adds one `我更看重` sentence. Result: 398 characters, zero D1, zero D3, one person marker; second scan grade light. Medium draft (720 characters) additionally had uniform sentence lengths and weak closing; pass 2 split two 42-character sentences, merged two fragments and replaced a vague closing with a concrete next action. No new fact was introduced.

## Common Misjudgments

1. Rewriting all three levels the same way. Heavy drafts need outline work; sentence polish leaves the structural monotony intact.
2. Injecting personal anecdotes the user never supplied. Voice is not permission to invent experience; use the speaker's known role or supplied material only.
3. Making every sentence short and punchy. That replaces uniform-long with uniform-short; mix long, medium and short deliberately.
4. Strengthening claims while editing. Humanization changes how something is said; `可能有效` must not become `效果显著`.
5. Leaving platform-specific emoji, hashtags or bullet formatting in the master draft. They belong in the platform adaptation, not the main copy.
6. Polishing past the stopping point. Extra edits increase meaning-drift risk without improving the reader's trust; re-grade and stop when light.
