# Cash Flow Statement Preparation Rules

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's cash-flow rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Three activity classes, supplementary schedule, common mistakes | Verified (package internal) | 2026-12-18 |
| references/tie-out-rules.md | v1.0.1 | 银橙AI | 2026-12-18 | Checks 2, 4, 15 covering cash agreement and main-schedule consistency | Verified (package internal) | 2026-12-18 |
| scripts/tie_out_check.py | sample run 2026-12-18 | 银橙AI | 2026-12-18 | R2 closing cash agreement on sample input | Verified (exit code 0) | 2026-12-18 |

## 1 Three activity classes

| Class | Typical items |
|---|---|
| Operating activities | Sales receipts, purchase payments, payroll, taxes |
| Investing activities | Purchase and disposal of long-term assets, investment recoveries |
| Financing activities | Borrowing and repayment, capital injection, dividends, interest |

## 2 Supplementary schedule: net profit to operating cash flow

| Adjustment item | Note |
|---|---|
| Net profit | Starting point |
| Add: asset impairment provisions | Expense with no cash outflow |
| Add: depreciation and amortisation | Same as above |
| Add: finance costs | Interest expense sits in financing activities |
| Add: investment losses | Remove investing-activity gains and losses |
| Add: decrease in deferred tax assets | Take sign by direction of movement |
| Add: decrease in inventories | Take sign by direction of movement |
| Add: decrease in operating receivables | Same as above |
| Add: increase in operating payables | Same as above |

## 3 Common mistakes

1. Bank acceptance-bill margin deposits are not cash and cash equivalents.
2. Time deposits over three months require judgement on whether they are equivalents.
3. Interest income and expense are classified by activity class separately.
4. The supplementary schedule total must equal operating cash flow in the main statement.

## Worked Example

Given: net profit 128,400.00; depreciation 18,600.00; increase in operating payables 9,200.00; decrease in inventories 4,100.00; increase in operating receivables 12,500.00.

| Item | Amount |
|---|---|
| Net profit | 128,400.00 |
| Add: depreciation | 18,600.00 |
| Add: decrease in inventories | 4,100.00 |
| Less: increase in operating receivables (shown as add: decrease of −12,500.00) | −12,500.00 |
| Add: increase in operating payables | 9,200.00 |
| Supplementary schedule total (operating cash flow) | 147,800.00 |

Check: 128,400 + 18,600 + 4,100 − 12,500 + 9,200 = 147,800. The main statement's net operating cash flow must show the same 147,800 (check 15). Closing cash must equal the balance-sheet cash (check 2); in the sample input both are 236,800.00. Never adjust closing cash directly to force check 2 — find the missing or misclassified cash item.

## Common Misjudgments

1. Plugging closing cash to make check 2 pass: the error is hidden inside the cash line. Rebuild from the activity classes and fix the classification.
2. Leaving interest expense in operating activities while also counting it in financing: the schedule does not add up. Classify interest by activity class once, consistently.
3. Treating a three-month-plus time deposit as cash equivalents without judgement: check 2 can fail by that amount. Evaluate the equivalent criteria and document the conclusion.
4. Forgetting acceptance-bill margin deposits in cash: restricted deposits inflate closing cash. Exclude them and note the restriction.
5. Dropping a supplementary adjustment item: check 15 fails by exactly the item amount. Re-add item by item and retest.
6. Taking signs by gut feel for working-capital movements: an increase in receivables is a negative adjustment. Take the sign from the direction of movement.
7. Reporting the schedule total without tying it to the main statement: the two statements disagree. Always run check 15 and show both figures.
