#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SUNO 提示词检查器（零依赖，仅标准库）。

用法：
  suno_prompt_lint.py              用内置示例自检，任何环境都能跑出结果
  suno_prompt_lint.py 输入.json     检查指定 JSON

输入字段（缺项按默认值继续，不阻塞）：
  mode            style / extend / inspect，缺省按 style
  style           Style 字段原文，必填
  lyrics          带方括号标签的歌词，缺省视为纯器乐
  exclude         逗号分隔的排除词，缺省跳过冲突检查
  target_seconds  目标时长秒数，缺省不参与判断
  has_vocals      布尔，缺省按 style 是否含人声词推断
  model           v5 / v5.5，缺省按 v5

退出码：0 无硬失败 / 2 输入不可用 / 3 存在硬失败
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
                '续接模式下 Style 为空：续接不继承原曲风格，必然体裁漂移，必须重贴风格词')
        else:
            add('FAIL', 'STYLE_EMPTY', 'Style 字段为空，无法评估')
        add('INFO', 'STYLE_STOP', 'Style 为空时其余检查项不评估，避免把未知当已知')
        return res
    add('PASS', 'STYLE_PRESENT', 'Style 字段非空，模型口径 %s' % model)

    tokens = tokenize(style)
    n = len(tokens)
    if n < 8:
        add('WARN', 'WORDS_LOW', 'Style 片段数 %d，低于 8：决定权过多交给模型' % n)
    elif n > 30:
        add('WARN', 'WORDS_HIGH', 'Style 片段数 %d，超过 30：后段词被前段稀释' % n)
    else:
        add('PASS', 'WORDS_OK', 'Style 片段数 %d，落在 10 到 30 的目标区间附近' % n)

    slots = [('GENRE', GENRE), ('MOOD', MOOD), ('VOCAL', VOCAL), ('INSTR', INSTR)]
    missing = []
    for name, table in slots:
        if not has_any(style, table):
            missing.append(name)
    has_bpm = bool(BPM_RE.search(style)) or bool(has_any(style, TEMPO_WORD))
    if not has_bpm:
        missing.append('TEMPO')
    if missing:
        add('WARN', 'SLOT_MISSING', '五槽位缺项：%s' % '、'.join(missing))
    else:
        add('PASS', 'SLOT_OK', '五槽位齐备（流派、情绪、人声、乐器与制作、速度）')

    if has_bpm:
        m = BPM_RE.search(style)
        if m:
            bpm = int(m.group(1))
            if bpm < 50 or bpm > 220:
                add('WARN', 'BPM_RANGE', 'BPM %d 超出常见区间 50 到 220' % bpm)
            else:
                add('PASS', 'BPM_OK', '已给出明确速度：%d BPM' % bpm)
        else:
            add('WARN', 'BPM_WORD_ONLY', '速度用词表达而非数字，数字约束更强')

    has_vocals = data.get('has_vocals')
    if has_vocals is None:
        has_vocals = bool(has_any(style, VOCAL)) and not has_any(style, ('instrumental', '纯器乐'))
    else:
        has_vocals = bool(has_vocals)
    if has_vocals and has_any(style, ('instrumental', '纯器乐')):
        add('WARN', 'VOCAL_CONFLICT', '标称有人声，但 Style 里写了器乐词，方向冲突')
    if not has_vocals and has_any(style, ('vocal', 'vocals', '人声', '女声', '男声')):
        add('WARN', 'VOCAL_CONFLICT', '标称器乐，但 Style 里出现了人声词')

    tags = [t.strip() for t in TAG_RE.findall(lyrics)]
    if lyrics.strip():
        if not tags:
            add('WARN', 'NO_STRUCT_TAG', '歌词框没有方括号标签，段落顺序不可控')
        else:
            low = [t.lower() for t in tags]
            perf = [t for t in low if any(p in t for p in PERFORM)]
            struct = [t for t in low if any(s in t for s in STRUCT)]
            if has_vocals and not any('chorus' in t for t in struct):
                add('WARN', 'NO_CHORUS', '有歌词但没标副歌段落，钩子位置不定')
            if len(perf) > 6:
                add('WARN', 'PERF_TOO_MANY',
                    '表演标签 %d 个，超过 6：标得越密越僵，建议只留关键事件' % len(perf))
            long_tag = [t for t in tags
                        if len(t) > 18
                        or t.strip().endswith(('。', '.', '，', ','))
                        or any(h in t for h in NOTE_HINT)]
            if long_tag:
                add('WARN', 'TAG_SENTENCE', '方括号里像句子：%s，容易被忽略或唱出来'
                    % '、'.join(long_tag[:3]))
            if not long_tag and not (len(perf) > 6):
                add('PASS', 'TAG_OK', '结构标签 %d 个、表演标签 %d 个，形式正常'
                    % (len(struct), len(perf)))
    else:
        add('PASS', 'LYRICS_INSTRUMENTAL', '歌词框为空，按纯器乐处理')

    if exclude.strip():
        ex_tokens = [t.strip().lower() for t in re.split(r'[,、，;；]+', exclude) if t.strip()]
        if len(ex_tokens) > 8:
            add('WARN', 'EXCLUDE_LONG',
                '排除清单 %d 条，超过 8：先回头确认主车道是否定清' % len(ex_tokens))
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
                '排除清单与 Style 同词冲突：%s，模型会任选一边' % '、'.join(sorted(set(clash))))
        else:
            add('PASS', 'EXCLUDE_OK', '排除清单 %d 条，与 Style 无同词冲突' % len(ex_tokens))
    else:
        add('PASS', 'EXCLUDE_EMPTY', '未提供排除清单，跳过冲突检查（不影响其他结论）')

    sec = data.get('target_seconds')
    if sec:
        try:
            sec = float(sec)
        except (TypeError, ValueError):
            add('WARN', 'TARGET_INVALID', 'target_seconds 不是数字，忽略该项')
            sec = 0
        if sec and sec < 30 and 'intro' in (lyrics or '').lower():
            add('WARN', 'SHORT_WITH_INTRO',
                '目标 %.0f 秒却排了前奏，钩子可能来不及出现' % sec)
        elif sec:
            add('PASS', 'TARGET_OK', '目标时长 %.0f 秒' % sec)
    return res


def report(res, title):
    print('== %s ==' % title)
    for lv, code, msg in res:
        print('[%s] %s %s' % (lv, code, msg))
    n_fail = len([1 for lv, _, _ in res if lv == 'FAIL'])
    n_warn = len([1 for lv, _, _ in res if lv == 'WARN'])
    n_pass = len([1 for lv, _, _ in res if lv == 'PASS'])
    if n_fail:
        print('-- 结论：%d 项硬失败、%d 项提示、%d 项通过，先修硬失败再花积分' % (n_fail, n_warn, n_pass))
    elif n_warn:
        print('-- 结论：无硬失败、%d 项提示、%d 项通过，可生成但建议先看提示项' % (n_warn, n_pass))
    else:
        print('-- 结论：全项通过（%d 项），可直接粘贴生成' % n_pass)
    return 3 if n_fail else 0


SAMPLE = {
    'mode': 'style',
    'style': ('warm lo-fi hip-hop, intimate and unhurried, soft Rhodes piano, '
              'brushed drums, upright bass, breathy female vocal, tape saturation, '
              '82 BPM'),
    'lyrics': ('[Intro]\n(mmm)\n\n[Verse 1]\n窗外的雨停在半空\n我把灯留到天亮\n\n'
               '[Chorus]\n再等一分钟\n再等一分钟'),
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
        return None, '无法读取：%s' % exc
    try:
        data = json.loads(raw)
    except ValueError as exc:
        return None, 'JSON 解析失败：%s' % exc
    if not isinstance(data, dict):
        return None, 'JSON 顶层必须是对象'
    return data, None


def main(argv):
    if argv and argv[0] in ('-h', '--help'):
        print(__doc__)
        return 0
    if argv:
        data, err = load(argv[0])
        if err:
            print('x 输入不可用：%s' % err)
            return 2
        return report(check(data), '输入文件 %s' % argv[0])
    rc1 = report(check(SAMPLE), '内置正例（口播 BGM 45 秒）')
    print('')
    rc2 = report(check(SAMPLE_BAD), '内置反例甲（续接时 Style 为空，必须拒绝）')
    print('')
    rc3 = report(check(SAMPLE_WEAK), '内置反例乙（弱提示词加备注标签，放行但标记）')
    ok = (rc1 == 0 and rc2 == 3 and rc3 == 3)
    print('')
    print('-- 自检：%s' % ('通过（正例零硬失败，两个反例均按预期拒绝）' if ok
                          else '未通过，脚本行为与预期不符，请先修脚本'))
    return 0 if ok else 3


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
