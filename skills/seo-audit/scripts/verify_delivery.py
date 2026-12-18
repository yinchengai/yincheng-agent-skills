#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SEO audit delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Exit codes: 0 valid, 1 bad arguments or input, 2 blocking findings.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "SEO audit"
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

    pages = arr("pages")
    if not pages:
        add(BLOCK, "pages missing", "at least one page required")
    titles = {}
    for i, p in enumerate(pages):
        if not isinstance(p, dict):
            add(BLOCK, "page not object", "pages[%d]" % i); continue
        url = str(p.get("url", "")).strip()
        if not url:
            add(BLOCK, "page url missing", "pages[%d] needs url" % i)
        if not isinstance(p.get("indexable"), bool):
            add(BLOCK, "indexable flag invalid", "pages[%d].indexable must be boolean" % i)
        title = str(p.get("title", "")).strip()
        if not title:
            add(BLOCK, "page title missing", "pages[%d] needs title" % i)
        elif p.get("indexable") is True:
            key = title.lower()
            if key in titles:
                add(BLOCK, "duplicate title among indexable pages", "pages[%d] duplicates %s" % (i, titles[key]))
            else:
                titles[key] = url
        if not str(p.get("canonical", "")).strip():
            add(BLOCK, "canonical missing", "pages[%d] needs canonical" % i)
    for i, it in enumerate(arr("issues")):
        if not isinstance(it, dict) or not str(it.get("code", "")).strip() or not str(it.get("target", "")).strip():
            add(BLOCK, "issue incomplete", "issues[%d] needs code and target" % i)
        elif it.get("severity") not in ("P0", "P1", "P2"):
            add(BLOCK, "issue severity invalid", "issues[%d].severity must be P0, P1 or P2" % i)
    return findings


def good_case():
    return {
    "project": "b2b saas sample audit",
    "basis": "10-page sample, crawl 2026-12-18, GSC unavailable; technical rulebook v1.0.2",
    "checks": [
        "Indexability gate checked on sample",
        "Template issues grouped",
        "Titles unique on indexable pages",
        "Fix list prioritized P0-P2"
    ],
    "evidence": [
        "8/10 sample pages indexable; 2 noindexed staging flags",
        "Two indexable article pages share identical title"
    ],
    "conclusion": "Fix noindex flags and duplicate titles first; re-audit same 10 pages in two weeks",
    "pages": [
        {
            "url": "https://example.com/",
            "indexable": True,
            "title": "Example - Project tracking for small teams",
            "canonical": "https://example.com/"
        },
        {
            "url": "https://example.com/pricing/",
            "indexable": True,
            "title": "Pricing and plans - Example",
            "canonical": "https://example.com/pricing/"
        },
        {
            "url": "https://example.com/blog/a/",
            "indexable": True,
            "title": "How to run a weekly client update",
            "canonical": "https://example.com/blog/a/"
        },
        {
            "url": "https://example.com/blog/b/",
            "indexable": True,
            "title": "Client update checklist for agencies",
            "canonical": "https://example.com/blog/b/"
        }
    ],
    "issues": [
        {
            "code": "SEO-01",
            "severity": "P0",
            "target": "/lp/staging-preview/ noindex flag left on"
        },
        {
            "code": "SEO-05",
            "severity": "P1",
            "target": "/pricing/ meta description missing"
        },
        {
            "code": "SEO-08",
            "severity": "P2",
            "target": "/blog/ images missing alt"
        }
    ],
    "assumptions": [
        "Sample of four representative URLs used in this fixture"
    ],
    "deliverables": [
        "Indexability gate table",
        "Issue list",
        "Rewrite plan",
        "Re-audit checklist"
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
        ('duplicate indexable title blocks', dict(g, pages=[g["pages"][0], dict(g["pages"][1], title=g["pages"][0]["title"])]), True),
        ('missing canonical blocks', dict(g, pages=[dict(g["pages"][0], canonical="")]), True),
        ('invalid issue severity blocks', dict(g, issues=[dict(g["issues"][0], severity="P3")]), True),
        ('empty page list blocks', dict(g, pages=[]), True),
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
