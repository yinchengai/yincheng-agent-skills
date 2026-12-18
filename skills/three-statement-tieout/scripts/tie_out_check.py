# -*- coding: utf-8 -*-
"""
三表编制与勾稽 —— 零依赖校验器（只用标准库）

用法：python tie_out_check.py <input.json>
输入契约见同目录 references/input-contract.md，样例见 scripts/sample_input.json。
用户只给自然语言时，由调用方按契约自行组数据，缺项按假设处理，不得停下等补齐。
"""
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")

FIELD_SPEC = {
    "assets": {
        "type": "number"
    },
    "liabilities": {
        "type": "number"
    },
    "equity": {
        "type": "number"
    },
    "net_profit": {
        "type": "number"
    },
    "closing_cash": {
        "type": "number"
    },
    "cf_closing_cash": {
        "type": "number"
    }
}

RULES = [
    {
        "id": "R1",
        "desc": "资产等于负债加所有者权益",
        "kind": "sum_eq",
        "addends": [
            "liabilities",
            "equity"
        ],
        "total": "assets",
        "tol": 0.01
    },
    {
        "id": "R2",
        "desc": "资产负债表期末现金与现金流量表期末现金一致",
        "kind": "sum_eq",
        "addends": [
            "cf_closing_cash"
        ],
        "total": "closing_cash",
        "tol": 0.01
    },
    {
        "id": "R3",
        "desc": "各报表项目金额不得为负（除允许为负的项目）",
        "kind": "non_negative",
        "keys": [
            "assets",
            "liabilities",
            "equity",
            "closing_cash",
            "cf_closing_cash"
        ]
    }
]


def load(path):
    with open(path, encoding="utf-8-sig") as f:
        return json.load(f)


def check_fields(data):
    errs, warns = [], []
    for name, spec in FIELD_SPEC.items():
        t = spec["type"]
        req = spec.get("required", True)
        if name not in data:
            (errs if req else warns).append("缺字段：%s" % name)
            continue
        v = data[name]
        if t == "number":
            try:
                float(v)
            except Exception:
                errs.append("字段 %s 应为数字，实际：%r" % (name, v))
        elif t == "list":
            if not isinstance(v, list):
                errs.append("字段 %s 应为数组，实际：%r" % (name, v))
            elif spec.get("min_len") is not None and len(v) < spec["min_len"]:
                errs.append("字段 %s 至少 %d 项，实际 %d 项" % (name, spec["min_len"], len(v)))
        elif t == "string":
            if not isinstance(v, str) or not v.strip():
                errs.append("字段 %s 应为非空文本" % name)
        elif t == "enum":
            if v not in spec["values"]:
                errs.append("字段 %s 取值应为 %s，实际：%r" % (name, spec["values"], v))
    return errs, warns


def num(data, key, default=0.0):
    try:
        return float(data.get(key, default))
    except Exception:
        return default


def check_rules(data):
    out = []
    for r in RULES:
        kind, rid, desc = r["kind"], r["id"], r["desc"]
        if kind == "sum_eq":
            left = sum(num(data, k) for k in r["addends"])
            total = num(data, r["total"])
            ok = abs(left - total) <= r.get("tol", 0.51)
            out.append((rid, desc, ok, "合计 %.2f vs 应得 %.2f" % (left, total)))
        elif kind == "ratio_range":
            a, b = num(data, r["a"]), num(data, r["b"])
            if b == 0:
                out.append((rid, desc, None, "分母为 0，跳过"))
                continue
            v = a / b
            lo, hi = r["min"], r["max"]
            out.append((rid, desc, lo <= v <= hi, "比值 %.3f，允许 %.3f~%.3f" % (v, lo, hi)))
        elif kind == "non_negative":
            bad = [k for k in r["keys"] if num(data, k) < 0]
            out.append((rid, desc, not bad, "负值字段：" + (", ".join(bad) if bad else "无")))
        elif kind == "coverage":
            got = data.get(r["key"]) or []
            miss = [x for x in r["must_include"] if x not in got]
            out.append((rid, desc, not miss, "缺失：" + (", ".join(miss) if miss else "无")))
        elif kind == "list_item_fields":
            items = data.get(r["key"]) or []
            miss_all = []
            for i, it in enumerate(items):
                for f in r["must_include"]:
                    if f not in it:
                        miss_all.append("第%d项缺%s" % (i + 1, f))
            out.append((rid, desc, not miss_all, "缺失：" + (", ".join(miss_all) if miss_all else "无")))
        elif kind == "value_range":
            key = r["key"]
            if key not in data:
                out.append((rid, desc, False, "缺字段 %s" % key))
                continue
            try:
                v = float(data[key])
            except Exception:
                out.append((rid, desc, False, "字段 %s 非数字：%r" % (key, data[key])))
                continue
            lo, hi = r["min"], r["max"]
            out.append((rid, desc, lo <= v <= hi, "实际 %.2f，允许 %.2f~%.2f" % (v, lo, hi)))
        elif kind == "list_field_sum_eq":
            items = data.get(r["key"]) or []
            fld = r["field"]
            tot, bad = 0.0, []
            for i, it in enumerate(items):
                if fld not in it:
                    bad.append("第%d项缺%s" % (i + 1, fld))
                    continue
                try:
                    tot += float(it[fld])
                except Exception:
                    bad.append("第%d项%s非数字" % (i + 1, fld))
            exp = float(r["expect"])
            ok = (not bad) and abs(tot - exp) <= r.get("tol", 0.51)
            detail = "合计 %.2f vs 应得 %.2f" % (tot, exp)
            if bad:
                detail += "；" + ", ".join(bad)
            out.append((rid, desc, ok, detail))
        else:
            out.append((rid, desc, None, "未知规则类型"))
    return out


def main():
    if len(sys.argv) < 2:
        print("用法：python tie_out_check.py <input.json>")
        return 2
    try:
        data = load(sys.argv[1])
    except FileNotFoundError:
        print("[FAIL] 输入文件不存在：%s" % sys.argv[1])
        return 2
    except json.JSONDecodeError as e:
        print("[FAIL] JSON 解析失败：%s" % e)
        return 2

    errs, warns = check_fields(data)
    print("=== 字段校验 ===")
    for w in warns:
        print("  [WARN] " + w)
    for e in errs:
        print("  [FAIL] " + e)
    if not errs and not warns:
        print("  字段齐备")

    print("=== 规则校验 ===")
    fails = 0
    for rid, desc, ok, detail in check_rules(data):
        if ok is None:
            print("  [SKIP] %s %s -- %s" % (rid, desc, detail))
        elif ok:
            print("  [PASS] %s %s -- %s" % (rid, desc, detail))
        else:
            fails += 1
            print("  [FAIL] %s %s -- %s" % (rid, desc, detail))

    print("=== 结论 ===")
    print("字段错误 %d 项，规则未过 %d 项" % (len(errs), fails))
    return 3 if (errs or fails) else 0


if __name__ == "__main__":
    sys.exit(main())
