#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Visual consistency governance delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Exit codes: 0 valid, 1 bad arguments or input, 2 blocking findings.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "Visual consistency governance"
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

    dims = data.get("dimensions")
    weights = data.get("weights")
    keys = ("c1", "c2", "c3", "c4", "c5", "c6")
    dims_ok = isinstance(dims, dict) and all(isinstance(dims.get(k), (int, float)) and 0 <= dims.get(k) <= 4 for k in keys)
    if not isinstance(dims, dict):
        add(BLOCK, "dimensions missing", "six dimensions c1-c6 required")
    elif not dims_ok:
        add(BLOCK, "dimension values invalid", "each c1-c6 must be between 0 and 4")
    weights_ok = isinstance(weights, dict) and all(isinstance(weights.get(k), (int, float)) and weights.get(k) > 0 for k in keys)
    if not isinstance(weights, dict):
        add(BLOCK, "weights missing", "six weights c1-c6 required")
    elif not weights_ok:
        add(BLOCK, "weight values invalid", "each weight must be > 0")
    else:
        if abs(sum(weights[k] for k in keys) - 1.0) > 0.01:
            add(BLOCK, "weights do not sum to 1", "sum %.3f must be within 0.01 of 1.0" % sum(weights[k] for k in keys))
        if weights["c1"] < 0.20:
            add(BLOCK, "c1 weight below 0.20", "character identity weight must be at least 0.20")
    ws = data.get("weighted_score")
    if not isinstance(ws, (int, float)) or not (0 <= ws <= 4):
        add(BLOCK, "weighted_score invalid", "must be between 0 and 4")
    elif dims_ok and weights_ok:
        expected = sum(dims[k] * weights[k] for k in keys)
        if abs(expected - ws) > 0.05:
            add(BLOCK, "weighted_score mismatch", "expected %.2f, got %.2f" % (expected, ws))
    verdict = data.get("verdict")
    if verdict not in ("pass", "conditional", "rework"):
        add(BLOCK, "verdict invalid", "must be pass, conditional or rework")
    om = data.get("open_major")
    if not isinstance(om, int) or om < 0:
        add(BLOCK, "open_major invalid", "must be an integer >= 0")
    if verdict == "pass":
        if (isinstance(om, int) and om > 0) or (dims_ok and any(dims[k] < 3 for k in keys)):
            add(BLOCK, "pass with open major or low dimension", "pass requires open_major=0 and all dimensions >= 3")
    return findings


def good_case():
    return {
    "project": "episode-04 four-shot dialogue review",
    "basis": "Reference pack v3.1; consistency rulebook v1.0.2",
    "checks": [
        "Six dimensions scored per shot",
        "Weights sum to 1.0 with C1 >= 0.20",
        "Rework triggers applied",
        "Recheck covers shared assets and adjacent cuts"
    ],
    "evidence": [
        "Scores c1=4, c2=3, c3=2, c4=4, c5=3, c6=4; weighted 3.40",
        "Two D2 on c2 and c3 plus low C3 light continuity"
    ],
    "conclusion": "Rework c3 lighting flip and c2 cuff; recheck shots from same setup and adjacent cuts",
    "dimensions": {
        "c1": 4,
        "c2": 3,
        "c3": 2,
        "c4": 4,
        "c5": 3,
        "c6": 4
    },
    "weights": {
        "c1": 0.25,
        "c2": 0.15,
        "c3": 0.15,
        "c4": 0.15,
        "c5": 0.15,
        "c6": 0.15
    },
    "weighted_score": 3.4,
    "verdict": "rework",
    "open_major": 1,
    "assumptions": [
        "C3 score 2 is triggered by key light switching sides in reverse shot"
    ],
    "deliverables": [
        "Dimension score table",
        "Rework ticket list",
        "Sign-off report"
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
        ('weights not summing to 1 block', dict(g, weights=dict(g["weights"], c1=0.30)), True),
        ('weighted score mismatch blocks', dict(g, weighted_score=4.0), True),
        ('pass with open major blocks', dict(g, verdict="pass", open_major=1), True),
        ('missing dimension blocks', dict(g, dimensions={k: v for k, v in g["dimensions"].items() if k != "c3"}), True),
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
