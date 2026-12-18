#!/usr/bin/env python3
"""Generate a 10-step primary ramp and CSS variables from a hex color (standard library only).

Usage:
  python scripts/design_tokens.py --primary "#1F6FEB"
  python scripts/design_tokens.py --primary "#1F6FEB" --css tokens.css
  python scripts/design_tokens.py --selftest
Exit codes: 0 valid, 1 bad arguments/input.
"""
import argparse
import re
import sys

HEX_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")
STEPS = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900]


def mix(hex1, hex2, ratio):
    a = [int(hex1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(hex2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(int(round(x + (y - x) * ratio)) for x, y in zip(a, b))


def ramp(primary):
    if not HEX_RE.match(primary):
        raise ValueError("primary must be a hex color like #1F6FEB")
    out = {}
    for step in STEPS:
        if step <= 500:
            ratio = (500 - step) / 500.0
            out[step] = mix(primary, "#FFFFFF", ratio * 0.95)
        else:
            ratio = (step - 500) / 400.0
            out[step] = mix(primary, "#08142E", ratio * 0.88)
    out[500] = primary.upper()
    return out


def css(primary):
    r = ramp(primary)
    lines = [":root {"]
    for step in STEPS:
        lines.append("  --color-primary-%d: %s;" % (step, r[step]))
    lines.append("}")
    return "\n".join(lines) + "\n"


def selftest():
    r = ramp("#1F6FEB")
    tests = [
        ("valid hex accepted", len(r) == 10),
        ("invalid hex rejected", _raises(lambda: ramp("1F6FEB"))),
        ("invalid length rejected", _raises(lambda: ramp("#1F6F"))),
        ("ramp has 10 steps", len(r) == 10),
        ("500 equals normalized primary", r[500] == "#1F6FEB"),
        ("50 is lighter than 500", int(r[50][1:3], 16) > int(r[500][1:3], 16)),
        ("900 is darker than 500", int(r[900][1:3], 16) < int(r[500][1:3], 16)),
        ("css contains primary variable", "--color-primary-500: #1F6FEB;" in css("#1F6FEB")),
    ]
    failed = 0
    for nm, ok in tests:
        failed += 0 if ok else 1
        print(("[PASS] " if ok else "[FAIL] ") + nm)
    print("selftest %d cases, %d failed" % (len(tests), failed))
    return 1 if failed else 0


def _raises(fn):
    try:
        fn(); return False
    except ValueError:
        return True


def main(argv):
    p = argparse.ArgumentParser(add_help=True)
    p.add_argument("--primary", default="")
    p.add_argument("--css", default="")
    p.add_argument("--selftest", action="store_true")
    args = p.parse_args(argv)
    if args.selftest:
        return selftest()
    if not args.primary:
        print("Usage: python scripts/design_tokens.py --primary \"#1F6FEB\" [--css tokens.css] | --selftest")
        return 1
    try:
        r = ramp(args.primary)
    except ValueError as exc:
        print("Invalid input: %s" % exc); return 1
    for step in STEPS:
        print("--color-primary-%d: %s" % (step, r[step]))
    if args.css:
        with open(args.css, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(css(args.primary))
        print("wrote %s" % args.css)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
