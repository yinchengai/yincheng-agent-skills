# Close Calendar, Cutoffs and Sign-Off

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| close-checklist.md, input-contract.md, variance-locating-tree.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | Close tasks, input fields, variance isolation | Verified (package internal) | 2026-12-18 |
| Close calendar and review control practice | accounting operations | Finance closing references | not re-read this session | Cutoff schedule, preparer/reviewer sign-off, evidence retention | Name-level only | 2026-12-18 |
| Five-day calendar fixture | package example | 银橙AI | 2026-12-18 | T+1 to T+5 owners and dependencies | Illustrative fixture | 2026-12-18 |

## 1. Calendar structure

A close calendar is a backwards schedule from the reporting deadline. Every line names: task, owner, reviewer, due date and time (with time zone), input source, dependency and evidence file. Publish it before period end, not on T+1. A five-business-day close typically follows this pattern:

| Day | Core tasks | Evidence produced |
|---|---|---|
| T-1 | Confirm cutoff times with AP/AR, sales and inventory; freeze routine changes to master data | Cutoff memo sent to process owners |
| T+1 | Post accruals and recurring entries; import bank statements; confirm subledger totals | Accrual entry list, bank import log |
| T+2 | Reconcile bank, AR, AP and inventory; record FX revaluation; intercompany confirmations | Recon files with tick marks, FX calculation |
| T+3 | Run trial balance; investigate imbalances using the variance tree; post adjusting entries | Trial balance with variance notes and approvals |
| T+4 | First-draft P&L and balance sheet review; flux analysis over thresholds; tax and deferred items | Flux table, review notes, tax schedule |
| T+5 | Final sign-off by controller/CFO; lock the period; archive evidence | Signed close checklist and lock confirmation |

## 2. Cutoff and control rules

Inventory and revenue cutoff must be communicated in writing one day before period end. Goods received not invoiced are accrued; invoices received for future periods are deferred only if they meet the policy's recognition criteria. Backdated entries after the close deadline require documented approval from the controller and are listed separately in the post-close adjustment log. The preparer and reviewer must be different people; if the team is too small for full segregation, the reviewer performs a documented second-line review of every manual journal over the materiality threshold.

## 3. Sign-off and evidence

Each task ends in one of three states: complete, complete-with-note or blocked. A blocked task names the missing input, the owner who must supply it and the expected date; it cannot be quietly marked complete. The close package contains the trial balance, reconciliation files, journal log, flux analysis, unresolved items list and signed checklist. Retain the package per the entity's record-retention policy and restrict edit access to the locked period.

## Worked Example

A 12-person finance team closes a mid-sized operating subsidiary on a five-day calendar. On T+2, the bank reconciliation shows a 14,200.00 unexplained difference; the variance tree maps it to an unrecorded outgoing wire dated the last day of the month. The team posts the entry on T+3, attaches the bank statement and approval to the journal, and marks the reconciliation complete-with-note. The close package has 28 scheduled tasks; 26 complete, 2 complete-with-note, 0 blocked. A post-close adjustment of 3,400.00 is logged one week after lock and reported separately in the next month's dashboard.

## Common Misjudgments

1. Publishing the close calendar on T+1. Cutoff notices need to reach operations before period end; a calendar that appears after the close has already lost its main control.
2. Treating the trial balance as the only deliverable. Without reconciliation files, journal approvals and flux notes, nobody can show how the numbers were supported.
3. Allowing the preparer to review their own manual journal. Even a small team should add a documented supervisor review for material entries; self-review defeats the control.
4. Recording accruals without a supporting calculation or contract reference. The entry is reversed next month with no traceable basis and audit prep becomes a scavenger hunt.
5. Leaving reconciliation differences unexplained under a materiality threshold when they repeat every month. Recurring small differences often point to a mapping error that grows over time.
6. Keeping the calendar in a personal spreadsheet. The team needs one authoritative shared version with named owners and visible status.
7. Closing the period in the ERP before all subledgers are interfaced. A late subledger post can silently change a closed trial balance that already went to the parent company.
