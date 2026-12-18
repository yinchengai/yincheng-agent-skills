#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Final-cut continuity QC delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Exit codes: 0 valid, 1 bad arguments or input, 2 blocking findings.
Missing values are treated as not filled and never turned into invented facts.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "Final-cut continuity QC"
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

    runtime = data.get("runtime_minutes")
    if not isinstance(runtime, (int, float)) or runtime <= 0:
        add(BLOCK, "runtime_minutes invalid", "must be > 0")
    total = data.get("shots_total")
    checked = data.get("shots_checked")
    deep = data.get("shots_deep_checked")
    if not isinstance(total, int) or total <= 0:
        add(BLOCK, "shots_total invalid", "must be an integer > 0")
    if not isinstance(checked, int) or checked <= 0 or (isinstance(total, int) and checked > total):
        add(BLOCK, "shots_checked invalid", "must be > 0 and <= shots_total")
    if isinstance(total, int) and total > 0:
        if not isinstance(deep, int) or deep < total * 0.2:
            add(BLOCK, "deep sample too small", "shots_deep_checked must cover at least 20% of shots_total")
    sev = {}
    for key in ("blockers", "majors", "minors"):
        val = data.get(key)
        if not isinstance(val, int) or val < 0:
            add(BLOCK, "%s invalid" % key, "must be an integer >= 0")
            sev[key] = None
        else:
            sev[key] = val
    verdict = str(data.get("verdict", "")).strip()
    if verdict not in ("pass", "conditional-pass", "fail"):
        add(BLOCK, "verdict invalid", "must be pass, conditional-pass or fail")
    elif verdict == "pass" and ((sev.get("blockers") or 0) > 0 or (sev.get("majors") or 0) > 0):
        add(BLOCK, "pass verdict with open blocker or major", "pass requires blockers=0 and majors=0")
    return findings


def good_case():
    return {
    "project": "episode-04 final cut QC",
    "basis": "Cut v7, 42 minutes, 612 shots; six-point checklist and defect taxonomy v1.0.1",
    "checks": [
        "Full cut watched in real time at normal speed",
        "Six-point check applied to every flagged shot",
        "Deep sample of 153 shots drawn with a recorded seed",
        "All blockers and majors fixed and rechecked with adjacent cuts"
    ],
    "evidence": [
        "24 defects: 2 blockers, 5 majors, 11 minors, 6 notes",
        "Defect density 0.57 per minute; deep sample 25% of shots"
    ],
    "conclusion": "Conditional pass: both blockers and all majors closed; two minors accepted with note, four scheduled before release",
    "runtime_minutes": 42.0,
    "shots_total": 612,
    "shots_checked": 612,
    "shots_deep_checked": 153,
    "blockers": 2,
    "majors": 5,
    "minors": 11,
    "verdict": "conditional-pass",
    "assumptions": [
        "A cut contains no unresolved legal or loudness compliance items; those are reviewed separately"
    ],
    "deliverables": [
        "QC report",
        "Defect log by code and severity",
        "Rework tickets",
        "Recheck sign-off"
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
        ('deep sample under 20 percent blocks', dict(g, shots_deep_checked=100), True),
        ('pass with an open major blocks', dict(g, verdict="pass"), True),
        ('unknown verdict blocks', dict(g, verdict="mostly fine"), True),
        ('zero runtime blocks', dict(g, runtime_minutes=0), True),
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
