#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Equity valuation engine delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Exit codes: 0 valid, 1 bad arguments or input, 2 blocking findings.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "Equity valuation engine"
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

    rev = arr("revenue_forecast")
    if len(rev) < 3 or not all(isinstance(x, (int, float)) and x > 0 for x in rev):
        add(BLOCK, "revenue_forecast invalid", "at least 3 positive revenue numbers required")
    peers = arr("peer_multiples")
    if len(peers) < 3 or not all(isinstance(x, (int, float)) and x > 0 for x in peers):
        add(BLOCK, "peer_multiples invalid", "at least 3 positive peer multiples required")
    selected = data.get("selected_multiple")
    if not isinstance(selected, (int, float)) or selected <= 0:
        add(BLOCK, "selected_multiple invalid", "must be > 0")
    elif len(peers) >= 3 and all(isinstance(x, (int, float)) for x in peers):
        if selected < min(peers) or selected > max(peers):
            add(BLOCK, "selected_multiple outside peer range", "must stay within peer min-max")
    ev, net_debt, eq = data.get("enterprise_value"), data.get("net_debt"), data.get("equity_value")
    shares = data.get("shares_millions")
    if not isinstance(ev, (int, float)) or ev <= 0:
        add(BLOCK, "enterprise_value invalid", "must be > 0")
    if not isinstance(net_debt, (int, float)):
        add(BLOCK, "net_debt invalid", "must be a number")
    if not isinstance(eq, (int, float)) or eq <= 0:
        add(BLOCK, "equity_value invalid", "must be > 0")
    if isinstance(ev, (int, float)) and isinstance(net_debt, (int, float)) and isinstance(eq, (int, float)):
        if abs((ev - net_debt) - eq) > max(0.01, abs(ev) * 0.01):
            add(BLOCK, "equity bridge mismatch", "equity_value must equal enterprise_value - net_debt within 1%")
    if not isinstance(shares, (int, float)) or shares <= 0:
        add(BLOCK, "shares_millions invalid", "must be > 0")
    return findings


def good_case():
    return {
    "project": "b2b software valuation fixture",
    "basis": "USD millions; FY2026 actuals, 3-year forecast; illustrative fixture",
    "checks": [
        "Inputs normalised to USD and fiscal year",
        "Revenue forecast uses customers x ARPU",
        "Peer multiple range justified",
        "Bridge ties EV to equity and per share"
    ],
    "evidence": [
        "Peer EV/EBITDA 11.0x-19.0x, median 14.0x; selected 14.0x",
        "EV 542.7 - net debt 30.0 = equity 512.7; shares 19.24"
    ],
    "conclusion": "Base value USD 542.7m EV and USD 26.6 per share; use range 375-560 in the report",
    "revenue_forecast": [
        120.0,
        138.6,
        160.0,
        184.0
    ],
    "peer_multiples": [
        11.0,
        12.5,
        14.0,
        16.0,
        19.0
    ],
    "selected_multiple": 14.0,
    "enterprise_value": 542.7,
    "net_debt": 30.0,
    "equity_value": 512.7,
    "shares_millions": 19.24,
    "assumptions": [
        "Net debt = debt 80 minus cash 50; no minority interest in this simplified fixture"
    ],
    "deliverables": [
        "Input table",
        "Forecast",
        "Multiple valuation",
        "Per-share bridge"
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
        ('forecast shorter than 3 years blocks', dict(g, revenue_forecast=[138.6,160.0]), True),
        ('multiple outside peer range blocks', dict(g, selected_multiple=21.0), True),
        ('bridge arithmetic mismatch blocks', dict(g, equity_value=530.0), True),
        ('non-positive share count blocks', dict(g, shares_millions=0), True),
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
