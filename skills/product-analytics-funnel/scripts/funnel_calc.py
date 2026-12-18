#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""漏斗计算器：按阶段计数算逐级转化率、累计转化率与最弱环节，输出 JSON。

用法：
    python funnel_calc.py --input funnel.json

输入 JSON（UTF-8，可带 BOM）：
    {
      "stages": [{"name": "访问", "count": 1000}, {"name": "注册", "count": 120}],
      "baseline": {"注册": 0.15}     # 可选，行业基线；缺省的阶段标记 unknown
    }

输出 JSON：
    {
      "stages": [{"name": "...", "count": 1000, "step_rate": null,
                  "cumulative_rate": 1.0}],
      "overall_rate": 0.12,
      "worst_step": {"name": "注册", "step_rate": 0.12},
      "baseline_gaps": [{"name": "注册", "gap": -0.03, "direction": "below"}],
      "verdict": "...",
      "notes": ["假设说明"]
    }

判据：step_rate = 本阶段计数 / 上一阶段计数；worst_step 取计数大于 0 的
阶段中逐级转化率最低的一环；无基线的阶段 direction 记 unknown，不编造方向。

退出码：0 正常 / 1 参数错误 / 2 输入不可用。
"""
import argparse
import json
import sys


def load_input(path):
    try:
        with open(path, 'r', encoding='utf-8-sig') as fh:
            data = json.load(fh)
    except OSError as exc:
        return None, '无法读取输入文件：%s' % exc
    except ValueError as exc:
        return None, '输入不是合法 JSON：%s' % exc
    if not isinstance(data, dict):
        return None, '输入必须是 JSON 对象'
    return data, None


def to_count(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    return None


def run(data):
    notes = []
    stages = data.get('stages')
    if not isinstance(stages, list) or not stages:
        return None, 'stages 必须是非空数组'
    baseline = data.get('baseline') or {}
    if not isinstance(baseline, dict):
        return None, 'baseline 必须是对象'

    rows = []
    prev = None
    for idx, st in enumerate(stages):
        name = (st or {}).get('name') or ('阶段%d' % (idx + 1))
        count = to_count((st or {}).get('count'))
        if count is None:
            notes.append('阶段「%s」缺有效 count，按数据缺失处理' % name)
        step = None
        if count is not None and prev not in (None, 0):
            step = count / prev
        cum = None
        if count is not None and rows:
            first = rows[0]['count']
            if first:
                cum = count / first
        rows.append({'name': name, 'count': count,
                     'step_rate': round(step, 4) if step is not None else None,
                     'cumulative_rate': round(cum, 4) if cum is not None else None})
        if count is not None:
            prev = count

    first_count = rows[0]['count']
    last_count = rows[-1]['count']
    overall = None
    if first_count and last_count is not None:
        overall = round(last_count / first_count, 4)

    candidates = [r for r in rows[1:] if r['step_rate'] is not None]
    worst = min(candidates, key=lambda r: r['step_rate']) if candidates else None

    gaps = []
    for r in rows:
        if r['step_rate'] is None:
            continue
        base = to_count(baseline.get(r['name']))
        if base is None:
            gaps.append({'name': r['name'], 'gap': None, 'direction': 'unknown'})
            continue
        gap = round(r['step_rate'] - base, 4)
        direction = 'below' if gap < 0 else ('above' if gap > 0 else 'at')
        gaps.append({'name': r['name'], 'gap': gap, 'direction': direction})

    if worst is None:
        verdict = '有效阶段不足两个，无法定位最弱环节'
    elif worst['step_rate'] < 0.2:
        verdict = '最弱环节为「%s」（逐级转化 %.1f%%），优先修复该环节再放大流量' % (
            worst['name'], worst['step_rate'] * 100)
    else:
        verdict = '各环节转化率均不低于 20%%，最弱环节为「%s」，可进入放量测试' % worst['name']

    out = {'stages': rows, 'overall_rate': overall,
           'worst_step': worst, 'baseline_gaps': gaps,
           'verdict': verdict, 'notes': notes}
    return out, None


def main(argv):
    ap = argparse.ArgumentParser(description='漏斗计算器')
    ap.add_argument('--input', required=True, help='输入 JSON 文件路径')
    args = ap.parse_args(argv)
    data, err = load_input(args.input)
    if err:
        print(json.dumps({'error': err}, ensure_ascii=False))
        return 2
    out, err = run(data)
    if err:
        print(json.dumps({'error': err}, ensure_ascii=False))
        return 2
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
