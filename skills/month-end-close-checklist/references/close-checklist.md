# Month-End Close Checklist

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Close checklist rulebook | v1.0.1 | 银橙AI | 2026-12-18 | 40-item checklist, cut-off, accruals, reconciliation, trial balance | Verified (package internal) | 2026-12-18 |
| input-contract.md, variance-locating-tree.md, 04-close-calendar-and-signoff.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Input fields, variance tree, calendar and sign-off | Verified (package internal) | 2026-12-18 |
| Close fixture | package example | 银橙AI | 2026-12-18 | 40 items with statuses and one imbalance | Illustrative fixture | 2026-12-18 |

## 1. Four blocks of work

The checklist is organized into four blocks, each with an owner and evidence: **cut-off and completeness** (goods received not invoiced, invoices not yet received, unearned revenue, payroll accruals, cut-off for sales and inventory); **accruals and adjustments** (recurring entries, prepaids, depreciation, FX revaluation, tax accruals, provisions); **reconciliations** (bank, AR, AP, inventory, fixed assets, intercompany, subledger-to-GL); **trial balance and reporting** (post adjusting entries, tie-out, flux analysis, report lock). Each item has a status `done`, `done-with-note`, `not applicable` (with reason) or `blocked` (with owner and due date).

## 2. Cut-off rules

Communicate cut-off dates in writing before period end. Goods received before period end with no invoice are accrued using the purchase order or receiving report. Sales are recorded when control transfers; cash received in advance is a liability, not revenue. Backdated entries after close require documented controller approval and are listed in the post-close adjustment log. A checklist marked complete while a material item sits in `blocked` is invalid.

## 3. Reconciliation and review

Each reconciliation must show opening balance, activity, closing balance, book balance, difference and explanation. Differences under a materiality threshold cannot be ignored if they recur monthly; recurring small differences often indicate a mapping error. Manual journals require a preparer and a separate reviewer; attach the calculation or contract. Flux analysis compares current month to prior month and budget; investigate variances over the threshold with a written reason.

## Worked Example

40-item checklist: 34 done, 4 done-with-note, 1 not applicable (no inventory), 1 blocked (payroll accrual missing overtime report, owner payroll lead, due T+2). Bank reconciliation shows a 14,200.00 unexplained difference traced by the variance tree to an unrecorded outgoing wire dated month-end; entry posted on T+3 with bank statement and approval attached. Trial balance post adjustments ties on three checks; flux review flags travel expense +38% vs budget, explained by a one-time conference. Close package has 39 of 40 items resolved by T+4; remaining blocked item cleared T+2, final sign-off on T+5.

## Common Misjudgments

1. Using a checklist as a tick-box without evidence. A "done" item without reconciliation file, calculation or approval cannot be reviewed or audited.
2. Leaving blocked items hidden until the end. Any blocked item with material effect blocks close sign-off; name the owner and date immediately.
3. Treating every threshold difference as immaterial. Small recurring differences may indicate systematic mapping errors that grow over time.
4. Letting the preparer review their own material journal. Segregation of duties is the control; small teams use a documented second-line review.
5. Recording accruals without supporting documents. Reversals become untraceable; attach calculation, contract or receiving record.
6. Closing the ERP period before subledgers finish interfacing. Late postings change a previously reported trial balance; lock only after interfaces complete.
7. Skipping flux analysis because the trial balance ties. It ties mathematically but may hide misclassification or missing accruals; review P&L fluctuations over threshold.
