#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Web visual system delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Exit codes: 0 valid, 1 bad arguments or input, 2 blocking findings.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "Web visual system"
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

    import re as _re
    pc = str(data.get("primary_color", ""))
    if not _re.fullmatch(r"#[0-9A-Fa-f]{6}", pc):
        add(BLOCK, "primary_color invalid", "must be a hex color #RRGGBB")
    if len([x for x in arr("semantic_tokens") if str(x).strip()]) < 6:
        add(BLOCK, "semantic_tokens too few", "at least 6 semantic token names required")
    ts = arr("type_scale")
    if len(ts) < 4 or not all(isinstance(x, (int, float)) and x > 0 for x in ts):
        add(BLOCK, "type_scale invalid", "at least 4 positive type sizes required")
    elif any(ts[i] >= ts[i + 1] for i in range(len(ts) - 1)):
        add(BLOCK, "type_scale not ascending", "type sizes must be strictly ascending")
    bp = arr("breakpoints")
    if len(bp) < 3 or not all(isinstance(x, (int, float)) and x > 0 for x in bp):
        add(BLOCK, "breakpoints invalid", "at least 3 positive breakpoints required")
    elif any(bp[i] >= bp[i + 1] for i in range(len(bp) - 1)):
        add(BLOCK, "breakpoints not ascending", "breakpoints must be strictly ascending")
    cc = arr("contrast_checks")
    if len(cc) < 4:
        add(BLOCK, "contrast_checks too few", "at least 4 contrast pairs required")
    for i, c in enumerate(cc):
        if not isinstance(c, dict) or not str(c.get("pair", "")).strip():
            add(BLOCK, "contrast check incomplete", "contrast_checks[%d] needs pair" % i); continue
        r = c.get("ratio")
        if not isinstance(r, (int, float)) or r < 4.5:
            add(BLOCK, "contrast ratio below 4.5", "contrast_checks[%d].ratio must be >= 4.5" % i)
        if c.get("theme") not in ("light", "dark"):
            add(BLOCK, "contrast theme invalid", "contrast_checks[%d].theme must be light or dark" % i)
    return findings


def good_case():
    return {
    "project": "saas design tokens v1",
    "basis": "Primary #1F6FEB; 10-step ramp, semantic roles and type scale; rulebook v1.0.2",
    "checks": [
        "Primary ramp derived with contrast checks",
        "Semantic tokens cover surfaces/text/actions/status",
        "Type scale ascending and body >= 16 px",
        "Breakpoints cover mobile to desktop"
    ],
    "evidence": [
        "Body text #16181D on #FFFFFF contrast 17.8:1",
        "Muted text #5B6472 on #FFFFFF 6.0:1; action #1A5FD0 5.9:1"
    ],
    "conclusion": "Approve token set for component specs; test dark theme action contrast before launch",
    "primary_color": "#1F6FEB",
    "semantic_tokens": [
        "surface",
        "surface-raised",
        "text-primary",
        "text-muted",
        "border",
        "action",
        "action-hover",
        "focus-ring",
        "success",
        "danger"
    ],
    "type_scale": [
        12,
        14,
        16,
        20,
        24,
        30,
        38,
        48
    ],
    "breakpoints": [
        480,
        768,
        1024,
        1280
    ],
    "contrast_checks": [
        {
            "pair": "text-primary on surface",
            "ratio": 17.8,
            "theme": "light"
        },
        {
            "pair": "text-muted on surface",
            "ratio": 6.0,
            "theme": "light"
        },
        {
            "pair": "action on surface",
            "ratio": 5.9,
            "theme": "light"
        },
        {
            "pair": "text-primary on dark surface",
            "ratio": 16.8,
            "theme": "dark"
        }
    ],
    "assumptions": [
        "Brand primary #1F6FEB supplied; font family system sans-serif"
    ],
    "deliverables": [
        "Color ramp",
        "Semantic token table",
        "Type/spacing scale",
        "Contrast check table"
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
        ('invalid primary hex blocks', dict(g, primary_color="1F6FEB"), True),
        ('non-ascending type scale blocks', dict(g, type_scale=[16, 14, 20, 24]), True),
        ('contrast below 4.5 blocks', dict(g, contrast_checks=[dict(g["contrast_checks"][0], ratio=3.2)]), True),
        ('too few breakpoints blocks', dict(g, breakpoints=[768, 1280]), True),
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
