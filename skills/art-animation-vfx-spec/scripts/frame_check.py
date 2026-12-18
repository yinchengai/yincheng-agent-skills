#!/usr/bin/env python3
"""Frame and event check for animation specs (standard library only).

Usage: python scripts/frame_check.py [--selftest] | <input.json>
Exit codes: 0 valid, 1 bad args/input, 2 blocking issue.
"""
import json
import sys


def issues(data):
    out = []
    anims = data.get("animations") if isinstance(data, dict) else None
    if not isinstance(anims, list) or not anims:
        return ["animations must be a non-empty array"]
    for i, a in enumerate(anims):
        if not isinstance(a, dict):
            out.append("animations[%d] not an object" % i); continue
        if not str(a.get("name", "")).strip():
            out.append("animations[%d] missing name" % i)
        if a.get("fps") not in (24, 30, 60):
            out.append("animations[%d].fps must be 24, 30 or 60" % i)
        fr = a.get("frames")
        if not isinstance(fr, int) or fr <= 0:
            out.append("animations[%d].frames must be integer > 0" % i); fr = None
        evs = a.get("events")
        if not isinstance(evs, list) or not evs:
            out.append("animations[%d].events must be non-empty" % i)
        else:
            if len(set(evs)) != len(evs):
                out.append("animations[%d].events has duplicates" % i)
            ef = a.get("event_frames")
            if isinstance(ef, dict) and fr:
                for k, v in ef.items():
                    if not isinstance(v, int) or v < 0 or v >= fr:
                        out.append("animations[%d].event_frames.%s outside 0..%d" % (i, k, fr - 1))
    return out


def selftest():
    good = {"animations": [{"name": "attack_a", "fps": 30, "frames": 21, "events": ["hit_open", "hit_close"], "event_frames": {"hit_open": 7, "hit_close": 10}}]}
    cases = [
        ("valid fixture", good, True),
        ("bad fps", {"animations": [dict(good["animations"][0], fps=25)]}, False),
        ("zero frames", {"animations": [dict(good["animations"][0], frames=0)]}, False),
        ("empty events", {"animations": [dict(good["animations"][0], events=[])]}, False),
        ("duplicate events", {"animations": [dict(good["animations"][0], events=["e", "e"])]}, False),
        ("missing animations", {}, False),
        ("empty name", {"animations": [dict(good["animations"][0], name="")]}, False),
        ("event frame out of range", {"animations": [dict(good["animations"][0], event_frames={"hit_open": 21})]}, False),
    ]
    failed = 0
    for nm, data, ok_exp in cases:
        ok = (len(issues(data)) == 0) == ok_exp
        failed += 0 if ok else 1
        print(("[PASS] " if ok else "[FAIL] ") + nm)
    print("selftest %d cases, %d failed" % (len(cases), failed))
    return 1 if failed else 0


def main(argv):
    if len(argv) == 2 and argv[1] == "--selftest":
        return selftest()
    if len(argv) != 2:
        print("Usage: python scripts/frame_check.py --selftest | <input.json>"); return 1
    try:
        data = json.load(open(argv[1], encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        print("Invalid input: %s" % exc); return 1
    iss = issues(data)
    print("frame check: %d issue(s)" % len(iss))
    for x in iss:
        print("  [blocking] " + x)
    return 2 if iss else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
