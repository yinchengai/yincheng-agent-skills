#!/usr/bin/env python3
"""Valuation report structure and bridge check (standard library only).

Usage: python scripts/check_report.py [--selftest] | <input.json>
Exit codes: 0 valid, 1 bad args/input, 2 blocking issue.
"""
import json
import sys


def check(data):
    out = []
    chapters = [c for c in (data.get("chapters", []) if isinstance(data, dict) else []) if str(c).strip()]
    if len(chapters) < 6:
        out.append("at least 6 chapters required")
    ex = data.get("exhibits", []) if isinstance(data, dict) else []
    if not isinstance(ex, list) or len(ex) < 4:
        out.append("at least 4 exhibits required")
    else:
        for i, e in enumerate(ex):
            if not isinstance(e, dict) or not all(str(e.get(k, "")).strip() for k in ("number", "title", "unit", "source")):
                out.append("exhibits[%d] needs number, title, unit, source" % i)
    b = data.get("bridge") if isinstance(data, dict) else None
    if not isinstance(b, dict):
        out.append("bridge missing"); return out
    for k in ("enterprise_value", "debt", "cash", "equity_value", "shares_millions"):
        if not isinstance(b.get(k), (int, float)) or b.get(k) < 0:
            out.append("bridge.%s must be a non-negative number" % k)
    if all(isinstance(b.get(k), (int, float)) for k in ("enterprise_value", "debt", "cash", "equity_value")):
        if abs((b["enterprise_value"] - b["debt"] + b["cash"]) - b["equity_value"]) > max(0.01, abs(b["enterprise_value"]) * 0.01):
            out.append("equity_value must equal EV - debt + cash within 1%")
    if isinstance(b.get("shares_millions"), (int, float)) and b["shares_millions"] <= 0:
        out.append("shares_millions must be > 0")
    return out


def selftest():
    g = {"chapters": ["Conclusion", "Company", "Industry", "Framework", "Model", "Financials", "Risks"], "exhibits": [{"number": i, "title": "Exhibit %d" % i, "unit": "USD millions", "source": "Model"} for i in range(1, 5)], "bridge": {"enterprise_value": 542.7, "debt": 80.0, "cash": 50.0, "equity_value": 512.7, "shares_millions": 19.24}}
    cases = [
        ("valid fixture", g, True),
        ("few chapters", dict(g, chapters=["Intro", "Model", "Conclusion"]), False),
        ("too few exhibits", dict(g, exhibits=g["exhibits"][:3]), False),
        ("exhibit missing source", dict(g, exhibits=[dict(g["exhibits"][0], source="")]), False),
        ("bridge mismatch", dict(g, bridge=dict(g["bridge"], equity_value=530.0)), False),
        ("zero shares", dict(g, bridge=dict(g["bridge"], shares_millions=0)), False),
        ("missing bridge", {k: v for k, v in g.items() if k != "bridge"}, False),
        ("negative debt", dict(g, bridge=dict(g["bridge"], debt=-1.0)), False),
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
        print("Usage: python scripts/check_report.py --selftest | <input.json>"); return 1
    try:
        data = json.load(open(argv[1], encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        print("Invalid input: %s" % exc); return 1
    iss = check(data)
    print("report check: %d issue(s)" % len(iss))
    for x in iss:
        print("  [blocking] " + x)
    return 2 if iss else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
