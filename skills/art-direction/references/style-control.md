# Style Control and Color Standards

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's style-control rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Style anchor template, palette rules, luminance ladder, consistency checks, iteration convergence, reference images | Verified (package internal) | 2026-12-18 |
| references/review.md | v1.0.1 | 银橙AI | 2026-12-18 | Review uses the anchor text verbatim as its basis | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py | selftest 11 cases | 银橙AI | 2026-12-18 | Review basis and findings validation | Verified (selftest 11 pass) | 2026-12-18 |

## 1 Style anchor (one paragraph, reused verbatim)

The style anchor is the **single source of style**. Once written, every prompt, review and outsourcing brief refers to it; "let us do it differently this time" is not allowed.

```
[Style anchor v1]
Art style:      <e.g. 2D hand-drawn cartoon / pixel / ink-wash silhouette / painterly realistic / low-poly 3D>
View:           <orthographic side view / 45-degree top-down / three-quarter front>
Lighting:       <top-left key + warm fill / cool moonlight backlight / flat even light>
Line weight:    <uniform 3px hand-drawn outline, darker outside lighter inside>
Texture:        <matte flat fill + light brush strokes, no specular reflection>
Proportion:     <chibi three-head-tall, head about 40% of total height>
Colour bias:    <low-saturation warm dominant; cool colours only for shadow and background>
Taboos:         <no living artist's personal style; no gradient glow; no realistic anatomy>
```

Check: taboos are mandatory, or later generation drifts. The anchor applies to both 2D and 3D, but a 3D project's anchor additionally states polygon tendency (low-poly hard edges / next-gen high poly) and material tendency (matte / metalness level).

## 2 Palette

| Role | Use | Hex (example; project anchor prevails) | Luminance |
|---|---|---|---|
| Primary | Hero / main button | `#C97B3A` | High |
| Secondary | Secondary elements | `#5A6B4A` | Mid |
| Accent | Interaction feedback / highlight | `#E8EDF2` | Highest |
| Danger | Damage / warning | `#C0392B` | High + high saturation |
| Background | Scene base | `#39485A` | Low (at least 2 steps below subject) |
| Shadow | Unified dark parts | `#141A20` | Lowest |

Hard rules:

1. **Subject and background must fall in different luminance bands** (at least 2 steps apart), or the thumbnail will blur.
2. More than 3 high-saturation colours on one screen = visual noise; remove the extras.
3. Same-family objects (one monster family) **share one secondary group** and differ only in primary.
4. Hex values go into the spec document; "adjust by feel" is not allowed.
5. **States never rely on colour alone**: danger / disabled / buff need a second difference in shape or icon for colour-vision-deficient players.
6. Define each colour once (hex); for 3D state whether values are sRGB or linear.

Extracting a palette from existing assets: take the top 8 colours and their proportions per the 2D asset generation palette procedure, then align to them.

## 3 Luminance ladder (more important than hue)

| Layer | Luminance range (L, 0-100) | Use |
|---|---|---|
| Highlight | 80-95 | Metal / water / accent |
| Subject lit face | 60-80 | Lit side |
| Subject mid-tone | 40-60 | Local colour |
| Subject shadow | 20-40 | Shaded side |
| Background | 10-35 or 75-90 | Kept apart from the subject |
| Shadow / outline | 5-20 | Unified contour |

Verification: convert the finished image to grayscale; if subject and background remain clearly separable, the luminance hierarchy passes. For 3D, check texture grayscale the same way, to avoid "renders out all grey".

## 4 Consistency checks (three gates)

| Check | Method | On failure |
|---|---|---|
| Same-family comparison | Put one family of monsters on one sheet | Unify line weight, proportion and secondary colour |
| Same-object state comparison | Normal / hurt / attack side by side | Unify light direction and outline strategy |
| Cross-category comparison | Character + scene + UI + VFX on one screen | Unify colour bias and texture; keep UI and VFX from outshining characters |

Tooling: the thumbnail contact sheet produced per the 2D asset generation procedure serves these three checks.

## 5 Iteration convergence

When a user iterates repeatedly, the common failures are **fixing one thing and forgetting another / a confirmed item being changed back**. Fixed process:

1. **Version number**: each iteration `_v1` → `_v2`, keep the old version for comparison.
2. **Change only what was asked**: if the user says "only adjust head proportion", touch only the head; do not also change palette or line weight.
3. **Freeze confirmed items**: confirmed anchor entries do not change without an explicit request; if a change is truly needed, state first which earlier items it overturns.
4. **Change record**: after each iteration record what changed, why, and which produced assets are affected.
5. **Convergence criterion**: two consecutive rounds without substantive user comment → treated as final; write the anchor version number and freeze.

One lesson: **get one image right first, then move to the next**. Generating 20 images and then revising the style costs ten times a single-image iteration.

## 6 Using reference images

| Reference given | Correct use | Forbidden |
|---|---|---|
| A game screenshot | Extract **structural features** (view, lighting, proportion, colour range) into the anchor | Redrawing that game's characters or scenes |
| An artist's work | Extract describable technique (line weight, brush, luminance handling) | Specifying "imitate that artist's personal style" |
| A protected IP character | Point out the risk; offer an original alternative | Generating it or "changing the colour to avoid it" |
| 3D asset or in-engine screenshot | Extract material tendency and lighting plan into texture and material parameters | Using the screenshot directly as a texture |

**Position of reference images**: they are a **communication tool for requirements**, not the generation target. The anchor is what gets reproduced.

## Worked Example

Moonlit melon-field project, 2026-12-18.

Style anchor v1 (excerpt): `Art style: Chinese ink-wash silhouette; View: orthographic side view, side-scrolling; Lighting: cool moonlight backlight + warm lantern points; Line weight: no outline, luminance separation, 1px rim on key contours; Texture: matte flat + light ink wash, no specular; Proportion: chibi three-head-tall, hero about 45% height; Colour bias: low-saturation cool overall, warm only for lanterns and interaction prompts; Taboos: no living artist's style; no gradient glow; no realistic anatomy; no high-saturation green.`

Palette: Moon White `#E8EDF2` (highlight, highest), Ink Cyan `#2B3A44` (subject local, mid-low), Far Mountain `#39485A` (background, low), Lantern `#C97B3A` (accent, high), Inkstone `#141A20` (shadow, lowest), Bamboo Green `#5A6B4A` (vegetation, mid). Subject local L≈30 vs background L≈24 would be too close; the team moved Far Mountain to L≈20 and subject highlight to 65, giving a gap of 2 steps. Grayscale check: subject silhouette still separable at 10% thumbnail. State differences on buttons use shape (lantern icon) plus colour — passes rule 5.

## Common Misjudgments

1. Writing a style anchor without taboos: later generation drifts back to generic looks. Taboos are mandatory (at least three, each tied to a visible failure).
2. Leaving subject and background less than 2 luminance steps apart: the thumbnail turns to mush. Test in grayscale and adjust one side.
3. Letting the user "try another colour feel" mid-iteration and rewriting the whole anchor: earlier produced assets stop matching. Change only the requested part; record what it affects.
4. Description-only palette with no hex values: two artists cannot hit the same colour. Write hex and luminance band into the spec doc.
5. Encoding state only by colour: colour-blind players lose it. Add shape or icon differences.
6. Treating a reference game screenshot as the target to copy: risk of infringing assets. Extract structural features into the anchor only.
7. Allowing the reference artist's name to be written into prompts: that is imitation of a living artist's personal style and prohibited. Describe technique, not the person.
8. Not keeping old versions: you cannot compare or roll back. Keep `_v1`, `_v2` and record the change log.
