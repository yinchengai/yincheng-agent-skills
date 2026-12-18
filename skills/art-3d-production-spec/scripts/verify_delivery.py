#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""3D production spec delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Exit codes: 0 valid, 1 bad arguments or input, 2 blocking findings.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "3D production spec"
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

    assets = arr("assets")
    if not assets:
        add(BLOCK, "assets missing", "at least one asset object required")
    for i, a in enumerate(assets):
        if not isinstance(a, dict):
            add(BLOCK, "asset not object", "assets[%d] must be an object" % i); continue
        nm = str(a.get("name", "")).strip()
        if not (nm.startswith("SM_") or nm.startswith("SK_")):
            add(BLOCK, "asset name prefix invalid", "assets[%d].name must start SM_ or SK_" % i)
        tri, bud = a.get("triangles"), a.get("budget")
        if not isinstance(tri, (int, float)) or tri <= 0 or not isinstance(bud, (int, float)) or bud <= 0:
            add(BLOCK, "triangle values invalid", "assets[%d] needs positive triangles and budget" % i)
        elif tri > bud:
            add(BLOCK, "triangle budget exceeded", "assets[%d] %s > budget %s" % (i, tri, bud))
        td = a.get("texel_density")
        if not isinstance(td, (int, float)) or td <= 0:
            add(BLOCK, "texel_density invalid", "assets[%d].texel_density must be > 0" % i)
        if not isinstance(a.get("lod_count"), int) or a.get("lod_count") < 1:
            add(BLOCK, "lod_count invalid", "assets[%d].lod_count must be >= 1" % i)
        if not isinstance(a.get("collision_hull_count"), int) or a.get("collision_hull_count") < 1:
            add(BLOCK, "collision_hull_count invalid", "assets[%d] needs at least one collision proxy" % i)
    return findings


def good_case():
    return {
    "project": "mobile prop pack spec review",
    "basis": "Mobile tier, Unity target; model-spec v1.0.2",
    "checks": [
        "Triangle budget checked per asset",
        "Naming follows SM_/SK_ prefix",
        "Each asset has at least one LOD",
        "Collision proxy delivered separately"
    ],
    "evidence": [
        "SM_Crate_A 3,980 / 4,000 triangles; texel 290 px/m; 3 LODs; 2 hulls",
        "SK_Hero_A 11,840 / 12,000 triangles; texel 540 px/m; 4 LODs; 1 capsule"
    ],
    "conclusion": "Approve both assets; fix hero texel density note before final export",
    "assets": [
        {
            "name": "SM_Crate_A",
            "triangles": 3980,
            "budget": 4000,
            "texel_density": 290,
            "lod_count": 3,
            "collision_hull_count": 2
        },
        {
            "name": "SK_Hero_A",
            "triangles": 11840,
            "budget": 12000,
            "texel_density": 540,
            "lod_count": 4,
            "collision_hull_count": 1
        }
    ],
    "assumptions": [
        "Mobile mid-tier target assumed; counts are illustrative"
    ],
    "deliverables": [
        "Spec table",
        "Review checklist",
        "Handoff manifest"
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
        ('asset over budget blocks', dict(g, assets=[dict(g["assets"][0], triangles=4200)]), True),
        ('missing SM_/SK_ prefix blocks', dict(g, assets=[dict(g["assets"][0], name="Crate_A")]), True),
        ('zero collision hulls blocks', dict(g, assets=[dict(g["assets"][0], collision_hull_count=0)]), True),
        ('zero texel density blocks', dict(g, assets=[dict(g["assets"][0], texel_density=0)]), True),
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
