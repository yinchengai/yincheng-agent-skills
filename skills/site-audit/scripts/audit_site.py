#!/usr/bin/env python3
"""Site audit weighted score and gate calculator (standard library only).

Usage: python scripts/audit_site.py [--selftest] | <input.json>
Exit codes: 0 valid, 1 bad args/input, 2 blocking issue.
"""
import json
import sys

WEIGHTS = {"seo": 0.20, "accessibility": 0.20, "responsiveness": 0.15, "performance": 0.20, "visual_consistency": 0.10, "structure": 0.15}


def evaluate(data):
    out = []
    ds = data.get("dimension_scores") if isinstance(data, dict) else None
    total = None
    if not isinstance(ds, dict):
        out.append("dimension_scores missing")
    else:
        for k in WEIGHTS:
            v = ds.get(k)
            if not isinstance(v, (int, float)) or not (0 <= v <= 10):
                out.append("dimension %s must be 0-10" % k)
        if not out:
            total = round(sum(ds[k] * WEIGHTS[k] for k in WEIGHTS) * 10, 2)
    issues = data.get("issues", []) if isinstance(data, dict) else []
    has_p0 = False
    for it in issues if isinstance(issues, list) else []:
        sev = it.get("severity") if isinstance(it, dict) else None
        if sev not in ("P0", "P1", "P2"):
            out.append("issue severity invalid")
        if sev == "P0":
            has_p0 = True
    gate = data.get("gate") if isinstance(data, dict) else None
    if gate not in ("pass", "conditional", "blocked"):
        out.append("gate must be pass, conditional or blocked")
    elif has_p0 and gate != "blocked":
        out.append("P0 present requires gate=blocked")
    elif gate == "pass" and (has_p0 or total is None or total < 80):
        out.append("pass requires zero P0 and total >= 80")
    reported = data.get("total_score") if isinstance(data, dict) else None
    if isinstance(reported, (int, float)) and total is not None and abs(reported - total) > 0.5:
        out.append("reported total_score %.2f differs from computed %.2f" % (reported, total))
    return total, has_p0, out


def selftest():
    g = {"dimension_scores": {"seo": 6.0, "accessibility": 5.0, "responsiveness": 8.5, "performance": 6.5, "visual_consistency": 8.0, "structure": 7.5}, "issues": [{"code": "A11Y-02", "severity": "P0"}], "total_score": 67.0, "gate": "blocked"}
    cases = [
        ("valid blocked case", g, True),
        ("computed total 67", g, True),
        ("wrong total fails", dict(g, total_score=75.0), False),
        ("P0 with pass fails", dict(g, gate="pass"), False),
        ("invalid gate fails", dict(g, gate="green"), False),
        ("missing dimension fails", dict(g, dimension_scores={k: v for k, v in g["dimension_scores"].items() if k != "seo"}), False),
        ("no P0 and 80+ pass passes", dict(g, dimension_scores={k: 8.0 for k in WEIGHTS}, total_score=80.0, issues=[{"code": "X", "severity": "P2"}], gate="pass"), True),
        ("no P0 but below 80 pass fails", dict(g, dimension_scores={k: 7.0 for k in WEIGHTS}, total_score=70.0, issues=[{"code": "X", "severity": "P2"}], gate="pass"), False),
    ]
    failed = 0
    for nm, data, ok_exp in cases:
        total, has_p0, iss = evaluate(data)
        ok = (len(iss) == 0) == ok_exp
        if nm == "computed total 67":
            ok = (total == 67.0)
        failed += 0 if ok else 1
        print(("[PASS] " if ok else "[FAIL] ") + nm)
    print("selftest %d cases, %d failed" % (len(cases), failed))
    return 1 if failed else 0


def main(argv):
    if len(argv) == 2 and argv[1] == "--selftest":
        return selftest()
    if len(argv) != 2:
        print("Usage: python scripts/audit_site.py --selftest | <input.json>"); return 1
    try:
        data = json.load(open(argv[1], encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        print("Invalid input: %s" % exc); return 1
    total, has_p0, iss = evaluate(data)
    print("site audit: computed total=%s, P0=%s, issues=%d" % (total, has_p0, len(iss)))
    for x in iss:
        print("  [blocking] " + x)
    return 2 if iss else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
