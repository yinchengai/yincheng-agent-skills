#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""quality-engineering delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Input JSON fields:
  project       Project or release name
  baseline      Regression baseline numbers at the same setting before and
                after; must contain at least one digit
  dimensions    Review record by axis (at least 5 items); must cover the
                keywords correctness, security, performance, readability, tests
  gates         Release gate checklist (at least 4 items); must cover the
                keywords regression, canary, monitoring, rollback
  conclusion    Executable conclusion under stated assumptions
                (never "it depends", never "ship first and see")
  assumptions   Array of explicit assumptions used this round
  deliverables  Array of deliverables produced this round

Exit codes: 0 validation done (may contain notices); 1 bad arguments or input;
2 blocking issues present. Missing values are treated as "not filled" and never
turned into invented negative conclusions.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "quality-engineering"
AXIS_KEYWORDS = ("correct", "security", "performance", "readability", "test")
GATE_KEYWORDS = ("regression", "canary", "monitoring", "rollback")
PLACEHOLDER_CONCLUSIONS = (
    "it depends", "depends", "uncertain", "not sure", "TBD",
    "ship first and see", "let the user decide", "case by case",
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
        add(WARN, "project not filled", "project is missing; result uses the generic wording")

    base = txt("baseline")
    if not base:
        add(BLOCK, "baseline missing",
            "baseline is empty; register a baseline before the change and re-run on the same setting")
    elif not any(ch.isdigit() for ch in base):
        add(BLOCK, "baseline has no numbers",
            "baseline contains no measured value; state before and after numbers")

    dims = [str(x).strip() for x in arr("dimensions") if str(x).strip()]
    if len(dims) < 5:
        add(BLOCK, "review dimensions too few",
            "dimensions has %d item(s), all five review axes are required" % len(dims))
    joined = " ".join(dims).lower()
    miss_d = [k for k in AXIS_KEYWORDS if k not in joined]
    if miss_d:
        add(BLOCK, "review axes missing", "dimensions does not cover: %s" % ", ".join(miss_d))

    gates = [str(x).strip() for x in arr("gates") if str(x).strip()]
    if len(gates) < 4:
        add(BLOCK, "gate items too few",
            "gates has %d item(s), at least 4 are required (regression, canary, monitoring, rollback)" % len(gates))
    joined_g = " ".join(gates).lower()
    miss_g = [k for k in GATE_KEYWORDS if k not in joined_g]
    if miss_g:
        add(BLOCK, "gate blocks missing", "gates does not cover: %s" % ", ".join(miss_g))

    con = txt("conclusion")
    if not con:
        add(BLOCK, "conclusion missing", "conclusion is not provided")
    elif con.lower().strip(" .。") in PLACEHOLDER_CONCLUSIONS:
        add(BLOCK, "conclusion pushed back",
            "conclusion must not hand the judgment back with %r" % con)

    if not arr("assumptions"):
        add(WARN, "assumptions not marked",
            "assumptions is empty; inference and fact are not separated")
    if not arr("deliverables"):
        add(WARN, "deliverables not listed",
            "deliverables is empty; first-round output cannot be checked")
    return findings


def good_case():
    return {
        "project": "checkout 2.4.0 release (worked example)",
        "baseline": "Same regression setting: 48 passed / 0 failed before; 52 passed / 0 failed after; 4 tests added",
        "dimensions": [
            "correctness: boundary on coupon expiry and zero-quantity lines covered",
            "security: permission check on refund endpoint verified; no secrets in logs",
            "performance: no query inside loop; order list index hit confirmed",
            "readability: state names match the data model; one ambiguous name renamed",
            "tests: regression case added for the duplicate-submit defect",
        ],
        "gates": [
            "regression: main flows and impacted areas all passed",
            "canary: first batch 5% for 60 minutes",
            "monitoring: p95 latency, error rate and order-creation count wired",
            "rollback: previous build still runnable; revert steps 5 minutes; trigger after 5 minutes of errors",
        ],
        "conclusion": "Gate checklist fully ticked; release allowed under the stated assumptions",
        "assumptions": [
            "The regression baseline was captured on the same build configuration",
            "The rollback image for the previous version is still available",
        ],
        "deliverables": [
            "Test plan ranked by benefit",
            "Five-axis review record",
            "Defect root-cause record and regression evidence",
            "Gate checklist and rollback note",
        ],
    }


def selftest():
    g = good_case()
    cases = [
        ("compliant input has no blocking issue", g, False),
        ("missing baseline must block", {k: v for k, v in g.items() if k != "baseline"}, True),
        ("baseline without digits must block", dict(g, baseline="looks fine after the change"), True),
        ("fewer than 5 review axes must block",
         dict(g, dimensions=["correctness ok", "security ok", "performance ok", "readability ok"]), True),
        ("review missing security axis must block",
         dict(g, dimensions=["correctness ok", "performance ok", "readability ok", "tests ok",
                             "correctness again"]), True),
        ("fewer than 4 gate items must block",
         dict(g, gates=["regression passed", "canary 5%"]), True),
        ("gates missing rollback must block",
         dict(g, gates=["regression passed", "canary 5%", "monitoring wired", "regression again"]), True),
        ("missing conclusion must block", {k: v for k, v in g.items() if k != "conclusion"}, True),
        ("conclusion 'it depends' must block", dict(g, conclusion="it depends"), True),
        ("conclusion 'ship first and see' must block", dict(g, conclusion="ship first and see"), True),
        ("missing project only notices", {k: v for k, v in g.items() if k != "project"}, False),
        ("missing assumptions only notices", {k: v for k, v in g.items() if k != "assumptions"}, False),
        ("empty input must block", {}, True),
    ]
    failed = 0
    for name, data, expect_block in cases:
        f = validate(data)
        blocked = any(x[0] == BLOCK for x in f)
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
    except (OSError, ValueError) as e:
        print("Invalid input: %s" % e)
        return 1
    blocks = [x for x in findings if x[0] == BLOCK]
    notices = [x for x in findings if x[0] == WARN]
    print("%s: %d blocking, %d notice" % (TITLE, len(blocks), len(notices)))
    for lv, label, msg in findings:
        print("  [%s] %s: %s" % (lv, label, msg))
    for k in ("project", "baseline", "conclusion"):
        v = data.get(k)
        if v:
            print("  %s = %s" % (k, str(v)[:90]))
    return 2 if blocks else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
