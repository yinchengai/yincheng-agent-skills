#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rewrite fidelity guard delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Exit codes: 0 valid, 1 bad arguments or input, 2 blocking findings.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "Rewrite fidelity guard"
PLACEHOLDER_CONCLUSIONS = (
    "it depends", "depends", "uncertain", "not sure", "let the user decide",
    "case by case", "to be decided",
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
        add(WARN, "project not filled", "project is missing; use a generic label")
    if not txt("basis"):
        add(BLOCK, "basis missing", "basis is required; the result cannot be rechecked")
    checks = [x for x in arr("checks") if str(x).strip()]
    if len(checks) < 4:
        add(BLOCK, "checks too few", "checks has %d item(s); at least 4 required" % len(checks))
    evidence = [x for x in arr("evidence") if str(x).strip()]
    if not evidence:
        add(BLOCK, "evidence missing", "evidence is empty; findings have no traceable support")
    con = txt("conclusion")
    if not con:
        add(BLOCK, "conclusion missing", "conclusion is required")
    elif con.lower().strip(" .") in PLACEHOLDER_CONCLUSIONS:
        add(BLOCK, "conclusion pushed back", "conclusion must not defer judgment with %r" % con)
    if not arr("assumptions"):
        add(WARN, "assumptions not listed", "assumptions is empty; inference and fact are not separated")
    if not arr("deliverables"):
        add(WARN, "deliverables not listed", "deliverables is empty; the round output is not stated")

    required = {"numbers", "units", "equations", "terminology", "citations", "figures", "conclusion"}
    checks7 = arr("seven_checks")
    seen = set()
    allowed_status = ("match", "deviation", "not-applicable")
    for i, c in enumerate(checks7):
        if not isinstance(c, dict):
            add(BLOCK, "seven_checks item invalid", "seven_checks[%d] must be an object" % i); continue
        cat = c.get("category")
        if cat not in required:
            add(BLOCK, "unknown fidelity category", "seven_checks[%d].category invalid" % i)
        else:
            seen.add(cat)
        if c.get("status") not in allowed_status:
            add(BLOCK, "invalid fidelity status", "seven_checks[%d].status invalid" % i)
    if seen != required:
        add(BLOCK, "seven categories incomplete", "missing: %s" % ", ".join(sorted(required - seen)))
    for i, d in enumerate(arr("deviations")):
        if not isinstance(d, dict):
            add(BLOCK, "deviation not object", "deviations[%d]" % i); continue
        sev = d.get("severity")
        if sev not in ("minor", "major", "critical"):
            add(BLOCK, "deviation severity invalid", "deviations[%d].severity invalid" % i)
        if sev in ("major", "critical") and d.get("approved") is not True:
            add(BLOCK, "unapproved major or critical deviation", "deviations[%d] must be approved" % i)
    total, matched = data.get("numbers_total"), data.get("numbers_matched")
    if not isinstance(total, int) or total < 0 or not isinstance(matched, int) or matched < 0:
        add(BLOCK, "number counts invalid", "numbers_total and numbers_matched must be integers >= 0")
    elif matched > total:
        add(BLOCK, "matched exceeds total", "numbers_matched cannot exceed numbers_total")
    return findings


def good_case():
    return {
    "project": "methods section rewrite fidelity check",
    "basis": "Source v2 and rewrite v1; seven-category checklist v1.0.1",
    "checks": [
        "All seven categories compared",
        "Deviations classified by severity",
        "Numbers matched against source",
        "Unverified items listed with owner"
    ],
    "evidence": [
        "18/18 numbers match; 4/4 citations match",
        "One minor deviation (voice) approved; zero critical/major"
    ],
    "conclusion": "Deliver with minor voice deviation disclosed; author must confirm reference 3 page number",
    "seven_checks": [
        {
            "category": "numbers",
            "status": "match"
        },
        {
            "category": "units",
            "status": "match"
        },
        {
            "category": "equations",
            "status": "not-applicable"
        },
        {
            "category": "terminology",
            "status": "match"
        },
        {
            "category": "citations",
            "status": "match"
        },
        {
            "category": "figures",
            "status": "match"
        },
        {
            "category": "conclusion",
            "status": "deviation"
        }
    ],
    "deviations": [
        {
            "category": "conclusion",
            "severity": "minor",
            "approved": True
        },
        {
            "category": "terminology",
            "severity": "minor",
            "approved": True
        }
    ],
    "numbers_total": 18,
    "numbers_matched": 18,
    "assumptions": [
        "Only the methods section was in scope"
    ],
    "deliverables": [
        "Verification table",
        "Diff log",
        "Four-part disclosure"
    ]
}


def selftest():
    g = good_case()
    cases = [
        ("compliant input has no blocking issue", g, False),
        ("missing basis blocks", {k: v for k, v in g.items() if k != "basis"}, True),
        ("fewer than 4 checks blocks", dict(g, checks=["only one check"]), True),
        ("missing evidence blocks", {k: v for k, v in g.items() if k != "evidence"}, True),
        ("missing conclusion blocks", {k: v for k, v in g.items() if k != "conclusion"}, True),
        ("deferred conclusion blocks", dict(g, conclusion="it depends"), True),
        ("missing project only notices", {k: v for k, v in g.items() if k != "project"}, False),
        ("missing assumptions only notices", {k: v for k, v in g.items() if k != "assumptions"}, False),
        ("empty input blocks", {}, True),
        ('missing category blocks', dict(g, seven_checks=g["seven_checks"][:6]), True),
        ('invalid status blocks', dict(g, seven_checks=[dict(g["seven_checks"][0], status="ok")]), True),
        ('unapproved major deviation blocks', dict(g, deviations=[{"category":"numbers","severity":"major","approved":False}]), True),
        ('matched above total blocks', dict(g, numbers_matched=20), True),
    ]
    failed = 0
    for name, data, expect_block in cases:
        try:
            f = validate(data)
            blocked = any(x[0] == BLOCK for x in f)
        except Exception as exc:
            print("[FAIL] %s: raised %s" % (name, exc))
            failed += 1
            continue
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
    except (OSError, ValueError) as exc:
        print("Invalid input: %s" % exc)
        return 1
    blocks = [x for x in findings if x[0] == BLOCK]
    notices = [x for x in findings if x[0] == WARN]
    print("%s: %d blocking, %d notice" % (TITLE, len(blocks), len(notices)))
    for lv, label, msg in findings:
        print("  [%s] %s: %s" % (lv, label, msg))
    for k in ("project", "basis", "conclusion"):
        v = data.get(k)
        if v:
            print("  %s = %s" % (k, str(v)[:100]))
    return 2 if blocks else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
