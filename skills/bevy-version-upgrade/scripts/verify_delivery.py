#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bevy version upgrade delivery validator (standard library only).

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
TITLE = "Bevy version upgrade"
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

    cur = str(data.get("current_version", "")).strip()
    tgt = str(data.get("target_version", "")).strip()
    if not cur or not tgt:
        add(BLOCK, "version missing", "current_version and target_version are required")
    elif cur == tgt:
        add(BLOCK, "versions identical", "target_version must differ from current_version")
    if len(arr("api_changes")) < 3:
        add(BLOCK, "api_changes too few", "list at least 3 change classes or call-site groups")
    before = data.get("save_schema_before")
    after = data.get("save_schema_after")
    if not isinstance(before, int) or before < 1 or not isinstance(after, int) or after < before:
        add(BLOCK, "save schema invalid", "integers >= 1 with save_schema_after >= save_schema_before are required")
    trigger = str(data.get("rollback_trigger", ""))
    if not trigger.strip() or not any(ch.isdigit() for ch in trigger):
        add(BLOCK, "rollback_trigger invalid", "rollback_trigger needs a numeric threshold")
    if len(arr("device_targets")) < 1:
        add(BLOCK, "device_targets empty", "name at least one target platform")
    return findings


def good_case():
    return {
    "project": "starlight-drift upgrade assessment",
    "basis": "Current release notes and plugin changelogs checked 2026-12-18; illustrative plan",
    "checks": [
        "Support window of current release recorded",
        "At least three benefit cases tied to issues or requirements",
        "Save schema and replay behavior verified on a branch",
        "Rollback trigger includes a numeric threshold"
    ],
    "evidence": [
        "42 compile errors across 11 files; 3 behavior differences found by deterministic replay",
        "Save fixtures v3 migrate to v4; p95 frame time 16.2 ms to 17.4 ms against 1.0 ms tolerance"
    ],
    "conclusion": "Upgrade after disabling the WebGL feature flag dependency; keep rollback tag through the next patch",
    "current_version": "0.15",
    "target_version": "0.16",
    "api_changes": [
        "Import and method renames across 30 call sites",
        "Query accessor changes in 8 systems",
        "Event trigger conversion in 3 systems"
    ],
    "save_schema_before": 3,
    "save_schema_after": 4,
    "rollback_trigger": "Rollback if crash-free sessions fall below 99.5% or save load failure exceeds 0.5%",
    "device_targets": [
        "Windows desktop",
        "WebGL",
        "Android"
    ],
    "assumptions": [
        "Target release is the next stable version, desktop-first with Web as secondary target"
    ],
    "deliverables": [
        "Upgrade decision note",
        "Impact table",
        "Step-by-step migration plan",
        "Rollback checklist"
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
        ('same current and target version blocks', dict(g, target_version="0.15"), True),
        ('fewer than 3 api changes blocks', dict(g, api_changes=["one rename"]), True),
        ('save schema going backwards blocks', dict(g, save_schema_after=2), True),
        ('rollback trigger without a number blocks', dict(g, rollback_trigger="rollback if users complain"), True),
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
