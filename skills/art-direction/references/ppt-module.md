# PPT Output Module (Enabled After Confirmation)

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's PPT module rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Trigger condition, page structure, chart selection, data contract, truncation rule | Verified (package internal) | 2026-12-18 |
| scripts/build_art_ppt.py | bundled generator | 银橙AI | 2026-12-18 | JSON to .pptx with native charts and real swatches; needs python-pptx | Executed with python-pptx 1.0.2 (selftest 14/14; template builds 10 pages, 2 native charts) | 2026-12-18 |
| templates/art-data.example.json | demo content | 银橙AI | 2026-12-18 | Full data contract example (English demo project; build fixture) | Reference only | 2026-12-18 |

> Converts **confirmed** art content into a PPT with native charts. Only "document → PPT"; it adds no design and changes no style anchor.

## 1 Trigger condition

**No PPT by default. Enabled only after the user explicitly confirms** (see deliverables.md):

- Allowed: after delivering the Markdown art document, user answers "yes / ok / make a PPT".
- Allowed: user proactively asks for "a PPT / a deck / a proposal presentation / something for the outsourcing vendor".
- Not allowed: producing a PPT while still at the Markdown stage — the order cannot be reversed.
- Not allowed: user did not answer or said no — stop at Markdown, **do not ask a second time**.

## 2 Page structure (10 pages, a page is skipped when its data is absent)

| Page | Content | Form |
|---|---|---|
| 1 | Cover: project name + one-line style positioning + design resolution + target platform and engine | — |
| 2 | Style anchor (art style / view / lighting / line weight / texture / proportion / colour bias / **taboos**) | table |
| 3 | Palette (name / hex / use / luminance band) | table with **real swatch fills** |
| 4 | Luminance ladder (six bands from highlight to shadow with uses) | table |
| 5 | Asset inventory (category / count / priority / spec highlights / atlas group) | table |
| 6 | **Asset count distribution** (by category, including animation and 3D) | **pie chart** |
| 7 | **Production batch plan** (count and purpose per batch) | **bar chart** + table |
| 8 | Gap list (what is missing / priority / blocks what / state) | table |
| 9 | Review verdict and polish-needed items | table |
| 10 | Next steps and pending items (including items awaiting measurement) | list |

## 3 Chart selection rules

| Data shape | Chart | Reason |
|---|---|---|
| Asset count by category | **Pie chart** | See where capacity is distributed |
| Volume and rhythm per batch | **Bar chart** | Compare batch sizes |
| Priority distribution (P0/P1/P2) | Table only | Three bands; a table is clearer than a chart |
| Texture memory use | Table only | Exact numbers and compression matter; a chart distorts |

**Forbidden**: 3D charts, dual Y axes, pie charts for trends, charts for unquantifiable things like "style".

## 4 Visual and copy rules

- **Use the style anchor's primary colour as the deck accent**; the PPT itself is a style demonstration (if technical limits conflict, switch to a neutral accent and say so).
- **The palette page must carry real swatches**: cell fill is the actual RGB of that hex, so the palette is visible at a glance.
- Every chart has a fixed one-line caption "In one line: …" below it.
- Footer fixed: `version | date | design resolution / platform | pending item count`.
- Keep numeric values as given (`256×256`, `#RRGGBB`, `MB`); never round or rewrite.

## 5 Data contract (JSON)

All fields optional; **omit a key when absent** (its page is skipped automatically):

```json
{
  "meta": { "project": "Moonlit Melon Field", "tagline": "Ink silhouette + high-contrast night palette",
            "resolution": "720x1280 portrait", "platform": "Douyin mini game",
            "version": "v1", "date": "2026-12-18",
            "accent": "#C97B3A",
            "doc_type": "风格提案" },
  "anchors": [{ "item": "Art style", "value": "Chinese ink-wash silhouette" }],
  "palette": [{ "name": "Primary", "hex": "#C97B3A", "usage": "Lantern, interaction", "luminance": "High" }],
  "luminance": [{ "level": "Highlight", "range": "80-95", "usage": "Metal / water" }],
  "assets": [{ "category": "Character", "count": 6, "priority": "P0",
               "spec": "256x256 PNG alpha", "group": "char_atlas" }],
  "batches": [{ "batch": "Batch 1", "content": "1 character + 1 monster base", "count": 2,
                "goal": "Settle anchor and line weight" }],
  "gaps": [{ "asset": "char_hero_idle_v1", "category": "Character", "priority": "P0",
             "blocks": "Core loop acceptance", "status": "Not started" }],
  "review": { "verdict": "Minor fix", "summary": "9 pass, 5 minor fix, 1 redo",
              "issues": [{ "asset": "mon_boar_normal", "issue": "Background too close in luminance",
                           "fix": "Darken background one step, add 1px dark outline", "priority": "P0" }] },
  "next": ["Produce batch 1 base images", "Pending: whether tiles must be seamless"]
}
```

Optional one-line caption keys (override the default caption under the matching page's chart/table): `anchors_note`, `palette_note`, `luminance_note`, `assets_note`, `assets_chart_note`, `batches_note`, `gaps_note`.

Two special keys in `meta`:

| Key | Effect | When omitted |
|---|---|---|
| `accent` | Uses the style anchor's primary colour as the deck accent (`#RRGGBB`) | Built-in teal accent |
| `doc_type` | Decides the default output file name: `style-proposal` / `review-report` / `asset-inventory` / `spec-and-budget` (the four legacy Chinese literals `风格提案` / `评审报告` / `资产清单` / `规格与预算` are accepted as aliases) | Treated as `style-proposal` (`<project>-art-style-proposal.pptx`) |

Note: the bundled builder accepts the four slugs above plus the four legacy Chinese literals and rejects anything else; it was executed in this build environment with python-pptx 1.0.2 (`--selftest` 14/14; full template builds 10 pages with 2 native charts and reopens cleanly). Validate page and chart counts before delivery.

**When the builder refuses to produce the deck**:

| Situation | Behaviour |
|---|---|
| **A whole section has no data** | Delete the corresponding key; that page is **skipped automatically** (allowed) |
| **A field value is invalid** | The script **lists all problems and stops**, producing no file |

Rejected as invalid: `null` or non-convertible strings in chart numeric positions, mismatched category and value counts, `palette` / `assets` written as objects where arrays are expected, array elements that are not objects.

**Long lists truncate automatically**: when table rows exceed the page space, the script truncates and appends "N items total, first M shown here" — otherwise the table overflows the canvas (measured: 30 issues make a 10.54-inch table on a 7.5-inch canvas) while still reporting "generated successfully". The complete list lives in the Markdown document.

## 6 Hard constraints

- **No new design**: every item in the PPT comes from a confirmed document; missing sections skip their page and go to page 10 pending items.
- **Taboo list on the page**: the style anchor on page 2 may not omit "taboos".
- **Palette swatches are real hex fills**, never replaced by text descriptions.
- **No generated images stuffed into the deck**: this module produces proposal and inventory decks only.
- **Native charts, not screenshots**: data and styles remain editable in PowerPoint / WPS after delivery.

## Worked Example

Confirmed style proposal for the moonlit melon-field game; after the user said "yes, make a PPT", 2026-12-18.

Input JSON assembled from the confirmed document: `meta` (project "Moonlit Melon Field", resolution 720×1280 portrait, platform Douyin mini game, version v1, date 2026-12-18, accent `#C97B3A`, doc_type `风格提案`), 8 `anchors`, 6 `palette` entries, 6 `luminance` rows, 5 `assets` rows, 4 `batches`, 3 `gaps`, `review` verdict "Minor fix", 2 `next` items. Ran in this build environment with python-pptx 1.0.2 on `templates/art-data.example.json` (same contract: 6 palette entries, 6 assets, 5 batches, 5 gaps, 4 open items): 10 pages, pie on page 6, bar on page 7, page 3 uses the six real swatch fills, page 2 includes the taboo row, page 10 lists the open items, and the `.pptx` reopened cleanly. For a specific `art-data.json` input, run `python scripts/build_art_ppt.py art-data.json` and confirm the same page and chart structure before delivering.

## Common Misjudgments

1. Producing the PPT before confirmation: the order is Markdown first, PPT only after a yes. Do not pre-empt.
2. Inventing content missing from the confirmed document to fill a page: the deck must trace to the document. Omit the key so the page skips, and add pending items to page 10.
3. Putting text descriptions instead of real hex fills on the palette page: the page loses its purpose. Fill cells with the actual colour.
4. Using a chart for priority counts or texture memory: three bands and exact numbers read worse as charts. Keep tables there.
5. Letting a 30-row table overflow the canvas: the script truncates with a notice; the full list stays in the Markdown. Do not fight the truncation.
6. Passing an arbitrary `doc_type`: the builder accepts only the four slugs (`style-proposal` / `review-report` / `asset-inventory` / `spec-and-budget`) and their four legacy Chinese literals; anything else stops generation with exit code 3.
7. Dropping the taboo row from the anchor page: the deck stops demonstrating the style rules. Keep it.
8. Reporting "PPT generated" without opening it: a repair prompt means broken XML. Verify reopening and chart count before delivering.
