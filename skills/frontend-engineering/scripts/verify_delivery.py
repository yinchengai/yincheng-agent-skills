#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""frontend-engineering delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Input JSON fields:
  project       Page or app name
  baseline      Measured before/after performance numbers at the same device
                and network; must contain at least one digit
  states        Array of per-page state checklist entries; across the entries
                all four keywords loading, empty, error, success must appear
  matrix        Array of compatibility targets verified (browser/device/input)
  conclusion    Executable conclusion under stated assumptions (never "it depends")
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
TITLE = "frontend-engineering"
STATE_KEYWORDS = ("loading", "empty", "error", "success")
PLACEHOLDER_CONCLUSIONS = (
    "it depends", "depends", "uncertain", "not sure", "TBD",
    "let the user decide", "case by case",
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
            "baseline is empty; performance claims need measured before/after numbers")
    elif not any(ch.isdigit() for ch in base):
        add(BLOCK, "baseline has no numbers",
            "baseline contains no measured value; state before and after numbers")

    states = [str(x).strip() for x in arr("states") if str(x).strip()]
    if len(states) < 4:
        add(BLOCK, "states too few",
            "states has %d item(s), at least 4 required (loading, empty, error, success)" % len(states))
    joined = " ".join(states).lower()
    missing = [k for k in STATE_KEYWORDS if k not in joined]
    if missing:
        add(BLOCK, "state keywords missing",
            "states does not cover: %s" % ", ".join(missing))

    matrix = [x for x in arr("matrix") if str(x).strip()]
    if not matrix:
        add(BLOCK, "matrix missing",
            "matrix is empty; no compatibility promise without verified targets")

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
        "project": "checkout page (worked example)",
        "baseline": "Same device and throttled network: LCP 3.4s -> 2.1s; initial bundle 812 KB -> 540 KB",
        "states": [
            "checkout: loading - skeleton rows match final layout",
            "checkout: empty - cart empty copy plus a browse button",
            "checkout: error - 'Load failed' with Retry and Back actions",
            "checkout: success - order confirmation with tracking entry",
        ],
        "matrix": [
            "Chrome 120 / Windows 11 / mouse",
            "Safari 16 / iOS 17 / touch",
            "360px viewport width / touch",
        ],
        "conclusion": "Under the stated assumptions, ship the checkout refactor once the release checklist passes",
        "assumptions": [
            "Baseline was measured on the same throttled profile as the re-test",
            "The compatibility matrix was confirmed by the requester",
        ],
        "deliverables": [
            "State ownership map",
            "Before/after performance comparison",
            "Per-page state checklist",
            "Release readiness table",
        ],
    }


def selftest():
    g = good_case()
    cases = [
        ("compliant input has no blocking issue", g, False),
        ("missing baseline must block", {k: v for k, v in g.items() if k != "baseline"}, True),
        ("baseline without digits must block", dict(g, baseline="should be faster now"), True),
        ("fewer than 4 states must block", dict(g, states=["checkout: loading", "checkout: error"]), True),
        ("states missing empty keyword must block",
         dict(g, states=["loading skeleton", "error retry", "success page", "another loading note"]), True),
        ("empty matrix must block", dict(g, matrix=[]), True),
        ("missing conclusion must block", {k: v for k, v in g.items() if k != "conclusion"}, True),
        ("conclusion 'it depends' must block", dict(g, conclusion="it depends"), True),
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
