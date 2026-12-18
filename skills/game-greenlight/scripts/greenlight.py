#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""游戏立项测算器（零依赖，仅用 Python 标准库）。

子命令：
  scope     把可计数交付物换算成总工时与日历工期，给出三档判定与裁剪顺序
  revenue   按平台与变现模型估算月收入区间，并做单变量敏感性
  gate      生成阶段止损表

退出码：0 通过 / 1 参数错误 / 2 输入不可用 / 3 判定为不可能
"""

import argparse
import json
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# 单位工时（小时），取资料表中位值
UNIT = {
    "levels": 4,          # 关卡（已有系统支撑）
    "systems": 12,        # 系统（规则明确）
    "content": 3,         # 内容单位（带新行为）
    "art": 1.5,           # 美术资源（有既定风格）
    "anim": 2,            # 动画（帧动画）
    "audio": 0.5,         # 音频（生成后修整）
    "text": 4,            # 文本（千字）
}
LABEL = {
    "levels": "关卡", "systems": "系统", "content": "内容单位",
    "art": "美术资源", "anim": "动画", "audio": "音频", "text": "文本（千字）",
}
DEFAULT_SPEC = {"levels": 18, "systems": 5, "content": 12, "art": 60,
                "anim": 8, "audio": 20, "text": 8}


def cmd_scope(args):
    if args.spec:
        try:
            with open(args.spec, encoding="utf-8") as f:
                spec = json.load(f)
        except Exception as e:
            print(f"错误：无法读取 spec 文件：{e}", file=sys.stderr)
            return 2
    else:
        spec = dict(DEFAULT_SPEC)

    unknown = [k for k in spec if k not in UNIT]
    if unknown:
        print(f"错误：未知的交付物类别 {unknown}，可选 {list(UNIT)}", file=sys.stderr)
        return 1

    print("交付物清单与工时")
    print("=" * 58)
    total = 0.0
    for k in UNIT:
        n = spec.get(k, 0) or 0
        h = n * UNIT[k]
        total += h
        if n:
            print(f"  {LABEL[k]:<12}{n:>8} 单位 × {UNIT[k]:>5.1f} h = {h:>8.1f} h")
    print("-" * 58)
    print(f"  {'内容工时小计':<12}{'':>8} {'':>8}   {total:>8.1f} h")

    integrated = total * 1.30
    publish = 40 if args.publish == "minigame" else 120
    grand = integrated + publish
    print(f"  集成与调试 +30%{'':>17}{integrated:>8.1f} h")
    print(f"  平台与发布（{args.publish}）{'':>8}{publish:>8.1f} h")
    print(f"  {'总工时':<12}{'':>8} {'':>8}   {grand:>8.1f} h")
    print()

    daily = args.hours * 0.7
    if daily <= 0:
        print("错误：每天可投入小时数必须大于 0", file=sys.stderr)
        return 1
    months = grand / (daily * 22)
    print(f"有效日产能：{args.hours} h × 0.7 = {daily:.2f} h/天")
    print(f"日历工期：{grand:.1f} ÷ ({daily:.2f} × 22) = {months:.1f} 个月")
    print(f"可投入：{args.months} 个月")
    print()

    limit_ok = args.months * 0.75
    limit_bad = args.months * 1.5
    if months <= limit_ok:
        verdict, code = "塞得下 —— 立，按计划推进", 0
    elif months <= limit_bad:
        verdict, code = "要砍一半 —— 裁剪后立", 0
    else:
        verdict, code = "不可能 —— 不立，换更小的形态", 3
    print(f"判定：{verdict}")
    print(f"（通过线 {limit_ok:.1f} 个月，上限 {limit_bad:.1f} 个月）")
    print()

    if code == 0 and months > limit_ok:
        need = months - limit_ok
        print("裁剪顺序（按此顺序砍，不要砍核心循环）：")
        for i, (k, why) in enumerate([
            ("text", "剧情与文本对核心循环贡献最小"),
            ("content", "内容单位减半，玩家感知损失小于工期收益"),
            ("levels", "保留机制展示必需的关卡，删重复刷的"),
            ("systems", "删非核心系统，注意检查依赖关系"),
            ("art", "美术从精修降到可用，风格统一优先"),
        ], 1):
            if spec.get(k):
                print(f"  {i}. {LABEL[k]}（当前 {spec[k]}）—— {why}")
        print(f"  需要压缩约 {need:.1f} 个月的工时，即 {need * daily * 22:.0f} 小时")
    return code


def cmd_revenue(args):
    if args.model == "iaa":
        units = [("DAU", args.dau), ("人均展示次数", args.imp), ("eCPM", args.ecpm)]
        def calc(factor):
            dau = args.dau * factor
            return dau * args.imp * args.ecpm / 1000 * 30
        print("变现模型：IAA 广告")
        print("月收入 = DAU × 人均展示次数 × eCPM ÷ 1000 × 30")
    elif args.model == "iap":
        units = [("DAU", args.dau), ("付费率", args.payrate), ("ARPPU", args.arppu)]
        def calc(factor):
            dau = args.dau * factor
            return dau * args.payrate * args.arppu * 30
        print("变现模型：内购")
        print("月收入 = DAU × 付费率 × ARPPU × 30")
    else:
        units = [("销量", args.dau), ("单价", args.arppu)]
        def calc(factor):
            return args.dau * factor * args.arppu * 0.7
        print("变现模型：买断")
        print("收入 = 销量 × 单价 × (1 - 分成 30%)")

    print("=" * 58)
    print("假设：" + "；".join(f"{n}={v}" for n, v in units))
    print()
    low, mid, high = calc(0.6), calc(1.0), calc(1.6)
    print(f"月收入区间：{low:,.0f} ～ {high:,.0f}（中位 {mid:,.0f}）")
    print()

    print("单变量敏感性（其余取中位）：")
    results = []
    for name, base in units:
        for label, f in (("取下限 ×0.6", 0.6), ("取上限 ×1.6", 1.6)):
            ratio = f
            results.append((abs(ratio - 1.0), name, label, ratio))
    results.sort(reverse=True)
    print("  各变量单独 ±40% 时，收入同比例变化；差别在于你对哪个变量最有把握。")
    print("  最需要先验证的变量（按影响从大到小）：" + "、".join(
        f"{n}" for _, n, _, _ in results[:3]))
    print()
    print("注：区间基于你给的假设，不是预测。关键假设变化时结论随之变化。")
    return 0


GATES = [
    ("一 可玩性验证", "做出能玩三十秒的最小循环",
     "自己连续玩三次不觉得无聊；三个陌生人愿意玩第二次",
     "改核心循环，不进入下一阶段", "2 至 4 周"),
    ("二 内容生产", "做出完整首关与基本美术音效",
     "首关完整可通；美术风格统一；包体在平台上限内",
     "按裁剪顺序砍内容，不加新系统", "4 至 8 周"),
    ("三 上线准备", "提审前检查全部通过",
     "隐私声明与后台一致；真机冒烟通过；崩溃率可接受",
     "不提交，先修阻断项", "2 至 4 周"),
    ("四 上线后验证", "拿到真实数据",
     "次留与展示次数达到立项时设定的下限",
     "停投、停止加内容，只做留存修复或终止", "上线后 4 周"),
]


def cmd_gate(args):
    print("阶段止损表")
    print("=" * 58)
    for name, goal, crit, action, dur in GATES:
        print(f"\n【{name}】建议时长 {dur}")
        print(f"  目标：{goal}")
        print(f"  通过判据：{crit}")
        print(f"  未通过：{action}")
    print()
    print("纪律：判据在阶段开始前写定，不中途改；")
    print("      阈值为「看反馈决定」这类无数字表述的，视为无效判据。")
    return 0


def build_parser():
    ap = argparse.ArgumentParser(description="游戏立项测算器")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("scope", help="体量与工期校核")
    p1.add_argument("--hours", type=float, required=True, help="每天真实可投入小时数")
    p1.add_argument("--months", type=float, required=True, help="可持续投入月数")
    p1.add_argument("--spec", help="交付物清单 JSON 路径，缺省用内置示例")
    p1.add_argument("--publish", choices=["minigame", "native"], default="minigame",
                    help="发布形态：minigame（40h）或 native（120h）")
    p1.set_defaults(func=cmd_scope)

    p2 = sub.add_parser("revenue", help="收入区间估算")
    p2.add_argument("--model", choices=["iaa", "iap", "buyout"], required=True)
    p2.add_argument("--dau", type=float, default=3000, help="DAU 或销量")
    p2.add_argument("--imp", type=float, default=4, help="人均展示次数（iaa）")
    p2.add_argument("--ecpm", type=float, default=30, help="eCPM（iaa）")
    p2.add_argument("--payrate", type=float, default=0.02, help="付费率（iap）")
    p2.add_argument("--arppu", type=float, default=30, help="ARPPU 或单价")
    p2.set_defaults(func=cmd_revenue)

    p3 = sub.add_parser("gate", help="阶段止损表")
    p3.set_defaults(func=cmd_gate)
    return ap


def main():
    args = build_parser().parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
