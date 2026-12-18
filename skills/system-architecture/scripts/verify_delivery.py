#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""system-architecture delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Input JSON fields:
  project            System or review name
  style              Chosen architecture style with the four facts; must name
                     a style (monolith, modular, service, microservice, event)
  failure_condition  When the recommendation stops holding
  stack              Array of stack choices; every entry states a fallback
                     path or an explicit risk (contains fallback or risk)
  contracts          Contract record (at least 5 items); must cover the
                     keywords resources, fields, error, idempotency, versioning
  capacity           Capacity estimate with formulas; must contain a digit
  conclusion         Executable conclusion under stated assumptions
  assumptions        Array of explicit assumptions used this round
  deliverables       Array of deliverables produced this round

Exit codes: 0 validation done (may contain notices); 1 bad arguments or input;
2 blocking issues present. Missing values are treated as "not filled" and never
turned into invented negative conclusions.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "system-architecture"
STYLE_KEYWORDS = ("monolith", "modular", "service", "microservice", "event")
CONTRACT_KEYWORDS = ("resources", "fields", "error", "idempotency", "versioning")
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

    style = txt("style")
    if not style:
        add(BLOCK, "style missing", "style is not provided; the four facts come first")
    elif not any(k in style.lower() for k in STYLE_KEYWORDS):
        add(BLOCK, "style not named",
            "style names no architecture style (monolith, modular, service, microservice or event)")

    if not txt("failure_condition"):
        add(BLOCK, "failure condition missing",
            "failure_condition is empty; state when the recommendation stops holding")

    stack = [str(x).strip() for x in arr("stack") if str(x).strip()]
    if not stack:
        add(BLOCK, "stack missing", "stack is empty; each choice needs a fallback path or an explicit risk")
    else:
        for i, item in enumerate(stack, 1):
            low = item.lower()
            if "fallback" not in low and "risk" not in low:
                add(BLOCK, "stack entry has no fallback or risk",
                    "stack[%d] states neither a fallback path nor an explicit risk" % i)

    contracts = [str(x).strip() for x in arr("contracts") if str(x).strip()]
    if len(contracts) < 5:
        add(BLOCK, "contract blocks too few",
            "contracts has %d item(s), five blocks are required" % len(contracts))
    joined = " ".join(contracts).lower()
    miss = [k for k in CONTRACT_KEYWORDS if k not in joined]
    if miss:
        add(BLOCK, "contract blocks missing", "contracts does not cover: %s" % ", ".join(miss))

    cap = txt("capacity")
    if not cap:
        add(BLOCK, "capacity missing", "capacity is empty; answer the three capacity questions with formulas")
    elif not any(ch.isdigit() for ch in cap):
        add(BLOCK, "capacity has no numbers", "capacity contains no measured value or formula result")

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
        "project": "order platform architecture review (worked example)",
        "style": "modular monolith: 3-person team, one shared deployment, two modules (orders, inventory), peak 80 QPS",
        "failure_condition": "Revisit splitting when one module's release cadence blocks another, or when modules pass 8 with cross-module table reads",
        "stack": [
            "PostgreSQL 16 via managed instance; fallback: swap to self-hosted or another managed service; risk low",
            "Redis 7 for product cache; fallback: in-process cache with lower hit rate; risk: cold-start latency",
            "No message queue yet; risk accepted while async work stays under 5% of traffic",
        ],
        "contracts": [
            "resources: plural nouns /orders, /refunds; one resource per aggregate",
            "fields: request and response fields with types and nullability listed in the contract file",
            "error: three ranges 1000-1999 caller, 2000-2999 server, 3000-3999 business rejection",
            "idempotency: Idempotency-Key header on writes, retained 24 hours, first response replayed",
            "versioning: /v1 with a 6-month retirement window for any breaking change",
        ],
        "capacity": "Orders 4.2M rows now, +120k/month, row width 0.8KB: in 12 months 5.6M rows x 0.8KB = 4.5GB plus 1.8GB indexes; peak 80 QPS against 200 QPS per app instance leaves 60% headroom; next order of magnitude in about 25 months",
        "conclusion": "Under the stated assumptions, keep the modular monolith and proceed with the contract-first API design",
        "assumptions": [
            "Peak QPS measured from last 30 days of gateway logs",
            "Row width estimated from a production table sample",
        ],
        "deliverables": [
            "Style decision record with failure condition",
            "Stack four-question scorecard and fallback paths",
            "API contract with minimal examples",
            "Capacity estimate and bottleneck table",
        ],
    }


def selftest():
    g = good_case()
    cases = [
        ("compliant input has no blocking issue", g, False),
        ("missing style must block", {k: v for k, v in g.items() if k != "style"}, True),
        ("style without a style keyword must block", dict(g, style="we follow best practices"), True),
        ("missing failure condition must block",
         {k: v for k, v in g.items() if k != "failure_condition"}, True),
        ("empty stack must block", dict(g, stack=[]), True),
        ("stack entry without fallback or risk must block",
         dict(g, stack=["PostgreSQL 16 managed instance"]), True),
        ("fewer than 5 contract blocks must block",
         dict(g, contracts=["resources: /orders", "fields: listed", "error: ranges", "idempotency: key"]), True),
        ("contracts missing idempotency must block",
         dict(g, contracts=["resources", "fields", "error", "versioning", "resources again"]), True),
        ("missing capacity must block", {k: v for k, v in g.items() if k != "capacity"}, True),
        ("capacity without digits must block", dict(g, capacity="plenty of room for growth"), True),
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
    for k in ("project", "style", "conclusion"):
        v = data.get(k)
        if v:
            print("  %s = %s" % (k, str(v)[:90]))
    return 2 if blocks else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
