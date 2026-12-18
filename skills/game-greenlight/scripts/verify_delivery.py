#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""game-greenlight delivery validator (standard library only).

Usage:
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

Input JSON fields:
  project         Project name
  verdict         Exactly one of: go, trim-then-go, no-go
  scope           Total hours and calendar months; must contain digits
  revenue         Monthly revenue range; must contain at least two numbers
  four_questions  Array (4+ items) covering who, why, finish and survive
  stop_loss       Stop-loss condition with a measurable threshold (a digit)
  conclusion      Executable conclusion under stated assumptions
  assumptions     Array of explicit assumptions used this round
  deliverables    Array of deliverables produced this round

Exit codes: 0 validation done (may contain notices); 1 bad arguments or input;
2 blocking issues present. Missing values are treated as "not filled" and never
turned into invented negative conclusions.
"""
import json
import re
import sys

BLOCK = "blocking"
WARN = "notice"
TITLE = "game-greenlight"
VERDICTS = ("go", "trim-then-go", "no-go")
QUESTION_KEYWORDS = ("who", "why", "finish", "survive")
PLACEHOLDER_CONCLUSIONS = (
    "it depends", "depends", "uncertain", "not sure", "TBD",
    "let the user decide", "case by case",
)
NUM_RE = re.compile(r"\d[\d,]*(?:\.\d+)?")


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

    verdict = txt("verdict").lower()
    if not verdict:
        add(BLOCK, "verdict missing", "verdict must be one of go, trim-then-go or no-go")
    elif verdict not in VERDICTS:
        add(BLOCK, "verdict not in the three bands",
            "verdict %r is not one of go, trim-then-go, no-go" % verdict)

    scope = txt("scope")
    if not scope:
        add(BLOCK, "scope missing", "scope is empty; state total hours and calendar months")
    elif not any(ch.isdigit() for ch in scope):
        add(BLOCK, "scope has no numbers", "scope contains no countable number")

    rev = txt("revenue")
    if not rev:
        add(BLOCK, "revenue missing", "revenue is empty; give a monthly range with assumptions")
    elif len(NUM_RE.findall(rev)) < 2:
        add(BLOCK, "revenue is not a range",
            "revenue contains fewer than two numbers; give a low and a high")

    qs = [str(x).strip() for x in arr("four_questions") if str(x).strip()]
    if len(qs) < 4:
        add(BLOCK, "four questions incomplete",
            "four_questions has %d item(s), four are required" % len(qs))
    joined = " ".join(qs).lower()
    miss = [k for k in QUESTION_KEYWORDS if k not in joined]
    if miss:
        add(BLOCK, "question keywords missing",
            "four_questions does not cover: %s" % ", ".join(miss))

    sl = txt("stop_loss")
    if not sl:
        add(BLOCK, "stop loss missing", "stop_loss is empty; every greenlight gives stop-loss conditions")
    elif not any(ch.isdigit() for ch in sl):
        add(BLOCK, "stop loss has no threshold",
            "stop_loss contains no measurable threshold (a number)")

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
        "project": "word puzzle minigame greenlight (worked example)",
        "verdict": "trim-then-go",
        "scope": "Content 316 h, total 450.8 h, calendar 7.3 months at 4 h/day over 8 months available",
        "revenue": "Monthly IAA range 6,480 to 17,280 CNY (mid 10,800) at DAU 3,000, 4 impressions per user, eCPM 30",
        "four_questions": [
            "who: parents of grade-school children who already play one-minute word games on phones",
            "why: existing games are too flashy to read; a clean layout with one-hand play",
            "finish: 18 levels, 5 systems, 12 content units = 316 h content, 7.3 months at 4 h/day",
            "survive: IAA 6,480 to 17,280 CNY/month needs 3,000 DAU at 4 impressions and eCPM 30",
        ],
        "stop_loss": "Stage 1 fails if by week 4 three strangers do not agree to a second play; then change the core loop and do not enter stage 2",
        "conclusion": "Trim-then-go: cut text and half the content units, then enter planning",
        "assumptions": [
            "4 hours per day for 8 months is realistic",
            "eCPM 30 CNY is the midpoint of comparable minigames",
        ],
        "deliverables": [
            "One-page greenlight memo",
            "Scope and calendar estimate",
            "Revenue range and sensitivity note",
            "Stage stop-loss table",
        ],
    }


def selftest():
    g = good_case()
    cases = [
        ("compliant input has no blocking issue", g, False),
        ("missing verdict must block", {k: v for k, v in g.items() if k != "verdict"}, True),
        ("verdict outside the three bands must block", dict(g, verdict="depends on execution"), True),
        ("missing scope must block", {k: v for k, v in g.items() if k != "scope"}, True),
        ("scope without digits must block", dict(g, scope="a small game that fits the schedule"), True),
        ("missing revenue must block", {k: v for k, v in g.items() if k != "revenue"}, True),
        ("revenue without a range must block", dict(g, revenue="about 10,800 CNY per month"), True),
        ("fewer than 4 questions must block",
         dict(g, four_questions=["who: parents", "why: clean layout", "finish: 7.3 months"]), True),
        ("questions missing survive must block",
         dict(g, four_questions=["who: parents", "why: clean layout", "finish: 7.3 months",
                                 "who: parents again"]), True),
        ("missing stop loss must block", {k: v for k, v in g.items() if k != "stop_loss"}, True),
        ("stop loss without a number must block",
         dict(g, stop_loss="stop if players give negative feedback"), True),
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
    for k in ("project", "verdict", "scope", "conclusion"):
        v = data.get(k)
        if v:
            print("  %s = %s" % (k, str(v)[:90]))
    return 2 if blocks else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
