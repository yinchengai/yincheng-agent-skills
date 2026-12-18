#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bevy game economy and monetization delivery validator (standard library only).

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
TITLE = "Bevy game economy and monetization"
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

    currencies = arr("currencies")
    if len(currencies) < 2:
        add(BLOCK, "currencies too few", "at least 2 currency layers required")
    for i, c in enumerate(currencies):
        if not isinstance(c, dict):
            add(BLOCK, "currency not an object", "currencies[%d] must be an object" % i)
            continue
        if not str(c.get("name", "")).strip():
            add(BLOCK, "currency name missing", "currencies[%d] needs a name" % i)
        for key in ("faucet_per_day", "sink_total"):
            val = c.get(key)
            if not isinstance(val, (int, float)) or val <= 0:
                add(BLOCK, "currency %s invalid" % key, "currencies[%d].%s must be > 0" % (i, key))
        stock = c.get("target_stock")
        if not isinstance(stock, (int, float)) or stock < 0:
            add(BLOCK, "currency target_stock invalid", "currencies[%d].target_stock must be >= 0" % i)
    launch = data.get("launch_model")
    if not isinstance(launch, dict):
        add(BLOCK, "launch_model missing", "provide price_usd, wishlist_conversion_pct and duration_weeks")
    else:
        price = launch.get("price_usd")
        conv = launch.get("wishlist_conversion_pct")
        weeks = launch.get("duration_weeks")
        if not isinstance(price, (int, float)) or price <= 0:
            add(BLOCK, "price_usd invalid", "price_usd must be > 0")
        if not isinstance(conv, (int, float)) or not (0 < conv <= 50):
            add(BLOCK, "wishlist_conversion_pct invalid", "must be between 0 and 50")
        if not isinstance(weeks, (int, float)) or weeks < 1:
            add(BLOCK, "duration_weeks invalid", "must be >= 1")
    return findings


def good_case():
    return {
    "project": "lantern-keeper economy model",
    "basis": "Design v0.4; economy-model and launch references v1.0.1; figures are illustrative",
    "checks": [
        "At most three currency layers defined",
        "Every currency has a faucet, sink and stock target",
        "Pacing checked against daily income",
        "Release structure and launch arithmetic recorded"
    ],
    "evidence": [
        "Coins: 1,020 per day faucet, 2,850 cumulative early sinks, day-7 median stock 2,100",
        "Launch model: $14.99, 12% assumed 14-day wishlist conversion, 10,000 wishlists"
    ],
    "conclusion": "Proceed with paid-plus-demo at $14.99; re-check shard sink after telemetry from the first playtest",
    "currencies": [
        {
            "name": "coins",
            "faucet_per_day": 1020,
            "sink_total": 2850,
            "target_stock": 2100
        },
        {
            "name": "shards",
            "faucet_per_day": 0.8,
            "sink_total": 40,
            "target_stock": 6
        }
    ],
    "launch_model": {
        "price_usd": 14.99,
        "wishlist_conversion_pct": 12,
        "duration_weeks": 2
    },
    "assumptions": [
        "Coin income assumes six 2-minute matches per day",
        "Wishlist conversion is a planning assumption, not observed data"
    ],
    "deliverables": [
        "Three economy tables",
        "Pacing calculation",
        "Release structure note",
        "Launch arithmetic sheet"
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
        ('single currency layer blocks', dict(g, currencies=[g["currencies"][0]]), True),
        ('currency without a sink blocks', dict(g, currencies=[g["currencies"][0], dict(g["currencies"][1], sink_total=0)]), True),
        ('price above zero required', dict(g, launch_model=dict(g["launch_model"], price_usd=0)), True),
        ('conversion percent must stay in range', dict(g, launch_model=dict(g["launch_model"], wishlist_conversion_pct=75)), True),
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
