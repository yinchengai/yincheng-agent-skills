# The 15 Three-Statement Tie-Out Checks

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's tie-out rulebook | v1.0.1 | 银橙AI | 2026-12-18 | The 15 checks, investigation order, prohibited practices | Verified (package internal) | 2026-12-18 |
| scripts/tie_out_check.py | sample run 2026-12-18 | 银橙AI | 2026-12-18 | Automates R1 to R3 on scripts/sample_input.json: 0 field errors, 0 failed rules | Verified (exit code 0) | 2026-12-18 |
| references/04-common-differences-playbook.md | v1.0.1 | 银橙AI | 2026-12-18 | Cause mapping and note wording for failing checks | Verified (package internal) | 2026-12-18 |

## 1 The 15 checks

| No. | Check | Criterion |
|---|---|---|
| 1 | Assets = liabilities + owners' equity | Difference is zero |
| 2 | Closing cash on the balance sheet = closing cash on the cash-flow statement | Same cash and cash-equivalent scope |
| 3 | Closing retained earnings − opening = net profit − dividends | Agrees with income-statement net profit |
| 4 | Income-statement net profit = starting point of the cash-flow supplementary schedule | Equal values |
| 5 | Taxes payable movement matches tax accrual and payments | Reconcile by tax type |
| 6 | Receivables movement matches revenue and collections | Same tax-inclusive / tax-exclusive basis |
| 7 | Inventory movement matches purchases and cost of sales | Consistent with cost carry-over |
| 8 | Fixed-asset cost movement matches additions and disposals | Consistent with investing cash flow |
| 9 | Increase in accumulated depreciation = current-period depreciation | Agrees with the expense schedule |
| 10 | Short-term borrowings movement matches financing cash flow | Borrowing and repayment checked separately |
| 11 | Paid-in capital movement matches capital increases and reductions | Consistent with the charter and resolutions |
| 12 | Employee benefits payable movement matches accrual and payment | Agrees with the payroll table |
| 13 | Revenue matches output VAT | Back-calculated by tax rate |
| 14 | Cost of sales matches inventory decrease and purchases | Consistent with cost carry-over |
| 15 | Net operating cash flow matches the supplementary schedule total | Main statement and schedule agree |

## 2 Investigation order

1. First check whether account reclassification is complete.
2. Then check whether tax-inclusive and tax-exclusive bases are mixed.
3. Then check cut-off and period attribution.
4. Finally reconcile specific journal entries one by one.

## 3 Prohibited practices

- Never plug a difference to force the statements to balance.
- Never skip a failing item and issue the statements anyway.

## 4 How the script covers part of the table

`scripts/tie_out_check.py` automates three rules on six input fields: R1 assets = liabilities + equity (tolerance 0.01), R2 `closing_cash` = `cf_closing_cash`, R3 non-negative balances (assets, liabilities, equity, closing_cash, cf_closing_cash). The remaining items in the table are manual checks supported by references/04-common-differences-playbook.md.

## Worked Example

Sample input (`scripts/sample_input.json`): assets 1,286,400.00; liabilities 520,000.00; equity 766,400.00; net_profit 128,400.00; closing_cash 236,800.00; cf_closing_cash 236,800.00.

| Rule | Computation | Result |
|---|---|---|
| R1 | 520,000.00 + 766,400.00 = 1,286,400.00 vs assets 1,286,400.00 | PASS |
| R2 | 236,800.00 vs 236,800.00 | PASS |
| R3 | Negative fields: none | PASS |

Run `python scripts/tie_out_check.py scripts/sample_input.json` → field errors 0, failed rules 0, exit code 0. Manual checks that can be performed from these same inputs: check 3 opening retained earnings = 766,400 − 128,400 = 638,000 (derived); check 4 net profit ties to the starting point of the supplementary schedule.

If assets are changed to 1,290,000 (difference 3,600), R1 fails: statement "expected 1,286,400.00 vs 1,290,000.00" and the script exits 3. The difference must be traced to a source line — never plugged.

## Common Misjudgments

1. Treating only the script's three rules as the whole tie-out: it covers R1 to R3 only; the other checks must still be walked manually.
2. Plugging a difference to reach zero: the statements balance and the cause is hidden. Trace to the source line and record the correction.
3. Skipping a failed item and issuing the statements: the failure resurfaces in review or audit. List every failed item in the tie-out table.
4. Checking journal entries before reclassification: most differences are a misclassified line or a wrong tax basis. Work the four-step order first.
5. Mixing tax-inclusive and tax-exclusive bases in revenue, VAT and receivables checks: the difference equals the VAT amount. Unify the basis and reconcile by tax type.
6. Marking a sample run as a real engagement result: `scripts/sample_input.json` is a demonstration. Label sample data "example basis only".
7. Ignoring check 2 because the cash-flow statement is not built yet: closing cash still has to agree with the balance sheet or the gap has to be named as open.
8. Assuming tolerance 0.01 hides rounding issues: it only absorbs cent-level rounding. A difference of 1.00 or more is a real failure.
