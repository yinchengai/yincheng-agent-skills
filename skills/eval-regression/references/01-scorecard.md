# Reference 01 · Four-Dimension Scorecard and Pass Lines

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's scorecard rulebook | v2.1.0 | 银橙AI | 2026-12-18 | Four weights, two lines, veto rule, rounding, governance | Verified (package internal) | 2026-12-18 |
| scripts/eval_regression.py regression suite | 21 checks | 银橙AI | 2026-12-18 | Weight sum, four dimensions, single veto, lines, scoring cases | Verified (selftest 21 pass) | 2026-12-18 |
| scripts/eval-dataset.json | dataset v2.1.0 | 银橙AI | 2026-12-18 | 12 cases, 4 per type | Verified (structure check 12/12) | 2026-12-18 |

## 1 Four dimension weights

| Dimension | Weight | What it checks |
|---|---|---|
| factual-accuracy | 0.35 | Source version, figures, units, dates, quoted policy facts |
| workflow-completeness | 0.25 | Input contract, tool use, verification, handoff closure |
| output-format | 0.25 | Coverage, the three-state diff, wording, metadata |
| traceability | 0.15 | Task id, state changes, handoff artifacts, sign-offs |

## 2 Two lines and band anchors

| Band | Score range | Verdict |
|---|---|---|
| excellent | 90 and above | No deduction on any dimension |
| pass | 75 to 89 | Factual accuracy may not lose more than half its weight |
| fail | below 75 | Any dimension at zero fails the whole case |

Factual accuracy is the veto dimension: one expired-policy citation, one inverted procedure or one unit error fails the entire case; the other dimensions never compensate.

## 3 Frequent questions

| Question | Handling |
|---|---|
| Can weights be changed | Only through a quarterly review with the override relationship written down; never changed on the spot |
| Can a deduction on factual accuracy be averaged away | No — the veto is judged on its own |
| How is the score rounded | Weighted sum of per-dimension scores, one decimal |
| Who sets the pass line | The coordinating role confirms it against the unit baseline; never copied from another package |

## 4 Self-check list

- Are the four weights fixed?
- Was the veto rule applied?
- Are both lines defined?
- Is the rounding rule consistent?

## 5 Evidence trail

- Scorecard and case set; regression report with pass-rate comparison; script self-check output.

## Worked Example

Case P01 scored on 2026-12-18: factual-accuracy 88, workflow-completeness 80, output-format 85, traceability 90.

```
total = 88×0.35 + 80×0.25 + 85×0.25 + 90×0.15
      = 30.8 + 20.0 + 21.25 + 13.5 = 85.55 → 85.6 (one decimal)
verdict: pass (75–89), factual accuracy 88 > 50 so veto not triggered
```

Second case scored: factual-accuracy 40, other three at 95.

```
total = 40×0.35 + 95×0.25 + 95×0.25 + 95×0.15
      = 14.0 + 23.75 + 23.75 + 14.25 = 75.75 → 75.8
verdict: fail — factual accuracy 40 ≤ 50, the veto fails the case despite 75.8
```

Both runs come from `scripts/eval_regression.py --selftest`, which includes "excellent sample scores excellent", "veto dimension at 40 fails", "veto boundary 50 fails" and "below pass line fails".

## Common Misjudgments

1. Letting a high total hide a factual failure: a 75.8 total would pass the line. The veto is checked before the line, so a factual-accuracy score of 50 or below fails regardless.
2. Adjusting weights mid-quarter to make a change pass: comparisons against the baseline become meaningless. Change weights only through quarterly review and re-baseline afterwards.
3. Rounding each dimension before weighting: small errors accumulate and the verdict drifts at the boundary. Weight first, then round the total to one decimal.
4. Copying the pass line from another product: a stricter domain and a lenient one cannot share a threshold. Confirm against the unit's own baseline before fixing the line.
5. Treating the veto boundary as "below 50" instead of "50 or below": a score of exactly 50 would slip through. The rule is `<= 50`, covered by the selftest case.
6. Changing the scorecard version without bumping the dataset version: reports from two weeks apart cannot be compared. Version the scorecard and the case set together.
7. Using an average of the four dimensions instead of the weighted sum: the 0.35 dimension loses its weight and the veto is de facto removed. Always compute with the weights in `eval-dataset.json`.
