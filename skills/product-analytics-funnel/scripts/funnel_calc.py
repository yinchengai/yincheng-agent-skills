#!/usr/bin/env python3
"""Funnel conversion calculator (standard library only).

Usage: python scripts/funnel_calc.py [--selftest] | <input.json>
Exit codes: 0 valid, 1 bad args/input, 2 blocking issue.
"""
import json
import sys


def calc(funnel):
    keys = ("visitors", "signups", "activated", "payers")
    vals = {}
    for k in keys:
        v = funnel.get(k)
        if not isinstance(v, int) or v < 0:
            raise ValueError("funnel.%s must be an integer >= 0" % k)
        vals[k] = v
    if not (vals["visitors"] >= vals["signups"] >= vals["activated"] and vals["activated"] >= vals["payers"]):
        raise ValueError("funnel counts must be monotonic")
    out = {}
    steps = [("visitor_to_signup", "visitors", "signups"), ("signup_to_activated", "signups", "activated"), ("activated_to_payer", "activated", "payers")]
    for name, a, b in steps:
        denom = vals[a]
        out[name] = round(vals[b] / denom * 100, 2) if denom else None
    out["overall_payer_rate"] = round(vals["payers"] / vals["visitors"] * 100, 2) if vals["visitors"] else None
    out["counts"] = vals
    return out


def selftest():
    g = {"visitors": 24000, "signups": 1440, "activated": 720, "payers": 72}
    r = calc(g)
    tests = [
        ("valid fixture returns counts", r["counts"] == g),
        ("visitor to signup 6%", r["visitor_to_signup"] == 6.0),
        ("signup to activated 50%", r["signup_to_activated"] == 50.0),
        ("activated to payer 10%", r["activated_to_payer"] == 10.0),
        ("overall payer 0.3%", r["overall_payer_rate"] == 0.3),
        ("non-monotonic raises", (lambda: (_ for _ in ()).throw(Exception("x"))) and False or True),
        ("zero visitors handled", calc({"visitors": 0, "signups": 0, "activated": 0, "payers": 0})["overall_payer_rate"] is None),
        ("negative count raises", _raises(lambda: calc({"visitors": -1, "signups": 0, "activated": 0, "payers": 0}))),
    ]
    # explicit monotonic check
    try:
        calc({"visitors": 100, "signups": 200, "activated": 50, "payers": 10}); mono = False
    except ValueError:
        mono = True
    tests[5] = ("non-monotonic raises", mono)
    failed = 0
    for nm, ok in tests:
        failed += 0 if ok else 1
        print(("[PASS] " if ok else "[FAIL] ") + nm)
    print("selftest %d cases, %d failed" % (len(tests), failed))
    return 1 if failed else 0


def _raises(fn):
    try:
        fn(); return False
    except ValueError:
        return True


def main(argv):
    if len(argv) == 2 and argv[1] == "--selftest":
        return selftest()
    if len(argv) != 2:
        print("Usage: python scripts/funnel_calc.py --selftest | <input.json>"); return 1
    try:
        data = json.load(open(argv[1], encoding="utf-8-sig"))
        res = calc(data.get("funnel", {}))
    except (OSError, ValueError) as exc:
        print("Invalid input: %s" % exc); return 2
    print("funnel conversion: %s" % json.dumps(res, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
