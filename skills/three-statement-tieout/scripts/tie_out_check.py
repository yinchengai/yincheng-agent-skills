#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Three-statement tie-out checker (standard library only).

Usage:
  python tie_out_check.py <input.json>
  python tie_out_check.py --selftest

Input contract: references/input-contract.md; sample: scripts/sample_input.json.
When the user gives only natural language, the caller assembles the contract data,
fills gaps by assumption and labels them; never stop and wait for the user.

Exit codes: 0 pass / 2 bad usage or unreadable file / 3 field errors or failed rules
"""
import json
import sys

FIELD_SPEC = {
    "assets": {"type": "number"},
    "liabilities": {"type": "number"},
    "equity": {"type": "number"},
    "net_profit": {"type": "number"},
    "closing_cash": {"type": "number"},
    "cf_closing_cash": {"type": "number"},
}

RULES = [
    {"id": "R1", "desc": "Assets equal liabilities plus owners' equity",
     "kind": "sum_eq", "addends": ["liabilities", "equity"], "total": "assets", "tol": 0.01},
    {"id": "R2", "desc": "Balance-sheet closing cash equals cash-flow closing cash",
     "kind": "sum_eq", "addends": ["cf_closing_cash"], "total": "closing_cash", "tol": 0.01},
    {"id": "R3", "desc": "Report items are non-negative (except items allowed negative)",
     "kind": "non_negative",
     "keys": ["assets", "liabilities", "equity", "closing_cash", "cf_closing_cash"]},
]


def load(path):
    with open(path, encoding="utf-8-sig") as fh:
        return json.load(fh)


def check_fields(data):
    errs, warns = [], []
    for name, spec in FIELD_SPEC.items():
        t = spec["type"]
        req = spec.get("required", True)
        if name not in data:
            (errs if req else warns).append("missing field: %s" % name)
            continue
        v = data[name]
        if t == "number":
            try:
                float(v)
            except Exception:
                errs.append("field %s must be a number, got: %r" % (name, v))
        elif t == "list":
            if not isinstance(v, list):
                errs.append("field %s must be an array, got: %r" % (name, v))
            elif spec.get("min_len") is not None and len(v) < spec["min_len"]:
                errs.append("field %s needs at least %d items, got %d" % (name, spec["min_len"], len(v)))
        elif t == "string":
            if not isinstance(v, str) or not v.strip():
                errs.append("field %s must be a non-empty string" % name)
        elif t == "enum":
            if v not in spec["values"]:
                errs.append("field %s must be one of %s, got: %r" % (name, spec["values"], v))
    return errs, warns


def num(data, key, default=0.0):
    try:
        return float(data.get(key, default))
    except Exception:
        return default


def check_rules(data):
    out = []
    for r in RULES:
        kind, rid, desc = r["kind"], r["id"], r["desc"]
        if kind == "sum_eq":
            left = sum(num(data, k) for k in r["addends"])
            total = num(data, r["total"])
            ok = abs(left - total) <= r.get("tol", 0.51)
            out.append((rid, desc, ok, "sum %.2f vs expected %.2f" % (left, total)))
        elif kind == "non_negative":
            bad = [k for k in r["keys"] if num(data, k) < 0]
            out.append((rid, desc, not bad, "negative fields: " + (", ".join(bad) if bad else "none")))
        else:
            out.append((rid, desc, None, "unknown rule kind"))
    return out


def selftest():
    good = {"assets": 1286400.0, "liabilities": 520000.0, "equity": 766400.0,
            "net_profit": 128400.0, "closing_cash": 236800.0, "cf_closing_cash": 236800.0}
    ok = fail = 0

    def expect(tag, cond, extra=""):
        nonlocal ok, fail
        if cond:
            ok += 1
            print("[PASS] %s" % tag)
        else:
            fail += 1
            print("[FAIL] %s %s" % (tag, extra))

    errs, warns = check_fields(good)
    expect("good sample has no field errors", not errs and not warns, str(errs))
    rules = {rid: passed for rid, _, passed, _ in check_rules(good)}
    expect("good sample passes R1", rules["R1"] is True)
    expect("good sample passes R2", rules["R2"] is True)
    expect("good sample passes R3", rules["R3"] is True)
    bad1 = dict(good, assets=1290000.0)
    r1 = {rid: passed for rid, _, passed, _ in check_rules(bad1)}
    expect("assets off by 3600 fails R1", r1["R1"] is False)
    expect("R2 still passes with cash unchanged", r1["R2"] is True)
    bad2 = dict(good, equity=-1000.0)
    r2 = {rid: passed for rid, _, passed, _ in check_rules(bad2)}
    expect("negative equity fails R3", r2["R3"] is False)
    missing = {k: v for k, v in good.items() if k != "cf_closing_cash"}
    errs2, _ = check_fields(missing)
    expect("missing cf_closing_cash is a field error", bool(errs2), str(errs2))
    bad3 = dict(good, assets="n/a")
    errs3, _ = check_fields(bad3)
    expect("non-numeric assets is a field error", bool(errs3), str(errs3))
    print("-- %d/%d passed" % (ok, ok + fail))
    return 0 if fail == 0 else 3


def main(argv):
    if len(argv) == 1 and argv[0] == "--selftest":
        return selftest()
    if len(argv) != 1:
        print("Usage: python tie_out_check.py <input.json> | --selftest")
        return 2
    try:
        data = load(argv[0])
    except FileNotFoundError:
        print("[FAIL] input file not found: %s" % argv[0])
        return 2
    except json.JSONDecodeError as e:
        print("[FAIL] JSON parse failed: %s" % e)
        return 2

    errs, warns = check_fields(data)
    print("=== field check ===")
    for w in warns:
        print("  [WARN] " + w)
    for e in errs:
        print("  [FAIL] " + e)
    if not errs and not warns:
        print("  fields complete")

    print("=== rule check ===")
    fails = 0
    for rid, desc, ok, detail in check_rules(data):
        if ok is None:
            print("  [SKIP] %s %s -- %s" % (rid, desc, detail))
        elif ok:
            print("  [PASS] %s %s -- %s" % (rid, desc, detail))
        else:
            fails += 1
            print("  [FAIL] %s %s -- %s" % (rid, desc, detail))

    print("=== conclusion ===")
    print("field errors %d, failed rules %d" % (len(errs), fails))
    return 3 if (errs or fails) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
