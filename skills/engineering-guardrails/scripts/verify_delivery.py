#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""engineering-guardrails delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Input JSON fields:
  project       Project name
  basis         Basis and source of this round's evidence chain
  checks        Array of item-by-item checks, at least 4 items
  evidence      Array of evidence sources, at least 1 item
  conclusion    Executable conclusion under stated assumptions (never "it depends")
  assumptions   Array of explicit assumptions used this round
  deliverables  Array of deliverables produced this round

Exit codes: 0 validation done (may contain notices); 1 bad arguments or input;
2 blocking issues present. Missing values are treated as "not filled" and never
turned into invented negative conclusions.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "engineering-guardrails"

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
        add(BLOCK, "basis missing", "basis is not provided, evidence chain cannot be rechecked")
    checks = [x for x in arr("checks") if str(x).strip()]
    if len(checks) < 4:
        add(BLOCK, "checks too few", "checks has %d item(s), at least 4 required" % len(checks))
    ev = [x for x in arr("evidence") if str(x).strip()]
    if not ev:
        add(BLOCK, "evidence missing", "evidence is empty, conclusion has no traceable source")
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
        "project": "sample municipal road upgrade (worked example)",
        "basis": "Tender document clause 2.1 and the current pricing basis",
        "checks": [
            "Eligibility conditions checked item by item",
            "Commercial terms deviation check",
            "Validity period and signature check",
            "Evidence source re-check",
            "Risk item grading",
        ],
        "evidence": [
            "Tender document clause 2.1",
            "Announcement publication page",
            "Qualification certificate",
            "Pricing code clause",
        ],
        "conclusion": "Under the stated assumptions, issue the executable conclusion per this round's check scope",
        "assumptions": [
            "The announcement version is the currently valid one",
            "The qualification certificate is within its validity period",
        ],
        "deliverables": [
            "Conclusion and basis",
            "Check item list",
            "Risks and open items",
            "Next-round actions",
        ],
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
            print("  %s = %s" % (k, str(v)[:70]))
    return 2 if blocks else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
