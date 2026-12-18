#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AI-flavor audit and rewrite delivery validator (standard library only).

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
TITLE = "AI-flavor audit and rewrite"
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

    def num_metric(obj_name, field):
        obj = data.get(obj_name)
        if not isinstance(obj, dict) or not isinstance(obj.get(field), (int, float)):
            add(BLOCK, "%s.%s missing" % (obj_name, field), "a numeric metric is required")
            return None
        return float(obj[field])

    bp = num_metric("before_metrics", "template_phrases")
    ap = num_metric("after_metrics", "template_phrases")
    bs = num_metric("before_metrics", "sentence_sd")
    asd = num_metric("after_metrics", "sentence_sd")
    if bp is not None and ap is not None and ap >= bp:
        add(BLOCK, "template phrases did not fall", "after %.1f must be lower than before %.1f" % (ap, bp))
    if bs is not None and asd is not None and asd <= bs:
        add(BLOCK, "sentence spread did not rise", "after SD %.1f must be higher than before %.1f" % (asd, bs))
    if len(arr("changes")) < 3:
        add(BLOCK, "changes too few", "list at least 3 changes with what changed and why")
    if len(arr("fidelity")) < 4:
        add(BLOCK, "fidelity checks too few", "list at least 4 preserved-fact checks")
    return findings


def good_case():
    return {
    "project": "product note de-AI rewrite",
    "basis": "Draft v3, WeChat register; quick-scan rulebook v1.0.1",
    "checks": [
        "Seven defect classes scanned in reading order",
        "Grade set by density and clustering",
        "Protected facts list created before editing",
        "Recheck run with the same counts after rewrite"
    ],
    "evidence": [
        "Defect density fell from 14.5 to 2.3 per 1,000 characters",
        "Template phrases fell from 6 to 1; sentence SD rose from 4.1 to 11.2"
    ],
    "conclusion": "Deliver the medium-process rewrite; one residual transition is acceptable and listed",
    "before_metrics": {
        "template_phrases": 6,
        "sentence_sd": 4.1
    },
    "after_metrics": {
        "template_phrases": 1,
        "sentence_sd": 11.2
    },
    "changes": [
        "Deleted three opening and closing template phrases because they carried no fact",
        "Split two 42-character sentences because rhythm was uniform",
        "Replaced one empty adjective with the supplied same-day dispatch fact because it is checkable"
    ],
    "fidelity": [
        "All four prices unchanged",
        "Two dates unchanged",
        "Company and product names unchanged",
        "Claim strength kept: may was not upgraded to will",
        "No new anecdote added"
    ],
    "assumptions": [
        "WeChat first-person register assumed because the venue was not stated"
    ],
    "deliverables": [
        "Rewritten draft",
        "Defect scan table",
        "Change log",
        "Before/after recheck table"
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
        ('template phrases did not fall blocks', dict(g, after_metrics={"template_phrases": 6, "sentence_sd": 11.2}), True),
        ('sentence spread did not rise blocks', dict(g, after_metrics={"template_phrases": 1, "sentence_sd": 4.0}), True),
        ('too few changes blocks', dict(g, changes=["only one change"]), True),
        ('too few fidelity checks blocks', dict(g, fidelity=["one fact"]), True),
        ('missing before_metrics blocks', {k: v for k, v in g.items() if k != "before_metrics"}, True),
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
