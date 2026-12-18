#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Month-end close checklist delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Exit codes: 0 valid, 1 bad arguments or input, 2 blocking findings.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "Month-end close checklist"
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

    tb = data.get("trial_balance")
    if not isinstance(tb, dict):
        add(BLOCK, "trial_balance missing", "provide debit_total, credit_total and difference")
    else:
        d, c, diff = tb.get("debit_total"), tb.get("credit_total"), tb.get("difference")
        if not all(isinstance(x, (int, float)) for x in (d, c, diff)):
            add(BLOCK, "trial_balance values invalid", "debit_total, credit_total and difference must be numbers")
        else:
            if abs(d - c) > 0.01:
                add(BLOCK, "trial balance does not balance", "debit_total and credit_total differ by %.2f" % abs(d - c))
            if abs(diff - (d - c)) > 0.01:
                add(BLOCK, "difference arithmetic invalid", "difference must equal debit_total - credit_total")
    checklist = arr("checklist")
    if not checklist:
        add(BLOCK, "checklist empty", "at least one checklist item required")
    allowed = ("done", "done-with-note", "not-applicable", "blocked")
    for i, item in enumerate(checklist):
        if not isinstance(item, dict) or not str(item.get("id", "")).strip() or not str(item.get("area", "")).strip():
            add(BLOCK, "checklist item invalid", "checklist[%d] needs id and area" % i); continue
        st = item.get("status")
        if st not in allowed:
            add(BLOCK, "checklist status invalid", "checklist[%d].status must be one of %s" % (i, ", ".join(allowed)))
        if st == "blocked" and (not str(item.get("owner", "")).strip() or not str(item.get("due", "")).strip()):
            add(BLOCK, "blocked item lacks owner or due", "checklist[%d] blocked item needs owner and due date" % i)
    return findings


def good_case():
    return {
    "project": "December 2026 close",
    "basis": "Trial balance export 2026-12-31, USD, unaudited; checklist v1.0.1",
    "checks": [
        "Cut-off and last-day wires checked",
        "Subledgers reconciled to GL",
        "Accruals supported by documents",
        "Trial balance ties after adjustments"
    ],
    "evidence": [
        "Debit 1,286,400.00 = credit 1,286,400.00; difference 0.00",
        "Bank reconciliation difference 14,200 traced to unrecorded wire and posted"
    ],
    "conclusion": "Close complete after posting one accrual; one blocked payroll item cleared on T+2",
    "trial_balance": {
        "debit_total": 1286400.0,
        "credit_total": 1286400.0,
        "difference": 0.0
    },
    "checklist": [
        {
            "id": "C01",
            "area": "cash",
            "status": "done",
            "owner": "staff accountant"
        },
        {
            "id": "C02",
            "area": "payroll",
            "status": "done",
            "owner": "payroll lead"
        },
        {
            "id": "C03",
            "area": "accruals",
            "status": "done-with-note",
            "owner": "senior accountant"
        },
        {
            "id": "C04",
            "area": "inventory",
            "status": "not-applicable",
            "owner": "controller"
        }
    ],
    "assumptions": [
        "All amounts in USD",
        "No inventory balance in this entity"
    ],
    "deliverables": [
        "Close checklist",
        "Trial balance tie-out",
        "Variance note"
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
        ('unbalanced trial balance blocks', dict(g, trial_balance=dict(g["trial_balance"], credit_total=1272200.0, difference=14200.0)), True),
        ('wrong difference arithmetic blocks', dict(g, trial_balance=dict(g["trial_balance"], difference=100.0)), True),
        ('invalid checklist status blocks', dict(g, checklist=[dict(g["checklist"][0], status="finished")]), True),
        ('blocked item without owner blocks', dict(g, checklist=[{"id":"C01","area":"payroll","status":"blocked","owner":"","due":"T+2"}]), True),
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
