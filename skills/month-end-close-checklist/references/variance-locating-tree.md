# Variance Locating Tree

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| Variance tree rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Difference signature, layered elimination, disposition | Verified (package internal) | 2026-12-18 |
| close-checklist.md, input-contract.md, 04-close-calendar-and-signoff.md in this skill | v1.1 | 银橙AI | 2026-12-18 | Checklist, input contract, close calendar | Verified (package internal) | 2026-12-18 |
| Variance fixture | package example | 银橙AI | 2026-12-18 | 14,200.00 unexplained bank difference | Illustrative fixture | 2026-12-18 |

## 1. Confirm the difference signature

Before looking for causes, record debit total, credit total and difference as debit minus credit. Then classify the number: exact multiple of a known amount (for example 14,200 equals one wire), a round percentage of a subledger, a difference that appears only after an adjustment, or a small cent residual. Check whether the imbalance is in the trial balance or in a subledger-to-GL reconciliation; they use different trees. Write the signature next to the difference.

## 2. Layered elimination order

1. **Completeness**: was every subledger imported/interface posted? Compare record counts and control totals.
2. **Cut-off**: transactions near period end (last day wires, invoices, receiving reports).
3. **One-sided entries**: an entry posted to only one side or to the wrong account (suspense, cleaning account).
4. **Duplicates and omissions**: same invoice imported twice, recurring entry skipped.
5. **Mapping/sign**: wrong sign for a contra account, debit/credit swap, FX conversion on one line only.
6. **Rounding**: cent residuals across many lines; check the largest residual first.

At each layer, compare totals before drilling into individual transactions; keep a written note of what was ruled out and why. Stop when the difference is fully explained or the next step requires source documents from outside finance.

## 3. Disposition rules

When the cause is found, post the correcting entry with a reference to the evidence (bank statement, receiving report, contract), state whether it affects the close or next period, and re-run the tie-out. Do not plug to suspense. If the cause cannot be determined within the close window, record the unexplained amount, owner, next steps and materiality assessment; sign-off is blocked if material.

## Worked Example

Trial balance difference: debit 1,300,600.00 vs credit 1,286,400.00, debit exceeds credit by 14,200.00. Signature: exact amount matching an outgoing wire on the last day of the month. Completeness: subledgers all imported (AP control total matches). Cut-off: bank reconciliation shows a 14,200.00 outgoing wire dated the last day, not in AP/GL; the entry was recorded in the bank feed but not in the cash disbursement journal. Disposition: post debit expense/asset and credit cash 14,200.00 with bank statement reference. Re-run: debit 1,300,600, credit 1,300,600, difference 0. Root cause: month-end wire posted after the initial journal cut. Prevention: cut-off checklist item for last-day wires added.

## Common Misjudgments

1. Starting with transaction-level search instead of the difference signature. A 14,200 difference is quickly matched to an exact wire; scanning 2,000 transactions wastes hours.
2. Assuming the trial balance is wrong when the subledger is. Compare control totals first; the imbalance can live in an interface.
3. Posting a plug to a suspense account. It makes the trial balance tie while hiding the cause; only documented corrections with evidence are allowed.
4. Checking cut-off before completeness. A missing subledger import can dominate the difference; rule out completeness first.
5. Reversing an FX or sign error without checking all affected lines. A one-sided FX adjustment can create a second difference; verify both sides and report impact.
6. Treating a cent residual as below materiality without explanation. Many cent residuals can reveal a rounding rule error; find the systematic cause.
7. Closing without rerunning the tie-out after the correcting entry. Every correction must be followed by a fresh debit/credit check and sign-off.
