#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""校验股权估值输入三要素是否齐备。仅使用标准库，零依赖。

用法：
  python check_inputs.py --name "某某科技有限公司" --rev "7052,9677,12000" --comps 5
"""
import argparse
import sys


def main():
    ap = argparse.ArgumentParser(description="校验估值输入三要素")
    ap.add_argument("--name", required=True, help="公司名")
    ap.add_argument("--rev", required=True, help="最近三年营业收入，逗号分隔")
    ap.add_argument("--comps", type=int, required=True, help="可比上市公司数量")
    a = ap.parse_args()

    problems = []

    if not str(a.name).strip():
        problems.append("公司名为空")

    parts = [p.strip() for p in str(a.rev).replace("，", ",").split(",") if p.strip()]
    if len(parts) != 3:
        problems.append("营业收入应为三年，实际 %d 个" % len(parts))
    vals = []
    for p in parts:
        try:
            v = float(p)
            vals.append(v)
            if v <= 0:
                problems.append("营业收入应为正数：%s" % p)
        except ValueError:
            problems.append("营业收入不是数字：%s" % p)

    if a.comps < 3:
        problems.append("可比公司建议不少于 3 家，实际 %d 家" % a.comps)

    if problems:
        print("待补项：")
        for x in problems:
            print(" -", x)
        sys.exit(3)

    print("通过：三要素齐备")
    print(" 公司：%s" % a.name)
    print(" 三年营收：%s" % vals)
    print(" 可比公司：%d 家" % a.comps)
    sys.exit(0)


if __name__ == "__main__":
    main()
