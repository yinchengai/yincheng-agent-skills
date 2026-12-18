#!/usr/bin/env python3
"""Valuation input check (standard library only).

Usage: python scripts/check_inputs.py [--selftest] | <input.json>
Exit codes: 0 valid, 1 bad args/input, 2 blocking issue.
"""
import json
import sys


def check(data):
    out = []
    rev = data.get("revenue_forecast") if isinstance(data, dict) else None
    if not isinstance(rev, list) or len(rev) < 3 or not all(isinstance(x, (int, float)) and x > 0 for x in rev):
        out.append("revenue_forecast needs at least 3 positive numbers")
    peers = data.get("peer_multiples") if isinstance(data, dict) else None
    if not isinstance(peers, list) or len(peers) < 3 or not all(isinstance(x, (int, float)) and x > 0 for x in peers):
        out.append("peer_multiples needs at least 3 positive numbers")
        peers = None
    sel = data.get("selected_multiple") if isinstance(data, dict) else None
    if not isinstance(sel, (int, float)) or sel <= 0:
        out.append("selected_multiple must be > 0")
    elif peers and not (min(peers) <= sel <= max(peers)):
        out.append("selected_multiple outside peer min-max")
    ev, nd, eq, sh = data.get("enterprise_value"), data.get("net_debt"), data.get("equity_value"), data.get("shares_millions")
    if not isinstance(ev, (int, float)) or ev <= 0:
        out.append("enterprise_value must be > 0")
    if not isinstance(nd, (int, float)):
        out.append("net_debt must be a number")
    if not isinstance(eq, (int, float)) or eq <= 0:
        out.append("equity_value must be > 0")
    if isinstance(ev, (int, float)) and isinstance(nd, (int, float)) and isinstance(eq, (int, float)):
        if abs((ev - nd) - eq) > max(0.01, abs(ev) * 0.01):
            out.append("equity_value must equal enterprise_value - net_debt within 1%")
    if not isinstance(sh, (int, float)) or sh <= 0:
        out.append("shares_millions must be > 0")
    return out


def selftest():
    g = {"revenue_forecast": [120.0, 138.6, 160.0], "peer_multiples": [11.0, 14.0, 19.0], "selected_multiple": 14.0, "enterprise_value": 542.7, "net_debt": 30.0, "equity_value": 512.7, "shares_millions": 19.24}
    cases = [
        ("valid fixture", g, True),
        ("short forecast", dict(g, revenue_forecast=[100.0, 110.0]), False),
        ("negative revenue", dict(g, revenue_forecast=[100.0, -1.0, 120.0]), False),
        ("two peers only", dict(g, peer_multiples=[11.0, 14.0]), False),
        ("multiple outside peers", dict(g, selected_multiple=21.0), False),
        ("bridge mismatch", dict(g, equity_value=530.0), False),
        ("zero shares", dict(g, shares_millions=0), False),
        ("non-positive EV", dict(g, enterprise_value=0), False),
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
        print("Usage: python scripts/check_inputs.py --selftest | <input.json>"); return 1
    try:
        data = json.load(open(argv[1], encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        print("Invalid input: %s" % exc); return 1
    iss = check(data)
    print("input check: %d issue(s)" % len(iss))
    for x in iss:
        print("  [blocking] " + x)
    return 2 if iss else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
