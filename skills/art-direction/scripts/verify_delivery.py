#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""art-direction delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Input JSON fields:
  project       Project or product name
  basis         Review basis (style anchor version / palette id / confirmed conclusion)
  checks        Array (4+ items) of review findings: where wrong / why it matters /
                what to change it to
  evidence      Array of image names and locations backing the findings
  conclusion    Banded verdict: pass / minor fix / redo (never "it depends")
  assumptions   Array of explicit assumptions used this round
  deliverables  Array of deliverables produced this round

Exit codes: 0 validation done (may contain notices); 1 bad arguments or input;
2 blocking issues present. Missing values are treated as "not filled" and never
turned into invented negative conclusions.
"""
import json
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "art-direction"
FINDING_KEYWORDS = ("fix", "change", "why", "because")
PLACEHOLDER_CONCLUSIONS = (
    "it depends", "depends", "uncertain", "not sure", "TBD",
    "let the user decide", "case by case", "视情况而定", "不确定", "待定", "由用户决定",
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
    if not txt("basis"):
        add(BLOCK, "basis missing", "basis is not provided; the review anchor cannot be rechecked")
    checks = [str(x).strip() for x in arr("checks") if str(x).strip()]
    if len(checks) < 4:
        add(BLOCK, "checks too few", "checks has %d item(s), at least 4 required" % len(checks))
    else:
        for i, item in enumerate(checks, 1):
            low = item.lower()
            if not ("->" in item or any(k in low for k in FINDING_KEYWORDS)) or ":" not in item:
                add(BLOCK, "check incomplete",
                    "checks[%d] does not answer where / why / fix (use 'asset: problem -> fix' form)" % i)
    ev = [x for x in arr("evidence") if str(x).strip()]
    if not ev:
        add(BLOCK, "evidence missing", "evidence is empty; findings have no image or location to verify")
    con = txt("conclusion")
    if not con:
        add(BLOCK, "conclusion missing", "conclusion is not provided")
    elif con.lower().strip(" .。") in PLACEHOLDER_CONCLUSIONS:
        add(BLOCK, "conclusion pushed back",
            "conclusion must not hand the judgment back with %r" % con)
    if not arr("assumptions"):
        add(WARN, "assumptions not marked", "assumptions is empty; inference and fact are not separated")
    if not arr("deliverables"):
        add(WARN, "deliverables not listed", "deliverables is empty; first-round output cannot be checked")
    return findings


def good_case():
    return {
        "project": "anime-style tower defence mobile game, first art review (worked example)",
        "basis": "Style anchor v1 (low-saturation ink night scene) and palette AD-2026-03",
        "checks": [
            "icon_skill_fire.png and icon_skill_ice.png: outline mixed 2px and 3px -> unify to 2px, step down by luminance",
            "char_hero_01..03.png: two lit from top-left, one from the right -> unify to 45 degrees top-left",
            "bg_night_city.png: background luminance too high, gap under 2 steps -> darken overall by 12%",
            "btn_primary.png and btn_secondary.png: corner radius mixed 4px and 8px -> unify to 8px and re-slice nine-patch",
        ],
        "evidence": [
            "icon_skill_fire.png and icon_skill_ice.png stroke width measured",
            "char_hero_01..03.png thumbnail contact sheet row 2",
            "bg_night_city.png luminance histogram",
            "btn_primary.png and btn_secondary.png radius measured",
        ],
        "conclusion": "Minor fix: 9 pass, 5 minor fix, 1 redo (char_hero_02 light direction and outline)",
        "assumptions": [
            "Style anchor v1 is still the active version, no change instruction received",
        ],
        "deliverables": [
            "Review report (Markdown)",
            "Fix list ranked P0/P1/P2",
        ],
    }


def selftest():
    g = good_case()
    cases = [
        ("compliant input has no blocking issue", g, False),
        ("missing basis must block", {k: v for k, v in g.items() if k != "basis"}, True),
        ("fewer than 4 checks must block", dict(g, checks=["only one check"]), True),
        ("check without fix answer must block", dict(g, checks=g["checks"][:3] + ["icon looks off"]), True),
        ("missing evidence must block", {k: v for k, v in g.items() if k != "evidence"}, True),
        ("missing conclusion must block", {k: v for k, v in g.items() if k != "conclusion"}, True),
        ("conclusion 'it depends' must block", dict(g, conclusion="it depends"), True),
        ("conclusion '视情况而定' must block", dict(g, conclusion="视情况而定"), True),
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
    for k in ("project", "basis", "conclusion"):
        v = data.get(k)
        if v:
            print("  %s = %s" % (k, str(v)[:90]))
    return 2 if blocks else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
