#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Site audit scorecard delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Exit codes: 0 valid, 1 bad arguments or input, 2 blocking findings.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "Site audit scorecard"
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

    ds = data.get("dimension_scores")
    weights = {"seo": 0.20, "accessibility": 0.20, "responsiveness": 0.15, "performance": 0.20, "visual_consistency": 0.10, "structure": 0.15}
    if not isinstance(ds, dict):
        add(BLOCK, "dimension_scores missing", "provide six dimension scores")
        ds = None
    else:
        for k in weights:
            v = ds.get(k)
            if not isinstance(v, (int, float)) or not (0 <= v <= 10):
                add(BLOCK, "dimension %s invalid" % k, "must be between 0 and 10")
        if not all(isinstance(ds.get(k), (int, float)) for k in weights):
            ds = None
    total = data.get("total_score")
    if not isinstance(total, (int, float)) or not (0 <= total <= 100):
        add(BLOCK, "total_score invalid", "must be between 0 and 100")
    elif ds is not None:
        expected = sum(ds[k] * weights[k] for k in weights) * 10
        if abs(expected - total) > 0.5:
            add(BLOCK, "total_score mismatch", "weighted score %.2f != total_score %.2f" % (expected, total))
    issues = arr("issues")
    if not issues:
        add(BLOCK, "issues missing", "at least one issue required")
    has_p0 = False
    for i, it in enumerate(issues):
        if not isinstance(it, dict) or not str(it.get("code", "")).strip() or not str(it.get("target", "")).strip():
            add(BLOCK, "issue incomplete", "issues[%d] needs code and target" % i); continue
        sev = it.get("severity")
        if sev not in ("P0", "P1", "P2"):
            add(BLOCK, "issue severity invalid", "issues[%d].severity must be P0, P1 or P2" % i)
        if sev == "P0":
            has_p0 = True
    gate = data.get("gate")
    if gate not in ("pass", "conditional", "blocked"):
        add(BLOCK, "gate invalid", "must be pass, conditional or blocked")
    elif has_p0 and gate != "blocked":
        add(BLOCK, "P0 present but gate not blocked", "any P0 requires gate=blocked")
    elif gate == "pass" and isinstance(total, (int, float)) and total < 80:
        add(BLOCK, "pass gate below 80", "pass requires zero P0 and total_score >= 80")
    return findings


def good_case():
    return {
    "project": "pricing and signup sample audit",
    "basis": "10 pages, mobile 375 px and desktop 1280 px, 2026-12-18; scorecard v1.0.1",
    "checks": [
        "Six dimensions scored",
        "P0 gate checked separately",
        "Manual keyboard and contrast checks done",
        "Weights applied as stated"
    ],
    "evidence": [
        "SEO 6.0, accessibility 5.0, responsiveness 8.5, performance 6.5, visual 8.0, structure 7.5",
        "Total 67.0; one P0 form label"
    ],
    "conclusion": "Gate blocked by one P0; fix signup form labels, duplicate titles, LCP hero and CLS before re-audit",
    "dimension_scores": {
        "seo": 6.0,
        "accessibility": 5.0,
        "responsiveness": 8.5,
        "performance": 6.5,
        "visual_consistency": 8.0,
        "structure": 7.5
    },
    "total_score": 67.0,
    "issues": [
        {
            "code": "A11Y-02",
            "severity": "P0",
            "target": "signup form labels"
        },
        {
            "code": "SEO-05",
            "severity": "P1",
            "target": "blog template duplicate titles"
        },
        {
            "code": "PERF-02",
            "severity": "P1",
            "target": "homepage LCP 4.1 s"
        },
        {
            "code": "VIS-01",
            "severity": "P2",
            "target": "off-token card radius"
        }
    ],
    "gate": "blocked",
    "assumptions": [
        "Scores are from a 10-page sample, not a legal compliance audit"
    ],
    "deliverables": [
        "Scorecard",
        "P0-P2 fix list",
        "Re-audit plan"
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
        ('wrong total score blocks', dict(g, total_score=75.0), True),
        ('P0 with pass gate blocks', dict(g, gate="pass"), True),
        ('missing dimension blocks', dict(g, dimension_scores={k: v for k, v in g["dimension_scores"].items() if k != "seo"}), True),
        ('invalid gate blocks', dict(g, gate="green"), True),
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
