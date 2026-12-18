#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""校验股权估值报告的结构完整性。仅使用标准库，零依赖。

用法：
  python check_report.py --file "report.md"
"""
import argparse
import os
import re
import sys

SECTIONS = [
    "估值结论",
    "企业基本信息",
    "行业分析",
    "估值图谱",
    "估值模型",
    "收入与利润预测",
    "财务分析",
    "关键假设",
    "附件",
]


def main():
    ap = argparse.ArgumentParser(description="校验估值报告结构")
    ap.add_argument("--file", required=True, help="报告文件路径（.md/.txt）")
    a = ap.parse_args()

    if not os.path.exists(a.file):
        print("路径不存在：%s" % a.file)
        sys.exit(2)
    if os.path.isdir(a.file):
        print("路径不是文件（是目录）：%s" % a.file)
        sys.exit(2)

    text = open(a.file, encoding="utf-8").read()
    problems = []

    for s in SECTIONS:
        if s not in text:
            problems.append("缺章节：%s" % s)

    if "区间" not in text or "取中" not in text:
        problems.append("估值结论缺「区间」或「取中」表述")
    if "倍" not in text:
        problems.append("缺倍数口径（倍）")

    fig_nums = [int(x) for x in re.findall(r"图\s*(\d+)", text)]
    if fig_nums:
        uniq = sorted(set(fig_nums))
        expect = list(range(1, len(uniq) + 1))
        if uniq != expect:
            problems.append("图表编号不连续：%s" % uniq)

    if problems:
        print("待补项：")
        for x in problems:
            print(" -", x)
        sys.exit(3)

    print("通过：报告结构齐备")
    print(" 章节 %d 项齐全" % len(SECTIONS))
    print(" 图表编号：%s" % (sorted(set(fig_nums)) if fig_nums else "无"))
    sys.exit(0)


if __name__ == "__main__":
    main()
