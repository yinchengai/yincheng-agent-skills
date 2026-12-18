---
name: art-direction
description: "Art direction and review: review standards, style anchors and palette, asset inventory, outsourcing brief and PPT module. Use when setting the visual direction for a game or reviewing outsourced art."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill art-direction v1.0.3; stage-2 English rewrite"
---

# Art Direction

Carries four jobs — **tone-setting, review, inventory and outsourcing** — and every output is a **document** (style proposal, review report, asset inventory, outsourcing brief). For image generation, use the 2D asset generation skill; for animation, VFX, 3D or engine-import specs, use the matching skill.

**Engine-agnostic**: every standard here is independent of any engine; engine differences appear only in import settings and budget tables at engine handoff.

## 1 What This Skill Provides

- **Style anchors and color control**: one reusable anchor paragraph (art style, view, lighting, line weight, texture, proportion, color tendency, taboos), a six-role palette with hex and luminance bands, a luminance ladder, three consistency checks, an iteration-convergence protocol, and rules for using reference images.
- **Review**: a six-dimension single-image scorecard (silhouette readability, luminance hierarchy, composition and negative space, style consistency, technical compliance, usability), mandatory 10% / 25% thumbnail tests, three-band verdicts (pass / minor fix / redo), a batch-review extension, a problem list with concrete fixes and priorities.
- **Asset inventory and spec**: ten fixed asset categories, a four-segment naming convention, a per-asset spec sheet, a gap list ranked by gameplay dependency (P0/P1/P2), and a six-batch production order.
- **Outsourcing brief and acceptance**: a six-part brief template, capacity and quote estimation with a rework factor, an eight-item acceptance checklist, and a revision-round / dispute table.
- **Delivery and PPT**: Markdown documents by default (naming, required sections, chat summary only); a PPT module used only after the user confirms.

It does not generate images, animation, VFX or 3D models, and does not give legal opinions on copyright; it never recommends imitating a living artist's personal style or a protected IP.

## 2 When to Use (Routing)

| User asks | Load reference |
|---|---|
| Review one image / a batch of assets / an outsourcing delivery | references/review.md |
| Set the style, inconsistent style, need a palette and luminance ladder | references/style-control.md |
| "What assets do we need" / "what is missing" / "rank priorities" | references/asset-inventory.md |
| Write an outsourcing request, estimate capacity and quote, accept delivery | references/outsourcing.md |
| **Deliver an art document (default form)** | references/deliverables.md |
| **Only after the user confirms a PPT** | references/ppt-module.md + scripts/build_art_ppt.py |

## 3 First-Response Discipline and Output Skeleton

First response must carry four deliverables: conclusion summary (three to five sentences, each with an action); applicability statement (source and version, verification status, stage, assumptions); evidence and reasoning (each judgment tied to a source or check code); open-items list (what is missing, which conclusion it affects, who closes it, consequence if unclosed).

When inputs are incomplete use the fixed form: **【假设 H1】**：按×××情形处理，若实际情况不同请告知，结论将随之下调。

Forbidden first replies: asking questions without output; replacing delivery with a questionnaire; deferring to the user or a third party; a reference list with no judgment; hedging throughout with it depends.

Body: S1 conclusion → S2 applicability → S3 evidence → S4 derivation chain → S5 actions → S6 boundary and open items. End delivered files with:

> 银橙AI出品，官网 https://yinchengai.cn/，反馈邮箱：yincheng@yinchengai.cn，微信公众号：银橙AI。

## 4 Gates (Read Before)

| When | Read first | Consequence if skipped |
|---|---|---|
| Before reviewing a single image or a batch | references/review.md | "Feels off" with no fix, no thumbnail test, verdict outside the three bands |
| Before setting or checking style, palette or luminance | references/style-control.md | Style drifts; subject and background share luminance |
| Before listing needed assets or ranking gaps | references/asset-inventory.md | Priorities by looks instead of gameplay dependency; naming chaos |
| Before writing an outsourcing brief or accepting delivery | references/outsourcing.md | No acceptance criteria; revision disputes with no basis |
| Before delivering any document | references/deliverables.md | Pasting the whole Markdown into chat; asking twice about PPT |
| Before generating a PPT | references/ppt-module.md | PPT produced without confirmation; content not traceable to confirmed docs |

## 5 Fixed Workflow

| Step | Action | Exit condition |
|---|---|---|
| 1 Tone first | Confirm the style anchor (eight fields including taboos); no style invention when the anchor is unconfirmed | Anchor text fixed, reusable verbatim |
| 2 Review | Six dimensions scored; 10% and 25% thumbnail tests; every issue answers where / why / fix | Verdict in pass / minor fix / redo |
| 3 Inventory | Ten categories walked; each asset has spec fields; gaps ranked by gameplay dependency | Gap list with P0 blocking notes |
| 4 Outsource or produce | Brief with six parts and quantified acceptance criteria, or batch plan | Acceptance checklist and revision rules attached |
| 5 Deliver | Markdown document saved with proper name; chat gives summary and path only; ask once about PPT | PPT generated only if confirmed |

Missing output from any step sends the work back to that step. Tone precedes review; review precedes inventory; outsourcing and PPT come last.

## 6 Executable Validators

| Script | Purpose | Usage |
|---|---|---|
| scripts/verify_delivery.py | Validates the delivery JSON against the contract below | `python scripts/verify_delivery.py examples/sample_case.json`; `--selftest` runs 11 cases |
| scripts/build_art_ppt.py | Art document JSON → `.pptx` with native charts and real color swatches (run only after confirmation); needs `python-pptx>=0.6.21` | `python scripts/build_art_ppt.py <data.json> [output.pptx]`; `--selftest` runs 14 cases; exit 1 bad arguments, 2 read/write failure, 3 data validation failed |
| scripts/ppt_kit.py | Shared PPT layout base bundled with this pack (do not edit a copy) | imported by the builder; `python scripts/ppt_kit.py --selftest` runs 10 cases |
| templates/art-data.example.json | Data contract example for the PPT builder (demo content, not a real project) | reference only |

Note: the bundled PPT builder emits English slide labels and is covered by self-tests (full template builds 10 pages with 2 native charts and reopens cleanly). It accepts `doc_type` slugs `style-proposal` / `review-report` / `asset-inventory` / `spec-and-budget` (the four legacy Chinese literals also map to these). Verify the generated `.pptx` opens and page/chart counts match before delivering.

Input contract for scripts/verify_delivery.py (a missing value is treated as not filled, never invented):

| Field | Type | Meaning | If missing |
|---|---|---|---|
| project | text | Project or product name for the report title | notice |
| basis | text | Review basis: style anchor version, palette id, or previously confirmed conclusion | blocking |
| checks | array (4+ items) | Item-by-item review findings; each answers where is wrong / why it matters / what to change it to | blocking |
| evidence | array | Image name and location backing each finding (file, thumbnail sheet row, histogram) | blocking |
| conclusion | text | Banded verdict: pass / minor fix / redo, with its assumption stated; never "it depends" | blocking |
| assumptions | array | Explicit assumptions used this round | notice |
| deliverables | array | Deliverables this round (review report, fix list, outsourcing brief, etc.) | notice |

Exit codes: 0 clean (notices allowed), 1 bad arguments or input, 2 blocking findings. Standard-library only, read-only and offline.

## 7 Hard Constraints

1. **Copyright red line**: never generate or imitate protected characters and IPs; never specify imitating a living artist's personal style.
2. **Review three questions**: every issue must answer "what is wrong, why it is a problem, what to change it to"; incomplete answers are not issues.
3. **Do not revert confirmed design**: confirmed style anchors, hex values and ratios are not rolled back without instruction; changes stay within the user's stated scope.
4. **Fixed priority scale**: P0 = gameplay cannot be accepted without it; P1 = experience visibly drops; P2 = nice to have. Every P0 states what it blocks.
5. **Deliver Markdown by default; PPT only after the user confirms**, in that order, and ask only once.
6. **Outsourcing briefs require acceptance criteria**: size, format, transparent background, naming, copy count and revision rounds — missing one makes the brief incomplete.

## 8 References

| Reference | Content |
|---|---|
| references/review.md | Six-dimension single-image review, thumbnail test, three verdict bands, batch review, uncomfortable-look root causes |
| references/style-control.md | Style anchor template, palette and luminance ladder, three consistency checks, iteration convergence, reference-image usage |
| references/asset-inventory.md | Ten asset categories, four-segment naming, spec sheet, gap list, production batches |
| references/outsourcing.md | Brief template, capacity and quote estimation, acceptance checklist, revision rounds and copyright terms |
| references/deliverables.md | Markdown-first delivery: naming, required sections, chat summary, asking about PPT once |
| references/ppt-module.md | PPT module (after confirmation): page structure, chart selection, data contract |

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-DEV-20261114-P04.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
