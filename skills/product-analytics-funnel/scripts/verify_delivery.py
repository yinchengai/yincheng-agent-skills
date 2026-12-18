#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Product analytics funnel delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Exit codes: 0 valid, 1 bad arguments or input, 2 blocking findings.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "Product analytics funnel"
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

    import re as _re
    events = arr("events")
    if len(events) < 4:
        add(BLOCK, "events too few", "at least 4 events required")
    stages_seen = set()
    stage_ok = ("acquisition", "activation", "retention", "revenue")
    for i, e in enumerate(events):
        if not isinstance(e, dict):
            add(BLOCK, "event not object", "events[%d] must be an object" % i); continue
        nm = str(e.get("name", ""))
        if not _re.fullmatch(r"[a-z][a-z0-9_]*", nm):
            add(BLOCK, "event name invalid", "events[%d].name must be lower snake_case" % i)
        st = e.get("stage")
        if st not in stage_ok:
            add(BLOCK, "event stage invalid", "events[%d].stage must be one of four stages" % i)
        else:
            stages_seen.add(st)
        if not isinstance(e.get("properties"), list):
            add(BLOCK, "event properties invalid", "events[%d].properties must be a list" % i)
    for st in stage_ok:
        if st not in stages_seen:
            add(BLOCK, "stage not covered: %s" % st, "events must cover acquisition, activation, retention and revenue")
    f = data.get("funnel")
    if not isinstance(f, dict):
        add(BLOCK, "funnel missing", "provide funnel object")
    else:
        vals = {}
        for k in ("visitors", "signups", "activated", "payers"):
            v = f.get(k)
            if not isinstance(v, int) or v < 0:
                add(BLOCK, "funnel %s invalid" % k, "must be an integer >= 0")
                vals[k] = None
            else:
                vals[k] = v
        if all(vals[k] is not None for k in vals):
            if not (vals["visitors"] >= vals["signups"] >= vals["activated"] and vals["activated"] >= vals["payers"]):
                add(BLOCK, "funnel not monotonic", "visitors >= signups >= activated >= payers required")
    if data.get("weakest_stage") not in stage_ok:
        add(BLOCK, "weakest_stage invalid", "must be one of the four stages")
    return findings


def good_case():
    return {
    "project": "b2b portal monthly funnel",
    "basis": "Product analytics and billing export 2026-12-18; event-library v1.0.2",
    "checks": [
        "Every stage maps to at least one event",
        "Funnel counts close and monotonic",
        "Weakest stage chosen by absolute loss",
        "PII excluded from event properties"
    ],
    "evidence": [
        "24,000 visitors -> 1,440 signups -> 720 activated -> 72 payers",
        "Largest recoverable loss at activation-to-payment: 648 users"
    ],
    "conclusion": "Weakest stage is activation-to-payment; instrument referral later but keep it secondary",
    "events": [
        {
            "name": "signup_completed",
            "stage": "acquisition",
            "properties": [
                "method",
                "user_id"
            ]
        },
        {
            "name": "project_created",
            "stage": "activation",
            "properties": [
                "project_id",
                "template_used"
            ]
        },
        {
            "name": "session_started",
            "stage": "retention",
            "properties": [
                "days_since_signup"
            ]
        },
        {
            "name": "purchase_completed",
            "stage": "revenue",
            "properties": [
                "plan_id",
                "amount",
                "currency"
            ]
        }
    ],
    "funnel": {
        "visitors": 24000,
        "signups": 1440,
        "activated": 720,
        "payers": 72
    },
    "weakest_stage": "activation",
    "assumptions": [
        "Payer counts exclude refunded transactions",
        "Date range covers one calendar month"
    ],
    "deliverables": [
        "Event schema",
        "Funnel table",
        "Weakest-stage diagnosis"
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
        ('invalid event name blocks', dict(g, events=[dict(g["events"][0], name="Signup Completed")]), True),
        ('missing revenue stage blocks', dict(g, events=g["events"][:3]), True),
        ('non-monotonic funnel blocks', dict(g, funnel=dict(g["funnel"], activated=2000)), True),
        ('invalid weakest stage blocks', dict(g, weakest_stage="referral"), True),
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
