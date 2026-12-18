#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bevy游戏经济与变现设计 交付校验器（零依赖，仅用标准库）。

用法：
  python scripts/verify_delivery.py --selftest
  python scripts/verify_delivery.py examples/sample_case.json

输入 JSON 字段：
  project       项目名称
  basis         定价不写死：各地区定价与折扣策略随商
  checks        数组，条款引用当期：商店分成、退款、税务规
  evidence      数组，不编造基准：不编造愿望单转化率、行业
  conclusion    Demo不破坏本体：Demo内容
  assumptions   数组，本轮用到的显式假设
  deliverables  数组，本轮交付物

退出码：0 校验完成（可能含提示项）；1 参数或输入不合法；2 存在阻断级问题。
空值一律按「未填写」处理，不臆测负面结论。
"""
import json
import sys

BLOCK = "阻断"
WARN = "提示"
LABELS = {
    "title": "Bevy游戏经济与变现设计",
    "basis": "定价不写死：各地区定价与折扣策略随商",
    "checks": "条款引用当期：商店分成、退款、税务规",
    "evidence": "不编造基准：不编造愿望单转化率、行业",
    "conclusion": "Demo不破坏本体：Demo内容"
}


def validate(data):
    findings = []

    def add(level, label, msg):
        findings.append((level, label, msg))

    def txt(k):
        v = data.get(k)
        return "" if v is None else str(v).strip()

    def arr(k):
        v = data.get(k)
        if v is None:
            return []
        if not isinstance(v, list):
            raise ValueError("字段 %s 必须是数组" % k)
        return v

    if not isinstance(data, dict):
        raise ValueError("输入必须是 JSON 对象")
    if not txt("project"):
        add(WARN, "项目名称未填写", "未提供 project，结果按通用口径给出")
    if not txt("basis"):
        add(BLOCK, LABELS["basis"] + "缺失", "未提供 basis，依据链无法复核")
    checks = [x for x in arr("checks") if str(x).strip()]
    if len(checks) < 4:
        add(BLOCK, "核对项不足", "checks 有 %d 项，至少需 4 项" % len(checks))
    ev = [x for x in arr("evidence") if str(x).strip()]
    if not ev:
        add(BLOCK, LABELS["evidence"] + "缺失", "evidence 为空，结论无出处可核")
    con = txt("conclusion")
    if not con:
        add(BLOCK, LABELS["conclusion"] + "缺失", "未提供 conclusion")
    elif con in ("视情况而定", "不确定", "待定", "由用户决定", "视项目情况"):
        add(BLOCK, "结论被推回", "结论不得用「%s」把判断推回给使用者" % con)
    if not arr("assumptions"):
        add(WARN, "未标注假设", "assumptions 为空，推断与事实未区分")
    if not arr("deliverables"):
        add(WARN, "交付物未列", "deliverables 为空，无法核对首轮产出")
    return findings


def good_case():
    return {
        "project": "某市政道路改造工程",
        "basis": "招标文件第二章与现行计价依据",
        "checks": ["资格条件逐条比对", "商务条款偏离核对", "时效与签章核对", "依据出处回查", "风险项分级"],
        "evidence": ["招标文件第二章 1.1", "公告发布页", "企业资质证书", "计价规范条文"],
        "conclusion": "在所列假设成立的前提下，按本轮核对口径给出可执行结论",
        "assumptions": ["公告版本为现行有效版本", "资质证书在有效期内"],
        "deliverables": ["结论与依据", "核对项清单", "风险与待确认项", "下一轮动作"],
    }


def selftest():
    g = good_case()
    cases = [
        ("合规输入无阻断", g, False),
        ("缺依据必须阻断", {k: v for k, v in g.items() if k != "basis"}, True),
        ("核对项少于4项必须阻断", dict(g, checks=["只核对一项"]), True),
        ("缺证据出处必须阻断", {k: v for k, v in g.items() if k != "evidence"}, True),
        ("缺结论必须阻断", {k: v for k, v in g.items() if k != "conclusion"}, True),
        ("结论写视情况而定必须阻断", dict(g, conclusion="视情况而定"), True),
        ("缺项目名称只提示不阻断", {k: v for k, v in g.items() if k != "project"}, False),
        ("缺假设只提示不阻断", {k: v for k, v in g.items() if k != "assumptions"}, False),
        ("空输入必须阻断", {}, True),
    ]
    failed = 0
    for name, data, expect_block in cases:
        f = validate(data)
        blocked = any(x[0] == BLOCK for x in f)
        ok = (blocked == expect_block)
        if not ok:
            failed += 1
        print(("[PASS] " if ok else "[FAIL] ") + name)
    print("自检 %d 项，失败 %d 项" % (len(cases), failed))
    return 1 if failed else 0


def main(argv):
    if len(argv) == 2 and argv[1] == "--selftest":
        return selftest()
    if len(argv) != 2:
        print("用法：python scripts/verify_delivery.py --selftest | <input.json>")
        return 1
    try:
        with open(argv[1], "r", encoding="utf-8-sig") as fh:
            data = json.load(fh)
        findings = validate(data)
    except (OSError, ValueError) as e:
        print("输入不合法：%s" % e)
        return 1
    blocks = [x for x in findings if x[0] == BLOCK]
    notices = [x for x in findings if x[0] == WARN]
    print("%s：阻断 %d 项，提示 %d 项" % (LABELS["title"], len(blocks), len(notices)))
    for lv, label, msg in findings:
        print("  [%s] %s：%s" % (lv, label, msg))
    for k in ("project", "basis", "conclusion"):
        v = data.get(k)
        if v:
            print("  %s = %s" % (k, str(v)[:60]))
    return 2 if blocks else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
