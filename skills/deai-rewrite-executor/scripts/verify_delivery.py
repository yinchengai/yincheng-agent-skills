#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""deai-rewrite-executor delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Input JSON fields:
  project       Project or draft name
  before_score  Structural risk score (0-100) before the rewrite
  after_score   Structural risk score (0-100) after the rewrite; must be
                lower than before_score
  passes        Array (3+ items) covering the three passes: concretize,
                burstiness, restructure
  fidelity      Array (4+ items) covering facts, numbers, conclusion, citations
  conclusion    Executable conclusion under stated assumptions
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
TITLE = "deai-rewrite-executor"
PASS_KEYWORDS = ("concretize", "burstiness", "restructure")
FIDELITY_KEYWORDS = ("facts", "numbers", "conclusion", "citations")
PLACEHOLDER_CONCLUSIONS = (
    "it depends", "depends", "uncertain", "not sure", "TBD",
    "let the user decide", "case by case",
)


def to_number(value):
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    s = str(value).strip()
    try:
        return float(s)
    except ValueError:
        return None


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

    before = to_number(data.get("before_score"))
    after = to_number(data.get("after_score"))
    if data.get("before_score") in (None, ""):
        add(BLOCK, "before_score missing", "record the structural risk score before the rewrite")
    elif before is None:
        add(BLOCK, "before_score is not numeric", "before_score must be a number between 0 and 100")
    elif not 0 <= before <= 100:
        add(BLOCK, "before_score out of range", "before_score %.1f is outside 0-100" % before)

    if data.get("after_score") in (None, ""):
        add(BLOCK, "after_score missing", "record the structural risk score after the rewrite")
    elif after is None:
        add(BLOCK, "after_score is not numeric", "after_score must be a number between 0 and 100")
    elif not 0 <= after <= 100:
        add(BLOCK, "after_score out of range", "after_score %.1f is outside 0-100" % after)

    if before is not None and after is not None and after >= before:
        add(BLOCK, "risk score did not drop",
            "after_score %.1f is not below before_score %.1f; the rewrite did not lower structural risk"
            % (after, before))

    passes = [str(x).strip() for x in arr("passes") if str(x).strip()]
    if len(passes) < 3:
        add(BLOCK, "passes incomplete",
            "passes has %d item(s), all three passes are required" % len(passes))
    joined = " ".join(passes).lower()
    miss_p = [k for k in PASS_KEYWORDS if k not in joined]
    if miss_p:
        add(BLOCK, "pass names missing", "passes does not cover: %s" % ", ".join(miss_p))

    fidelity = [str(x).strip() for x in arr("fidelity") if str(x).strip()]
    if len(fidelity) < 4:
        add(BLOCK, "fidelity checklist too short",
            "fidelity has %d item(s), at least 4 checks are required" % len(fidelity))
    joined_f = " ".join(fidelity).lower()
    miss_f = [k for k in FIDELITY_KEYWORDS if k not in joined_f]
    if miss_f:
        add(BLOCK, "fidelity checks missing", "fidelity does not cover: %s" % ", ".join(miss_f))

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
        "project": "education analytics section 3.2 rewrite (worked example)",
        "before_score": 100,
        "after_score": 28,
        "passes": [
            "pass 1 concretize: deleted time-background opener, numbering and closing summary; added module name, two classes, twelve weeks",
            "pass 2 burstiness: split long uniform sentences, added short closing sentences at judgments",
            "pass 3 restructure: reordered to problem -> mechanism -> trade-off in four paragraphs",
        ],
        "fidelity": [
            "facts: module name and setup from the author's notes, none invented",
            "numbers: two classes, twelve weeks and three labels came from the author",
            "conclusion: same direction, not strengthened or weakened",
            "citations: no citation markers were present; none added",
        ],
        "conclusion": "Rewrite accepted: risk score 100 to 28, all fidelity checks pass, noise budget within limits",
        "assumptions": [
            "The author confirmed the module name and the trial length before pass 1",
            "Sentence length is measured in words on both drafts",
        ],
        "deliverables": [
            "Before and after drafts",
            "Per-pass change notes",
            "Signal scan comparison output",
            "Fidelity checklist",
        ],
    }


def selftest():
    g = good_case()
    cases = [
        ("compliant input has no blocking issue", g, False),
        ("missing before_score must block", {k: v for k, v in g.items() if k != "before_score"}, True),
        ("non-numeric before_score must block", dict(g, before_score="high"), True),
        ("before_score out of range must block", dict(g, before_score=120), True),
        ("missing after_score must block", {k: v for k, v in g.items() if k != "after_score"}, True),
        ("non-numeric after_score must block", dict(g, after_score="low"), True),
        ("equal scores must block", dict(g, before_score=50, after_score=50), True),
        ("higher after score must block", dict(g, before_score=50, after_score=60), True),
        ("fewer than 3 passes must block",
         dict(g, passes=["pass 1 concretize", "pass 2 burstiness"]), True),
        ("passes missing restructure must block",
         dict(g, passes=["concretize facts", "burstiness injected", "concretize again"]), True),
        ("fidelity shorter than 4 must block",
         dict(g, fidelity=["facts: kept", "numbers: kept", "conclusion: kept"]), True),
        ("fidelity missing citations must block",
         dict(g, fidelity=["facts kept", "numbers kept", "conclusion kept", "facts again"]), True),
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
    for k in ("project", "before_score", "after_score", "conclusion"):
        v = data.get(k)
        if v is not None and v != "":
            print("  %s = %s" % (k, str(v)[:90]))
    return 2 if blocks else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
