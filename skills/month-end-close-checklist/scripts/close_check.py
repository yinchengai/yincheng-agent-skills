#!/usr/bin/env python3
"""Month-end close checklist and trial-balance check (standard library only).

Usage: python scripts/close_check.py [--selftest] | <input.json>
Exit codes: 0 valid, 1 bad args/input, 2 blocking issue.
"""
import json
import sys


def check(data):
    out = []
    tb = data.get("trial_balance") if isinstance(data, dict) else None
    if not isinstance(tb, dict):
        out.append("trial_balance missing")
    else:
        d, c, diff = tb.get("debit_total"), tb.get("credit_total"), tb.get("difference")
        if not all(isinstance(x, (int, float)) for x in (d, c, diff)):
            out.append("trial_balance values must be numbers")
        else:
            if abs(d - c) > 0.01:
                out.append("debit and credit differ by %.2f" % abs(d - c))
            if abs(diff - (d - c)) > 0.01:
                out.append("difference must equal debit - credit")
    cl = data.get("checklist") if isinstance(data, dict) else None
    if not isinstance(cl, list) or not cl:
        out.append("checklist must be non-empty")
        return out
    allowed = ("done", "done-with-note", "not-applicable", "blocked")
    for i, it in enumerate(cl):
        if not isinstance(it, dict) or not str(it.get("id", "")).strip() or not str(it.get("area", "")).strip():
            out.append("checklist[%d] needs id and area" % i); continue
        st = it.get("status")
        if st not in allowed:
            out.append("checklist[%d].status invalid" % i)
        if st == "blocked" and (not str(it.get("owner", "")).strip() or not str(it.get("due", "")).strip()):
            out.append("checklist[%d] blocked item needs owner and due" % i)
    return out


def selftest():
    g = {"trial_balance": {"debit_total": 1286400.0, "credit_total": 1286400.0, "difference": 0.0}, "checklist": [{"id": "C01", "area": "cash", "status": "done", "owner": "accountant"}]}
    cases = [
        ("valid fixture", g, True),
        ("unbalanced trial balance", dict(g, trial_balance={"debit_total": 100.0, "credit_total": 90.0, "difference": 10.0}), False),
        ("difference arithmetic wrong", dict(g, trial_balance={"debit_total": 100.0, "credit_total": 100.0, "difference": 5.0}), False),
        ("invalid checklist status", dict(g, checklist=[dict(g["checklist"][0], status="finished")]), False),
        ("blocked without owner", dict(g, checklist=[{"id": "C1", "area": "payroll", "status": "blocked", "due": "T+2"}]), False),
        ("blocked with owner", dict(g, checklist=[{"id": "C1", "area": "payroll", "status": "blocked", "owner": "lead", "due": "T+2"}]), True),
        ("missing trial balance", {"checklist": g["checklist"]}, False),
        ("empty checklist", dict(g, checklist=[]), False),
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
        print("Usage: python scripts/close_check.py --selftest | <input.json>"); return 1
    try:
        data = json.load(open(argv[1], encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        print("Invalid input: %s" % exc); return 1
    iss = check(data)
    print("close check: %d issue(s)" % len(iss))
    for x in iss:
        print("  [blocking] " + x)
    return 2 if iss else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
