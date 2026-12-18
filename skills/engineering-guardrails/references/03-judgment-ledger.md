# Reference 03 · Judgment Ledger (Error Book and Success Book)

An ordinary retrospective records "this time I hit a pit". Looking back later you see only the result, not how the thinking went wrong, so the same pit returns under new wording — because **what gets compared is the surface wording, and the wording is different every time**.

This reference changes the unit of record from "pit" to "judgment": not only where it went wrong, but **what was wrongly trusted, what was ignored, and why it was not thought of**. Next time the lookup compares the shape of the misjudgment, not the words.

It also adds an easy-to-miss column: recording only failures makes people more and more conservative, so good practice is recorded too — **something done right that was not obvious goes in the success book as well**, with the condition under which it stops working.

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's ledger rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Two error types, entry template, eight-step loop, outcome gate, cross-references | Verified (package internal) | 2026-12-18 |
| Initial registered entries in this file | ERR-001 to ERR-003, SUC-001 | 银橙AI | 2026-12-18 | Real misses and one reusable method from earlier deliveries | Verified (package internal) | 2026-12-18 |

Any entry added later must pass the outcome gate in section 5 and be numbered from the current maximum; never number from memory.

## 1 Step 1: record the two error types separately

| Type | When it applies | What to write |
|---|---|---|
| Factual | Something in the world behaves differently from what was believed | Cause and correct practice |
| Judgment error | The evidence was misread, or a counterexample was ignored | Cause, correct practice, plus three columns |

The three columns: **what was misread** (which signal was trusted, which counterexample ignored), **the correct standard** (falsifiable), **why it was not thought of** (the gap in reasoning).

Never downgrade a judgment error to a factual one to skip the three columns — those columns are what prevents the same-shaped misjudgment from recurring.

## 2 Step 2: entry template

| Field | Content |
|---|---|
| ID | ERR plus number in the error book, SUC plus number in the success book; scan existing entries first and take the maximum plus one, never number from memory |
| Title | One sentence: scenario + cause + consequence |
| Type | Factual or judgment error |
| When it is hit | Which kind of work triggers it |
| Cause | The real cause, not the surface symptom |
| What was misread | Required for judgment errors |
| Correct standard | Required for judgment errors; must be falsifiable |
| Why not thought of | Required for judgment errors |
| Wrong practice vs right practice | Each stated separately; count how many times it has happened |
| How to avoid next time | A concrete action |
| Still valid? | Valid, pending review or expired, with the last review date |

The success book has one field the error book does not: **when it stops being valid** (what change makes the entry no longer apply).

## 3 Step 3: the eight-step loop

| # | Stage | What to do | Consequence if skipped |
|---|---|---|---|
| 1 | Look up before acting | Check the ledger before starting the kind of work it covers | The same pit, reworded, is stepped in again |
| 2 | Targeted lookup | Search by keyword and read only matching entries, not the whole book | Noise, or a missed entry leads to "this pit does not exist" |
| 3 | Record a new pit on the spot | Write the entry as soon as it clears the gate, not at the end of the chat | The struggle is lost and repeated next time |
| 4 | No colliding IDs | Scan existing entries, take max plus one, verify after writing | Duplicate IDs; looking up hits someone else's entry |
| 5 | Index is the entry point | Keep entries and index consistent; find by index | An entry that cannot be found is as good as unwritten |
| 6 | Review when read | On reading an entry confirm the correct practice still holds | Entries silently expire; the most-used wrong content is noticed last |
| 7 | Archive review | Only at batch close or when an entry gets too long; do not move common entries because of count | The book bloats, or common entries are misplaced |
| 8 | Disposal exit | Every candidate entry gets a conclusion and is revocable | The same candidates reappear every round as noise |

## 4 Step 4: outcome gate (one-vote veto)

If the thing was not done, not solved, failed verification, sent back for a major redo, or went through repeated attempts without closing the loop, **it is never recorded**. Reason: **the struggle is not experience; "it took a long time" is not a reason to record.**

After passing the outcome gate, one of these must also hold: the investigation took long; there were many back-and-forth rounds; or **it caused a rework-causing error** (regardless of time spent).

Recording also requires four conditions at once: clear reuse value; makes the next lookup or decision faster; contains non-obvious information; can be abstracted into a method or standard usable in another project. **Abstraction does not mean deleting detail** — concrete content stays as evidence; only the scope of the conclusion is generalized.

## 5 Step 5: review when read

Each time an entry is read, confirm its "correct practice" still holds: system version, software version or the user's environment may have changed and the entry may have expired. If expired or wrong, fix it on the spot; if still valid, refresh the review date; if it was actually hit again, increment the hit count. Do not audit all entries every time, and do not edit automatically.

When two conclusions conflict, **do not choose one bluntly**: first check whether their conditions differ (version, system, premise, trigger). If they do, write each scope and cross-reference them; only when one is proven wrong with no applicable scenario may it be changed or merged.

## 6 Step 6: every reminder needs an exit

**Any new check or reminder that "lists candidates" must come with its own exit**: it can be dismissed, it can be revoked, and how many times it was dismissed must be visible. A dismissed item gets a reason appended; deleting that paragraph restores the candidate.

Reason: a reminder with no exit re-lists the same candidates every round; after a few rounds nobody reads it. **A reminder without an exit is unfinished work.**

## 7 Step 7: the two books reference each other

When writing an error-book entry, if its "correct practice" already satisfies success-book admission (verified, non-obvious, reusable — all three), add a success-book entry and cross-reference the IDs. Only when the practice depends on this specific situation and fails elsewhere may it be omitted, and then the error entry states "right answer not recorded separately".

## 8 Registered entries

These come from real past deliveries and form the initial book.

### ERR-001 · "No response" treated as a crash

- Type: judgment error
- When hit: when the user reports "it did nothing" or "clicked and nothing happened"
- Cause: the program may have finished normally with no output, output was scrolled away, or it never started
- What was misread: treating "no visible result" as "the program errored" and going straight to code bugs
- Correct standard: first confirm whether it started, what the exit code was and where output went; only then talk about fixes
- Why not thought of: habit starts from an error message, and here there was none
- Wrong practice: guessing at code while "no response" was only a symptom
- Right practice: ask the user to paste everything on screen after running it, every line; then decide: not started, no output, or invisible output
- How to avoid next time: every delivery states "after running, you should see exactly these lines" so the user can compare
- Still valid: yes

### ERR-002 · Tested only on self-made sample data before delivering

- Type: judgment error
- When hit: when the program runs smoothly on samples made by the author
- Cause: the sample was shaped to fit what the program handles, naturally bypassing problems in real data
- What was misread: taking "sample passed" as "their data will pass"
- Correct standard: must run one piece of the user's real data; if unavailable, say the item is unverified
- Why not thought of: the sample avoided trouble unconsciously, so everything looked normal
- Wrong practice: delivering with "tested and passed"
- Right practice: either obtain a piece of real data, or write in the delivery "tested only on sample data; check one real input first"
- How to avoid next time: delivery notes state which data was used for testing
- Still valid: yes

### ERR-003 · Hidden failures on Windows with non-ASCII content and line endings

- Type: factual
- When hit: reading and writing files in a Chinese-locale Windows environment
- Cause: default encoding and line endings differ across systems; non-ASCII paths and content can be silently corrupted
- Correct practice: specify encoding explicitly on file I/O; normalize line endings for cross-system deliverables; run a minimal test first when paths contain non-ASCII characters
- How to avoid next time: run once with a non-ASCII sample and read it back to confirm the content is unchanged
- Still valid: yes

### SUC-001 · Probe the environment first, then choose what to use

- Type: method
- Scenario: when deciding which language or runtime to implement in
- Practice: probe first, list the runtimes already on the user's machine, prefer what exists to installing something new, and prepare a path that needs no install
- Evidence: in past deliveries, all that followed this path ran first time on the user's machine; those that skipped probing repeatedly failed to install or failed after install
- When it expires: the deliverable truly can only be built on a specific runtime, or the user agrees to install new software

## Worked Example

A batch rename of 12 files was done in place; 3 files without a baseline were overwritten and the originals were unrecoverable. The author wants to record it.

| Field | Value |
|---|---|
| ID | Scan shows current maximum ERR-003 and SUC-001; next error entry is ERR-004 |
| Title | "Batch rename treated as low-risk: 3 unbacked-up files overwritten with no rollback" |
| Type | Judgment error (not factual: nothing about the file system was unknown) |
| What was misread | Trusted "rename is a simple operation" as a low-risk signal; ignored that 3 files had no copy |
| Correct standard | Any operation that overwrites existing user files requires a baseline copy and a rollback line first |
| Why not thought of | Routine operations are assumed harmless, so the overwrite scenario was never checked |
| Cross-ref | The correct practice already satisfies success-book admission → write SUC-002 and reference ERR-004 in both entries |
| Outcome gate | The task closed after restore of the remaining 9 files from the source directory; verification passed → gate open |

## Common Misjudgments

1. Recording a judgment error as factual: then the three columns (misread / standard / why not thought of) are skipped, and the same shape returns. The type is decided by whether evidence was misread, not by how simple the cause sounds.
2. Numbering from memory: collisions and gaps appear silently. Scan the file, take max plus one, verify after writing.
3. Recording work that failed outright: a struggle that never closed is not experience. Pass the outcome gate first; only then apply the extra conditions.
4. Recording only failures: the book drifts conservative and the user loses the practices that actually worked. Add the success book, including its expiry condition.
5. Reading the whole ledger before every task: slow and noisy. Search by keyword, read the hits, confirm validity.
6. Letting an expired entry stand because it was not hit recently: the oldest entries mislead the most. On reading, confirm the correct practice still holds and update or fix it.
7. Adding a standing reminder with no way to dismiss it: every round repeats the same list until ignored. Give it an exit, record dismissals and reasons, make it revocable.
8. Bluntly picking one of two conflicting entries: one gets deleted while its scenario still exists. Check whether the conditions differ first, then keep both with scopes and cross-references.
