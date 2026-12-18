#!/usr/bin/env python3
"""Asset budget check for cross-engine handoff (standard library only).

Usage: python scripts/asset_budget.py [--selftest] | <input.json>
Exit codes: 0 valid, 1 bad args/input, 2 over budget.
"""
import json
import sys


def check(data):
    out = []
    allowed = ("Unity", "Unreal", "Godot", "Cocos")
    for t in data.get("targets", []) if isinstance(data, dict) else []:
        if t not in allowed:
            out.append("invalid target: %s" % t)
    b = data.get("budgets") if isinstance(data, dict) else None
    if not isinstance(b, dict) or not all(isinstance(b.get(k), (int, float)) and b.get(k) > 0 for k in ("triangles", "texture_mb", "draw_calls")):
        out.append("budgets must define positive triangles, texture_mb, draw_calls")
        return out
    for i, a in enumerate(data.get("assets", []) if isinstance(data, dict) else []):
        if not isinstance(a, dict) or not str(a.get("name", "")).strip():
            out.append("assets[%d] needs a name" % i); continue
        for k in ("triangles", "texture_mb", "draw_calls"):
            v = a.get(k)
            if not isinstance(v, (int, float)) or v < 0:
                out.append("assets[%d].%s invalid" % (i, k))
            elif v > b[k]:
                out.append("assets[%d] %s %s > budget %s" % (i, k, v, b[k]))
    return out


def selftest():
    g = {"targets": ["Unity", "Godot"], "budgets": {"triangles": 12000, "texture_mb": 24.0, "draw_calls": 8}, "assets": [{"name": "SK_Hero_A", "triangles": 11840, "texture_mb": 18.5, "draw_calls": 6}]}
    cases = [
        ("valid fixture", g, True),
        ("invalid target", dict(g, targets=["Unity", "CryEngine"]), False),
        ("triangles over", dict(g, assets=[dict(g["assets"][0], triangles=13000)]), False),
        ("texture over", dict(g, assets=[dict(g["assets"][0], texture_mb=30)]), False),
        ("draw calls over", dict(g, assets=[dict(g["assets"][0], draw_calls=10)]), False),
        ("missing budgets", {"assets": g["assets"]}, False),
        ("zero budget", dict(g, budgets={"triangles": 0, "texture_mb": 1, "draw_calls": 1}), False),
        ("unnamed asset", dict(g, assets=[{"triangles": 10, "texture_mb": 1, "draw_calls": 1}]), False),
    ]
    failed = 0
    for nm, data, ok_exp in cases:
        ok = (len(check(data)) == 0) == ok_exp
        failed += 0 if ok else 1
        print(("[PASS] " if ok else "[FAIL] ") + nm)
    print("selftest %d cases, %d failed" % (len(cases), failed))
    return 1 if failed else 0


def main(argv):
    if len(argv) == 2 and argv[1] == "--selftest":
        return selftest()
    if len(argv) != 2:
        print("Usage: python scripts/asset_budget.py --selftest | <input.json>"); return 1
    try:
        data = json.load(open(argv[1], encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        print("Invalid input: %s" % exc); return 1
    iss = check(data)
    print("asset budget: %d issue(s)" % len(iss))
    for x in iss:
        print("  [blocking] " + x)
    return 2 if iss else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
