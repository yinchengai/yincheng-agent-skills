# Wireframe, Grid and Spacing Rules

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| page-archetypes.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | Nine page archetypes and section sequences | Verified (package internal) | 2026-12-18 |
| Grid and vertical rhythm practice | layout practice | Design references | not re-read this session | Column grids, spacing scales, visual hierarchy | Name-level only | 2026-12-18 |
| Landing wireframe fixture | package example | 银橙AI | 2026-12-18 | 12-column grid at three widths | Illustrative fixture | 2026-12-18 |

## 1. Grid definitions

Desktop uses a 12-column grid with a 1200-1280 px max content width, 24 px gutters and 40-48 px outer margins. Tablet uses 8 columns with 20 px gutters; mobile uses 4 columns with 16 px gutters. Define the grid in tokens or CSS variables once; sections align to it rather than inventing new widths. Text blocks usually span 6-8 columns on desktop; full-width text beyond about 75 characters per line hurts readability.

## 2. Spacing and rhythm

Use an 8-point spacing scale (4, 8, 12, 16, 24, 32, 48, 64, 96, 128). Section padding is consistent on the same page: mobile 64/72 px vertical, desktop 96/128 px; tighten only when two adjacent sections are part of one narrative block. Inside a section, separate heading from body by 12-16 px, body from CTA by 24-32 px. Whitespace is a grouping tool: related elements sit closer, unrelated blocks get more space. Do not fill every row with a card; a short text-only band can lower density after a dense section.

## 3. Wireframe sequence

Start with a grayscale mid-fidelity wireframe: section order, content blocks, visual weight and CTA placement, no color or imagery. Mark one primary action per viewport and the reading path (usually F-pattern for text-heavy pages, Z-pattern for sparse landing pages). The wireframe is approved before visual design; if a stakeholder wants a new section, it must earn its place by answering a user question or removing an objection.

## Worked Example

A SaaS landing page wireframe at 1280 px: header 64 px; hero 640 px with headline spanning columns 1-7 and product screenshot columns 7-12; social proof bar 120 px; three feature cards each spanning 4 columns; one testimonial row spanning 8 columns offset by 2; pricing preview 3 cards; FAQ accordion 8 columns centered; footer 4 columns. On mobile, the same sections stack in order: hero text, CTA, screenshot, proof, features, testimonial, pricing, FAQ, footer. Section padding is 96 px desktop and 64 px mobile; the one deviation, the proof bar, uses 48 px on both because it belongs to the hero block.

## Common Misjudgments

1. Designing on a 1440 px canvas without checking 1024 and 375 px. A layout that only works on the artboard breaks in the browser at the next breakpoint.
2. Varying section widths from section to section without a reason. The page loses alignment and feels assembled from unrelated blocks.
3. Using spacing inconsistently (24 px here, 30 px there) because it "looks right". Arbitrary gaps make hierarchy noisy; use the scale and adjust grouping instead.
4. Putting multiple equal-weight CTAs in the same viewport. When everything is primary, nothing reads as the next step.
5. Filling the hero with a carousel of three messages. Only the first slide is seen by most visitors; one clear headline plus proof outperforms rotation.
6. Writing copy before the wireframe proves the reading order. Content and structure co-design, but every block needs a job in the sequence first.
7. Approving a wireframe in color. Color and imagery trigger subjective opinions; grayscale keeps review on hierarchy, sequence and spacing.
