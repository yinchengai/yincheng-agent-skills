#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Monetization design delivery validator (standard library only).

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
TITLE = "Monetization design"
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

    for key in ("value_metric", "free_boundary"):
        if not str(data.get(key, "")).strip():
            add(BLOCK, "%s missing" % key, "a non-empty statement is required")
    if len(arr("paid_triggers")) < 2:
        add(BLOCK, "paid_triggers too few", "at least 2 measurable triggers required")
    tiers = arr("tiers")
    if len(tiers) < 2:
        add(BLOCK, "tiers too few", "at least 2 tiers required")
    free_count = 0
    paid_count = 0
    for i, tier in enumerate(tiers):
        if not isinstance(tier, dict):
            add(BLOCK, "tier not an object", "tiers[%d] must be an object" % i)
            continue
        if not str(tier.get("name", "")).strip():
            add(BLOCK, "tier name missing", "tiers[%d] needs a name" % i)
        price = tier.get("price_monthly")
        if not isinstance(price, (int, float)) or price < 0:
            add(BLOCK, "tier price invalid", "tiers[%d].price_monthly must be >= 0" % i)
        elif price == 0:
            free_count += 1
        else:
            paid_count += 1
        feat = tier.get("features")
        ok = (isinstance(feat, str) and feat.strip()) or (isinstance(feat, list) and len(feat) > 0)
        if not ok:
            add(BLOCK, "tier features empty", "tiers[%d].features must be non-empty" % i)
    if free_count > 1:
        add(BLOCK, "multiple free tiers", "at most one free tier allowed")
    if paid_count < 1:
        add(BLOCK, "no paid tier", "at least one tier with price > 0 required")
    if not arr("guardrails"):
        add(BLOCK, "guardrails missing", "list an anti-abuse or grandfathering guardrail")
    return findings


def good_case():
    return {
    "project": "doc-portal monetization model",
    "basis": "Product and buyer assumptions v1.0.1; open-core boundary draft; not legal advice",
    "checks": [
        "Value metric tied to customer value and predictable billing",
        "Free boundary keeps core useful for individuals",
        "At least two measurable upgrade triggers",
        "Tier limits and guardrails recorded"
    ],
    "evidence": [
        "Free tier covers 100 conversions/month; Pro $9 for 2,000; Team $39 for 20,000 with SSO and audit log",
        "Upgrade triggers: 80% usage warning and 100-conversion cap",
        "Hosted layer paid; local CLI stays Apache-2.0"
    ],
    "conclusion": "Proceed with free 100-conversion tier and two paid tiers; validate pricing with 8 free users before changing prices",
    "value_metric": "Converted documents per month, because it grows with the value the customer receives and is predictable from normal usage",
    "free_boundary": "Local CLI is open and unlimited; hosted web conversion is free up to 100 documents per month; team governance, audit log and higher volume are paid",
    "paid_triggers": [
        "80% usage warning before the 100-document monthly cap",
        "Need for SSO, audit log or more than 2,000 conversions per month"
    ],
    "tiers": [
        {
            "name": "Free",
            "price_monthly": 0,
            "features": [
                "100 conversions per month",
                "7-day history",
                "Community support"
            ]
        },
        {
            "name": "Pro",
            "price_monthly": 9,
            "features": [
                "2,000 conversions per month",
                "90-day history",
                "Email support"
            ]
        },
        {
            "name": "Team",
            "price_monthly": 39,
            "features": [
                "20,000 conversions per month",
                "SSO and audit log",
                "Priority support"
            ]
        }
    ],
    "guardrails": [
        "Existing customers receive 60 days notice and a grandfathering option before price changes",
        "Unverified accounts are rate limited at 20 conversions per hour to limit abuse"
    ],
    "assumptions": [
        "Self-serve buyer assumed; enterprise sales not staffed in this phase"
    ],
    "deliverables": [
        "Value-metric note",
        "Tier table",
        "Boundary matrix",
        "Pricing validation plan"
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
        ('only one paid trigger blocks', dict(g, paid_triggers=["one trigger"]), True),
        ('multiple free tiers block', dict(g, tiers=[g["tiers"][0], dict(g["tiers"][0], name="Starter"), g["tiers"][1]]), True),
        ('no paid tier blocks', dict(g, tiers=[g["tiers"][0]]), True),
        ('empty tier features block', dict(g, tiers=[g["tiers"][0], dict(g["tiers"][1], features=[])]), True),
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
