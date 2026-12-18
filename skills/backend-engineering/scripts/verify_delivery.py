#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""backend-engineering delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Input JSON fields:
  project        Service name
  migrations     Array of migration entries; every entry must contain both
                 the word apply and the word rollback
  scenarios      Array of self-test scenario entries (at least 4); across the
                 entries all keywords main, empty, duplicate and timeout appear
  observability  Logging, metrics and alerts wiring; must name a trace
                 identifier (trace, correlation or request id)
  conclusion     Executable conclusion under stated assumptions
                 (never "it depends")
  assumptions    Array of explicit assumptions used this round
  deliverables   Array of deliverables produced this round

Exit codes: 0 validation done (may contain notices); 1 bad arguments or input;
2 blocking issues present. Missing values are treated as "not filled" and never
turned into invented negative conclusions.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "backend-engineering"
SCENARIO_KEYWORDS = ("main", "empty", "duplicate", "timeout")
TRACE_TOKENS = ("trace", "correlation", "request id", "request_id", "requestid")
PLACEHOLDER_CONCLUSIONS = (
    "it depends", "depends", "uncertain", "not sure", "TBD",
    "let the user decide", "case by case",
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
        add(WARN, "project not filled", "project is missing; result uses the generic wording")

    migrations = [str(x).strip() for x in arr("migrations") if str(x).strip()]
    if not migrations:
        add(BLOCK, "migrations missing", "migrations is empty; every change needs an apply and rollback pair")
    else:
        for i, item in enumerate(migrations, 1):
            low = item.lower()
            missing = [w for w in ("apply", "rollback") if w not in low]
            if missing:
                add(BLOCK, "migration incomplete",
                    "migrations[%d] lacks %s; pair apply with rollback" % (i, " and ".join(missing)))

    scenarios = [str(x).strip() for x in arr("scenarios") if str(x).strip()]
    if len(scenarios) < 4:
        add(BLOCK, "scenarios too few",
            "scenarios has %d item(s), at least 4 required (main, empty, duplicate, timeout)" % len(scenarios))
    joined = " ".join(scenarios).lower()
    missing_sc = [k for k in SCENARIO_KEYWORDS if k not in joined]
    if missing_sc:
        add(BLOCK, "scenario keywords missing",
            "scenarios does not cover: %s" % ", ".join(missing_sc))

    obs = txt("observability")
    if not obs:
        add(BLOCK, "observability missing",
            "observability is empty; logs, metrics, alerts and trace identifier are required")
    elif not any(tok in obs.lower() for tok in TRACE_TOKENS):
        add(BLOCK, "trace identifier missing",
            "observability names no trace identifier (trace, correlation or request id)")

    con = txt("conclusion")
    if not con:
        add(BLOCK, "conclusion missing", "conclusion is not provided")
    elif con.lower().strip(" .。") in PLACEHOLDER_CONCLUSIONS:
        add(BLOCK, "conclusion pushed back",
            "conclusion must not hand the judgment back with %r" % con)

    if not arr("assumptions"):
        add(WARN, "assumptions not marked",
            "assumptions is empty; inference and fact are not separated")
    if not arr("deliverables"):
        add(WARN, "deliverables not listed",
            "deliverables is empty; first-round output cannot be checked")
    return findings


def good_case():
    return {
        "project": "order-service (worked example)",
        "migrations": [
            "apply: add orders.idempotency_key nullable with a unique index; rollback: drop the index and the column",
            "apply: create order_events_archive for rows older than 180 days; rollback: drop the archive table after exporting rows",
        ],
        "scenarios": [
            "main: POST /orders with valid items creates one order and returns 201 with the order id",
            "empty: missing items returns 422 with field errors before any write",
            "duplicate: the same Idempotency-Key sent twice returns the first response and creates one row",
            "timeout: inventory service timeout at 800 ms returns 503; one retry stays inside the 2-attempt budget",
        ],
        "observability": "Structured JSON logs carry trace_id from gateway to database call; p95 latency, error rate by code and connection-pool saturation are collected; one alert fires when 5xx rate exceeds 5% for 5 minutes, with registered silence capped at 30 minutes.",
        "conclusion": "Under the stated assumptions, ship the order creation change once the migration rehearsal passes on staging",
        "assumptions": [
            "Staging data volume is a production-scale sample",
            "The inventory service timeout budget can be split across two hops",
        ],
        "deliverables": [
            "Migration pair and rehearsal record",
            "API contract and error-code table",
            "Four-scenario self-test record",
            "Observability wiring list and troubleshooting path",
        ],
    }


def selftest():
    g = good_case()
    cases = [
        ("compliant input has no blocking issue", g, False),
        ("missing migrations must block", {k: v for k, v in g.items() if k != "migrations"}, True),
        ("migration without rollback must block",
         dict(g, migrations=["apply: add orders.idempotency_key"]), True),
        ("fewer than 4 scenarios must block",
         dict(g, scenarios=["main flow works", "empty input rejected"]), True),
        ("scenarios missing timeout keyword must block",
         dict(g, scenarios=["main flow ok", "empty input rejected", "duplicate returns first",
                            "another main case"]), True),
        ("empty observability must block", dict(g, observability=""), True),
        ("observability without trace identifier must block",
         dict(g, observability="Logs go to stdout and one dashboard exists"), True),
        ("missing conclusion must block", {k: v for k, v in g.items() if k != "conclusion"}, True),
        ("conclusion 'it depends' must block", dict(g, conclusion="it depends"), True),
        ("missing project only notices", {k: v for k, v in g.items() if k != "project"}, False),
        ("missing assumptions only notices", {k: v for k, v in g.items() if k != "assumptions"}, False),
        ("empty input must block", {}, True),
    ]
    failed = 0
    for name, data, expect_block in cases:
        f = validate(data)
        blocked = any(x[0] == BLOCK for x in f)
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
    except (OSError, ValueError) as e:
        print("Invalid input: %s" % e)
        return 1
    blocks = [x for x in findings if x[0] == BLOCK]
    notices = [x for x in findings if x[0] == WARN]
    print("%s: %d blocking, %d notice" % (TITLE, len(blocks), len(notices)))
    for lv, label, msg in findings:
        print("  [%s] %s: %s" % (lv, label, msg))
    for k in ("project", "observability", "conclusion"):
        v = data.get(k)
        if v:
            print("  %s = %s" % (k, str(v)[:90]))
    return 2 if blocks else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
