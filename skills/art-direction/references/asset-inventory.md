# Asset Inventory and Spec Standards

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's inventory rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Ten asset categories, naming, spec sheet, gap list, production batches | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py | selftest 11 cases | 银橙AI | 2026-12-18 | Delivery JSON contract | Verified (selftest 11 pass) | 2026-12-18 |
| references/review.md | v1.0.1 | 银橙AI | 2026-12-18 | Alpha rule and thumbnail test referenced by specs | Verified (package internal) | 2026-12-18 |

## 1 Asset categories (ten fixed)

| Category | Prefix | Description | Common sub-types |
|---|---|---|---|
| Character | `char` | Player / hero | Idle, action, hurt, VFX overlay |
| Monster | `mon` | Enemy / NPC | Grouped by family; one base + variants per family |
| Scene | `env` | Map / background / tile | Ground, decor, interactive props, foreground occluders |
| UI | `ui` | Interface controls | Button (normal / pressed / disabled), panel, progress bar, dialog base |
| Icon | `icon` | Functions and items | Item, skill, currency, status icon |
| VFX | `fx` | Hits / feedback | Hit, explosion, level-up, light effect |
| Animation | `anim` | Frame sequences and skeletal parts | Frame sequence, sprite sheet, bone parts, loop clips |
| 3D asset | `mdl` | Models and textures | Model body, material, `tex` texture, LOD and collision proxy |
| Font | `font` | Text rendering | Title, body, numerals, outlined text |
| Illustration | `img` | Narrative and promotion | Character art, cutscene, card face, opening |

> Count **in-game runtime assets only**. Store screenshots, promo videos and ad creatives belong to store and growth; list them separately as "external material" and keep them out of this inventory.

## 2 Naming convention (four segments)

```
<category prefix>_<object>_<variant or state>_v<version>.<ext>
e.g. mon_boar_normal_v2.png
     ui_btn_primary_pressed_v1.png
     fx_hit_slash_small_v3.png
     anim_hero_run_06_v1.png
     tex_hero_body_albedo_1k.png
```

| Segment | Requirement |
|---|---|
| Category prefix | Fixed set: `char` / `mon` / `env` / `ui` / `icon` / `fx` / `anim` / `mdl` / `tex` / `font` / `img` |
| Object | Lowercase English with underscores; no Chinese, no spaces |
| Variant or state | `normal` / `attack` / `hurt` / `pressed` / `disabled` / size tier (`small` / `large`) |
| Version | Start at `_v1`, increment each iteration; **never delete old versions** — rename with `_deprecated` |

**Use underscore `_v2`, never `@v2`**: `@` gets misparsed by command lines, script arguments and email-format checks when passing across toolchains.

**Forbidden**: `新建文件夹`, `未命名-1`, `最终版`, `最终版2`, `改过的`, spaces and Chinese file names.

## 3 Asset spec sheet (required per asset)

| Field | Meaning |
|---|---|
| Asset name | Per the naming convention |
| Category | One of the ten |
| Use | Which screen or gameplay stage it appears in |
| Canvas size | Width × height (px); power-of-two preferred |
| Canvas ratio | Uniform within a family (e.g. all characters on a 1:1 canvas) |
| Format | PNG (needs alpha) / JPG (opaque large image) / WebP / engine-native (models) |
| Transparent background | Yes / no; if yes, no colour residue around edges |
| Orientation | One direction only + code mirroring (saves half the production) |
| Atlas group | Which atlas it joins (same-screen assets in the same group) |
| Priority | P0 gameplay-required / P1 should have / P2 nice to have |
| State | Not started / prompt ready / generated, needs polish / final |

## 4 Gap list (inventory output)

Columns: `# | asset | category | spec | use | priority | state | blocks what`. Example row: `char_hero_idle_v1 | character | 256×256 PNG alpha | main screen | P0 | not started | core loop cannot be accepted`.

Inventory rules:

- Priority is set by **gameplay dependency only**, never by how good it looks.
- P0 = gameplay cannot be accepted without it; P1 = experience visibly drops; P2 = nice to have.
- Every P0 states "blocks what", which drives scheduling.

## 5 Production batches and order

Batch by **what one set of anchors can cover**, not by category:

| Batch | Content | Purpose |
|---|---|---|
| 1 | **Base images** for one character + one monster | Settle the style anchor and line weight (**only 1-2 images**) |
| 2 | Same-family variants + action states | Verify the anchor is reusable |
| 3 | Scenes and tiles | Verify they read as one family with characters |
| 4 | UI and icons | Verify on-interface behaviour |
| 5 | Animation and VFX | Depends on batches 1-4 being final; done last |
| 6 | 3D assets and textures | Only if 3D is needed; white model for proportion first, then materials |

> **Do not schedule 60 images at once.** Before batch 1 is final, later specs keep changing and everything produced becomes rework.

## Worked Example

Moonlit melon-field vertical minigame, inventory on 2026-12-18.

| # | Asset | Category | Spec | Use | Priority | Blocks what |
|---|---|---|---|---|---|---|
| 1 | `char_hero_idle_v1` | character | 256×256 PNG alpha, facing right, mirror for left | main screen | P0 | core loop cannot be accepted |
| 2 | `mon_badger_normal_v1` | monster | 256×256 PNG alpha, one direction | first wave | P0 | wave 1 cannot be tested |
| 3 | `env_field_tile_v1` | scene | 128×128 PNG opaque, seamless | play field | P0 | field assembly blocked |
| 4 | `ui_btn_guard_normal_v1` | UI | 192×96 PNG alpha, 9-patch | guard button | P1 | usable, feedback weak |
| 5 | `fx_guard_hit_small_v1` | VFX | 128×128 PNG alpha | guard hit | P1 | feedback drops |
| 6 | `anim_hero_idle_04_v1` | animation | sprite sheet 1024×256, 8 fps | hero idle | P2 | nice to have |

Batch plan: batch 1 is items 1-2 only (two base images); batch 2 adds variants after the anchor is frozen; batch 3 scenes and tiles; batch 4 UI and icons; batch 5 animation and VFX. Total 6 categories, 22 assets counted; 3 P0 items all state what they block.

## Common Misjudgments

1. Batching by category (all characters first, then all monsters): the style anchor is not frozen and everything becomes rework. Batch 1 is only one character and one monster base image.
2. Priority set by looks: the P0 gameplay blockers get scheduled late. Rank strictly by gameplay dependency and write what each P0 blocks.
3. Naming with `最终版` or spaces: upload and script tools break. Use the four-segment convention with `_vN`.
4. Using `@v2`: it breaks command-line and parameter parsing across tools. Always `_v2`.
5. Deleting old versions: no rollback and no comparison. Keep them and rename `_deprecated`.
6. Mixing store screenshots and ad creatives into the runtime inventory: totals and priorities both get distorted. List them separately as external material.
7. Leaving canvas ratio inconsistent within a family: atlases and UI layout break. Unify ratio in the spec sheet before batch 2.
8. Counting 60 images in the first schedule: before anchor freeze the specs are not stable. Keep batch 1 to 1-2 images and re-plan after confirmation.
