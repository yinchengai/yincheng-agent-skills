# Reference 01 · AI Fingerprint Pattern Library

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's pattern rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Three-layer patterns, rewrite directions, over-edit warnings, scan order | Verified (package internal) | 2026-12-18 |
| scripts/scan_ai_signals.py regression suite | 13 assertions | 银橙AI | 2026-12-18 | Boilerplate and connective lexicons fire on generated samples, not on human samples | Verified (selftest 13 pass) | 2026-12-18 |
| Writing-quality guidance on lexical diversity | current practice | writing and editing references | not re-read this session | Sentence rhythm, word choice, abstract-vs-concrete phrasing | Name-level only | 2026-12-18 |

Three layers: the content layer decides "worth reading", the language layer decides "does it sound human", the style layer decides "is the whole piece one voice". Rewrite in that order: fix content, then language, then style.

## 1 Content layer

This layer matters most; it directly determines the five-check score.

| Pattern | Signal | Rewrite direction |
|---|---|---|
| Templated problem statement | "With the rapid development of…, the problem of… has become increasingly prominent" | Replace with a concrete scene or measured phenomenon; delete the era-setting opener |
| Numbered progression | First, second, third, finally laid out as four points | Break into natural paragraphs linked by cause or timeline; no ordinal markers |
| Highly symmetric parallelism | Three or four clauses with identical structure in a row | Keep the information, vary clause length |
| Redundant closing summary | Each paragraph re-summarises what it just said | Delete; stop where the paragraph should stop |
| Vague attribution | "Experts believe", "Studies show" without a source | Add the specific reference, or turn into the author's own judgment, or delete |
| Generalised conclusion | "Has important theoretical and practical value" | State specifically what this paper solves and what remains |
| Theory-first opener | Starts with "Based on X theory" | Start from the phenomenon or data; place theory where it explains something |
| Case-confirmation cliché | "This case confirms the above view" | State which detail of the case supports which claim |

## 2 Language layer

| Pattern | Signal | Rewrite direction |
|---|---|---|
| Evaluative high-frequency words | "profoundly reveals", "of great significance", "effectively enhances", "empowers", "highlights" | Replace with quantifiable statements or delete |
| Copula substitution | "serves as an important vehicle for", "plays the role of" | Restore "is" or state directly |
| Excessive antithesis | Strings of balanced clauses with strictly equal length | Break the symmetry; allow one long and one short clause |
| Padding and hedging | "to a certain extent", "in a sense", "one could say" | Delete unless a real scope limit is needed |
| Connective density | however, therefore, furthermore, meanwhile, thereby repeated | Keep only logically necessary ones; let word order carry the rest |
| Dash extremes | Em dashes everywhere, or none at all | Use as needed; neither avoid nor overuse |
| Monotonous punctuation | Only commas and periods; no semicolons, colons, parentheses | Restore semicolons and colons at lists and explanations |

## 3 Style layer

| Pattern | Signal | Rewrite direction |
|---|---|---|
| Uniform paragraph lengths | Adjacent paragraphs nearly equal, visually blocky | Alternate long and short; close key points with short paragraphs |
| Topic-sentence openings | Every paragraph starts with a summary sentence then expands | Let some paragraphs start from a detail or a number |
| One voice throughout | Abstract, body and conclusion share the same difficulty | Adjust register by section; see reference 03 |
| No trace of author judgment | All reported, no "I argue" or "this paper leans towards" | Add author judgment where methods are chosen and results interpreted |
| No argumentative gaps | Logic too smooth, no turns or reservations | Add real difficulties, failed attempts and trade-offs |

## 4 The three easiest places to over-edit

1. **Turning technical terms into plain talk.** Academic terms are assets, not AI traces — especially in medicine, law and engineering. Keep the term; change how terms connect.
2. **Replacing one high-frequency word everywhere.** This creates a new uniform pattern and makes the text look more machine-generated. The same word appearing several times in one text is normal.
3. **Sacrificing accuracy to lower the score.** Changing "significantly improved" to "somewhat better" looks more human but weakens the conclusion. Accuracy beats score reduction.

## 5 Scan order

Do not skip steps when scanning a text:

1. First check for measured details and unique proper nouns (content layer, class 1).
2. Then check for numbered progression and symmetric parallelism (content layer, classes 2 and 3).
3. Then check high-frequency words and connective density (language layer).
4. Finally check paragraph length and opening sentences (style layer).

If any of the first three steps hits, skip step 4 and go straight to rewriting.

## Worked Example

Opening of a draft education-technology section, 2026-12-18.

| Layer | Hit in the draft | Pattern | Fix |
|---|---|---|---|
| Content | "With the rapid development of information technology, educational informatisation has become an important trend" | Templated problem statement | Start from the data gap: exam scores exist, days between them are blank |
| Content | "First… Second… Third… Finally…" | Numbered progression | One paragraph per idea, linked by causality |
| Content | "In summary, … has significant advantages and is worth further promotion" | Redundant closing summary + general conclusion | Delete; stop at the trade-off |
| Language | "important practical significance", "effectively improve", "comprehensive and holistic" | Evaluative boilerplate | Replace with two classes, twelve weeks, three labels from the author |
| Style | Four paragraphs of almost identical length | Uniform paragraph lengths | Make one paragraph two sentences, another twenty-word sentences |

## Common Misjudgments

1. Rewriting language before content: synonym swaps leave the real signals (no numbers, no mechanism) untouched. Scan content layer first; if it hits, go straight to pass 1.
2. Treating technical terms as AI traces: turning "convolution kernel" into everyday wording destroys the academic register. Keep the term and change the sentence around it.
3. Replacing a repeated word everywhere: this manufactures a new uniform pattern. Leave repeats alone unless the word itself is evaluative boilerplate.
4. Softening a strong accurate claim to look human: accuracy is not negotiable. Keep "significantly improved" if the data says so; add the measured value next to it.
5. Adding a personal "I think" in every paragraph: overdone personal voice looks staged. Put author judgment where choices and trade-offs are made.
6. Deleting punctuation variety in favour of commas only: the monotone punctuation is itself a signal. Restore semicolons and colons at lists and explanations.
7. Keeping a "studies show" with no reference because adding a citation feels like work: unsupported attribution is a content-layer hit. Add the source or drop the claim.
8. Skipping the scan order and polishing style first: paragraph rhythm improves while the text still has no measured detail. Run the four steps in order.
