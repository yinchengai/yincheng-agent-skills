#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Site blueprint delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Exit codes: 0 valid, 1 bad arguments or input, 2 blocking findings.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "Site blueprint"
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

    pos = data.get("positioning")
    if not isinstance(pos, dict):
        add(BLOCK, "positioning missing", "provide target, problem, alternative, difference, proof")
    else:
        for k in ("target", "problem", "alternative", "difference", "proof"):
            if not str(pos.get(k, "")).strip():
                add(BLOCK, "positioning %s missing" % k, "positioning.%s must be non-empty" % k)
    pages = arr("pages")
    if len(pages) < 4:
        add(BLOCK, "pages too few", "at least 4 pages required")
    import re as _re
    for i, p in enumerate(pages):
        if not isinstance(p, dict):
            add(BLOCK, "page not object", "pages[%d]" % i); continue
        path = str(p.get("path", ""))
        if not _re.fullmatch(r"/([a-z0-9][a-z0-9\-/]*)?", path):
            add(BLOCK, "page path invalid", "pages[%d].path must be lowercase path starting with /" % i)
        if not str(p.get("title", "")).strip() or not str(p.get("purpose", "")).strip():
            add(BLOCK, "page fields missing", "pages[%d] needs title and purpose" % i)
    if not str(data.get("primary_cta", "")).strip():
        add(BLOCK, "primary_cta missing", "one primary conversion action required")
    depth = data.get("sitemap_depth_max")
    if not isinstance(depth, int) or not (1 <= depth <= 3):
        add(BLOCK, "sitemap_depth_max invalid", "must be an integer between 1 and 3")
    return findings


def good_case():
    return {
    "project": "b2b advisory site blueprint",
    "basis": "Positioning workshop notes 2026-12-18; playbook v1.0.1",
    "checks": [
        "Eight positioning questions answered",
        "Site type selected with rationale",
        "Money pages at depth 2",
        "Every legacy URL has migration action"
    ],
    "evidence": [
        "38 planned URLs; 31 depth 2 or less; 12 lead pages",
        "Primary CTA: book a 20-minute audit call"
    ],
    "conclusion": "Approve sitemap and content inventory; one tree-test label change needed before design",
    "positioning": {
        "target": "small and mid-sized accounting firms",
        "problem": "client document chasing consumes billable hours",
        "alternative": "email plus shared drives",
        "difference": "automated reminders and complete audit trail",
        "proof": "case: 6.4 hours/week saved at a 12-person firm"
    },
    "pages": [
        {
            "path": "/",
            "title": "Home",
            "purpose": "Route visitors to services or audit call"
        },
        {
            "path": "/services/",
            "title": "Services",
            "purpose": "Explain four service lines"
        },
        {
            "path": "/services/audit-prep/",
            "title": "Audit preparation",
            "purpose": "Service detail page with proof and CTA"
        },
        {
            "path": "/case-studies/",
            "title": "Case studies",
            "purpose": "Show outcomes for similar firms"
        }
    ],
    "primary_cta": "Book a 20-minute audit call",
    "sitemap_depth_max": 2,
    "assumptions": [
        "English-language site for US/UK accounting firms"
    ],
    "deliverables": [
        "Positioning brief",
        "Sitemap",
        "Page inventory",
        "Migration table"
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
        ('missing positioning proof blocks', dict(g, positioning=dict(g["positioning"], proof="")), True),
        ('fewer than 4 pages block', dict(g, pages=g["pages"][:2]), True),
        ('bad page path blocks', dict(g, pages=[dict(g["pages"][0], path="/Home Page")]), True),
        ('sitemap depth 4 blocks', dict(g, sitemap_depth_max=4), True),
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
