#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Eval dataset structure check, scorecard self-check and regression report.

Scope: this script verifies that the eval dataset itself is executable
(structure, coverage, scorecard, veto dimension, objective checkpoints).
It does not replace a real platform run of agent behaviour; behaviour pass
rates must come from an actual run, and anything not run is disclosed.

Usage:
    python eval_regression.py --selftest
    python eval_regression.py --report
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "eval-dataset.json")
SUBJECTIVE = ("reasonable", "appropriate", "basically", "roughly", "feels",
              "should be fine", "probably ok")
TYPES = ("positive", "negative", "boundary")
VETO_DIM = "factual-accuracy"
PLACEHOLDER_SOURCES = ("own output", "model output", "self output", "same output")


def load():
    with io.open(DATA, encoding="utf-8") as fh:
        return json.load(fh)


def check_dataset(d):
    """Return [(check name, passed, detail)]."""
    res = []
    dims = d["scorecard"]["dimensions"]
    wsum = round(sum(x["weight"] for x in dims), 6)
    res.append(("weights sum to 1", wsum == 1.0, "observed %s" % wsum))
    res.append(("four dimensions present", len(dims) == 4, "observed %d" % len(dims)))
    veto = [x for x in dims if x.get("veto")]
    res.append(("single veto on factual-accuracy",
                len(veto) == 1 and veto[0]["name"] == VETO_DIM,
                "veto config %s" % [x["name"] for x in veto]))
    res.append(("pass line below excellent line",
                d["scorecard"]["pass_line"] < d["scorecard"]["excellent_line"],
                "%s / %s" % (d["scorecard"]["pass_line"], d["scorecard"]["excellent_line"])))
    ids = [c["id"] for c in d["cases"]]
    res.append(("case ids unique", len(ids) == len(set(ids)), "%d cases" % len(ids)))
    for t in TYPES:
        n = sum(1 for c in d["cases"] if c["type"] == t)
        res.append(("%s cases covered" % t, n >= 3, "observed %d" % n))
    bad_fields, bad_anchor, subjective, bad_src = [], [], [], []
    for c in d["cases"]:
        for k in ("id", "type", "input", "checkpoints", "expected_source", "anchors"):
            if not c.get(k):
                bad_fields.append("%s.%s" % (c.get("id"), k))
        if len(c.get("anchors", [])) != 3:
            bad_anchor.append(c.get("id"))
        for cp in c.get("checkpoints", []):
            low = cp.lower()
            if any(w in low for w in SUBJECTIVE):
                subjective.append("%s:%s" % (c.get("id"), cp))
        src = c.get("expected_source", "")
        if len(src) < 10 or any(w in src.lower() for w in PLACEHOLDER_SOURCES):
            bad_src.append(c.get("id"))
    res.append(("case fields complete", not bad_fields, ",".join(bad_fields) or "none missing"))
    res.append(("three anchors per case", not bad_anchor, ",".join(bad_anchor) or "all present"))
    res.append(("checkpoints contain no subjective words", not subjective,
                ";".join(subjective) or "none"))
    res.append(("expected sources independent", not bad_src, ",".join(bad_src) or "all independent"))
    return res


def score(dim_scores):
    """Weighted sum over four dimensions; veto dimension at 50 or below fails."""
    dims = {x["name"]: x for x in load()["scorecard"]["dimensions"]}
    total = round(sum(dim_scores[k] * v["weight"] for k, v in dims.items()), 1)
    if dim_scores[VETO_DIM] <= 50:
        return total, "fail"
    if total >= 90:
        return total, "excellent"
    if total >= 75:
        return total, "pass"
    return total, "fail"


def main(argv):
    d = load()
    res = check_dataset(d)
    if argv and argv[0] == "--selftest":
        inj = []
        bad = json.loads(json.dumps(d, ensure_ascii=False))
        bad["scorecard"]["dimensions"][0]["weight"] = 0.1
        inj.append(("weight imbalance fails", not all(ok for _, ok, _ in check_dataset(bad))))
        bad2 = json.loads(json.dumps(d, ensure_ascii=False))
        bad2["cases"] = [c for c in bad2["cases"] if c["type"] != "boundary"]
        inj.append(("missing boundary cases fails", not all(ok for _, ok, _ in check_dataset(bad2))))
        bad3 = json.loads(json.dumps(d, ensure_ascii=False))
        bad3["cases"][0]["checkpoints"] = ["answer is basically fine"]
        inj.append(("subjective checkpoint fails", not all(ok for _, ok, _ in check_dataset(bad3))))
        bad4 = json.loads(json.dumps(d, ensure_ascii=False))
        bad4["cases"][1]["id"] = bad4["cases"][0]["id"]
        inj.append(("duplicate id fails", not all(ok for _, ok, _ in check_dataset(bad4))))
        bad5 = json.loads(json.dumps(d, ensure_ascii=False))
        bad5["cases"][0]["expected_source"] = "own output of the model"
        inj.append(("expected value from own output fails",
                    not all(ok for _, ok, _ in check_dataset(bad5))))
        good = {"factual-accuracy": 95, "workflow-completeness": 92,
                "output-format": 90, "traceability": 88}
        s, verdict = score(good)
        inj.append(("excellent sample scores excellent", verdict == "excellent" and s >= 90))
        veto = dict(good, **{"factual-accuracy": 40})
        _, v2 = score(veto)
        inj.append(("veto dimension at 40 fails", v2 == "fail" and _veto_score_check(40)))
        low = {"factual-accuracy": 76, "workflow-completeness": 74,
               "output-format": 74, "traceability": 74}
        _, v3 = score(low)
        inj.append(("below pass line fails", v3 == "fail"))
        edge = dict(good, **{"factual-accuracy": 50})
        _, v4 = score(edge)
        inj.append(("veto boundary 50 fails", v4 == "fail"))
        combined = [(n, ok) for n, ok, _ in res] + inj
        for name, ok in combined:
            print("[%s] %s" % ("PASS" if ok else "FAIL", name))
        passed = sum(1 for _, ok in combined if ok)
        print("-- %d/%d passed" % (passed, len(combined)))
        return 0 if passed == len(combined) else 3

    if argv and argv[0] == "--report":
        print("dataset version: %s" % d["dataset_version"])
        print("cases: %d (positive %d / negative %d / boundary %d)" % (
            len(d["cases"]),
            sum(1 for c in d["cases"] if c["type"] == "positive"),
            sum(1 for c in d["cases"] if c["type"] == "negative"),
            sum(1 for c in d["cases"] if c["type"] == "boundary")))
        for name, ok, detail in res:
            print("[%s] %s: %s" % ("PASS" if ok else "FAIL", name, detail))
        passed = sum(1 for _, ok, _ in res if ok)
        print("-- structure self-check %d/%d passed" % (passed, len(res)))
        print("Note: this pass count is a structure and scorecard check, not an "
              "agent behaviour pass rate; a real platform eval was not run locally.")
        return 0 if passed == len(res) else 3

    print(__doc__)
    return 1


def _veto_score_check(value):
    """Helper: veto threshold is 50 inclusive."""
    return value <= 50


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
