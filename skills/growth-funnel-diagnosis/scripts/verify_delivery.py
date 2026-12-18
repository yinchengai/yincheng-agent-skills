#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Growth funnel diagnosis delivery validator (standard library only).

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
TITLE = "Growth funnel diagnosis"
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

    funnel = data.get("funnel")
    keys = ("visitors", "signups", "activated", "retained", "payers")
    if not isinstance(funnel, dict):
        add(BLOCK, "funnel missing", "provide funnel object with five integer counts")
    else:
        vals = {}
        for key in keys:
            val = funnel.get(key)
            if not isinstance(val, int) or val < 0:
                add(BLOCK, "funnel %s invalid" % key, "must be an integer >= 0")
                vals[key] = None
            else:
                vals[key] = val
        if all(vals[k] is not None for k in keys):
            if not (vals["visitors"] >= vals["signups"] >= vals["activated"] >= vals["retained"]):
                add(BLOCK, "funnel not monotonic", "visitors >= signups >= activated >= retained required")
            if vals["payers"] > vals["activated"]:
                add(BLOCK, "payers exceed activated", "payers must be <= activated")
    if not str(data.get("constraint", "")).strip():
        add(BLOCK, "constraint missing", "name one primary constraint")
    actions = arr("actions")
    if len(actions) < 3:
        add(BLOCK, "actions too few", "at least 3 actions required")
    for i, action in enumerate(actions):
        if not isinstance(action, dict) or not all(str(action.get(k, "")).strip() for k in ("action", "owner", "indicator", "stop_condition")):
            add(BLOCK, "action incomplete", "actions[%d] needs action, owner, indicator, stop_condition" % i)
    return findings


def good_case():
    return {
    "project": "b2b portal monthly funnel",
    "basis": "Product analytics and billing export 2026-12-18; referral event shipped last week",
    "checks": [
        "Stage definitions and windows stated",
        "Missing referral data marked instead of estimated",
        "Constraint chosen by absolute loss and downstream value",
        "Each action has owner, indicator and stop condition"
    ],
    "evidence": [
        "24,000 visitors -> 1,440 signups (6.0%) -> 720 activated (50%) -> 288 retained (40%) -> 72 payers (10%)",
        "Referral stage data missing because share event shipped last week"
    ],
    "conclusion": "Primary constraint is activation-to-payment; secondary candidate is retention; close referral instrumentation in week 1",
    "funnel": {
        "visitors": 24000,
        "signups": 1440,
        "activated": 720,
        "retained": 288,
        "payers": 72
    },
    "referral": "data missing: share event shipped last week; owner instrumentation",
    "constraint": "activation-to-payment",
    "actions": [
        {
            "action": "Add pricing FAQ and ROI calculator to pricing page",
            "owner": "Growth PM",
            "indicator": "Pricing CTA click rate from 9% to 11% within 7 days",
            "stop_condition": "Stop if CTA click rate falls below 9% after 7 days"
        },
        {
            "action": "Trigger upgrade prompt after 50th document upload",
            "owner": "Product manager",
            "indicator": "Prompt click rate and upgrade starts within 7 days",
            "stop_condition": "Stop if prompt dismiss rate exceeds 85%"
        },
        {
            "action": "Instrument referral share and qualified visit events",
            "owner": "Data analyst",
            "indicator": "Referral stage present in weekly dashboard",
            "stop_condition": "Escalate if event not live in 7 days"
        }
    ],
    "assumptions": [
        "Channel mix unchanged during the 4-week period",
        "Payer counts exclude refunded transactions"
    ],
    "deliverables": [
        "Funnel table",
        "Constraint diagnosis",
        "Prioritized action plan",
        "Weekly review agenda"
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
        ('non-monotonic funnel blocks', dict(g, funnel=dict(g["funnel"], activated=2000)), True),
        ('payers above activated blocks', dict(g, funnel=dict(g["funnel"], payers=800)), True),
        ('missing constraint blocks', dict(g, constraint=""), True),
        ('fewer than 3 actions blocks', dict(g, actions=g["actions"][:2]), True),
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
