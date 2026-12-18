#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cross-engine art handoff delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Exit codes: 0 valid, 1 bad arguments or input, 2 blocking findings.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "Cross-engine art handoff"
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

    allowed = ("Unity", "Unreal", "Godot", "Cocos")
    targets = arr("targets")
    if not targets:
        add(BLOCK, "targets missing", "at least one target engine required")
    for t in targets:
        if t not in allowed:
            add(BLOCK, "target invalid: %s" % t, "target must be Unity, Unreal, Godot or Cocos")
    budgets = data.get("budgets")
    if not isinstance(budgets, dict) or not all(isinstance(budgets.get(k), (int, float)) and budgets.get(k) > 0 for k in ("triangles", "texture_mb", "draw_calls")):
        add(BLOCK, "budgets invalid", "budgets needs positive triangles, texture_mb and draw_calls")
        budgets = None
    assets = arr("assets")
    if not assets:
        add(BLOCK, "assets missing", "at least one asset required")
    for i, a in enumerate(assets):
        if not isinstance(a, dict) or not str(a.get("name", "")).strip():
            add(BLOCK, "asset invalid", "assets[%d] needs a name" % i); continue
        for k in ("triangles", "texture_mb", "draw_calls"):
            v = a.get(k)
            if not isinstance(v, (int, float)) or v < 0 or (k != "texture_mb" and v <= 0):
                add(BLOCK, "asset %s invalid" % k, "assets[%d].%s invalid" % (i, k))
            elif budgets and v > budgets[k]:
                add(BLOCK, "asset exceeds %s budget" % k, "assets[%d] %s > budget %s" % (i, v, budgets[k]))
    return findings


def good_case():
    return {
    "project": "hero and crate handoff pack",
    "basis": "Unity 2022 LTS and Godot 4; mobile mid-tier 60 fps; illustrative fixture",
    "checks": [
        "One DCC source exported with engine presets",
        "Three-asset smoke test on both engines",
        "Budgets compared actual vs limit",
        "Manifest and provenance rows complete"
    ],
    "evidence": [
        "SK_Hero_A 11,840 tris, 18.5 MB textures, 6 draw calls against 12,000 / 24 / 8",
        "SM_Crate_A 3,980 tris, 2.5 MB textures, 1 draw call"
    ],
    "conclusion": "Accept the pack for both engines; replace missing provenance row for one texture before release",
    "targets": [
        "Unity",
        "Godot"
    ],
    "assets": [
        {
            "name": "SK_Hero_A",
            "triangles": 11840,
            "texture_mb": 18.5,
            "draw_calls": 6
        },
        {
            "name": "SM_Crate_A",
            "triangles": 3980,
            "texture_mb": 2.5,
            "draw_calls": 1
        }
    ],
    "budgets": {
        "triangles": 12000,
        "texture_mb": 24.0,
        "draw_calls": 8
    },
    "assumptions": [
        "Mobile mid-tier tier values are starting points until device test"
    ],
    "deliverables": [
        "Export matrix",
        "Asset budget sheet",
        "Acceptance checklist"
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
        ('invalid target engine blocks', dict(g, targets=["Unity", "CryEngine"]), True),
        ('triangle over budget blocks', dict(g, assets=[dict(g["assets"][0], triangles=15000)]), True),
        ('texture memory over budget blocks', dict(g, assets=[dict(g["assets"][0], texture_mb=30)]), True),
        ('draw calls over budget blocks', dict(g, assets=[dict(g["assets"][0], draw_calls=12)]), True),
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
