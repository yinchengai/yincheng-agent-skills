# Reference 04 · Common Differences Playbook

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's difference rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Common out-of-balance causes mapped to the 15 tie-out checks, note wording, order of investigation | Verified (package internal) | 2026-12-18 |
| scripts/tie_out_check.py sample run | 2026-12-18 | 银橙AI | 2026-12-18 | Run on scripts/sample_input.json: field check passed; R1, R2, R3 PASS; 0 errors | Verified (exit code 0) | 2026-12-18 |
| references/tie-out-rules.md | v1.0.1 | 银橙AI | 2026-12-18 | The 15 checks, investigation order, prohibited practices | Verified (package internal) | 2026-12-18 |

## 1 What to look at

A failing tie-out item is a pointer, not a number to plug. Every difference maps to one or more of the 15 checks; the job is to name the line, find the cause, correct at the source and write the note.

## 2 Common differences mapped to the checks

| Check no. | Failing symptom | Typical cause | First check | Correction |
|---|---|---|---|---|
| 1 | Assets ≠ liabilities + equity | One side missing a current-period profit transfer into retained earnings; an opening balance mistyped; a reclassification not posted on both sides | Re-add the equity section and compare with the prior year's closing | Correct the source line; never add a plug line |
| 2 | Balance-sheet cash ≠ cash-flow closing cash | Restricted deposits (for example acceptance-bill margin) included in cash equivalents; interest classified differently | Compare the cash and cash-equivalent scope notes of both statements | Restate the non-equivalent item; rerun both statements |
| 3 | Closing retained earnings ≠ opening + net profit − dividends | Opening retained earnings mis-keyed; dividend declared but not deducted; prior-year adjustment not carried | Roll forward the retained earnings account line by line | Fix opening balance or dividend entry, then rerun check 3 |
| 4 | Income-statement net profit ≠ indirect-method starting point | Prior-year net profit used by mistake; net profit before tax used | Compare with the face of the income statement | Use current-year net profit |
| 5 | Taxes payable movement ≠ accrual minus payment | VAT on a tax-inclusive vs tax-exclusive basis; one tax type omitted | Reconcile each tax type separately with the tax returns | Separate tax types; unify the tax basis |
| 6 | Receivables movement ≠ revenue and collections | Revenue recorded gross of VAT while collections are net; write-offs omitted | Check the VAT basis and any write-off approvals | Align the tax basis; record the write-off |
| 9 | Accumulated depreciation increase ≠ current depreciation | A disposal removed accumulated depreciation without reducing the charge; a new asset posted in the wrong period | Recompute depreciation for additions and disposals | Post the disposal entry; rerun |
| 10 | Short-term borrowings movement ≠ financing cash flow | Interest classified into principal; borrowings between subsidiaries netted | Read the borrowing ledger by loan | Separate principal and interest; list loans gross |
| 15 | Operating cash flow main statement ≠ supplementary statement total | One adjusting item missing (for example impairment or deferred tax) | Re-add the supplementary schedule item by item | Add the missing adjustment; rerun |

## 3 Order of investigation

1. Reclassification first: is the item in the right statement line on both sides?
2. Tax basis next: is tax-inclusive / tax-exclusive used consistently?
3. Cut-off next: does the item belong to this period?
4. Journal level last: check specific entries.

## 4 Difference note wording

A difference note in the workpaper has four parts: the check number and the two amounts; the cause; the correction made; the rerun result. It must not say "rounding" or "immaterial timing" unless those were verified. Wording template: "Check 3 failed: closing retained earnings per draft 266,400 vs roll-forward expected 276,400, difference 10,000. Cause: opening retained earnings keyed as 138,000 instead of 148,000. Correction: opening balance amended to 148,000; no effect on current profit. Rerun: closes to 0.00."

## Worked Example

Draft numbers: total assets 1,286,400.00; liabilities 520,000.00; share capital 490,000.00; retained earnings opening 138,000.00 (as keyed); net profit 128,400.00; dividends 0; closing cash 236,800.00; cash-flow closing cash 236,800.00.

| Check | Computation | Result |
|---|---|---|
| 1 Assets = liabilities + equity | Equity draft = 490,000 + (138,000 + 128,400) = 756,400; liabilities + equity = 1,276,400; assets = 1,286,400; difference 10,000 | FAIL |
| 2 Cash agreement | 236,800 vs 236,800 | PASS |
| 3 Retained earnings roll-forward | Draft 266,400; after correcting opening to 148,000: 148,000 + 128,400 − 0 = 276,400 | FAIL, then PASS |

Investigation: check 3 first because the whole equity block is short by exactly the same 10,000 as the balance-sheet difference. Prior-year closing retained earnings in the trial balance is 148,000; the draft opening line was keyed as 138,000. Correction: opening retained earnings 148,000; closing 276,400; equity 766,400; liabilities + equity 1,286,400 = assets; rerun checks 1 and 3 both pass with difference 0.00. The draft's cash figures already tie (check 2), so no cash-flow adjustment is made and no plug line is added.

## Common Misjudgments

1. Plugging the difference into a "other" line to balance: the statement balances and the cause is hidden forever. Correct the source line and cite the check that failed.
2. Starting with journal-level search before reclassification: most differences are a misclassified line or a tax-basis mismatch. Work the four-step order first.
3. Treating a retained earnings gap as a rounding issue: 10,000 on a 1.28M balance sheet is not rounding. Verify the roll-forward and opening balance before writing any such claim.
4. Fixing only the balance sheet when the opening balance was wrong: the roll-forward still fails next period. Correct the opening and current-period entries together.
5. Mixing tax-inclusive and tax-exclusive amounts in receivables or revenue checks: the check fails by the VAT amount. Unify the basis and reconcile by tax type.
6. Writing "will reconcile later" in the difference note: an open difference with no owner is an unfinished workpaper. Each note carries cause, correction and rerun result.
7. Ignoring the tie-out when only one statement is presented: check 1 and check 2 are mandatory even in a partial pack. Run the script on the available fields and list skipped checks as unverified.
8. Reporting a schedule run as a real engagement conclusion: sample data is a demo. Mark any demonstration as "example basis only" in the note and the delivery.
