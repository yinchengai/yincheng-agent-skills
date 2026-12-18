#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Page layout design delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Exit codes: 0 valid, 1 bad arguments or input, 2 blocking findings.
Missing values are treated as not filled and never turned into invented facts.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "Page layout design"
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

    allowed = ("home", "landing", "list", "detail", "pricing", "about", "contact", "article", "error")
    page_type = str(data.get("page_type", "")).strip()
    if page_type not in allowed:
        add(BLOCK, "page_type invalid", "must be one of the nine page archetypes")
    sections = arr("sections")
    mobile = arr("mobile_order")
    if len(sections) < 4:
        add(BLOCK, "sections too few", "at least 4 sections required")
    if len(mobile) != len(sections):
        add(BLOCK, "mobile_order length mismatch", "mobile_order must match sections length")
    columns = data.get("grid_columns")
    if not isinstance(columns, int) or not (4 <= columns <= 16):
        add(BLOCK, "grid_columns invalid", "must be an integer between 4 and 16")
    if data.get("primary_cta_count") != 1:
        add(BLOCK, "primary_cta_count invalid", "exactly one primary CTA required")
    if not str(data.get("above_fold", "")).strip():
        add(BLOCK, "above_fold missing", "state what is visible before scrolling")
    return findings


def good_case():
    return {
    "project": "checkout pricing page layout",
    "basis": "Page list and site type supplied 2026-12-18; pricing archetype v1.0.1",
    "checks": [
        "One archetype selected and section order maps to visitor questions",
        "Grayscale wireframe checked at 12-column desktop grid",
        "One primary CTA per viewport",
        "Mobile order matches DOM order"
    ],
    "evidence": [
        "Pricing section sequence: headline/toggle, 3 plan cards, comparison, FAQ, guarantee CTA",
        "User test with 5 prospects: 5/5 found the plan with SSO; 1 needed per-seat billing clarification"
    ],
    "conclusion": "Approve the pricing layout spec; add per-user/month billing note and keep one primary CTA",
    "page_type": "pricing",
    "sections": [
        "billing toggle",
        "plan cards",
        "comparison table",
        "FAQ",
        "guarantee band",
        "final CTA"
    ],
    "grid_columns": 12,
    "primary_cta_count": 1,
    "above_fold": "Headline, billing toggle and all three plan cards with Pro marked most popular",
    "mobile_order": [
        "billing toggle",
        "plan cards",
        "comparison table",
        "FAQ",
        "guarantee band",
        "final CTA"
    ],
    "assumptions": [
        "Monthly default selected; annual discount shown as 17%"
    ],
    "deliverables": [
        "Page layout spec table",
        "Grayscale wireframe notes",
        "Mobile reflow order"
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
        ('unknown page type blocks', dict(g, page_type="brochure"), True),
        ('two primary CTAs block', dict(g, primary_cta_count=2), True),
        ('mobile order mismatch blocks', dict(g, mobile_order=["billing toggle", "plan cards"]), True),
        ('fewer than 4 sections blocks', dict(g, sections=["plan cards", "FAQ", "CTA"], mobile_order=["plan cards", "FAQ", "CTA"]), True),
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
