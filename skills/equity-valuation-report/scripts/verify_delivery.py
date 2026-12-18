#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Equity valuation report delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Exit codes: 0 valid, 1 bad arguments or input, 2 blocking findings.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "Equity valuation report"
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

    chapters = [c for c in arr("chapters") if str(c).strip()]
    if len(chapters) < 6:
        add(BLOCK, "chapters too few", "list at least 6 chapters")
    exhibits = arr("exhibits")
    if len(exhibits) < 4:
        add(BLOCK, "exhibits too few", "list at least 4 exhibits")
    for i, e in enumerate(exhibits):
        if not isinstance(e, dict) or not all(str(e.get(k, "")).strip() for k in ("number", "title", "unit", "source")):
            add(BLOCK, "exhibit incomplete", "exhibits[%d] needs number, title, unit and source" % i)
    b = data.get("bridge")
    if not isinstance(b, dict):
        add(BLOCK, "bridge missing", "provide bridge object")
    else:
        ev, debt, cash, eq, sh = b.get("enterprise_value"), b.get("debt"), b.get("cash"), b.get("equity_value"), b.get("shares_millions")
        for k, v in (("enterprise_value", ev), ("debt", debt), ("cash", cash), ("equity_value", eq), ("shares_millions", sh)):
            if not isinstance(v, (int, float)) or v < 0:
                add(BLOCK, "bridge %s invalid" % k, "bridge.%s must be a non-negative number" % k)
        if isinstance(ev, (int, float)) and isinstance(debt, (int, float)) and isinstance(cash, (int, float)) and isinstance(eq, (int, float)):
            if abs((ev - debt + cash) - eq) > max(0.01, abs(ev) * 0.01):
                add(BLOCK, "bridge arithmetic mismatch", "equity_value must equal EV - debt + cash within 1%")
        if isinstance(sh, (int, float)) and sh <= 0:
            add(BLOCK, "shares_millions invalid", "must be > 0")
    return findings


def good_case():
    return {
    "project": "b2b software valuation report",
    "basis": "Model outputs 2026-12-18; report rulebook v1.0.2; illustrative fixture",
    "checks": [
        "Conclusion appears before chapters",
        "Every key number traceable to an exhibit",
        "Bridge arithmetic ties",
        "Assumptions labelled by type"
    ],
    "evidence": [
        "EV 542.7 - debt 80.0 + cash 50.0 = equity 512.7; shares 19.24",
        "10 exhibits built with unit, source and date"
    ],
    "conclusion": "Report v1 is ready for sponsor review; confirm reference 3 page number before client release",
    "chapters": [
        "Valuation conclusion",
        "Company overview",
        "Industry and market",
        "Valuation framework",
        "Model and calculations",
        "Financial analysis",
        "Risks and conclusion"
    ],
    "exhibits": [
        {
            "number": 1,
            "title": "Company snapshot",
            "unit": "USD millions",
            "source": "Registry and filings 2026-12-18"
        },
        {
            "number": 2,
            "title": "Revenue by segment",
            "unit": "USD millions",
            "source": "Management accounts"
        },
        {
            "number": 3,
            "title": "Peer multiple table",
            "unit": "x",
            "source": "Market data 2026-12-18"
        },
        {
            "number": 4,
            "title": "Enterprise-to-equity bridge",
            "unit": "USD millions",
            "source": "Model and cap table"
        }
    ],
    "bridge": {
        "enterprise_value": 542.7,
        "debt": 80.0,
        "cash": 50.0,
        "equity_value": 512.7,
        "shares_millions": 19.24
    },
    "assumptions": [
        "USD millions unless stated",
        "Cash and debt as of 2026-09-30 balance sheet"
    ],
    "deliverables": [
        "Report outline",
        "Exhibit catalog",
        "Bridge exhibit",
        "QA log"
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
        ('fewer than 6 chapters block', dict(g, chapters=["Intro","Model","Conclusion"]), True),
        ('exhibit missing source blocks', dict(g, exhibits=[dict(g["exhibits"][0], source="")]), True),
        ('bridge arithmetic mismatch blocks', dict(g, bridge=dict(g["bridge"], equity_value=530.0)), True),
        ('zero shares blocks', dict(g, bridge=dict(g["bridge"], shares_millions=0)), True),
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
