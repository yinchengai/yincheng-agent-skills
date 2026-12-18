# Close Input Contract

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Input contract rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Field list, validation rules, minimal runnable example | Verified (package internal) | 2026-12-18 |
| close-checklist.md, variance-locating-tree.md, 04-close-calendar-and-signoff.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Checklist, variance diagnosis, close calendar | Verified (package internal) | 2026-12-18 |
| Sample input | package example | 银橙AI | 2026-12-18 | Trial balance and checklist fields | Illustrative fixture | 2026-12-18 |

## 1. Required fields

| Field | Type | Meaning | Missing rule |
|---|---|---|---|
| project | text | Entity or period name | generic label |
| basis | text | Trial balance source, period, currency | blocks computation |
| checks | array | At least 4 close checks performed | blocks computation |
| evidence | array | Supporting records or notes | blocks |
| conclusion | text | Close status or variance conclusion | blocks |
| trial_balance | object | debit_total, credit_total, difference (numbers) | blocks |
| checklist | array | Items with id, area, status, owner | blocks |
| trial_balance_checks | array | At least 4 numeric checks | blocks |
| assumptions | array | Explicit assumptions | notice only |
| deliverables | array | Outputs produced | notice only |

Each checklist item uses status `done`, `done-with-note`, `not-applicable` or `blocked`; `blocked` requires an owner and due date. Trial balance checks might include assets, liabilities, equity, revenue and expense subtotals; at minimum debit and credit totals must agree after adjustments.

## 2. Validation rules

Numbers are in one currency and one unit; state them in `basis`. `debit_total` must equal `credit_total` within a cent for a balanced trial balance; if not, `difference` must equal debit minus credit and the variance tree is invoked. Missing fields are reported as not filled, never defaulted to zero silently. A checklist with open `blocked` items cannot have a `clean` conclusion; the output says blocked with the list. The script checks structure and arithmetic consistency, not accounting correctness.

## 3. Minimal runnable example

```json
{
  "project": "FY2026 December close",
  "basis": "Trial balance export 2026-12-31, USD, unaudited",
  "checks": ["Bank reconciliation reviewed", "AR subledger agrees to GL", "Accruals supported", "Trial balance ties"],
  "evidence": ["Bank reconciliation file FIN-REC-12", "AR aging report 2026-12-31"],
  "conclusion": "Close ready after posting one accrual; one blocked payroll item cleared",
  "trial_balance": {"debit_total": 1286400.00, "credit_total": 1286400.00, "difference": 0.0},
  "checklist": [{"id": "C01", "area": "cash", "status": "done", "owner": "staff accountant"}],
  "trial_balance_checks": ["Assets 1286400 = liabilities 520000 + equity 766400", "Debit total equals credit total", "No negative cash balance", "Retained earnings roll-forward checked"],
  "assumptions": ["All amounts in USD"],
  "deliverables": ["Close checklist", "Trial balance tie-out"]
}
```

## Worked Example

An export with debit 1,286,400.00 and credit 1,272,200.00 yields difference 14,200.00, exactly the unrecorded wire found in the bank reconciliation. The validator flags the imbalance and passes the difference to the variance tree. After posting the wire, debit and credit both read 1,286,400.00 and difference 0.00. A checklist with one `blocked` payroll item cannot return `clean`; the report lists the item, owner and due date.

## Common Misjudgments

1. Omitting the currency/unit in basis. A trial balance without units can be read as thousands vs units and produce a 1,000x error.
2. Forcing debit and credit equal by plugging a difference into suspense. The validator should show the imbalance; plugging hides an unrecorded transaction.
3. Marking all checklist items done while one is pending. Statuses must reflect reality; blocked items are listed with owner and date.
4. Using a different period for the trial balance and the checklist. December close with a November export invalidates the ties; record dates.
5. Treating the JSON validator as an audit opinion. It checks fields and arithmetic, not whether the accounting treatment is correct.
6. Leaving optional assumptions empty when using estimates. Unlabeled estimates look like facts; list assumptions explicitly.
7. Deleting failed items instead of recording disposition. Every item should end in a status; removal erases the audit trail.
