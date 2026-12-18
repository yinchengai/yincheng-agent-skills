# Input Data Contract

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's input contract | v1.0.1 | 银橙AI | 2026-12-18 | Field list, validation rules R1 to R3, minimal runnable example | Verified (package internal) | 2026-12-18 |
| scripts/tie_out_check.py | sample run 2026-12-18 | 银橙AI | 2026-12-18 | Field check and R1 to R3 on scripts/sample_input.json | Verified (field errors 0, failed rules 0, exit 0) | 2026-12-18 |
| scripts/verify_delivery.py | selftest 9 cases | 银橙AI | 2026-12-18 | Delivery JSON contract | Verified (selftest 9 pass) | 2026-12-18 |

## 1 Field table

This skill accepts a JSON file with the fields below. Missing fields are filled by assumption and labelled, and never block the run.

| Field | Type | Required | Meaning |
|---|---|---|---|
| `assets` | number | yes | Total assets |
| `liabilities` | number | yes | Total liabilities |
| `equity` | number | yes | Total owners' equity |
| `net_profit` | number | yes | Net profit |
| `closing_cash` | number | yes | Balance-sheet closing cash |
| `cf_closing_cash` | number | yes | Cash-flow closing cash and equivalents |

## 2 Validation rules

| ID | Rule | How it is judged |
|---|---|---|
| R1 | Assets equal liabilities plus owners' equity | See `scripts/tie_out_check.py` (tolerance 0.01) |
| R2 | Balance-sheet closing cash equals cash-flow closing cash | See `scripts/tie_out_check.py` (tolerance 0.01) |
| R3 | No negative amounts in the report items (except items allowed to be negative) | See `scripts/tie_out_check.py` (assets, liabilities, equity, closing_cash, cf_closing_cash) |

## 3 Minimal runnable example

```json
{
  "assets": 1286400.0,
  "liabilities": 520000.0,
  "equity": 766400.0,
  "net_profit": 128400.0,
  "closing_cash": 236800.0,
  "cf_closing_cash": 236800.0
}
```

> Sample data is for demonstrating the basis only and must not be used as a real conclusion for a user.

## Worked Example

Run: `python scripts/tie_out_check.py scripts/sample_input.json` → field check "fields complete"; R1 PASS (520,000 + 766,400 = 1,286,400); R2 PASS (236,800 = 236,800); R3 PASS (no negative fields); conclusion "field errors 0, failed rules 0"; exit code 0.

Negative case: change `assets` to 1,290,000 while keeping the rest. Field check still passes (all fields numeric), R1 FAIL (520,000 + 766,400 = 1,286,400 vs 1,290,000, difference 3,600), conclusion "field errors 0, failed rules 1", exit code 3. Second negative case: set `equity` to −1,000 → R3 FAIL and exit code 3. Third: remove `cf_closing_cash` → field error and exit code 3.

## Common Misjudgments

1. Treating missing fields as zero: the rules then pass or fail silently on wrong data. The script reports field errors; fill the field or label it as an assumption.
2. Passing a JSON array instead of an object: the field check fails. The contract is one flat JSON object.
3. Editing the sample file and quoting its output as the user's numbers: sample data is demonstration only. Keep the "example basis only" label on any sample run.
4. Assuming the tolerance is 0.51: R1/R2 use 0.01. A 1.00 difference is a real failure; do not round it away.
5. Reading exit code 3 as a file error: exit 3 means field errors or failed rules; exit 2 means bad usage or unreadable file. Handle them differently.
6. Using the six-field script as the whole tie-out: it checks R1 to R3; the remaining checks in the 15-check table stay manual.
7. Filling `cf_closing_cash` with the balance-sheet number to make R2 pass: that is a plug inside the input. Build cash flow properly and explain the difference.
8. Quoting the run without a timestamp: results are only comparable within one period and one dataset. Record the period and date with the output.
