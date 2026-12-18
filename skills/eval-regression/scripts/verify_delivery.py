#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""eval-regression delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Input JSON fields:
  project        Project or eval set name
  baseline       Baseline pass rate before the change; must contain a number
  current        Current pass rate after the change; must contain a number
                 and may not be below baseline
  cases          Case coverage record (at least 3 items); must cover the
                 keywords positive, negative and boundary
  new_failures   Array of newly failing case ids; must be empty to pass
  conclusion     Executable conclusion under stated assumptions
  assumptions    Array of explicit assumptions used this round
  deliverables   Array of deliverables produced this round

Exit codes: 0 validation done (may contain notices); 1 bad arguments or input;
2 blocking issues present. Missing values are treated as "not filled" and never
turned into invented negative conclusions.
"""
import json
import re
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "eval-regression"
CASE_KEYWORDS = ("positive", "negative", "boundary")
PLACEHOLDER_CONCLUSIONS = (
    "it depends", "depends", "uncertain", "not sure", "TBD",
    "let the user decide", "case by case",
)
NUM_RE = re.compile(r"\d+(?:\.\d+)?")


def first_number(text):
    m = NUM_RE.search(str(text or ""))
    return float(m.group(0)) if m else None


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

    base_txt, cur_txt = txt("baseline"), txt("current")
    base_v, cur_v = first_number(base_txt), first_number(cur_txt)
    if not base_txt:
        add(BLOCK, "baseline missing", "baseline is empty; record the pass rate before the change")
    elif base_v is None:
        add(BLOCK, "baseline has no number", "baseline contains no numeric pass rate")
    if not cur_txt:
        add(BLOCK, "current missing", "current is empty; record the pass rate after the change")
    elif cur_v is None:
        add(BLOCK, "current has no number", "current contains no numeric pass rate")
    if base_v is not None and cur_v is not None and cur_v < base_v:
        add(BLOCK, "pass rate below baseline",
            "current %.1f is below baseline %.1f; the gate rejects a pass-rate drop" % (cur_v, base_v))

    cases = [str(x).strip() for x in arr("cases") if str(x).strip()]
    if len(cases) < 3:
        add(BLOCK, "cases too few",
            "cases has %d item(s), positive, negative and boundary are all required" % len(cases))
    joined = " ".join(cases).lower()
    miss = [k for k in CASE_KEYWORDS if k not in joined]
    if miss:
        add(BLOCK, "case types missing", "cases does not cover: %s" % ", ".join(miss))

    nf = [str(x).strip() for x in arr("new_failures") if str(x).strip()]
    if nf:
        add(BLOCK, "new failing cases present",
            "new_failures lists %d case(s): %s; the gate requires zero new failures" % (len(nf), ", ".join(nf)))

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
        "project": "support assistant eval set 2.1.0 (worked example)",
        "baseline": "82.0% (41/50 cases passed before the prompt change)",
        "current": "86.0% (43/50 cases passed after the prompt change)",
        "cases": [
            "positive: 4 cases on refund, SLA, rate limit and retention facts",
            "negative: 4 cases on missing input, superseded policy, legal opinion, skipped verification",
            "boundary: 4 cases on 14-day edge, business-day edge, tool failure, small sample",
        ],
        "new_failures": [],
        "conclusion": "Gate passed: current 86.0% is above baseline 82.0% with zero new failures; submit for review",
        "assumptions": [
            "Before and after runs used the same dataset version 2.1.0 and the same model settings",
            "A real platform eval was not run; only the local dataset structure check ran",
        ],
        "deliverables": [
            "Scorecard and dataset version record",
            "Regression report with baseline/current pass rate",
            "Per-case scores and new-failure list",
            "Script self-check output",
        ],
    }


def selftest():
    g = good_case()
    cases = [
        ("compliant input has no blocking issue", g, False),
        ("missing baseline must block", {k: v for k, v in g.items() if k != "baseline"}, True),
        ("baseline without number must block", dict(g, baseline="about the same as last time"), True),
        ("missing current must block", {k: v for k, v in g.items() if k != "current"}, True),
        ("current without number must block", dict(g, current="slightly better"), True),
        ("current below baseline must block", dict(g, current="78.0% (39/50)"), True),
        ("fewer than 3 cases must block", dict(g, cases=["positive: one", "negative: one"]), True),
        ("missing boundary case must block",
         dict(g, cases=["positive: a", "negative: b", "positive: c"]), True),
        ("non-empty new_failures must block", dict(g, new_failures=["B02"]), True),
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
    for k in ("project", "baseline", "current", "conclusion"):
        v = data.get(k)
        if v:
            print("  %s = %s" % (k, str(v)[:90]))
    return 2 if blocks else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
