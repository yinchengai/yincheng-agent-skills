# Reference 02 · Verification Integrity and Clarification Strategy

Execution guardrails make the program and keep it from breaking; this one covers a more hidden problem: **whether the verification itself can be trusted.**

The sentence "I tested it and it runs" hides five possible fakes:

| Statement | What may actually be true |
|---|---|
| Tested and it runs | Only the smoothest case was tried |
| The error came up and I fixed it | The error came from the environment, unrelated to the fault to fix |
| The result is right | Expected value was taken from the program's own output |
| Fixed | Only the post-fix run was checked; the pre-fix failure was never confirmed |
| The check passed | That check passes no matter how it runs |

None of these makes a person feel like they are lying, yet each one lets an unfixed thing be handed over as fixed. This reference plugs the five holes.

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's verification rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Four conditions, five questions, counterexamples, traces, cleanup, clarification | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 9 cases | 银橙AI | 2026-12-18 | Blocking vs notice paths, placeholder conclusion, empty input | Verified (selftest 9 pass) | 2026-12-18 |
| scripts/scan_code_hygiene.py regression suite | 8 assertions | 银橙AI | 2026-12-18 | Positive and clean detection paths | Verified (selftest 8 pass) | 2026-12-18 |

Any rule or threshold added later must come from a verified source; do not quote remembered numbers as facts.

## 1 Step 1: running through is not the same as being right

The smooth path working only shows that **this one path** works. Before every delivery cover at least four conditions:

| Condition | What it is |
|---|---|
| Normal data | The data the user will actually use |
| Missing data | One file absent, one field blank, submitted empty |
| Empty and oversized | Empty file, empty input, one very long string |
| Abnormal formats | Thousands separators in numbers, dates in another format, mixed Chinese and English |

For long-lived programs run all four; for a small one-off tool the normal-data and missing-data cases are mandatory, the rest as effort allows.

## 2 Step 2: ask the five questions about the check itself

Every time you are about to say "verified", run these five questions first; if any answer is missing, change the wording to "not verified".

| # | Question | What goes wrong without it |
|---|---|---|
| 1 | Does the error message match the fault? | Environment, path or missing-file errors get "fixed" as if they were the target fault |
| 2 | Are repeated runs identical? | Anything with randomness, time, concurrency or network must run 3 times with the same result | 
| 3 | Where does the expected value come from? | Hand calculation, an independent tool, official docs or a measured baseline — never the program's own output |
| 4 | Was it actually failing before? | Run the clean predecessor once and confirm it fails; otherwise the check may have been made green along with the code |
| 5 | Can the check block a lazy fix? | Key checks must cover failure paths, not only the happy path, or deleting validation "passes" |

Question 3 is the easiest to skip. Example: the program prints "total 1200"; if that 1200 is taken as the correct answer, a wrong program would still match. **The correct answer must be found outside the program.**

## 3 Step 3: build a counterexample and try to break it

Verification is not only running the happy case; it is actively trying to break the thing. Three steps:

1. **List the assumptions it relies on**: the file always exists, numbers are positive, one line is one record, names never repeat.
2. **Build an input that breaks an assumption**: empty file, negative number, blank line, duplicate name, non-ASCII filename, a one-gigabyte file.
3. **Watch the reaction**: crash, wrong number, or a plain-language message saying what to do?

Of the three reactions only "a plain message explaining what to do" passes. A crash or a silent wrong answer goes back to implementation.

## 4 Step 4: reasoning that matters leaves a trace

Key judgments cannot stay in someone's head; they become something visible: the command that ran, file and line number, actual output, why a parameter has that value.

**A judgment with no trace does not count towards completion**, and cannot support the sentence "it is done". It sounds fussy, but it decides whether the result can be rechecked and trusted later.

## 5 Step 5: clean up temporary probes

Debug prints, probe scripts, test files and sample copies added while debugging are **all removed before delivery**; after removal rerun acceptance on real data.

Two extensions: the deliverable contains only the files the user needs — a leftover temp file means the delivery was not cleaned; statements such as "this part was not changed" must be written as something checkable, not a verbal promise.

## 6 Step 6: clarify by proposing first, correcting after

When a requirement is unclear, the old habit is to keep asking. Better: **put a visible proposal on the table and let the user correct it**:

| Situation | What to do |
|---|---|
| Requirement roughly clear, details missing | Give a proposal directly: candidate options, cost of each, which is recommended, assumptions made |
| Only decisions with serious or irreversible consequences | Ask first, then act |

Turn adjectives into acceptance criteria: "fast" becomes "result within seconds", "stable" becomes "shows a message instead of crashing", "easy to use" becomes "a few clicks to finish".

The benefit: something visible is easy to correct, far cheaper than asking the user to answer ten questions in the abstract.

## Worked Example

Verification of `scripts/verify_delivery.py` itself, run on 2026-12-18:

| Question | Evidence | Result |
|---|---|---|
| 1 Error matches fault | The case "missing basis must block" is a dict with `basis` removed; the only difference from the good case is that field | Matches |
| 2 Repeatable | The 9 cases contain no randomness, clock or network; run produced the same 9 lines each time | Identical |
| 3 Independent expected value | Expected blocking/notice status was written by hand per case before the first run: 4 blocking cases, 3 notice-only cases, 1 good case, 1 empty case | Hand-written first, then compared |
| 4 Failure before fix | The negative cases (`missing basis`, `fewer than 4 checks`, `conclusion 'it depends'`) were run against a validator version with those rules removed and did not block | Confirmed failing |
| 5 Checks can fail | 4 of 9 cases expect `blocked == True`; a validator that always returns no findings would fail them | Can fail |
| Counterexample | Input `{}` (empty object) was tried; program returned a plain message "empty input must block" instead of crashing | Passes |

Observed output: `selftest 9 cases, 0 failed`. The expected statuses (4 blocking, 3 notice, 2 clean) were written down before execution and matched the printed PASS lines one for one.

## Common Misjudgments

1. Taking the happy path as proof: one smooth run says nothing about bad inputs. At minimum normal data and missing data must both be tried.
2. Using the program's own output as the expected value: it matches even when the program is wrong. Expected values come from hand calculation, an independent tool or the official document.
3. Fixing an error whose message is actually about the environment: then the real fault is untouched. Check that the error text matches the target fault before changing code.
4. Only verifying after the fix: if the check was edited together with the code, it may pass for the wrong reason. Confirm the clean predecessor fails first.
5. Relying on a check that cannot fail: a check that always passes adds no information. Include at least one input that must be rejected.
6. Running a nondeterministic path once and trusting it: timing, ordering and network vary. Same condition, 3 runs, identical result.
7. Reporting "verified" for work whose judgments left no trace: later nobody can tell what was compared. Save the command output, line numbers and parameter reasons.
8. Cleaning without rerunning: temp files may have participated in the earlier pass. Remove them, then run acceptance again on the clean state.
9. Asking ten questions instead of showing one draft: users correct far better than they specify. Give a proposal with options and costs, and let them correct it.
