#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AIGC structural signal scanner (standard library only).

Computes structural indicators on an English text to show how "machine-even"
it reads. The score is NOT any platform's detection score; use it only to
compare before and after a rewrite on the same setting.

Usage:
  python scan_ai_signals.py draft.txt
  python scan_ai_signals.py draft.txt --json
  python scan_ai_signals.py --compare before.txt after.txt
  python scan_ai_signals.py --selftest

Exit codes: 0 ok / 1 bad arguments / 2 unusable input
"""
import argparse
import io
import json
import math
import os
import re
import sys
import tempfile

# Connectives: carry little information and are highly predictable.
CONNECTIVES = (
    "in conclusion", "to sum up", "overall", "in summary", "it is worth noting",
    "it is important to note", "however", "therefore", "moreover", "furthermore",
    "additionally", "consequently", "in addition", "firstly", "secondly", "thirdly",
    "finally", "meanwhile", "nevertheless", "on the other hand", "as a result",
    "for instance", "notably", "indeed", "ultimately", "thus", "hence", "also",
)

# Evaluative phrases and boilerplate typical of generated prose.
AI_PHRASES = (
    "in today's fast-paced", "in the ever-evolving", "plays a crucial role",
    "plays a vital role", "plays a pivotal role", "it is important to note",
    "it is worth noting", "a testament to", "navigating the complexities",
    "delves into", "delve into", "tapestry", "underscores the", "pivotal",
    "robust", "seamless", "holistic", "comprehensive", "multifaceted",
    "paramount", "foster", "landscape", "realm", "empower", "cutting-edge",
    "game-changer", "unlock the", "elevate", "streamline", "utilize",
    "showcase", "intricate", "nuanced", "vibrant", "meticulous", "boasts",
    "nestled", "bustling", "ever-evolving", "transformative", "leverage",
    "harness", "synergy", "navigate the", "underscore", "fruitful",
)

WORD_RE = re.compile(r"[A-Za-z0-9]+(?:['\-][A-Za-z0-9]+)*")
SENT_SPLIT = re.compile(r"(?<=[.!?;])\s+|\n+")


def read_text(path):
    if not os.path.exists(path):
        return None, "path does not exist: %s" % path
    if os.path.isdir(path):
        return None, "path is a directory, not a file: %s" % path
    try:
        with io.open(path, encoding="utf-8-sig") as fh:
            return fh.read(), None
    except OSError as exc:
        return None, "cannot read: %s" % exc
    except UnicodeDecodeError:
        return None, "not UTF-8 encoded: %s" % path


def seg_len(text):
    """Sentence length in words; punctuation is not counted."""
    return len(WORD_RE.findall(text))


def split_sentences(text):
    out = []
    for part in SENT_SPLIT.split(text):
        part = part.strip()
        if not part:
            continue
        n = seg_len(part)
        if n > 0:
            out.append((part, n))
    return out


def split_paragraphs(text):
    out = []
    for block in re.split(r"\n\s*\n|\r\n\s*\r\n", text):
        block = block.strip()
        if not block:
            continue
        n = seg_len(block)
        if n > 0:
            out.append((block, n))
    return out


def mean(xs):
    return sum(xs) / float(len(xs)) if xs else 0.0


def stdev(xs):
    if len(xs) < 2:
        return 0.0
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / float(len(xs) - 1))


def burstiness(lens):
    """Burstiness: mean absolute difference of adjacent sentence lengths / mean."""
    if len(lens) < 2:
        return 0.0
    diffs = [abs(lens[i + 1] - lens[i]) for i in range(len(lens) - 1)]
    m = mean(lens)
    return (mean(diffs) / m) if m else 0.0


def count_hits(text_low, table):
    hits = []
    for w in table:
        pattern = r"(?<![a-z])" + re.escape(w) + r"(?![a-z])"
        c = len(re.findall(pattern, text_low))
        if c:
            hits.append((w, c))
    hits.sort(key=lambda x: (-x[1], x[0]))
    return hits


def score_of(burst, sd, pcv, phrase_density, conn_density):
    """Structural risk score 0-100; higher reads more machine-even. Fixed weights."""
    parts = {}
    if burst < 0.35:
        parts["burstiness"] = 30
    elif burst < 0.45:
        parts["burstiness"] = 20
    elif burst <= 0.75:
        parts["burstiness"] = 5
    else:
        parts["burstiness"] = 0

    if sd < 3.5:
        parts["sentence-sd"] = 20
    elif sd < 5:
        parts["sentence-sd"] = 12
    elif sd <= 12:
        parts["sentence-sd"] = 3
    else:
        parts["sentence-sd"] = 0

    if pcv < 0.25:
        parts["paragraph-symmetry"] = 15
    elif pcv < 0.30:
        parts["paragraph-symmetry"] = 8
    elif pcv <= 0.55:
        parts["paragraph-symmetry"] = 2
    else:
        parts["paragraph-symmetry"] = 0

    if phrase_density > 6:
        parts["phrase-density"] = 20
    elif phrase_density > 3:
        parts["phrase-density"] = 12
    elif phrase_density > 1:
        parts["phrase-density"] = 5
    else:
        parts["phrase-density"] = 0

    if conn_density > 12:
        parts["connective-density"] = 15
    elif conn_density > 8:
        parts["connective-density"] = 8
    elif conn_density > 4:
        parts["connective-density"] = 3
    else:
        parts["connective-density"] = 0
    return min(100, sum(parts.values())), parts


def analyse(text):
    sents = split_sentences(text)
    paras = split_paragraphs(text)
    lens = [n for _, n in sents]
    plens = [n for _, n in paras]
    words = seg_len(text) or 1
    k = words / 1000.0

    sd = stdev(lens)
    burst = burstiness(lens)
    pm, psd = mean(plens), stdev(plens)
    pcv = (psd / pm) if pm else 0.0

    low = text.lower()
    phrase_hits = count_hits(low, AI_PHRASES)
    conn_hits = count_hits(low, CONNECTIVES)
    phrase_total = sum(c for _, c in phrase_hits)
    conn_total = sum(c for _, c in conn_hits)
    phrase_density = phrase_total / k if k else 0.0
    conn_density = conn_total / k if k else 0.0

    short = sum(1 for n in lens if n <= 6)
    long_ = sum(1 for n in lens if n >= 30)
    short_ratio = (short / float(len(lens)) * 100.0) if lens else 0.0
    long_ratio = (long_ / float(len(lens)) * 100.0) if lens else 0.0

    score, parts = score_of(burst, sd, pcv, phrase_density, conn_density)
    if score >= 60:
        grade = "high"
        verdict = "highly even structure; rewrite with the three-pass method"
    elif score >= 35:
        grade = "medium"
        verdict = "locally even; fix burstiness first"
    else:
        grade = "low"
        verdict = "structural features read human; do not rewrite further"

    return {
        "words": words,
        "sentences": len(sents),
        "paragraphs": len(paras),
        "sent_len_mean": round(mean(lens), 1),
        "sent_len_sd": round(sd, 1),
        "burstiness": round(burst, 2),
        "para_len_mean": round(pm, 1),
        "para_cv": round(pcv, 2),
        "short_ratio": round(short_ratio, 1),
        "long_ratio": round(long_ratio, 1),
        "phrase_hits": phrase_hits,
        "connective_hits": conn_hits,
        "phrase_density": round(phrase_density, 1),
        "connective_density": round(conn_density, 1),
        "score": score,
        "score_parts": parts,
        "grade": grade,
        "verdict": verdict,
    }


def show_single(label, r, out=sys.stdout):
    w = out.write
    w("\n=== %s ===\n" % label)
    w("words %d | sentences %d | paragraphs %d\n" % (r["words"], r["sentences"], r["paragraphs"]))
    w("\nstructural metrics\n")
    w("  mean sentence length   %6.1f words\n" % r["sent_len_mean"])
    w("  sentence length SD     %6.1f  (target 5-12; below 3.5 is high risk)\n" % r["sent_len_sd"])
    w("  burstiness             %6.2f  (target 0.45-0.75; below 0.35 is high risk)\n" % r["burstiness"])
    w("  paragraph length CV    %6.2f  (target 0.30-0.55; below 0.25 is high risk)\n" % r["para_cv"])
    w("  short sentence share   %6.1f%% (target 5-15%%, at most 6 words)\n" % r["short_ratio"])
    w("  long sentence share    %6.1f%% (30 words or more)\n" % r["long_ratio"])
    w("\nlexical signals (per 1,000 words)\n")
    w("  boilerplate density    %6.1f\n" % r["phrase_density"])
    w("  connective density     %6.1f\n" % r["connective_density"])
    if r["phrase_hits"]:
        w("  phrase hits: " + ", ".join("%s x%d" % (a, b) for a, b in r["phrase_hits"][:10]) + "\n")
    if r["connective_hits"]:
        w("  connective hits: " + ", ".join("%s x%d" % (a, b) for a, b in r["connective_hits"][:10]) + "\n")
    w("\nstructural risk score %d / 100 (%s) - %s\n" % (r["score"], r["grade"], r["verdict"]))
    w("  parts: " + ", ".join("%s %d" % (k, v) for k, v in sorted(r["score_parts"].items())) + "\n")
    w("  note: this is a structural proxy, not any platform's detection score.\n")


def show_compare(a, ra, rb):
    rows = (
        ("mean sent len", "sent_len_mean", "%.1f", "flat"),
        ("sent length SD", "sent_len_sd", "%.1f", "up"),
        ("burstiness", "burstiness", "%.2f", "up"),
        ("paragraph CV", "para_cv", "%.2f", "up"),
        ("short share", "short_ratio", "%.1f%%", "flat"),
        ("phrase density", "phrase_density", "%.1f", "down"),
        ("connective dens", "connective_density", "%.1f", "down"),
        ("risk score", "score", "%d", "down"),
    )
    w = sys.stdout.write
    w("\n=== before/after: %s ===\n" % a)
    w("%-18s %10s %10s   %s\n" % ("metric", "before", "after", "direction"))
    w("-" * 56 + "\n")
    for name, key, fmt, want in rows:
        x, y = ra[key], rb[key]
        if want == "up":
            arrow = "up, closer to target" if y > x else ("down, away from target" if y < x else "flat")
        elif want == "down":
            arrow = "down, better" if y < x else ("up, worse" if y > x else "flat")
        else:
            arrow = "change %+.1f" % (y - x)
        w("%-18s %10s %10s   %s\n" % (name, fmt % x, fmt % y, arrow))
    d = ra["score"] - rb["score"]
    if d > 0:
        w("\nrisk score dropped %d points.\n" % d)
    else:
        w("\nrisk score did not drop; check whether the rewrite created new uniform patterns.\n")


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

    ai_text = (
        "In today's fast-paced world, it is important to note that learning analytics plays a crucial role in modern education. "
        "Furthermore, these systems can collect data, and therefore they can improve outcomes. "
        "Moreover, this approach offers a comprehensive and holistic view. "
        "Additionally, it is worth noting that the results demonstrate a seamless and robust solution. "
        "In conclusion, this approach is pivotal for the future."
    )
    human_text = (
        "The module logs every click, pause and answer, then rolls them up once a day into three labels: steady, wobbling, stalled.\n\n"
        "Why a day, not a lesson? A lesson produces hundreds of clicks; no teacher reads that. A week is worse: by Friday a stall that began on Tuesday is old news. Two classes, twelve weeks, and the labels moved within the week.\n\n"
        "It has a catch, though. Students must log in daily. If they skip two days the series breaks and the label is noise."
    )
    ra, rh = analyse(ai_text), analyse(human_text)
    expect("words counted in English", seg_len("one two three.") == 3, str(seg_len("one two three.")))
    expect("sentences split on punctuation", len(split_sentences(ai_text)) == 5,
           str(len(split_sentences(ai_text))))
    expect("paragraphs split on blank lines", len(split_paragraphs(human_text)) == 3,
           str(len(split_paragraphs(human_text))))
    expect("ai sample scores higher", ra["score"] > rh["score"], "%s vs %s" % (ra["score"], rh["score"]))
    expect("ai sample grade high or medium", ra["grade"] in ("high", "medium"), ra["grade"])
    expect("human sample grade low", rh["grade"] == "low", "%s score=%s" % (rh["grade"], rh["score"]))
    expect("ai phrases detected", len(ra["phrase_hits"]) >= 3, str(ra["phrase_hits"][:3]))
    expect("connectives detected", len(ra["connective_hits"]) >= 2, str(ra["connective_hits"][:3]))
    expect("human has no phrase hits", rh["phrase_hits"] == [], str(rh["phrase_hits"]))
    expect("short ratio is a percentage", 0.0 <= rh["short_ratio"] <= 100.0, str(rh["short_ratio"]))
    expect("score parts add to score",
           sum(ra["score_parts"].values()) == ra["score"] or ra["score"] == 100)
    expect("missing path returns an error", read_text(os.path.join(tempfile.gettempdir(), "no_such_scan_file.txt"))[0] is None)
    tmp = os.path.join(tempfile.gettempdir(), "scan_selftest_sample.txt")
    with io.open(tmp, "w", encoding="utf-8") as fh:
        fh.write("One short sentence.")
    expect("utf-8 file reads back", read_text(tmp)[0] == "One short sentence.")
    try:
        os.remove(tmp)
    except OSError:
        pass
    print("-- %d/%d passed" % (ok, ok + fail))
    return 0 if fail == 0 else 3


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] == "--selftest":
        return selftest()
    ap = argparse.ArgumentParser(description="AIGC structural signal scanner (zero dependencies)")
    ap.add_argument("file", nargs="?", help="text file to scan")
    ap.add_argument("--json", action="store_true", help="print JSON")
    ap.add_argument("--compare", nargs=2, metavar=("BEFORE", "AFTER"), help="compare two drafts")
    args = ap.parse_args(argv)

    if args.compare:
        ta, ea = read_text(args.compare[0])
        if ea:
            sys.stderr.write(ea + "\n")
            return 2
        tb, eb = read_text(args.compare[1])
        if eb:
            sys.stderr.write(eb + "\n")
            return 2
        ra, rb = analyse(ta), analyse(tb)
        if args.json:
            print(json.dumps({"before": ra, "after": rb}, ensure_ascii=False, indent=2))
        else:
            show_single("before " + args.compare[0], ra)
            show_single("after " + args.compare[1], rb)
            show_compare(os.path.basename(args.compare[0]), ra, rb)
        return 0

    if not args.file:
        ap.print_help()
        return 1
    text, err = read_text(args.file)
    if err:
        sys.stderr.write(err + "\n")
        return 2
    r = analyse(text)
    if args.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        show_single(args.file, r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
