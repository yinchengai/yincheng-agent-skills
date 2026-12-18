# Deliverable Standards (Markdown First)

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's delivery rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Four document types, naming, required sections, chat summary, PPT confirmation | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py | selftest 11 cases | 银橙AI | 2026-12-18 | Delivery JSON contract | Verified (selftest 11 pass) | 2026-12-18 |
| references/ppt-module.md | v1.0.1 | 银橙AI | 2026-12-18 | PPT generation only after confirmation | Verified (package internal) | 2026-12-18 |

> The default deliverable is a **Markdown art document**, not a chat reply and not a PPT. PPT is an action taken only after confirmation.

## 1 Four document types and naming

| Document | File name | When produced |
|---|---|---|
| Art style proposal | `<project>-art-style-proposal.md` | Style setting |
| Art review report | `<project>-art-review-report.md` | Review |
| Art asset inventory | `<project>-art-asset-inventory.md` | Inventory; before and after production |
| Art spec and budget | `<project>-art-spec-budget.md` | Spec and budget |

- Project name in Chinese or code name; strip spaces and special characters.
- For staged versions add batch or date suffix, e.g. batch 2.
- On filename conflict add an index; **never overwrite an existing file**.
- Save to the workspace root by default, or the directory the user specifies.

## 2 Required sections of the style proposal

```
# <Project> Art Style Proposal

> version v1 | date YYYY-MM-DD | design resolution 720x1280 | target platform and engine

## 1. Style anchor (reused verbatim, copy whole block when generating)
## 2. Palette (hex + luminance + use)
## 3. Luminance ladder and background/subject separation requirements
## 4. Presentation conventions per asset category (character / monster / scene / UI / icon / VFX / animation / 3D)
## 5. Taboo list
## 6. Reference coordinates (which structural features were extracted)
## 7. Batch 1 base-image plan (only 1-2 images)
```

## 3 Required sections of the spec and budget document

```
# <Project> Art Spec and Budget

> version v1 | date | target engine and version | device tier

## 1. Animation spec (fps / frame count / loop point / state interface)
## 2. VFX spec (texture and blend mode / particle count / duration and rhythm)
## 3. 3D spec (polygon count / LOD / UV / material channels)
## 4. Cross-engine import settings table (Unity / Unreal / Godot / Cocos / minigame platform)
## 5. Performance budget (texture memory / draw calls / package size)
## 6. Items awaiting measurement (low-end devices)
```

## 4 What to put in chat

**Do not paste the whole .md again.** Deliver exactly three blocks:

1. File generated + path.
2. **Short summary**: three to five key conclusions (confirmed / pending).
3. **Ask once**: whether a PPT is wanted.

```
Generated: moonlit-melon-field-art-style-proposal.md

Style anchor: ink silhouette + high-contrast two-tone night palette + chibi three-head-tall, top-left key light, uniform 3px outline.
Key conclusions:
1. Palette of 6 colours settled; subject sits 2+ luminance steps above background, separable at thumbnail size.
2. Characters drawn facing right only, left side mirrored in code; one-eyed monsters need both directions.
3. Generation uses a solid background (#FF00FF) then keyout to transparent; both versions delivered.
4. Pending: whether tiles must be seamless (affects how the scene batch is produced).

Do you want this proposal turned into a PPT? (yes / no)
```

## 5 PPT is generated only after confirmation

- User answers "yes / ok / make a PPT" → follow `ppt-module.md`, **content reuses the confirmed document only**.
- User does not answer or says no → **stop here; never ask a second time**.
- User proactively asks for "a PPT / a deck / a proposal presentation" → may generate directly.
- File name same as the .md with `.pptx`; same directory. The PPT default name follows `meta.doc_type`, aligned with the four document types: `风格提案` → `<project>-美术风格提案.pptx`, `评审报告` → `<project>-美术评审报告.pptx`, `资产清单` → `<project>-美术资产清单.pptx`, `规格与预算` → `<project>-美术规格与预算.pptx`. (These four literal values are the ones the bundled builder accepts; other values are rejected by its data validation.)

## Worked Example

Style proposal for the moonlit melon-field game, 2026-12-18.

- File saved: `moonlit-melon-field-art-style-proposal.md` in workspace root (not overwritten; first version).
- Top meta line present: version v1, date 2026-12-18, 720×1280 portrait, WeChat mini game.
- Sections 1-7 all present; style anchor has eight fields including a four-item taboo list; palette has six hex colours with luminance bands; batch 1 plan lists one hero and one monster base image only.
- Chat reply contains exactly the three blocks above: path, four summary lines, and one PPT question. When the user answered "not now", no second question was asked and no `.pptx` was produced.

## Common Misjudgments

1. Pasting the whole Markdown document into chat: the user asked for a file, not a wall of text. Reply with path + summary + one question.
2. Writing the file only into the chat answer without saving: no deliverable exists. Save to disk first, then report the path.
3. Asking about PPT more than once: it turns a confirmation into nagging. Ask once; stop on no or silence.
4. Generating the PPT before confirmation: order violated. Markdown first; PPT only on yes.
5. Overwriting an existing file with the same name: earlier versions are lost. Add an index or date suffix.
6. Leaving out the version/date/resolution/platform meta line: two versions become indistinguishable. Include the meta line at the top.
7. Omitting taboos or pending items from the proposal: later generation drifts and open questions get lost. Both sections are required.
8. Sending an English filename that breaks the suffix convention (e.g. spaces, Chinese project name with spaces): downstream tools fail. Use clean names and the suffix family above.
