# Math, Units and Terminology Fidelity

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| 01-fidelity-checklist.md and 02-disclosure-template.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | Seven check categories, disclosure format | Verified (package internal) | 2026-12-18 |
| SI unit and quantity conventions | metrology standard | BIPM SI brochure | not re-read this session | Unit symbols, prefixes, quantity equations | Name-level only | 2026-12-18 |
| Terminology and arithmetic fixture | package example | 银橙AI | 2026-12-18 | Rewritten methods paragraph with equation and units | Illustrative fixture | 2026-12-18 |

## 1. Equations and symbols

Treat every equation as content, not formatting. Preserve variable names, subscripts, superscripts, signs, operator order and indexing. Do not "simplify" an equation or reorder terms unless the rewrite is explicitly editing the math; even then show both forms in the diff log. Check that each symbol is defined before first use and that a symbol reused in the original is not silently repurposed. If the original uses a typeset equation image, transcribe it to LaTeX or plain text with a note that the transcription was checked character by character.

## 2. Units and dimensions

Carry units through the rewrite: a number without its unit can change meaning. Keep the same unit system; do not convert units unless requested, and if converting, show original and converted values with the conversion factor. Percent versus percentage point is a common trap: from 12.5% to 15.0% is an increase of 2.5 percentage points or 20% relative. Check compound units (mg/kg/day, kWh/m2/year), temperature scales, currency and time period (per month vs annualized). Use the original significant figures or state rounding explicitly.

## 3. Terminology and defined terms

Build a glossary from the source before rewriting: each technical term, abbreviation, product name, proper noun and defined phrase gets one approved rendering. Keep abbreviations that the source defines; expand them at first use only if the source did. Do not swap a precise term for a popular synonym (`myocardial infarction` to `heart attack` changes register and may change meaning in a clinical context). If a term has different meanings across fields, keep the source field's meaning and record the choice in the glossary.

## Worked Example

Source sentence: "The normalized flux F_n was computed as F_n = (I - I_dark) / (I_ref - I_dark), where I is the measured intensity in W/m2 and I_dark is the dark current in W/m2; exposure time t was 30 s." Rewrite keeps the equation exactly, defines each symbol, keeps W/m2 and the 30 s exposure. A careless rewrite converts the result to "flux per minute" without multiplying by time, or changes 30 s to 0.5 min and adjusts only the number while leaving the formula unchanged. The fidelity check marks: equation identical, variable definitions preserved, units unchanged, significant figures preserved, no new symbol introduced. The diff log notes that the rewrite only reordered the explanatory clause.

## Common Misjudgments

1. Rewriting an equation into "equivalent" prose without checking it. Prose often drops a negative sign, a condition or a denominator; keep the original equation visible.
2. Converting a rate to a different time basis without adjusting the formula. "Per month" to "per year" requires multiplying by 12 throughout, not changing the label.
3. Treating "percent" and "percentage point" as synonyms. A rise from 4% to 5% is 1 percentage point and 25% relative; the two statements support different conclusions.
4. Dropping units in tables because the header had them once. Each standalone value or table needs its unit; mixed units in one column are a defect.
5. Replacing a technical term with a near-synonym. Precision matters in medicine, law, engineering and finance; use the glossary rendering.
6. Changing significant figures or rounding during rewriting. A 0.0345 value becoming 0.03 changes precision; keep the source digits and add a rounding note if needed.
7. Redefining an abbreviation that already has a different meaning in the source. Check the glossary before expanding; an acronym can carry a field-specific meaning.
