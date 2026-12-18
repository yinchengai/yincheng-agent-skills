#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""three-statement-tieout delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Input JSON fields:
  project        Project or workpaper name
  basis          Basis for this round's judgement (source, version, or setting)
  checks         Array of item-by-item checks, at least 4 items
  evidence       Array of evidence sources supporting the conclusion
  conclusion     Executable conclusion under stated assumptions
                 (never "it depends")
  assumptions    Array of explicit assumptions used this round
  deliverables   Array of deliverables produced this round

Exit codes: 0 validation done (may contain notices); 1 bad arguments or input;
2 blocking issues present. Missing values are treated as "not filled" and never
turned into invented negative conclusions.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "three-statement-tieout"
PLACEHOLDER_CONCLUSIONS = (
    "it depends", "depends", "uncertain", "not sure", "TBD",
    "let the user decide", "case by case",
)


def validate(data):
    findings = []

    def add(level, label, msg):
        findings.append((level, label, msg))

    def txt(k):
        v = data.get(k)
        return "" if v is None else str(v).strip()

    def arr(k):
        v = data.get(k)
        if v is None:
            return []
        if not isinstance(v, list):
            raise ValueError("field %s must be an array" % k)
        return v

    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    if not txt("project"):
        add(WARN, "project not filled", "project is missing; result uses the generic wording")
    if not txt("basis"):
        add(BLOCK, "basis missing", "basis is not provided; the evidence chain cannot be rechecked")
    checks = [x for x in arr("checks") if str(x).strip()]
    if len(checks) < 4:
        add(BLOCK, "checks too few", "checks has %d item(s), at least 4 required" % len(checks))
    ev = [x for x in arr("evidence") if str(x).strip()]
    if not ev:
        add(BLOCK, "evidence missing", "evidence is empty; the conclusion has no traceable source")
    con = txt("conclusion")
    if not con:
        add(BLOCK, "conclusion missing", "conclusion is not provided")
    elif con.lower().strip(" .。") in PLACEHOLDER_CONCLUSIONS:
        add(BLOCK, "conclusion pushed back",
            "conclusion must not hand the judgment back with %r" % con)
    if not arr("assumptions"):
        add(WARN, "assumptions not marked", "assumptions is empty; inference and fact are not separated")
    if not arr("deliverables"):
        add(WARN, "deliverables not listed", "deliverables is empty; first-round output cannot be checked")
    return findings


def good_case():
    return {
    "project": "FY2026 trial-balance tie-out (worked example)",
    "basis": "Trial balance export 2026-12-18; prior-year statements; input-contract fields",
    "checks": [
        "R1 assets 1,286,400.00 = liabilities 520,000.00 + equity 766,400.00",
        "R2 balance-sheet closing cash 236,800.00 = cash-flow closing cash 236,800.00",
        "R3 no negative balances across the five checked fields",
        "Check 3 retained earnings roll-forward: 148,000 + 128,400 - 0 = 276,400",
        "All 15 tie-out items walked; failed items listed with check number"
    ],
    "evidence": [
        "tie_out_check.py on scripts/sample_input.json: field errors 0, failed rules 0",
        "Trial balance export and prior-year retained earnings 148,000.00"
    ],
    "conclusion": "Tie-out passes on R1 to R3 and the manual 15-item table; sample figures marked example basis only",
    "assumptions": [
        "The six contract fields come from the same period and entity",
        "Retained earnings opening balance 148,000.00 was verified against prior-year statements"
    ],
    "deliverables": [
        "Tie-out table with 15 checks",
        "Variance notes for any failed item",
        "Filled workpaper template",
        "Script run output"
    ]
}


def selftest():
    g = good_case()
    cases = [
        ("compliant input has no blocking issue", g, False),
        ("missing basis must block", {k: v for k, v in g.items() if k != "basis"}, True),
        ("fewer than 4 checks must block", dict(g, checks=["only one check"]), True),
        ("missing evidence must block", {k: v for k, v in g.items() if k != "evidence"}, True),
        ("missing conclusion must block", {k: v for k, v in g.items() if k != "conclusion"}, True),
        ("conclusion 'it depends' must block", dict(g, conclusion="it depends"), True),
        ("missing project only notices", {k: v for k, v in g.items() if k != "project"}, False),
        ("missing assumptions only notices", {k: v for k, v in g.items() if k != "assumptions"}, False),
        ("empty input must block", {}, True),
    ]
    failed = 0
    for name, data, expect_block in cases:
        f = validate(data)
        blocked = any(x[0] == BLOCK for x in f)
        ok = (blocked == expect_block)
        if not ok:
            failed += 1
        print(("[PASS] " if ok else "[FAIL] ") + name)
    print("selftest %d cases, %d failed" % (len(cases), failed))
    return 1 if failed else 0


def main(argv):
    if len(argv) == 2 and argv[1] == "--selftest":
        return selftest()
    if len(argv) != 2:
        print("Usage: python scripts/verify_delivery.py --selftest | <input.json>")
        return 1
    try:
        with open(argv[1], "r", encoding="utf-8-sig") as fh:
            data = json.load(fh)
        findings = validate(data)
    except (OSError, ValueError) as e:
        print("Invalid input: %s" % e)
        return 1
    blocks = [x for x in findings if x[0] == BLOCK]
    notices = [x for x in findings if x[0] == WARN]
    print("%s: %d blocking, %d notice" % (TITLE, len(blocks), len(notices)))
    for lv, label, msg in findings:
        print("  [%s] %s: %s" % (lv, label, msg))
    for k in ("project", "basis", "conclusion"):
        v = data.get(k)
        if v:
            print("  %s = %s" % (k, str(v)[:90]))
    return 2 if blocks else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
