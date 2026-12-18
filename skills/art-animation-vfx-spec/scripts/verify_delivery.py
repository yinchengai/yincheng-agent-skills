#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Animation and VFX spec delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Exit codes: 0 valid, 1 bad arguments or input, 2 blocking findings.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "Animation and VFX spec"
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

    caps = {"S": 32, "A": 96, "B": 64, "C": 160}
    anims = arr("animations")
    if not anims:
        add(BLOCK, "animations missing", "at least one animation required")
    for i, a in enumerate(anims):
        if not isinstance(a, dict):
            add(BLOCK, "animation not object", "animations[%d] must be an object" % i); continue
        if not str(a.get("name", "")).strip():
            add(BLOCK, "animation name missing", "animations[%d] needs a name" % i)
        if a.get("fps") not in (24, 30, 60):
            add(BLOCK, "animation fps invalid", "animations[%d].fps must be 24, 30 or 60" % i)
        if not isinstance(a.get("frames"), int) or a.get("frames") <= 0:
            add(BLOCK, "animation frames invalid", "animations[%d].frames must be an integer > 0" % i)
        if not isinstance(a.get("loop"), bool):
            add(BLOCK, "animation loop invalid", "animations[%d].loop must be boolean" % i)
        evs = a.get("events")
        if not isinstance(evs, list) or not evs:
            add(BLOCK, "animation events missing", "animations[%d].events must be non-empty" % i)
    vfx = arr("vfx")
    if not vfx:
        add(BLOCK, "vfx missing", "at least one VFX item required")
    for i, v in enumerate(vfx):
        if not isinstance(v, dict):
            add(BLOCK, "vfx not object", "vfx[%d] must be an object" % i); continue
        if not str(v.get("name", "")).strip():
            add(BLOCK, "vfx name missing", "vfx[%d] needs a name" % i)
        tier = v.get("tier")
        if tier not in caps:
            add(BLOCK, "vfx tier invalid", "vfx[%d].tier must be S, A, B or C" % i)
        p = v.get("particles")
        if not isinstance(p, int) or p <= 0:
            add(BLOCK, "particles invalid", "vfx[%d].particles must be a positive integer" % i)
        elif tier in caps and p > caps[tier]:
            add(BLOCK, "particles exceed tier cap", "vfx[%d] %s particles over %s cap %s" % (i, p, tier, caps[tier]))
        if not isinstance(v.get("draw_calls"), int) or v.get("draw_calls") <= 0:
            add(BLOCK, "draw_calls invalid", "vfx[%d].draw_calls must be > 0" % i)
        if not isinstance(v.get("lifetime_s"), (int, float)) or v.get("lifetime_s") <= 0:
            add(BLOCK, "lifetime_s invalid", "vfx[%d].lifetime_s must be > 0" % i)
    return findings


def good_case():
    return {
    "project": "hero combat animation and VFX spec",
    "basis": "30 fps action mobile; animation/vfx rulebook v1.0.1",
    "checks": [
        "Action phases listed with frame ranges",
        "Frame events placed on exact frames",
        "Sprite pivot and padding checked",
        "VFX tiers within particle ceilings"
    ],
    "evidence": [
        "Attack A frames 0-20, events hit_open at 7 and hit_close at 10",
        "Hit spark S: 24 particles, 1 draw call, 0.25 s; Ultimate A: 92 particles, 2 draw calls, 1.1 s"
    ],
    "conclusion": "Approve animation table and VFX tiers; reduce ultimate coverage before device test",
    "animations": [
        {
            "name": "attack_a",
            "fps": 30,
            "frames": 21,
            "loop": False,
            "events": [
                "anim_start",
                "hit_open",
                "hit_close",
                "anim_end"
            ]
        },
        {
            "name": "run",
            "fps": 30,
            "frames": 20,
            "loop": True,
            "events": [
                "footstep_l",
                "footstep_r"
            ]
        }
    ],
    "vfx": [
        {
            "name": "hit_spark",
            "tier": "S",
            "particles": 24,
            "draw_calls": 1,
            "lifetime_s": 0.25
        },
        {
            "name": "ultimate_burst",
            "tier": "A",
            "particles": 92,
            "draw_calls": 2,
            "lifetime_s": 1.1
        }
    ],
    "assumptions": [
        "30 fps mobile action target assumed"
    ],
    "deliverables": [
        "Animation table",
        "Event list",
        "VFX spec table"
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
        ('invalid fps blocks', dict(g, animations=[dict(g["animations"][0], fps=25)]), True),
        ('animation without events blocks', dict(g, animations=[dict(g["animations"][0], events=[])]), True),
        ('particles over tier cap block', dict(g, vfx=[dict(g["vfx"][0], particles=40)]), True),
        ('unknown VFX tier blocks', dict(g, vfx=[dict(g["vfx"][0], tier="X")]), True),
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
