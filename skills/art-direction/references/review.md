# Art Review Standards

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's review rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Six-dimension scorecard, thumbnail test, verdict bands, batch review, root-cause table | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py | selftest 11 cases | 银橙AI | 2026-12-18 | Every finding must answer where / why / fix | Verified (selftest 11 pass) | 2026-12-18 |
| references/style-control.md | v1.0.1 | 银橙AI | 2026-12-18 | Style anchor cited as review basis | Verified (package internal) | 2026-12-18 |

The purpose of review is not nit-picking: it tells the author **where to change next and what to change it to**. A finding without a concrete fix is not a finding.

This file covers 2D static assets (characters, monsters, scenes, UI, icons, fonts). Animation and VFX review uses the animation/VFX skill; 3D asset review uses the 3D asset spec skill.

## 1 Single-image review: six dimensions (1-5 each)

| Dimension | 5-point standard | Common deductions |
|---|---|---|
| Silhouette readability | Recognisable after filling black; clear at 10% size | Outline broken by inner detail; limbs merge with body; weapon same colour as body |
| Luminance hierarchy | Subject / secondary / background clearly separated in grayscale | Subject and background too close; everything in mid-tones |
| Composition and negative space | Clear focal weight, sensible whitespace, key parts not cropped | Subject touching edge, head cropped, whitespace evenly spread with no hierarchy |
| Style consistency | Same family as confirmed assets in line weight, proportion, colour, texture | Line weight varying, height ratio differs, colour temperature mixed |
| Technical compliance | Correct size and format, no transparent-edge residue, no colour fringe, not upscaled | White rim, semi-transparent dirt in transparent area, real resolution below label |
| Usability | Tap target large enough, text contrast passes, states distinguishable | Tap area smaller than visual, text contrast low, disabled state unclear |

**Thumbnail test (mandatory)**: view the image at 10% and 25%.

- At 10% the subject cannot be recognised → silhouette or luminance problem → **redo**.
- At 25% recognisable, detail soft → normal, usable range.

**Verdict bands**:

| Band | Criterion | Handling |
|---|---|---|
| Pass | All dimensions ≥ 4, no technical compliance issue | May enter the atlas |
| Minor fix | Silhouette and style pass; issues concentrated in luminance / edges / contrast | No structural change; adjust colour and edges only |
| Redo | Silhouette unrecognisable, style not in the family, or upscaled to size | Redo, and confirm the style anchor first |

## 2 Batch review (a batch of assets / a whole folder)

Beyond single-image review, add four systematic checks:

| Check | What to look at | Output |
|---|---|---|
| Naming consistency | Matches the project naming convention (see asset-inventory.md) | Rename list |
| Spec consistency | Size / canvas ratio / orientation uniform within a family | Spec exception list |
| Duplication and redundancy | Same-function duplicates, deprecated unused assets | Merge / delete list |
| Gap inventory | Assets the gameplay needs but do not exist yet | Gap list with priority |

Procedure: check naming, size, format, transparent-edge residue and colour fringe item by item; list problems by severity as fix items; assemble candidate thumbnails into a contact sheet for the batch thumbnail test. Thresholds are in asset-inventory.md section 3.

> **Alpha channel rule**: only `char` / `mon` / `ui` / `icon` / `fx` / `font` require an alpha channel; `env` (scene / background) may be opaque and is not a defect, otherwise a legitimate background would be flagged.
> **`trim` keeps subdirectory structure**, so same-named files in different subfolders do not overwrite each other.

## 3 Review report format

A review report carries: verdict line (e.g. "overall: minor fix — 3 pass, 5 minor fix, 1 redo"), a problem table with columns `# | asset | dimension | problem | why it is a problem | concrete fix | priority`, a separate polish-needed list, and a recommended order of work (fix P0 luminance and silhouette first, then unify line weight, then batch-fix edges).

Hard requirements:

- Every issue answers "what to change it to" (a number, a hex value or a concrete action).
- Sorted by priority; P0 = affects readability or blocks entering the atlas.
- Style judgements **quote the style anchor text verbatim** as the basis, not personal preference.

## 4 Common "looks uncomfortable" root-cause table

| Subjective feeling | Likely root cause | Fix direction |
|---|---|---|
| Blurry, unreadable | Luminance hierarchy too weak / detail noise | Widen luminance gap, reduce inner detail, add rim light or outline |
| Looks cobbled together | Line weight or proportion inconsistent | Unify line weight and head-body ratio, unify outline strategy |
| Too dirty | Saturation and luminance both high, too much ambient colour | Lower saturation, unify light direction, reduce stray hues |
| Flat | No luminance gradient or material contrast | Add highlights and shadow, differentiate material reflections |
| Cramped, stuffy | Insufficient whitespace, subject too large | Widen margins, shrink subject, adjust focal weight |
| Not from the same set | Colour tendency inconsistent | Pull to the palette, reuse the same secondary colours |
| Busy, stealing attention | UI brighter than characters, VFX covering gameplay markers | Lower UI luminance and saturation, keep VFX away from key markers |

## Worked Example

First batch of 15 assets for an anime-style tower defence game, reviewed 2026-12-18 against style anchor v1 and palette AD-2026-03.

| Dimension | Score | Note |
|---|---|---|
| Silhouette readability | 4 | Monsters readable at 10%; one hero icon merges with its shield |
| Luminance hierarchy | 3 | Night background within one band of characters; fix is darken background 12% |
| Composition | 5 | No cropping, whitespace sensible |
| Style consistency | 3 | Outline 2px and 3px mixed; one hero lit from the right |
| Technical compliance | 4 | One icon has a faint white rim on the transparent edge |
| Usability | 4 | Button tap area passes; disabled state distinguishable by shape |

Verdict: **minor fix** — 9 pass, 5 minor fix, 1 redo (`char_hero_02` light direction and outline). Thumbnail test: 10% shows all monsters and characters except one icon merging with its shield; the 25% check is fine. Each finding in the table answers where / why / fix, for example: "`icon_skill_fire.png`: outline 2px next to `icon_skill_ice.png` 3px → reads as two different icon sets → unify to 2px and step down by luminance."

## Common Misjudgments

1. Writing "feels off" as a finding: there is nothing to act on. Every finding answers where is wrong, why it matters, what to change it to — with a number, hex or action.
2. Skipping the thumbnail test: a full-size view hides readability failures. Test at 10% and 25% before giving a verdict.
3. Putting the verdict in an undefined band ("looks okay for now"): the author cannot tell whether to redo or ship. Use pass / minor fix / redo only.
4. Judging style by personal preference: the review loses its authority. Quote the style anchor text verbatim as the basis.
5. Flagging an opaque background for lacking alpha: that is not a defect for `env`. Apply the alpha rule by category.
6. Treating an upscaled image as technical pass: a lower real resolution than labelled is a redo item. Check actual pixel dimensions.
7. Listing problems without priorities: the author fixes the easy ones first. Order P0/P1/P2 with P0 tied to readability or atlas entry.
8. Mixing the polish-needed list into "passing" assets: it hides what still needs work. Keep it as a separate section.
