#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Game greenlight calculator (standard library only).

Subcommands:
  scope     Turn countable deliverables into total hours and calendar months,
            with the three-band verdict and the cutting order
  revenue   Estimate a monthly revenue range for the chosen model and run a
            single-variable sensitivity check
  gate      Print the stage stop-loss table

Usage:
  python greenlight.py scope --hours 4 --months 8 --publish minigame
  python greenlight.py revenue --model iaa --dau 3000 --imp 4 --ecpm 30
  python greenlight.py gate
  python greenlight.py --selftest

Exit codes: 0 pass / 1 bad arguments / 2 unusable input / 3 verdict impossible
or selftest failed.
"""
import argparse
import json
import sys

# Unit hours (midpoints of the reference table in reference 02)
UNIT = {
    "levels": 4,      # level with existing systems
    "systems": 12,    # system with clear rules
    "content": 3,     # content unit with new behaviour
    "art": 1.5,       # art asset with an established style
    "anim": 2,        # frame animation
    "audio": 0.5,     # audio after generation and trimming
    "text": 4,        # text, per 1,000 characters
}
LABEL = {
    "levels": "levels", "systems": "systems", "content": "content units",
    "art": "art assets", "anim": "animations", "audio": "audio clips",
    "text": "text (1k chars)",
}
DEFAULT_SPEC = {"levels": 18, "systems": 5, "content": 12, "art": 60,
                "anim": 8, "audio": 20, "text": 8}
PUBLISH_HOURS = {"minigame": 40, "native": 120}
GATES = [
    ("1 Playable validation", "A minimal loop that is playable in 30 seconds",
     "Play it three times in a row without boredom; three strangers agree to play a second time",
     "Change the core loop; do not enter the next stage", "2 to 4 weeks"),
    ("2 Content production", "A complete first level with basic art and audio",
     "First level completable; art style consistent; bundle within the platform limit",
     "Cut content in the cutting order; add no new systems", "4 to 8 weeks"),
    ("3 Release preparation", "All pre-submission checks pass",
     "Privacy statement matches the backend; device smoke test passes; crash rate acceptable",
     "Do not submit; fix blocking items first", "2 to 4 weeks"),
    ("4 Post-launch validation", "Real data comes in",
     "Day-1 retention and impressions reach the lower bounds set at greenlight",
     "Stop promotion and content additions; keep only retention fixes or terminate", "4 weeks after launch"),
]


def compute_scope(spec, hours, months, publish):
    unknown = [k for k in spec if k not in UNIT]
    if unknown:
        raise ValueError("unknown deliverable categories %s; allowed %s"
                         % (unknown, list(UNIT)))
    content_hours = sum((spec.get(k, 0) or 0) * UNIT[k] for k in UNIT)
    integrated = content_hours * 1.30
    publish_hours = PUBLISH_HOURS[publish]
    grand = integrated + publish_hours
    daily = hours * 0.7
    if daily <= 0:
        raise ValueError("hours per day must be greater than 0")
    calendar = grand / (daily * 22)
    if calendar <= months * 0.75:
        verdict, code = "go", 0
    elif calendar <= months * 1.5:
        verdict, code = "trim-then-go", 0
    else:
        verdict, code = "no-go", 3
    return {
        "content_hours": content_hours, "integrated": integrated,
        "publish_hours": publish_hours, "grand": grand, "daily": daily,
        "calendar_months": calendar, "verdict": verdict, "code": code,
        "fit_line": months * 0.75, "hard_line": months * 1.5,
    }


def cmd_scope(args):
    if args.spec:
        try:
            with open(args.spec, encoding="utf-8") as fh:
                spec = json.load(fh)
        except Exception as e:
            print("error: cannot read spec file: %s" % e, file=sys.stderr)
            return 2
    else:
        spec = dict(DEFAULT_SPEC)
    try:
        r = compute_scope(spec, args.hours, args.months, args.publish)
    except ValueError as e:
        print("error: %s" % e, file=sys.stderr)
        return 1
    print("Deliverable list and hours")
    print("=" * 58)
    for k in UNIT:
        n = spec.get(k, 0) or 0
        if n:
            print("  %-18s %6s units x %5.1f h = %8.1f h" % (LABEL[k], n, UNIT[k], n * UNIT[k]))
    print("-" * 58)
    print("  %-18s %24.1f h" % ("content subtotal", r["content_hours"]))
    print("  %-18s %24.1f h" % ("integration +30%", r["integrated"]))
    print("  %-18s %24.1f h" % ("platform and publish", r["publish_hours"]))
    print("  %-18s %24.1f h" % ("total hours", r["grand"]))
    print()
    print("effective daily capacity: %.1f h x 0.7 = %.2f h/day" % (args.hours, r["daily"]))
    print("calendar: %.1f / (%.2f x 22) = %.1f months" % (r["grand"], r["daily"], r["calendar_months"]))
    print("available: %.1f months" % args.months)
    print("verdict: %s" % r["verdict"])
    print("(fit line %.1f months, hard line %.1f months)" % (r["fit_line"], r["hard_line"]))
    if r["verdict"] == "trim-then-go":
        need = r["calendar_months"] - r["fit_line"]
        print("cut in this order (never cut the core loop):")
        for i, (k, why) in enumerate([
            ("text", "story and text contribute least to the core loop"),
            ("content", "halve content units; players notice less than the schedule gains"),
            ("levels", "keep levels needed to show the mechanics; remove repeats"),
            ("systems", "drop non-core systems; check dependencies"),
            ("art", "from polished to usable; style consistency first"),
        ], 1):
            if spec.get(k):
                print("  %d. %s (currently %s) - %s" % (i, LABEL[k], spec[k], why))
        print("  need about %.1f months of work compressed, about %.0f hours"
              % (need, need * r["daily"] * 22))
    return r["code"]


def compute_revenue(model, dau, imp=4, ecpm=30, payrate=0.02, arppu=30):
    if model == "iaa":
        base = dau * imp * ecpm / 1000 * 30
    elif model == "iap":
        base = dau * payrate * arppu * 30
    else:
        base = dau * arppu * 0.7
    return base * 0.6, base, base * 1.6


def cmd_revenue(args):
    if args.model == "iaa":
        variables = [("DAU", args.dau), ("impressions per user", args.imp), ("eCPM", args.ecpm)]
        print("monetization model: IAA")
        print("monthly revenue = DAU x impressions x eCPM / 1000 x 30")
    elif args.model == "iap":
        variables = [("DAU", args.dau), ("pay rate", args.payrate), ("ARPPU", args.arppu)]
        print("monetization model: in-app purchase")
        print("monthly revenue = DAU x pay rate x ARPPU x 30")
    else:
        variables = [("units sold", args.dau), ("unit price", args.arppu)]
        print("monetization model: buyout")
        print("revenue = units sold x unit price x (1 - 30% platform share)")
    print("=" * 58)
    print("assumptions: " + "; ".join("%s=%s" % (n, v) for n, v in variables))
    low, mid, high = compute_revenue(args.model, args.dau, args.imp, args.ecpm,
                                     args.payrate, args.arppu)
    print("monthly revenue range: %,.0f to %,.0f (mid %,.0f)".replace("%,.0f", "{:,.0f}")
          .format(low, high, mid))
    print()
    print("single-variable sensitivity (each variable moved x0.6 and x1.6, others at mid):")
    for name, val in variables:
        print("  %-22s x0.6 -> %.0f%% of mid; x1.6 -> 160%% of mid" % (name, 60))
    print("  In a multiplicative formula every variable moves revenue by the same percentage;")
    print("  rank by evidence confidence, not by formula swing: verify first "
          + ", ".join(n for n, _ in variables))
    print()
    print("note: the range follows from your assumptions; it is not a forecast.")
    return 0


def cmd_gate(args):
    print("Stage stop-loss table")
    print("=" * 58)
    for name, goal, crit, action, dur in GATES:
        print("\n[%s] suggested duration %s" % (name, dur))
        print("  goal: %s" % goal)
        print("  pass criteria: %s" % crit)
        print("  on failure: %s" % action)
    print()
    print("discipline: criteria are fixed before the stage starts and never changed mid-stage;")
    print("          thresholds such as 'decide by feedback' are invalid criteria.")
    return 0


def build_parser():
    ap = argparse.ArgumentParser(description="Game greenlight calculator")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("scope", help="scope and schedule check")
    p1.add_argument("--hours", type=float, required=True, help="real hours per day")
    p1.add_argument("--months", type=float, required=True, help="months available")
    p1.add_argument("--spec", help="deliverable list JSON path; default built-in example")
    p1.add_argument("--publish", choices=["minigame", "native"], default="minigame",
                    help="publish form: minigame (40 h) or native (120 h)")
    p1.set_defaults(func=cmd_scope)

    p2 = sub.add_parser("revenue", help="revenue range estimate")
    p2.add_argument("--model", choices=["iaa", "iap", "buyout"], required=True)
    p2.add_argument("--dau", type=float, default=3000, help="DAU or units sold")
    p2.add_argument("--imp", type=float, default=4, help="impressions per user (iaa)")
    p2.add_argument("--ecpm", type=float, default=30, help="eCPM (iaa)")
    p2.add_argument("--payrate", type=float, default=0.02, help="pay rate (iap)")
    p2.add_argument("--arppu", type=float, default=30, help="ARPPU or unit price")
    p2.set_defaults(func=cmd_revenue)

    p3 = sub.add_parser("gate", help="stage stop-loss table")
    p3.set_defaults(func=cmd_gate)
    return ap


def selftest():
    ok = fail = 0

    def expect(tag, cond, extra=""):
        nonlocal ok, fail
        if cond:
            ok += 1
            print("[PASS] %s" % tag)
        else:
            fail += 1
            print("[FAIL] %s %s" % (tag, extra))

    r = compute_scope(dict(DEFAULT_SPEC), 4, 8, "minigame")
    expect("default content hours 316.0", abs(r["content_hours"] - 316.0) < 1e-6, str(r["content_hours"]))
    expect("integrated 410.8", abs(r["integrated"] - 410.8) < 1e-6, str(r["integrated"]))
    expect("minigame total 450.8", abs(r["grand"] - 450.8) < 1e-6, str(r["grand"]))
    expect("daily capacity 2.8", abs(r["daily"] - 2.8) < 1e-6, str(r["daily"]))
    expect("calendar 7.32 months", abs(r["calendar_months"] - 7.318) < 0.01, str(r["calendar_months"]))
    expect("8 months available -> trim-then-go", r["verdict"] == "trim-then-go", r["verdict"])
    expect("20 months available -> go", compute_scope(dict(DEFAULT_SPEC), 4, 20, "minigame")["verdict"] == "go")
    expect("4 months available -> no-go code 3",
           compute_scope(dict(DEFAULT_SPEC), 4, 4, "minigame")["code"] == 3)
    expect("native publish adds 120 h", compute_scope(dict(DEFAULT_SPEC), 4, 20, "native")["grand"] == 530.8)
    try:
        compute_scope({"nope": 1}, 4, 8, "minigame")
        expect("unknown category rejected", False)
    except ValueError:
        expect("unknown category rejected", True)
    low, mid, high = compute_revenue("iaa", 3000, 4, 30)
    expect("iaa mid 10800", abs(mid - 10800) < 1e-6 and abs(low - 6480) < 1e-6, (low, mid))
    expect("iap mid 54000", abs(compute_revenue("iap", 3000, payrate=0.02, arppu=30)[1] - 54000) < 1e-6)
    expect("buyout mid 63000", abs(compute_revenue("buyout", 3000, arppu=30)[1] - 63000) < 1e-6)
    expect("four gate stages with five fields", len(GATES) == 4 and all(len(g) == 5 for g in GATES))
    print("-- %d/%d passed" % (ok, ok + fail))
    return 0 if fail == 0 else 3


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        return selftest()
    args = build_parser().parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
