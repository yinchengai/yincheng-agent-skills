# Reference 04 · Code Hygiene and Pre-Delivery Cleanup

The last gate before delivery covers "is there anything in the code that should not be there": marker residue, suspected hardcoded credentials, machine-specific absolute paths, oversized files and temporary probes. None is fatal alone; together they read as "nobody maintains this repository" and carry real risk.

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| This skill's hygiene rulebook | v1.0.1 | 银橙AI | 2026-12-18 | Four scan criteria, dispositions, silencing register, clean-state rerun | Verified (package internal) | 2026-12-18 |
| scripts/scan_code_hygiene.py regression suite | 8 assertions | 银橙AI | 2026-12-18 | Marker, secret, absolute path, oversized file, clean file, missing path | Verified (selftest 8 pass) | 2026-12-18 |
| scripts/scan_code_hygiene.py on this skill folder | live scan 2026-12-18 | 银橙AI | 2026-12-18 | Self-scan of the packaged skill | Verified (`0 finding(s) active, 0 silenced`) | 2026-12-18 |

Any rule or threshold added later must come from a verified source.

## 1 Step 1: run the hygiene scan

Before delivery run `scripts/scan_code_hygiene.py` against the target directory. Four criteria:

| Criterion | What it detects |
|---|---|
| Marker residue | Four conventional plan or patch markers (built into the script) |
| Suspected hardcoded credential | A password, api_key, secret, token or similar field assigned a non-empty string literal |
| Machine-specific absolute path | User-home style hardcoded paths such as drive-specific user profile directories or Unix home-directory prefixes |
| Oversized file | Line count above the threshold (default 800) |

## 2 Step 2: dispose of each finding

| Finding | Disposition |
|---|---|
| Marker residue | Convert a real item into a tracked task id; delete if already done |
| Suspected credential | Treat as leaked: rotate the key first, move to environment variables or a secret store |
| Absolute path | Replace with a relative path or a config value |
| Oversized file | Assess a split; do not force one, state the reason |

Suspected credentials are the only one of the four handled as an incident: when it appears, rotate the key; do not gamble on it being fake.

## 3 Step 3: silencing must be registered

A confirmed false positive may be silenced, but it must be registered in the SILENCED table at the top of the script with four fields: file, matched criterion, reason it is a false positive, and expiry. At expiry the warning returns automatically. An unregistered silence counts as not handled; silenced items stay visible in the report and can be revoked at any time.

## 4 Step 4: remove temporary objects and rerun on the clean state

Before delivery remove debug prints, temporary scripts and probe files, then rerun acceptance in the clean state — a "pass" obtained with temp files sitting nearby does not count. Write the cleanup action into the delivery checklist instead of relying on memory.

## Worked Example

Run of 2026-12-18 on the packaged skill folder and on the regression fixture:

| Command | Observed output | Reading |
|---|---|---|
| `python scripts/scan_code_hygiene.py .` (in the skill folder) | `-- 0 finding(s) active, 0 silenced` and exit code 0 | The shipped folder is clean; the script does not match itself |
| `python scripts/scan_code_hygiene.py --selftest` | 8 of 8 PASS, including `marker_found`, `secret_found`, `abspath_found`, `longfile_found`, `clean_file_ok` | Each criterion has a positive fixture and a clean control |
| Same fixture scanned with `--selftest` default threshold | `-- 3 finding(s) active, 0 silenced` | Three planted defects in one file were all reported |

The fixture used by the selftest contains one planted marker line, one credential assignment and one absolute path in a single file, plus one clean control file and one 40-line file. The 40-line file exceeds the default 800-line threshold only when `--max-lines 10` is passed; the selftest confirms that path as well.

## Common Misjudgments

1. Shipping without scanning because "I wrote it myself": authors are blind to their own leftovers. Run the scan on the delivered directory and read every line of the report.
2. Treating a hardcoded credential as a style issue: by the time it is noticed the value has usually been copied. Rotate the key first, then move it to a secret store.
3. Silencing a finding without registration: the warning disappears and nobody can tell why. Register file, rule, reason and expiry; keep it visible and revocable.
4. Ignoring that the scanner can match its own source: a scanner that flags itself gets muted by habit. Build criteria from concatenated pieces and keep the self-scan at zero findings.
5. Splitting an oversized file by reflex: a split may hurt readability more than length does. Assess first, state the reason when keeping it whole.
6. Rerunning acceptance while temp probes are still present: the pass may depend on them. Remove the probes, then run acceptance on the clean state.
7. Chasing zero lines rather than zero active findings: silenced false positives are allowed to stay visible. The goal is `active = 0` with registered exceptions, not an empty output achieved by ignoring the report.
