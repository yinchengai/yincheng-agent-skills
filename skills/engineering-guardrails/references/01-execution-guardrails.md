# Reference 01 · Execution Guardrails and Wrap-Up

The previous guardrails produce the work; this one stops it from being quietly broken before delivery: testing one file and calling it fine, not knowing what else the edit broke, losing track in the middle of a multi-place change, overwriting the user's only copy with no way back, or shipping code nobody can follow.

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's execution rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Change classification, baseline, checkpoints, rollback, bloat, memory, two definitions of done | Verified (package internal) | 2026-12-18 |
| scripts/verify_delivery.py regression suite | 9 cases | 银橙AI | 2026-12-18 | Input contract, blocking vs notice, placeholder conclusion | Verified (selftest 9 pass) | 2026-12-18 |
| scripts/scan_code_hygiene.py regression suite | 8 assertions | 银橙AI | 2026-12-18 | Marker, secret, absolute path, oversized file, clean case | Verified (selftest 8 pass) | 2026-12-18 |

Any threshold or category added later must come from a verified source; do not write remembered numbers into a delivery.

## 1 What this covers

Classify the job first, then decide which guardrails apply:

| What this job is | Typical case | Which guardrails |
|---|---|---|
| One point | Change one number, one sentence, one filename | Record it |
| Several places at once | Process several files in one run, or generate several programs | Previous row plus item-by-item check, baseline, batching, bounded retries, no bloat code |
| Would overwrite what the user already has | Replace their existing file, modify something they are actively using | All of the above plus: state first how to restore the original |

## 2 Step 1: same-kind items are checked one by one

This is the easiest mistake to make and the hardest to notice. The test is one sentence: **however many items of this kind exist, look at each one.**

| Kind | What to check one by one |
|---|---|
| Multiple input files | Run each file once with real data |
| Multiple branches | Walk every branch, not only the happiest one |
| The same wording in several places | Fix every occurrence, then search the whole text again for leftovers |
| A column of data | Every row may be wrong; do not spot-check only the first rows |

A real example: a checking tool originally inspected only the first item, and problems buried in the other two stayed hidden for a long time; once changed to check item by item, the first run reported them. **One place working does not mean every place works.**

## 3 Step 2: keep a baseline before touching anything

1. Run once on sample data before the change and keep the output.
2. Run again after the change and compare on the **same** sample data.
3. State the result as "more of this, less of that" — never as "looks fine".

Starting without a baseline gives up the judgment. When overwriting the user's existing file, copy it first; after the change is confirmed, decide whether to keep the copy.

## 4 Step 3: in multi-place work, pause and report every few items

Do not work silently to the end. After every 5 items, stop and write down four things:

| What to write | Content |
|---|---|
| Done | What is finished and what proves it |
| Tried | Which cases were run and what the results were |
| Remaining | What is left |
| Blocked | Where it fails and what the user needs to do |

Three supplements: if one item is much larger than its peers (more than three times), handle it separately instead of dragging the whole batch; if one item fails, restore it to its original state first, finish the rest, and report together at the end — one failure does not stop everything; report **results**, not process.

## 5 Step 4: cap the number of attempts

| Item | Default |
|---|---|
| Rounds per job | Hand over a usable result within 3 rounds |
| Rounds per single problem | At most 6 rounds, then stop |
| At the cap | State where things stand, what was tried, and two options with their costs; let the user choose |

"One more try should do it" is not allowed. Reaching the cap is not failure; it is the point to hand the decision back.

## 6 Step 5: say how to restore the original first

Before acting, answer three questions: can this step be undone? What does undoing take? How long does it take? **If any answer is missing, do not act yet, or copy a backup first.**

| Situation | Before acting |
|---|---|
| Overwrite the user's existing file | Copy a backup, act, confirm, then decide whether to keep the backup |
| Delete something | List what will be deleted for the user to see; act only after approval |
| Modify something in active use | Record the original state and write down how to change it back |
| Install something | State what will be installed, how success will be confirmed, and any alternative that needs no install |

Delivery includes one line: "to return to the previous state, do this". If that line cannot be written, the step should not have been taken.

## 7 Step 6: do not leave unreadable piles of code

| Bloat pattern | What it looks like | What to do |
|---|---|---|
| Overthinking | User wanted a small tool; they got a whole system | If ten lines suffice, do not split it into five files |
| Shell code | Functions, parameters and settings kept "just in case" | Delete everything unused |
| Echo comments | Comments restate the code or say "optimized here" | Comments say what the line does or why |
| Swallowing errors | One broad check catches everything and reports nothing | Each specific error gets a specific message |
| Fake checks | A check that always passes, to fill the count | A check must be able to fail or it is not a check |

When deciding whether to keep a piece: **if deleted, what concrete thing would the user lose?** No answer means delete.

## 8 Step 7: remembered items go in a fixed place

- **Where**: what is on the user's machine, where they keep files, conventions already agreed — all in one fixed place, not scattered across conversations.
- **When to write**: after each job completes, not later in batches.
- **When to read**: before the first action of a new conversation; always when the user says "continue" or "pick up where we left off"; skip for trivia such as what a word means.
- Record only three kinds: agreed conventions, mistakes hit with their causes, and judgments reusable next time. Temporary paths and one-off errors are not recorded.

## 9 Step 8: align the two definitions of "done"

| Definition | What it means |
|---|---|
| Technical | Sample data ran, missing data did not crash it, edge cases did not crash it |
| The user's | The user looked at the result and said "this is what I wanted" |

When they disagree, the user's definition wins, and the technical status is reported honestly — for example "the function is in place, but two cases were not tested". Never substitute your own definition for the user's "no problem".

## Worked Example

Job: rename a key across 12 configuration files and regenerate 3 reports.

| Point | Action | Recorded |
|---|---|---|
| Classify | Several files at once, no overwrite of live files | Batch; baseline + checkpoints + rollback note required |
| Baseline | Run generator on sample configs before editing | 10 files valid, 2 errors — output kept as `baseline.log` |
| Batch | 5 files changed, pause | Done: 5/12; tried: 5 files against the schema; remaining: 7; blocked: none |
| Batch | Next 5 files changed, pause | Done: 10/12; same; remaining: 2; blocked: none |
| Batch | Last 2 files changed | Done: 12/12 |
| Verify | Same sample configs, same generator | 12 valid, 0 errors — "more: 2 valid files; less: 2 errors" |
| Clean | Temp comparison scripts removed, rerun acceptance | Acceptance passes on clean state |
| Rollback note | Files copied to `backup/` before edit | To return: copy the 12 files back from `backup/`; about 1 minute |

## Common Misjudgments

1. Testing only the first file and reporting the batch as working: the first file is usually the easiest, and the odd ones hide later. Check each item, and count how many exist.
2. Skipping the baseline on "small" edits: without a before-run there is nothing to compare against, and "looks fine" is not a result. Run once before and once after on the same data.
3. Reporting at the very end only: by then a failure has already fanned out. Pause every 5 items or at each stage change and write the four fields.
4. Retrying "one more time" past the cap: the same failed idea rarely succeeds on round seven. Stop at six, give the current state and two options with costs.
5. Overwriting the user's file directly: the original state is gone before anyone notices. Copy a backup and write the rollback line before acting.
6. Keeping dead parameters and echo comments "for later": they make every later reader guess which parts matter. Ask what concretely breaks if deleted; none means delete.
7. Treating the technical "done" as the user's "done": a passing self-test is not acceptance. State both separately and let the user's view decide the open items.
8. Leaving temporary comparison files in the deliverable: results obtained with leftovers nearby do not count. Clean, then rerun acceptance on the original state.
