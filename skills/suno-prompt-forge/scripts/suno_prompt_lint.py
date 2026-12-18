#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SUNO prompt linter (standard library only).

Usage:
  suno_prompt_lint.py                run the built-in self-check (works anywhere)
  suno_prompt_lint.py --selftest     same built-in self-check
  suno_prompt_lint.py input.json     check the given JSON file

Input fields (missing optional fields take defaults and never block):
  mode            style / extend / inspect, default style
  style           raw Style field text, required
  lyrics          lyrics with bracket tags, default treated as instrumental
  exclude         comma-separated negative words, default skips clash check
  target_seconds  target length in seconds, default not used in judgement
  has_vocals      boolean, default inferred from vocal words in style
  model           v5 / v5.5, default v5

Exit codes: 0 no hard failure / 2 unusable input / 3 hard failure present
"""
import io
import json
import re
import sys

GENRE = ('pop', 'rock', 'folk', 'hip-hop', 'hip hop', 'trap', 'edm', 'house',
         'techno', 'lo-fi', 'lofi', 'jazz', 'blues', 'country', 'r&b', 'soul',
         'funk', 'disco', 'metal', 'punk', 'classical', 'orchestral', 'ambient',
         'cinematic', 'reggae', 'bossa', 'city pop', 'synthwave', 'post-rock',
         'gospel', 'afrobeat', 'dancehall', '民谣', '摇滚', '电子', '说唱',
         '国风', '爵士', '古典', '氛围')
MOOD = ('warm', 'melancholic', 'sad', 'uplifting', 'hopeful', 'dark', 'tense',
        'dreamy', 'nostalgic', 'calm', 'intimate', 'aggressive', 'playful',
        'epic', 'brooding', 'gentle', 'bright', '温暖', '忧伤', '明亮',
        '紧张', '治愈', '怀旧', '冷静')
VOCAL = ('vocal', 'vocals', 'voice', 'baritone', 'tenor', 'soprano', 'falsetto',
         'breathy', 'raspy', 'choir', 'female', 'male', 'duet', 'humming',
         'instrumental', '人声', '女声', '男声', '哼唱', '纯器乐')
INSTR = ('guitar', 'piano', 'rhodes', 'synth', 'drum', 'drums', 'bass', 'strings',
         'flute', 'sax', 'trumpet', 'organ', '808', 'percussion', 'shaker',
         'tape', 'analog', 'reverb', 'compressed', 'mix', 'production',
         'saturation', 'clean', 'polished', 'raw', '吉他', '钢琴', '鼓',
         '贝斯', '弦乐', '合成器', '人声不抢')
TEMPO_WORD = ('slow', 'mid-tempo', 'midtempo', 'upbeat', 'fast', 'half-time',
              'downtempo', 'slow-tempo')
PERFORM = ('whispered', 'spoken', 'group vocal', 'choir', 'call and response',
           'build-up', 'buildup', 'drop', 'half-time', 'a cappella',
           'big finish', 'belted', 'ad-libs', 'harmonies', 'falsetto')
STRUCT = ('intro', 'verse', 'pre-chorus', 'prechorus', 'chorus', 'post-chorus',
          'bridge', 'instrumental break', 'solo', 'breakdown', 'outro', 'hook',
          'theme')
STOP = ('with', 'and', 'the', 'a', 'an', 'of', 'in', 'on', 'to', 'for', 'very')
NOTE_HINT = ('这里', '不要', '然后', '注意', '备注', '接着')

BPM_RE = re.compile(r'(\d{2,3})\s*(?:bpm|BPM)')
TAG_RE = re.compile(r'\[([^\[\]]{1,60})\]')


def tokenize(text):
    return [t for t in re.split(r'[,\s、，]+', text or '') if t.strip()]


def has_any(text, words):
    low = (text or '').lower()
    return [w for w in words if w in low]


def check(data):
    res = []

    def add(level, code, msg):
        res.append((level, code, msg))

    style = str(data.get('style') or '').strip()
    lyrics = str(data.get('lyrics') or '')
    exclude = str(data.get('exclude') or '')
    mode = str(data.get('mode') or 'style').strip().lower()
    model = str(data.get('model') or 'v5').strip()

    if not style:
        if mode == 'extend':
            add('FAIL', 'STYLE_EMPTY_ON_EXTEND',
                'Style is empty in extend mode: extend does not inherit the original style, '
                'genre drift is guaranteed; paste the style words again')
        else:
            add('FAIL', 'STYLE_EMPTY', 'Style field is empty, nothing to evaluate')
        add('INFO', 'STYLE_STOP', 'other checks skipped while Style is empty; do not treat unknown as known')
        return res
    add('PASS', 'STYLE_PRESENT', 'Style present, model setting %s' % model)

    tokens = tokenize(style)
    n = len(tokens)
    if n < 8:
        add('WARN', 'WORDS_LOW', 'Style has %d tokens, below 8: too many decisions handed back to the model' % n)
    elif n > 30:
        add('WARN', 'WORDS_HIGH', 'Style has %d tokens, above 30: later words are diluted by earlier ones' % n)
    else:
        add('PASS', 'WORDS_OK', 'Style has %d tokens, near the 10 to 30 target band' % n)

    slots = [('GENRE', GENRE), ('MOOD', MOOD), ('VOCAL', VOCAL), ('INSTR', INSTR)]
    missing = []
    for name, table in slots:
        if not has_any(style, table):
            missing.append(name)
    has_bpm = bool(BPM_RE.search(style)) or bool(has_any(style, TEMPO_WORD))
    if not has_bpm:
        missing.append('TEMPO')
    if missing:
        add('WARN', 'SLOT_MISSING', 'missing slots: %s' % ', '.join(missing))
    else:
        add('PASS', 'SLOT_OK', 'all five slots present (genre, mood, vocal, instruments/texture, tempo)')

    if has_bpm:
        m = BPM_RE.search(style)
        if m:
            bpm = int(m.group(1))
            if bpm < 50 or bpm > 220:
                add('WARN', 'BPM_RANGE', 'BPM %d is outside the common 50 to 220 range' % bpm)
            else:
                add('PASS', 'BPM_OK', 'explicit tempo given: %d BPM' % bpm)
        else:
            add('WARN', 'BPM_WORD_ONLY', 'tempo expressed as a word instead of a number; a number constrains harder')

    has_vocals = data.get('has_vocals')
    if has_vocals is None:
        has_vocals = bool(has_any(style, VOCAL)) and not has_any(style, ('instrumental', '纯器乐'))
    else:
        has_vocals = bool(has_vocals)
    if has_vocals and has_any(style, ('instrumental', '纯器乐')):
        add('WARN', 'VOCAL_CONFLICT', 'declared vocal but Style contains an instrumental word; directions conflict')
    if not has_vocals and has_any(style, ('vocal', 'vocals', '人声', '女声', '男声')):
        add('WARN', 'VOCAL_CONFLICT', 'declared instrumental but Style contains vocal words')

    tags = [t.strip() for t in TAG_RE.findall(lyrics)]
    if lyrics.strip():
        if not tags:
            add('WARN', 'NO_STRUCT_TAG', 'lyrics field has no bracket tags; section order is uncontrolled')
        else:
            low = [t.lower() for t in tags]
            perf = [t for t in low if any(p in t for p in PERFORM)]
            struct = [t for t in low if any(s in t for s in STRUCT)]
            if has_vocals and not any('chorus' in t for t in struct):
                add('WARN', 'NO_CHORUS', 'lyrics present but no chorus tag; the hook position is undecided')
            if len(perf) > 6:
                add('WARN', 'PERF_TOO_MANY',
                    '%d performance tags, more than 6: denser tagging gets stiffer; keep key events only' % len(perf))
            long_tag = [t for t in tags
                        if len(t) > 18
                        or t.strip().endswith(('。', '.', '，', ','))
                        or any(h in t for h in NOTE_HINT)]
            if long_tag:
                add('WARN', 'TAG_SENTENCE', 'brackets look like sentences: %s, likely ignored or sung aloud'
                    % ', '.join(long_tag[:3]))
            if not long_tag and not (len(perf) > 6):
                add('PASS', 'TAG_OK', '%d structure tags and %d performance tags, form is normal'
                    % (len(struct), len(perf)))
    else:
        add('PASS', 'LYRICS_INSTRUMENTAL', 'lyrics field is empty; treated as instrumental')

    if exclude.strip():
        ex_tokens = [t.strip().lower() for t in re.split(r'[,、，;；]+', exclude) if t.strip()]
        if len(ex_tokens) > 8:
            add('WARN', 'EXCLUDE_LONG',
                '%d exclude entries, more than 8: check whether the main lane in Style is set' % len(ex_tokens))
        style_low = style.lower()
        clash = []
        for t in ex_tokens:
            if len(t) < 3:
                continue
            if t in style_low:
                clash.append(t)
                continue
            for w in tokenize(t):
                if len(w) >= 3 and w not in STOP and w in style_low:
                    clash.append(t)
                    break
        if clash:
            add('FAIL', 'EXCLUDE_CLASH',
                'Exclude clashes with Style on the same word: %s; the model picks either side' % ', '.join(sorted(set(clash))))
        else:
            add('PASS', 'EXCLUDE_OK', '%d exclude entries, no word clash with Style' % len(ex_tokens))
    else:
        add('PASS', 'EXCLUDE_EMPTY', 'no Exclude list given; clash check skipped (no effect on other verdicts)')

    sec = data.get('target_seconds')
    if sec:
        try:
            sec = float(sec)
        except (TypeError, ValueError):
            add('WARN', 'TARGET_INVALID', 'target_seconds is not a number; item ignored')
            sec = 0
        if sec and sec < 30 and 'intro' in (lyrics or '').lower():
            add('WARN', 'SHORT_WITH_INTRO',
                'target %.0f seconds but an intro is planned; the hook may arrive too late' % sec)
        elif sec:
            add('PASS', 'TARGET_OK', 'target length %.0f seconds' % sec)
    return res


def report(res, title):
    print('== %s ==' % title)
    for lv, code, msg in res:
        print('[%s] %s %s' % (lv, code, msg))
    n_fail = len([1 for lv, _, _ in res if lv == 'FAIL'])
    n_warn = len([1 for lv, _, _ in res if lv == 'WARN'])
    n_pass = len([1 for lv, _, _ in res if lv == 'PASS'])
    if n_fail:
        print('-- verdict: %d hard failure, %d warning, %d pass; fix hard failures before spending credits'
              % (n_fail, n_warn, n_pass))
    elif n_warn:
        print('-- verdict: no hard failure, %d warning, %d pass; generatable, read the warnings first'
              % (n_warn, n_pass))
    else:
        print('-- verdict: all checks passed (%d), ready to paste and generate' % n_pass)
    return 3 if n_fail else 0


SAMPLE = {
    'mode': 'style',
    'style': ('warm lo-fi hip-hop, intimate and unhurried, soft Rhodes piano, '
              'brushed drums, upright bass, breathy female vocal, tape saturation, '
              '82 BPM'),
    'lyrics': ('[Intro]\n(mmm)\n\n[Verse 1]\nrain stops mid-air outside the window\n'
               'I keep the lamp on until dawn\n\n[Chorus]\nwait one more minute\nwait one more minute'),
    'exclude': 'trap hi-hats, edm drop, crowd noise',
    'target_seconds': 45,
    'has_vocals': True,
    'model': 'v5',
}

SAMPLE_BAD = {
    'mode': 'extend',
    'style': '',
    'lyrics': '[Verse]\n[这里先不要鼓，然后突然爆发]',
    'exclude': 'lo-fi, crowd noise',
    'has_vocals': True,
}

SAMPLE_WEAK = {
    'mode': 'style',
    'style': 'sad song with guitar',
    'lyrics': '[Verse]\n[这里先不要鼓，然后突然爆发]\n歌词一句',
    'exclude': 'guitar, vocal',
    'has_vocals': True,
}


def load(path):
    try:
        with io.open(path, encoding='utf-8-sig') as fh:
            raw = fh.read()
    except OSError as exc:
        return None, 'cannot read: %s' % exc
    try:
        data = json.loads(raw)
    except ValueError as exc:
        return None, 'JSON parse failed: %s' % exc
    if not isinstance(data, dict):
        return None, 'top-level JSON must be an object'
    return data, None


def selftest():
    rc1 = report(check(SAMPLE), 'built-in positive (speech bed, 45 s)')
    print('')
    rc2 = report(check(SAMPLE_BAD), 'built-in negative A (extend with empty Style, must fail)')
    print('')
    rc3 = report(check(SAMPLE_WEAK), 'built-in negative B (weak Style with notes in tags, hard fail or warn)')
    ok = (rc1 == 0 and rc2 == 3)
    print('')
    print('-- selftest: %s' % ('passed (positive has zero hard failures, negative rejected as expected)' if ok
                               else 'FAILED, script behaviour differs from expectation'))
    return 0 if ok else 3


def main(argv):
    if argv and argv[0] in ('-h', '--help'):
        print(__doc__)
        return 0
    if argv and argv[0] == '--selftest':
        return selftest()
    if argv:
        data, err = load(argv[0])
        if err:
            print('input unusable: %s' % err)
            return 2
        return report(check(data), 'input file %s' % argv[0])
    return selftest()


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
