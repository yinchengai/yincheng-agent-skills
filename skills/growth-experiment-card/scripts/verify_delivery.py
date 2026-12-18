#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Growth experiment card delivery validator (standard library only).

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
TITLE = "Growth experiment card"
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

    if not str(data.get("hypothesis", "")).strip():
        add(BLOCK, "hypothesis missing", "a falsifiable hypothesis is required")
    if not str(data.get("primary_metric", "")).strip():
        add(BLOCK, "primary_metric missing", "one primary metric is required")
    baseline = data.get("baseline_pct")
    mde = data.get("mde_pp")
    if not isinstance(baseline, (int, float)) or not (0 <= baseline <= 100):
        add(BLOCK, "baseline_pct invalid", "must be between 0 and 100")
    if not isinstance(mde, (int, float)) or mde <= 0:
        add(BLOCK, "mde_pp invalid", "must be > 0")
    elif isinstance(baseline, (int, float)) and baseline + mde > 100:
        add(BLOCK, "baseline plus mde exceeds 100", "check absolute vs relative MDE")
    sample = data.get("sample_per_arm")
    days = data.get("duration_days")
    if not isinstance(sample, int) or sample < 100:
        add(BLOCK, "sample_per_arm too small", "must be an integer >= 100")
    if not isinstance(days, int) or days < 7:
        add(BLOCK, "duration_days too short", "must be an integer >= 7")
    if not arr("guardrails"):
        add(BLOCK, "guardrails missing", "list at least one guardrail metric")
    if not str(data.get("decision_rule", "")).strip():
        add(BLOCK, "decision_rule missing", "state ship/iterate/stop thresholds")
    if not str(data.get("owner", "")).strip():
        add(BLOCK, "owner missing", "one accountable owner is required")
    return findings


def good_case():
    return {
    "project": "EXP-042 annual billing default",
    "basis": "Baseline from billing dashboard last 28 days; card v1.0.2",
    "checks": [
        "Hypothesis names single variable and audience",
        "Primary metric and window fixed before launch",
        "Guardrails and decision thresholds written on the card",
        "Instrumentation QA completed with a test signup"
    ],
    "evidence": [
        "Baseline annual-plan share 59%; MDE 6 pp; sample target 2,100 per arm",
        "Checkout abandonment baseline 31.0%; guardrail limit 34.0%"
    ],
    "conclusion": "Run the 7-day card; ship if annual share rises at least 4 pp with abandonment under 34%",
    "hypothesis": "Because 41% of monthly visitors choose monthly billing and churn at 6.8% monthly, making annual billing the visual default for new visitors will raise the annual-plan share of new paid subscriptions from 59% to 65% within 14 days without raising checkout abandonment above 32%",
    "primary_metric": "Annual-plan share of new paid subscriptions within 14 days",
    "baseline_pct": 59.0,
    "mde_pp": 6.0,
    "sample_per_arm": 2100,
    "duration_days": 7,
    "guardrails": [
        "Checkout abandonment at or below 34%",
        "Refund rate does not rise more than 0.3 pp"
    ],
    "decision_rule": "Ship if lift >= 4 pp and guardrails hold; iterate if 1-4 pp; stop if negative or guardrail breach",
    "owner": "Growth PM",
    "assumptions": [
        "Traffic estimate 300 per arm per day holds",
        "Existing customers excluded from assignment"
    ],
    "deliverables": [
        "Completed experiment card",
        "Sample-size calculation",
        "Decision and rollout record"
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
        ('baseline plus MDE above 100 blocks', dict(g, baseline_pct=98.0, mde_pp=5.0), True),
        ('sample below 100 per arm blocks', dict(g, sample_per_arm=50), True),
        ('duration under 7 days blocks', dict(g, duration_days=5), True),
        ('missing owner blocks', dict(g, owner=""), True),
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
