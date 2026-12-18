#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Page build frontend skeleton delivery validator (standard library only).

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
TITLE = "Page build frontend skeleton"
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

    if not str(data.get("page_type", "")).strip():
        add(BLOCK, "page_type missing", "non-empty page type required")
    landmarks = [str(x).lower() for x in arr("landmarks")]
    for need in ("header", "nav", "main", "footer"):
        if not any(need in item for item in landmarks):
            add(BLOCK, "landmark missing: %s" % need, "landmarks must cover header, nav, main, footer")
    breakpoints = arr("breakpoints")
    if len(breakpoints) < 2 or not all(isinstance(x, (int, float)) and x > 0 for x in breakpoints):
        add(BLOCK, "breakpoints invalid", "at least two positive pixel widths required")
    if len(arr("tokens_used")) < 3:
        add(BLOCK, "tokens_used too few", "name at least 3 design tokens used")
    if len(arr("a11y_checks")) < 4:
        add(BLOCK, "a11y_checks too few", "record at least 4 accessibility checks")
    lcp = data.get("lcp_ms")
    cls = data.get("cls")
    if not isinstance(lcp, (int, float)) or lcp <= 0 or lcp > 2500:
        add(BLOCK, "lcp_ms out of budget", "must be > 0 and <= 2500")
    if not isinstance(cls, (int, float)) or cls < 0 or cls > 0.1:
        add(BLOCK, "cls out of budget", "must be between 0 and 0.1")
    return findings


def good_case():
    return {
    "project": "pricing landing skeleton",
    "basis": "page-spec.json and tokens.css supplied 2026-12-18; placeholder copy marked in preview notes",
    "checks": [
        "Semantic landmarks and one h1 present",
        "Keyboard path and focus visible",
        "No horizontal scroll at 320 px",
        "LCP hero image not lazy-loaded and dimensions set"
    ],
    "evidence": [
        "Preview opens offline at 375 and 1280 px",
        "Measured throttled mobile: LCP 2.3 s, CLS 0.02; contrast 5.8:1 for body text"
    ],
    "conclusion": "Skeleton is ready for frontend alignment; replace placeholder copy and wire real form endpoint before release",
    "page_type": "landing",
    "landmarks": [
        "header",
        "nav",
        "main",
        "footer"
    ],
    "breakpoints": [
        375,
        768,
        1280
    ],
    "tokens_used": [
        "color.surface",
        "space.5",
        "type.h1",
        "radius.md"
    ],
    "a11y_checks": [
        "Keyboard order checked",
        "Focus ring visible on all controls",
        "Form labels and error association checked",
        "Contrast 5.8:1 on body text",
        "Reduced-motion mode checked"
    ],
    "lcp_ms": 2300,
    "cls": 0.02,
    "assumptions": [
        "No brand token file supplied; neutral 8-point tokens generated and labeled"
    ],
    "deliverables": [
        "index.html",
        "styles.css",
        "Preview notes",
        "Self-check table"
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
        ('missing main landmark blocks', dict(g, landmarks=["header", "nav", "footer"]), True),
        ('only one breakpoint blocks', dict(g, breakpoints=[768]), True),
        ('fewer than 4 a11y checks blocks', dict(g, a11y_checks=["keyboard checked"]), True),
        ('LCP over 2500 ms blocks', dict(g, lcp_ms=2800), True),
        ('CLS over 0.1 blocks', dict(g, cls=0.18), True),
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
