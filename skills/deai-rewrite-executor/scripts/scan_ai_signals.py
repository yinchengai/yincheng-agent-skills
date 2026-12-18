#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AIGC 结构信号扫描器（零依赖，仅用标准库）。

给一段中文文本算结构指标，判断它有多"像机器写的"。
分数不是任何平台的检测分数，只用于同口径比较改前改后。

用法：
  python scan_ai_signals.py 稿件.txt
  python scan_ai_signals.py 稿件.txt --json
  python scan_ai_signals.py --compare 原文.txt 改写稿.txt

退出码：0 正常 / 1 参数错误 / 2 输入不可用
"""
import argparse
import io
import json
import math
import os
import re
import sys

# 连接组织：不承载信息，却是高度可预测的
CONNECTIVES = (
    '综上所述', '综上', '由此可见', '可见', '需要注意的是', '值得注意的是',
    '然而', '因此', '此外', '同时', '从而', '进而', '并且', '而且',
    '首先', '其次', '再次', '最后', '总之', '基于此', '在此背景下',
    '一方面', '另一方面', '与此同时', '总的来说',
)

# 评价性高频词与套话
AI_PHRASES = (
    '重要现实意义', '重要意义', '具有重要的理论意义', '显著优势', '值得进一步',
    '深入挖掘', '有效提升', '深刻揭示', '综合运用', '赋能', '凸显',
    '不可或缺', '日益突出', '普遍关注', '形成闭环', '共同构成',
    '在一定程度上', '从某种意义上说', '扮演着', '重要载体',
    '发挥着重要作用', '提供了有力支撑', '奠定了坚实基础',
    '取得了显著成效', '具有广阔前景', '值得推广',
)

CJK = re.compile(r'[\u4e00-\u9fff]')
EN_WORD = re.compile(r'[A-Za-z]+')
SENT_SPLIT = re.compile(r'[。！？；!?;]+|\n+')


def read_text(path):
    if not os.path.exists(path):
        return None, '路径不存在：%s' % path
    if not os.path.isdir(path):
        try:
            with io.open(path, encoding='utf-8-sig') as fh:
                return fh.read(), None
        except OSError as exc:
            return None, '无法读取：%s' % exc
        except UnicodeDecodeError:
            return None, '不是 UTF-8 编码：%s' % path
    return None, '路径不是文件（可能是目录）：%s' % path


def seg_len(text):
    """句长：中文字符数 + 英文单词数。标点不计入。"""
    return len(CJK.findall(text)) + len(EN_WORD.findall(text))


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
    for block in re.split(r'\n\s*\n|\r\n\s*\r\n', text):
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
    """突发度：相邻句长差的平均绝对值 / 平均句长。"""
    if len(lens) < 2:
        return 0.0
    diffs = [abs(lens[i + 1] - lens[i]) for i in range(len(lens) - 1)]
    m = mean(lens)
    return (mean(diffs) / m) if m else 0.0


def count_hits(text, table):
    hits = []
    for w in table:
        c = text.count(w)
        if c:
            hits.append((w, c))
    hits.sort(key=lambda x: (-x[1], x[0]))
    return hits


def score_of(burst, sd, pcv, phrase_density, conn_density):
    """结构风险分 0-100，越高越像机器写。各分项权重固定，便于复算。"""
    parts = {}

    if burst < 0.35:
        parts['突发度'] = 30
    elif burst < 0.45:
        parts['突发度'] = 20
    elif burst <= 0.75:
        parts['突发度'] = 5
    else:
        parts['突发度'] = 0

    if sd < 8:
        parts['句长离散'] = 20
    elif sd < 10:
        parts['句长离散'] = 12
    elif sd <= 16:
        parts['句长离散'] = 3
    else:
        parts['句长离散'] = 0

    if pcv < 0.25:
        parts['段落对称'] = 15
    elif pcv < 0.30:
        parts['段落对称'] = 8
    elif pcv <= 0.55:
        parts['段落对称'] = 2
    else:
        parts['段落对称'] = 0

    if phrase_density > 6:
        parts['套话密度'] = 20
    elif phrase_density > 3:
        parts['套话密度'] = 12
    elif phrase_density > 1:
        parts['套话密度'] = 5
    else:
        parts['套话密度'] = 0

    if conn_density > 8:
        parts['连接词密度'] = 15
    elif conn_density > 4:
        parts['连接词密度'] = 8
    elif conn_density > 2:
        parts['连接词密度'] = 3
    else:
        parts['连接词密度'] = 0

    return min(100, sum(parts.values())), parts


def analyse(text):
    sents = split_sentences(text)
    paras = split_paragraphs(text)
    lens = [n for _, n in sents]
    plens = [n for _, n in paras]

    total = seg_len(text) or 1
    k = total / 1000.0

    sd = stdev(lens)
    burst = burstiness(lens)
    pm, psd = mean(plens), stdev(plens)
    pcv = (psd / pm) if pm else 0.0

    phrase_hits = count_hits(text, AI_PHRASES)
    conn_hits = count_hits(text, CONNECTIVES)
    phrase_total = sum(c for _, c in phrase_hits)
    conn_total = sum(c for _, c in conn_hits)

    phrase_density = phrase_total / k if k else 0.0
    conn_density = conn_total / k if k else 0.0

    short = sum(1 for n in lens if n <= 10)
    long_ = sum(1 for n in lens if n >= 45)
    short_ratio = (short / float(len(lens)) * 100.0) if lens else 0.0
    long_ratio = (long_ / float(len(lens)) * 100.0) if lens else 0.0

    score, parts = score_of(burst, sd, pcv, phrase_density, conn_density)
    if score >= 60:
        grade = '高'
        verdict = '结构高度均匀，建议按三遍法改写'
    elif score >= 35:
        grade = '中'
        verdict = '有局部均匀特征，建议先改突发度'
    else:
        grade = '低'
        verdict = '结构特征接近人写，不建议再动'

    return {
        'chars': total,
        'sentences': len(sents),
        'paragraphs': len(paras),
        'sent_len_mean': round(mean(lens), 1),
        'sent_len_sd': round(sd, 1),
        'burstiness': round(burst, 2),
        'para_len_mean': round(pm, 1),
        'para_cv': round(pcv, 2),
        'short_ratio': round(short_ratio, 1),
        'long_ratio': round(long_ratio, 1),
        'phrase_hits': phrase_hits,
        'connective_hits': conn_hits,
        'phrase_density': round(phrase_density, 1),
        'connective_density': round(conn_density, 1),
        'score': score,
        'score_parts': parts,
        'grade': grade,
        'verdict': verdict,
    }


def show_single(label, r, out=sys.stdout):
    w = out.write
    w('\n=== %s ===\n' % label)
    w('字数 %d ｜ 句数 %d ｜ 段数 %d\n' % (r['chars'], r['sentences'], r['paragraphs']))
    w('\n结构指标\n')
    w('  句长均值      %6.1f 字\n' % r['sent_len_mean'])
    w('  句长标准差    %6.1f  （目标 10-16，低于 8 判高危）\n' % r['sent_len_sd'])
    w('  突发度        %6.2f  （目标 0.45-0.75，低于 0.35 判高危）\n' % r['burstiness'])
    w('  段长离散度    %6.2f  （目标 0.30-0.55，低于 0.25 判高危）\n' % r['para_cv'])
    w('  极短句占比    %6.1f%% （目标 5-15%%）\n' % r['short_ratio'])
    w('  超长句占比    %6.1f%%\n' % r['long_ratio'])
    w('\n词面信号\n')
    w('  套话密度      %6.1f 处每千字\n' % r['phrase_density'])
    w('  连接词密度    %6.1f 处每千字\n' % r['connective_density'])
    if r['phrase_hits']:
        w('  套话命中：' + '、'.join('%s×%d' % (a, b) for a, b in r['phrase_hits'][:10]) + '\n')
    if r['connective_hits']:
        w('  连接词命中：' + '、'.join('%s×%d' % (a, b) for a, b in r['connective_hits'][:10]) + '\n')
    w('\n结构风险分 %d / 100（%s）—— %s\n' % (r['score'], r['grade'], r['verdict']))
    w('  分项：' + '，'.join('%s %d' % (k, v) for k, v in sorted(r['score_parts'].items())) + '\n')
    w('  注意：此分数为结构代理指标，不等于任何平台检测分数。\n')


def show_compare(a, ra, rb):
    rows = (
        ('句长均值', 'sent_len_mean', '%.1f', 'in'),
        ('句长标准差', 'sent_len_sd', '%.1f', 'up'),
        ('突发度', 'burstiness', '%.2f', 'up'),
        ('段长离散度', 'para_cv', '%.2f', 'up'),
        ('极短句占比', 'short_ratio', '%.1f%%', 'flat'),
        ('套话密度', 'phrase_density', '%.1f', 'down'),
        ('连接词密度', 'connective_density', '%.1f', 'down'),
        ('结构风险分', 'score', '%d', 'down'),
    )
    w = sys.stdout.write
    w('\n=== 改前改后对照：%s ===\n' % a)
    w('%-12s %10s %10s   %s\n' % ('指标', '改前', '改后', '方向'))
    w('-' * 46 + '\n')
    for name, key, fmt, want in rows:
        x, y = ra[key], rb[key]
        if name == '结构风险分':
            arrow = '↓ 更好' if y < x else ('↑ 变差' if y > x else '持平')
        elif want == 'up':
            arrow = '↑ 接近目标' if y > x else ('↓ 偏离目标' if y < x else '持平')
        elif want == 'down':
            arrow = '↓ 更好' if y < x else ('↑ 变差' if y > x else '持平')
        else:
            arrow = '变化 %+.1f' % (y - x)
        w('%-12s %10s %10s   %s\n' % (name, fmt % x, fmt % y, arrow))
    d = ra['score'] - rb['score']
    w('\n风险分下降 %d 分。\n' % d if d > 0 else '\n风险分未下降，建议检查改写是否制造了新的一致模式。\n')


def main(argv=None):
    ap = argparse.ArgumentParser(description='AIGC 结构信号扫描器（零依赖）')
    ap.add_argument('file', nargs='?', help='待扫描的文本文件')
    ap.add_argument('--json', action='store_true', help='输出 JSON')
    ap.add_argument('--compare', nargs=2, metavar=('原文', '改写稿'), help='对照两份稿件')
    args = ap.parse_args(argv)

    if args.compare:
        ta, ea = read_text(args.compare[0])
        if ea:
            sys.stderr.write(ea + '\n')
            return 2
        tb, eb = read_text(args.compare[1])
        if eb:
            sys.stderr.write(eb + '\n')
            return 2
        ra, rb = analyse(ta), analyse(tb)
        if args.json:
            print(json.dumps({'before': ra, 'after': rb}, ensure_ascii=False, indent=2))
        else:
            show_single('改前 ' + args.compare[0], ra)
            show_single('改后 ' + args.compare[1], rb)
            show_compare(os.path.basename(args.compare[0]), ra, rb)
        return 0

    if not args.file:
        ap.print_help()
        return 1
    text, err = read_text(args.file)
    if err:
        sys.stderr.write(err + '\n')
        return 2
    r = analyse(text)
    if args.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        show_single(args.file, r)
    return 0


if __name__ == '__main__':
    sys.exit(main())
