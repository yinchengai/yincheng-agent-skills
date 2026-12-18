# Reference 03 · Academic Register Adaptation

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's academic register rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Degree-level and section registers, terminology protection, over-edits, supervisor test | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 17 cases | 银橙AI | 2026-12-18 | Fidelity checks include citations and conclusion direction | Verified (selftest 17 pass) | 2026-12-18 |
| Academic writing register references | current practice | university writing guides | not re-read this session | Voice, hedging and section conventions | Name-level only | 2026-12-18 |

The same paragraph reads fine in a bachelor's thesis and thin in a doctoral dissertation. De-AI rewriting must not flatten the register along with the traces. **Technical terms are assets, not AI traces.** Change how terms connect, not the terms.

## 1 Degree-level differences

| Dimension | Bachelor | Master | Doctor |
|---|---|---|---|
| Main task | Explain one thing clearly | Do one thing well and say why this way | Pose a new question and argue it is worth answering |
| First person | "This paper" throughout is acceptable, even frequent | Limited to method choice and result interpretation | Restrained "this paper argues", at claims |
| Literature | Listing reviews acceptable | Needs classification and comparison, pointing out gaps | Needs scholarly lineage and a position |
| Method description | Clear steps suffice | Justify the choice and alternatives | Argue the applicability boundary |
| Conclusion tone | Moderate certainty acceptable | Carry qualifying conditions | Distinguish proven from to-be-tested |

One thing most often missed: **repeated "this paper argues" in a bachelor's thesis is not an AI trace** — it is undergraduate habit. Conversely, a doctoral thesis with no author position anywhere is suspicious.

## 2 Section registers

| Section | Register | Common over-edit |
|---|---|---|
| Abstract | Highest information density; every sentence carries substance | Adding rhetorical questions for rhythm; an abstract should have none |
| Introduction | Start from the phenomenon or problem; short background | Turning background into casual narration |
| Literature review | Compare and judge; avoid paper-by-paper listing | Changing "Smith argues" to "some people say", weakening scholarship |
| Technical background | Dense terms are normal; no need to explain each in plain words | Turning definitions into plain talk, distorting them |
| Method | Steps, parameters, conditions must be exact | Deleting parameters for sentence rhythm — a serious error |
| Experiment | Data first, explanation after | Turning values into "greatly", "obviously" — destroying evidence |
| Conclusion | Close on the specific contribution; do not repeat the abstract | Chasing wording here pays little |
| Acknowledgements | Register can relax | Usually no need to change |

## 3 Terminology protection list

Keep these verbatim: no substitution, no omission, no reordering that changes meaning.

| Category | Example | Handling |
|---|---|---|
| Domain terms | cognitive load, marginal utility, finite element, convolution kernel | Keep as is |
| Self-built models or system names | Custom framework, module, table names | Keep as is; may add more mentions |
| Parameters and units | learning rate 0.001, threshold 0.75, mm | Keep as is; never separate value and unit |
| Formulas and symbols | Variables, sub/superscripts, Greek letters | Keep as is; notation consistent throughout |
| Citation markers | Superscript numbers, author-year | Keep as is; numbering order unchanged |
| Figure and table numbers | Figure 3-1, Table 4-2 | Keep as is; consistent with in-text references |

## 4 Three frequent over-edits

1. **Turning definitions into plain talk.** In technical background, a sentence like "a convolutional neural network is a feedforward network containing convolution and depth" becomes unprofessional when colloqialised. Change its links to context, not the definition itself.
2. **Uniformly lowering sentence difficulty.** All short sentences read like a manual. Academic writing permits long sentences; what is wanted is alternation.
3. **Adding too much personal voice.** Lines like "I was surprised at first" in an experiment section make the thesis look less rigorous. Personal voice belongs where method trade-offs and failed attempts are recorded.

## 5 One criterion: would the supervisor cross this out

After rewriting, ask: will the supervisor read this sentence and cross it out saying "this is not how a thesis is written"? If yes, it is over-edited. The boundary of de-AI rewriting is academic convention; crossing it makes a lower score meaningless.

## Worked Example

Master's thesis, experiment section 4.2 (two classes, twelve weeks), 2026-12-18.

| Draft phrasing | Register check | Handling |
|---|---|---|
| "I was honestly shocked that the labels moved so fast." | Personal voice too strong for experiment section | Move the judgment into the method paragraph: "Why a day, not a lesson? A week is too coarse." |
| "The Learning Signal module ran in two classes for twelve weeks." | Module name protected; numbers exact | Keep verbatim |
| "Students marked stalled got a short one-to-one session." | Mechanism description at master's level; needs why | Add the prior sentence "Teachers got one status distribution each Monday" to show the mechanism |
| "Convolution kernel" in related background (other section) | Domain term | Keep; do not rephrase |
| Citation markers `[12]`, `[13]` | Protected | Unchanged and in the same order |

## Common Misjudgments

1. Flattening the whole text to bachelor level: a doctoral thesis loses its academic register. Check degree level and section before rewriting.
2. Turning protected domain terms into plain language: the text gets less accurate, not more human. Keep the term; rewrite its connections.
3. Removing all first-person "this paper argues": in a bachelor's thesis that is normal habit; in a doctorate it signals missing position. Judge by degree level.
4. Adding rhetorical questions to the abstract: the abstract has the highest density; questions waste it. Keep questions for the introduction or method rationale, within budget.
5. Deleting parameters so a sentence scans better: parameters are protected content. Never trade a value for rhythm.
6. Turning numerical results into "greatly" or "obviously": the evidence is destroyed. Keep numbers; put wording changes around them.
7. Adding personal "I was surprised" in the experiment section: the register breaks. Move personal voice to method trade-offs or failed attempts.
8. Ignoring the supervisor test and delivering a stylistically casual paragraph: the score may look good while the draft gets rejected. Apply the test before delivering.
