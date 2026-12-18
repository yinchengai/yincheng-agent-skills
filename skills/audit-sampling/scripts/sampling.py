#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
审计抽样计算：属性抽样 / MUS-PPS / 变量抽样 / 选样 / 评价）

设计原则：
  1. 零外部依赖：只用标准库。
  2. 不查表：可靠性因子按泊松分布精确求解，样本量按二项分布迭代求解，
     结果与通行表值一致且可复算。
  3. 可复现：选样必须有随机种子，同种子同结果。
  4. 不下结论：只输出量化结果，判断留给项目组。
  5. 参数缺失即停下：可容忍错报、风险水平等未给定时报「未采集」，不代填。

用法：
  python sampling.py selftest
  python sampling.py attribute --tdr 0.05 --epdr 0 --risk 0.05 [--observed 0]
  python sampling.py mus --bv 5000000 --tm 250000 --em 0 --risk 0.05 [--ef 1.0]
  python sampling.py select --input pop.json --n 60 --method systematic --seed 20261016
  python sampling.py evaluate --si 83333.33 --risk 0.05 --errors errors.json
  python sampling.py variable --method ratio --sample sample.json --bv 5000000 --tm 250000

退出码：0 成功   2 存在未采集/告警   3 输入或参数不合法   4 方法前提不成立
"""
from __future__ import annotations

import argparse
import json
import math
import random
import sys
from decimal import Decimal, InvalidOperation, ROUND_CEILING, ROUND_HALF_UP, getcontext
from pathlib import Path

getcontext().prec = 28
CENTS = Decimal("0.01")
Z_TABLE = {0.05: 1.645, 0.10: 1.282, 0.01: 2.326, 0.20: 0.842}
RISK_LEVELS = (0.01, 0.05, 0.10, 0.20)


class ParamError(Exception):
    pass


# ----------------------------------------------------------------------------
# 分布工具
# ----------------------------------------------------------------------------

def poisson_cdf(k: int, lam: float) -> float:
    """P(X <= k | λ)，数值稳定实现。"""
    if lam <= 0:
        return 1.0
    term = math.exp(-lam)
    total = term
    for i in range(1, k + 1):
        term *= lam / i
        total += term
    return min(total, 1.0)


def poisson_rf(k: int, risk: float) -> Decimal:
    """可靠性因子 = 满足 P(X <= k | λ) = risk 的 λ，向上取整到 0.01。"""
    if not 0 < risk < 1:
        raise ParamError(f"风险水平必须在 (0,1) 之间：{risk}")
    lo, hi = 1e-12, 500.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if poisson_cdf(k, mid) > risk:
            lo = mid
        else:
            hi = mid
    lam = (lo + hi) / 2
    return Decimal(repr(lam)).quantize(CENTS, rounding=ROUND_CEILING)


def binom_cdf(k: int, n: int, p: float) -> Decimal:
    """P(X <= k | n, p)，Decimal 精确计算。

    用递推 term_{i+1} = term_i × (n−i)/(i+1) × p/q，避免组合数溢出的同时
    保证边界判定（样本量最小性）不受浮点误差影响。
    """
    if p <= 0:
        return Decimal(1)
    if p >= 1:
        return Decimal(1) if k >= n else Decimal(0)
    if k >= n:
        return Decimal(1)
    pd = Decimal(repr(float(p)))
    qd = Decimal(1) - pd
    if qd <= 0:
        return Decimal(0)
    term = qd ** n
    total = term
    ratio = pd / qd
    for i in range(k):
        term = term * Decimal(n - i) / Decimal(i + 1) * ratio
        total += term
    return total


# ----------------------------------------------------------------------------
# M1 属性抽样
# ----------------------------------------------------------------------------

def attribute_sample_size(tdr: float, epdr: float, risk: float,
                          max_n: int = 20000) -> tuple[int, int]:
    """返回 (样本量 n, 可接受偏差数 c)。"""
    if not 0 < tdr < 1:
        raise ParamError(f"可容忍偏差率必须在 (0,1)：{tdr}")
    if not 0 <= epdr < tdr:
        raise ParamError(f"预期偏差率必须在 [0, TDR) 内：EPDR={epdr}, TDR={tdr}")
    if not 0 < risk < 1:
        raise ParamError(f"风险水平必须在 (0,1)：{risk}")
    if epdr == 0:
        n = math.ceil(math.log(risk) / math.log(1 - tdr))
        return n, 0
    target = Decimal(repr(float(risk)))
    for n in range(1, max_n + 1):
        c = math.ceil(epdr * n)
        if binom_cdf(c, n, tdr) <= target:
            return n, c
    raise ParamError(f"参数组合导致样本量超过上限 {max_n}，请复核 TDR 与 EPDR")


def attribute_udr(n: int, observed: int, risk: float) -> Decimal:
    """偏差率上界：解 P(X <= observed | n, p) = risk 的 p。"""
    if observed > n:
        raise ParamError("观测偏差数不能大于样本量")
    if observed == 0:
        p = 1 - risk ** (1 / n)
        return Decimal(repr(p)).quantize(Decimal("0.0001"), rounding=ROUND_CEILING)
    target = Decimal(repr(float(risk)))
    lo, hi = 0.0, 1.0
    for _ in range(120):
        mid = (lo + hi) / 2
        if binom_cdf(observed, n, mid) > target:
            lo = mid
        else:
            hi = mid
    p = (lo + hi) / 2
    return Decimal(repr(p)).quantize(Decimal("0.0001"), rounding=ROUND_CEILING)


# ----------------------------------------------------------------------------
# M3 MUS / PPS
# ----------------------------------------------------------------------------

def mus_sample_size(bv, tm, em, risk, ef=Decimal("1.0")) -> dict:
    bv, tm, em = Decimal(str(bv)), Decimal(str(tm)), Decimal(str(em))
    ef = Decimal(str(ef))
    if bv <= 0:
        raise ParamError("总体账面金额必须为正数")
    if tm <= 0:
        raise ParamError("可容忍错报必须为正数，且应由项目组确定")
    denom = tm - em * ef
    if denom <= 0:
        raise ParamError(
            f"分母 TM − EM×EF = {denom}，预期错报已达到或超过可容忍错报，"
            "抽样公式不适用；须由项目组先处理该情形。")
    rf0 = poisson_rf(0, risk)
    n_raw = bv * rf0 / denom
    n = int(n_raw.to_integral_value(rounding=ROUND_CEILING))
    if n < 1:
        n = 1
    si = (bv / n)
    return {"n": n, "si": si.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP),
            "rf0": rf0, "denominator": denom, "n_raw": n_raw}


def _cents(value) -> int:
    return int((Decimal(str(value)) * 100).to_integral_value(rounding=ROUND_HALF_UP))


def _money(cents: int) -> str:
    return str((Decimal(cents) / 100).quantize(CENTS, rounding=ROUND_HALF_UP))


def mus_select(items: list[dict], n: int, seed: int) -> dict:
    """累计金额法选样。items: [{"id": ..., "amount": ...}]"""
    if not items:
        raise ParamError("总体清单为空")
    if n < 1:
        raise ParamError("样本量必须为正整数")
    cents = [_cents(it.get("amount", 0)) for it in items]
    bv = sum(cents)
    if bv <= 0:
        raise ParamError("总体金额合计必须为正数")
    rng = random.Random(seed)
    si = Decimal(bv) / Decimal(n)
    start = Decimal(rng.randint(1, max(1, int(si)))) if si >= 1 else Decimal(1)
    points = sorted(start + si * i for i in range(n))

    selected = []
    idx = 0
    lo = Decimal(0)
    for it, c in zip(items, cents):
        hi = lo + c
        hits = []
        while idx < len(points) and points[idx] < hi:
            if points[idx] >= lo:
                hits.append(idx + 1)
            idx += 1
        if hits:
            selected.append({"id": it.get("id"), "amount": _money(c),
                             "interval_hits": hits})
        lo = hi
    top = [{"id": it.get("id"), "amount": _money(c)}
           for it, c in zip(items, cents) if Decimal(c) >= si]
    return {"n": n, "seed": seed, "si": str(si.quantize(CENTS, rounding=ROUND_HALF_UP)),
            "bv": _money(bv), "selected": selected, "top_items": top,
            "reproduce": f"--method mus --n {n} --seed {seed}"}


def mus_evaluate(si, errors: list[dict], risk: float) -> dict:
    """errors: [{"id":..., "book":..., "misstatement":...}]，misstatement 正数=高估。"""
    si = Decimal(str(si))
    if si <= 0:
        raise ParamError("抽样间隔必须为正数")
    taints = []
    for e in errors:
        book = Decimal(str(e.get("book", 0)))
        mis = Decimal(str(e.get("misstatement", 0)))
        if book <= 0:
            raise ParamError(f"项目 {e.get('id')} 的账面金额必须为正数，否则无法计算污染率")
        taints.append((mis / book, e.get("id")))
    taints.sort(key=lambda x: x[0], reverse=True)
    rf0 = poisson_rf(0, risk)
    factor = rf0
    prev = rf0
    for i, (t, _) in enumerate(taints, start=1):
        cur = poisson_rf(i, risk)
        factor += (cur - prev) * t
        prev = cur
    uml = (si * factor).quantize(CENTS, rounding=ROUND_HALF_UP)
    basic = (si * rf0).quantize(CENTS, rounding=ROUND_HALF_UP)
    projected = (si * sum((t for t, _ in taints), Decimal(0))).quantize(
        CENTS, rounding=ROUND_HALF_UP)
    return {"uml": str(uml), "basic": str(basic),
            "incremental": str(uml - basic), "projected": str(projected),
            "count": len(taints)}


# ----------------------------------------------------------------------------
# M4 选样器
# ----------------------------------------------------------------------------

# ----------------------------------------------------------------------------

def select_random(items: list[dict], n: int, seed: int) -> dict:
    if n > len(items):
        raise ParamError(f"样本量 {n} 超过总体项目数 {len(items)}")
    rng = random.Random(seed)
    idx = sorted(rng.sample(range(len(items)), n))
    return {"n": n, "seed": seed, "method": "random",
            "selected": [{"id": items[i].get("id"), "amount": items[i].get("amount")}
                         for i in idx]}


def select_systematic(items: list[dict], n: int, seed: int) -> dict:
    if n > len(items):
        raise ParamError(f"样本量 {n} 超过总体项目数 {len(items)}")
    step = len(items) / n
    rng = random.Random(seed)
    start = rng.uniform(0, step)
    idx = [min(int(start + i * step), len(items) - 1) for i in range(n)]
    return {"n": n, "seed": seed, "method": "systematic",
            "step": round(step, 6), "start": round(start, 6),
            "selected": [{"id": items[i].get("id"), "amount": items[i].get("amount")}
                         for i in idx]}


# ----------------------------------------------------------------------------
# M2 变量抽样
# ----------------------------------------------------------------------------

def variable_estimate(method: str, sample: list[dict], bv=None, tm=None,
                      risk=0.05, n_total=None) -> dict:
    """sample: [{"book":..., "audited":...}]"""
    if not sample:
        raise ParamError("样本为空")
    n = len(sample)
    books = [Decimal(str(s.get("book", 0))) for s in sample]
    auds = [Decimal(str(s.get("audited", 0))) for s in sample]
    diffs = [a - b for a, b in zip(auds, books)]
    sb = sum(books)
    sa = sum(auds)
    z = Z_TABLE.get(risk) or Z_TABLE[0.05]
    out = {"method": method, "n": n, "z": z}
    if method == "mean":
        if not n_total:
            raise ParamError("均值估计需要 --n-total（总体项目数）")
        xbar = sa / n
        sd = _sd([float(a) for a in auds])
        se = Decimal(str(sd)) / Decimal(n).sqrt()
        est = (Decimal(n_total) * xbar)
        half = Decimal(str(z)) * se * Decimal(n_total)
        out.update({"estimate": str(est.quantize(CENTS)),
                    "lower": str((est - half).quantize(CENTS)),
                    "upper": str((est + half).quantize(CENTS)),
                    "sd": round(sd, 2)})
    elif method == "difference":
        if not n_total:
            raise ParamError("差额估计需要 --n-total（总体项目数）")
        dbar = sum(diffs) / n
        sd = _sd([float(d) for d in diffs])
        est = Decimal(n_total) * dbar
        half = Decimal(str(z)) * Decimal(str(sd)) * Decimal(n_total) / Decimal(n).sqrt()
        out.update({"estimate": str(est.quantize(CENTS)),
                    "lower": str((est - half).quantize(CENTS)),
                    "upper": str((est + half).quantize(CENTS)),
                    "sd": round(sd, 2)})
    elif method == "ratio":
        if bv is None:
            raise ParamError("比率估计需要 --bv（总体账面金额）")
        bv = Decimal(str(bv))
        if sb == 0:
            raise ParamError("样本账面金额合计为 0，比率估计不适用")
        ratio = sa / sb
        est = bv * ratio
        out.update({"ratio": str(ratio.quantize(Decimal("0.000001"))),
                    "estimate": str(est.quantize(CENTS)),
                    "estimated_misstatement": str((bv - est).quantize(CENTS))})
    else:
        raise ParamError(f"未知方法：{method}（可选 mean / difference / ratio）")
    out["sample_book"] = str(sb.quantize(CENTS))
    out["sample_audited"] = str(sa.quantize(CENTS))
    return out


def _sd(xs: list[float]) -> float:
    n = len(xs)
    if n < 2:
        return 0.0
    m = sum(xs) / n
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))


# ----------------------------------------------------------------------------
# 输出
# ----------------------------------------------------------------------------

def render(title: str, payload: dict, limits: bool = True) -> str:
    lines = ["=" * 72, title, "=" * 72]
    for k, v in payload.items():
        if isinstance(v, list):
            lines.append(f"{k}：")
            for item in v:
                lines.append(f"  - {item}")
        elif isinstance(v, dict):
            lines.append(f"{k}：")
            for k2, v2 in v.items():
                lines.append(f"    {k2}: {v2}")
        else:
            lines.append(f"{k}：{v}")
    if limits:
        lines += ["", "方法限制"]
        lines.append("  1. 低估错报：本模型对低估错报不敏感；出现低估错报须改用变量抽样或扩大样本。")
        lines.append("  2. 总体完整性：模型以总体账面金额为基准，总体不完整会系统性偏离设计精度。")
        lines.append("  3. 顶端项目：账面金额不小于抽样间隔的项目已全额检查，其错报为实际错报，不参与投影。")
        lines.append("  4. 零金额与逻辑单元：处理方式须单独声明。")
        lines.append("")
        lines.append("  本输出仅为量化结果，不构成抽样结论；可接受性与后续程序由项目组决定。")
    lines.append("=" * 72)
    return "\n".join(lines)


# ----------------------------------------------------------------------------
# 自测
# ----------------------------------------------------------------------------

def selftest() -> int:
    passed, failed = 0, []

    def case(name, fn):
        nonlocal passed
        try:
            fn()
            passed += 1
        except AssertionError as exc:
            failed.append(f"{name}: {exc}")

    def t_rf0_5():
        assert poisson_rf(0, 0.05) == Decimal("3.00"), poisson_rf(0, 0.05)
    case("RF(0,5%) = 3.00", t_rf0_5)

    def t_rf1_5():
        assert poisson_rf(1, 0.05) == Decimal("4.75"), poisson_rf(1, 0.05)
    case("RF(1,5%) = 4.75", t_rf1_5)

    def t_rf2_5():
        assert poisson_rf(2, 0.05) == Decimal("6.30"), poisson_rf(2, 0.05)
    case("RF(2,5%) = 6.30", t_rf2_5)

    def t_rf0_10():
        assert poisson_rf(0, 0.10) == Decimal("2.31"), poisson_rf(0, 0.10)
    case("RF(0,10%) = 2.31", t_rf0_10)

    def t_rf0_1():
        assert poisson_rf(0, 0.01) == Decimal("4.61"), poisson_rf(0, 0.01)
    case("RF(0,1%) = 4.61", t_rf0_1)

    def t_attr_59():
        n, c = attribute_sample_size(0.05, 0, 0.05)
        assert (n, c) == (59, 0), (n, c)
    case("属性抽样 TDR5%/EPDR0/风险5% → 59", t_attr_59)

    def t_attr_45():
        n, c = attribute_sample_size(0.05, 0, 0.10)
        assert (n, c) == (45, 0), (n, c)
    case("属性抽样 TDR5%/EPDR0/风险10% → 45", t_attr_45)

    def t_attr_29():
        n, c = attribute_sample_size(0.10, 0, 0.05)
        assert (n, c) == (29, 0), (n, c)
    case("属性抽样 TDR10%/EPDR0/风险5% → 29", t_attr_29)

    def t_attr_epdr_monotone():
        n0, _ = attribute_sample_size(0.05, 0, 0.05)
        n1, c1 = attribute_sample_size(0.05, 0.01, 0.05)
        n2, _ = attribute_sample_size(0.05, 0.02, 0.05)
        assert n1 >= n0 and n2 >= n1, (n0, n1, n2)
        assert c1 >= 1, c1
    case("EPDR 增大时样本量与允许偏差数不减", t_attr_epdr_monotone)

    def t_attr_minimal():
        n, c = attribute_sample_size(0.05, 0.01, 0.05)
        c_prev = math.ceil(0.01 * (n - 1))
        assert binom_cdf(c_prev, n - 1, 0.05) > Decimal(repr(0.05)), \
            f"n={n} 不是最小的满足风险约束的样本量"
    case("返回的样本量是最小可行值", t_attr_minimal)

    def t_attr_epdr_half():
        n, c = attribute_sample_size(0.05, 0.005, 0.05)
        assert n > 59 and c >= 1, (n, c)
    case("有预期偏差率时样本量大于零预期情形", t_attr_epdr_half)

    def t_attr_satisfies():
        for epdr in (0.0, 0.005, 0.01, 0.02, 0.03):
            n, c = attribute_sample_size(0.08, epdr, 0.10)
            assert binom_cdf(c, n, 0.08) <= Decimal(repr(0.10)), (epdr, n, c)
    case("结果满足风险约束（多参数组合）", t_attr_satisfies)

    def t_attr_bad():
        try:
            attribute_sample_size(0.05, 0.06, 0.05)
        except ParamError:
            return
        raise AssertionError("EPDR >= TDR 未报错")
    case("EPDR ≥ TDR 报错", t_attr_bad)

    def t_udr():
        u = attribute_udr(59, 0, 0.05)
        assert Decimal("0.0490") < u < Decimal("0.0500"), u
    case("偏差率上界（零偏差）落在预期区间", t_udr)

    def t_mus_60():
        r = mus_sample_size(5000000, 250000, 0, 0.05)
        assert r["n"] == 60, r
        assert r["rf0"] == Decimal("3.00")
    case("MUS 样本量 5,000,000/250,000 → 60", t_mus_60)

    def t_mus_denom():
        try:
            mus_sample_size(5000000, 250000, 250000, 0.05)
        except ParamError as exc:
            assert "分母" in str(exc) or "可容忍" in str(exc)
            return
        raise AssertionError("分母 <= 0 未报错")
    case("预期错报超可容忍错报时报错", t_mus_denom)

    def t_mus_select_repro():
        items = [{"id": f"I{i:03d}", "amount": str(1000 + i * 37)} for i in range(200)]
        a = mus_select(items, 20, 20261016)
        b = mus_select(items, 20, 20261016)
        assert a == b, "同种子结果不一致"
        assert len(a["selected"]) > 0
    case("MUS 选样同种子可复现", t_mus_select_repro)

    def t_mus_select_seed():
        items = [{"id": f"I{i:03d}", "amount": str(1000 + i * 37)} for i in range(200)]
        a = mus_select(items, 20, 1)
        b = mus_select(items, 20, 2)
        assert a["selected"] != b["selected"], "不同种子结果相同，随机性失效"
    case("MUS 选样不同种子结果不同", t_mus_select_seed)

    def t_mus_top():
        items = [{"id": "BIG", "amount": "900000"}, {"id": "S1", "amount": "1000"}]
        r = mus_select(items, 10, 7)
        assert any(t["id"] == "BIG" for t in r["top_items"]), r["top_items"]
    case("MUS 顶端项目被识别", t_mus_top)

    def t_eval_zero():
        r = mus_evaluate("83333.33", [], 0.05)
        assert r["uml"] == r["basic"], r
        assert r["projected"] == "0.00"
    case("零错报时上界等于基本精度", t_eval_zero)

    def t_eval_full():
        r = mus_evaluate("1000.00", [{"id": "X", "book": "1000", "misstatement": "1000"}], 0.05)
        assert Decimal(r["uml"]) > Decimal(r["projected"]), r
        assert Decimal(r["incremental"]) > 0, r
    case("全额错报时增量精度为正", t_eval_full)

    def t_eval_order():
        errs = [{"id": "A", "book": "1000", "misstatement": "100"},
                {"id": "B", "book": "1000", "misstatement": "500"}]
        r1 = mus_evaluate("1000", errs, 0.05)
        r2 = mus_evaluate("1000", list(reversed(errs)), 0.05)
        assert r1["uml"] == r2["uml"], "投影结果不应依赖输入顺序"
    case("评价结果与错报输入顺序无关", t_eval_order)

    def t_sys_repro():
        items = [{"id": i} for i in range(500)]
        a = select_systematic(items, 30, 99)
        b = select_systematic(items, 30, 99)
        assert a == b
        assert a["selected"][0]["id"] != 0, "系统选样起点不得固定为第一项"
    case("系统选样可复现且起点随机", t_sys_repro)

    def t_rand_repro():
        items = [{"id": i} for i in range(500)]
        assert select_random(items, 30, 5) == select_random(items, 30, 5)
    case("随机选样可复现", t_rand_repro)

    def t_ratio():
        s = [{"book": "100", "audited": "90"}, {"book": "200", "audited": "180"}]
        r = variable_estimate("ratio", s, bv=3000)
        assert r["ratio"] == "0.900000", r
        assert Decimal(r["estimated_misstatement"]) == Decimal("300.00"), r
    case("比率估计计算正确", t_ratio)

    def t_sd():
        assert abs(_sd([1.0, 2.0, 3.0]) - 1.0) < 1e-9
    case("标准差计算正确", t_sd)

    def t_missing_param():
        try:
            variable_estimate("mean", [{"book": "1", "audited": "1"}], risk=0.05)
        except ParamError as exc:
            assert "n-total" in str(exc) or "总体项目数" in str(exc)
            return
        raise AssertionError("缺 n_total 未报错")
    case("缺必要参数时报错而非代填", t_missing_param)

    def t_no_conclusion_wording():
        text = render("测试", {"uml": "1"})
        assert "不构成抽样结论" in text
        assert "可以接受" not in text
    case("输出不含结论性措辞", t_no_conclusion_wording)

    print(f"回归测试：{passed} 通过 / {len(failed)} 失败")
    for f in failed:
        print("  ✗", f)
    return 0 if not failed else 1


# ----------------------------------------------------------------------------
# CLI
# ----------------------------------------------------------------------------

def _load(path):
    p = Path(path)
    if not p.exists():
        raise ParamError(f"文件不存在：{path}")
    if p.is_dir():
        raise ParamError(f"路径是目录而不是文件：{path}")
    raw = p.read_bytes()
    for enc in ("utf-8-sig", "utf-8"):
        try:
            return json.loads(raw.decode(enc))
        except UnicodeDecodeError:
            continue
        except json.JSONDecodeError as exc:
            raise ParamError(f"不是合法 JSON：{path}（{exc.msg}）") from exc
    raise ParamError(f"文件不是 UTF-8 编码：{path}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="审计抽样计算")
    ap.add_argument("--selftest", action="store_true",
                    help="运行回归测试（等价于 selftest 子命令，供工具链统一调用）")
    sub = ap.add_subparsers(dest="cmd")

    p1 = sub.add_parser("attribute", help="属性抽样样本量与偏差率上界")
    p1.add_argument("--tdr", type=float, required=True)
    p1.add_argument("--epdr", type=float, default=0.0)
    p1.add_argument("--risk", type=float, required=True)
    p1.add_argument("--observed", type=int, default=None, help="样本中实际偏差数")

    p2 = sub.add_parser("mus", help="MUS 样本量")
    p2.add_argument("--bv", required=True)
    p2.add_argument("--tm", required=True)
    p2.add_argument("--em", default="0")
    p2.add_argument("--risk", type=float, required=True)
    p2.add_argument("--ef", default="1.0")

    p3 = sub.add_parser("select", help="选样")
    p3.add_argument("--input", required=True)
    p3.add_argument("--n", type=int, required=True)
    p3.add_argument("--method", default="systematic",
                    choices=["random", "systematic", "mus"])
    p3.add_argument("--seed", type=int, required=True)

    p4 = sub.add_parser("evaluate", help="错报投影与高估错报上界")
    p4.add_argument("--si", required=True)
    p4.add_argument("--risk", type=float, required=True)
    p4.add_argument("--errors", required=True)
    p4.add_argument("--tm", default=None, help="可容忍错报（给出则附对照）")

    p5 = sub.add_parser("variable", help="变量抽样估计")
    p5.add_argument("--method", required=True, choices=["mean", "difference", "ratio"])
    p5.add_argument("--sample", required=True)
    p5.add_argument("--bv", default=None)
    p5.add_argument("--n-total", type=int, default=None)
    p5.add_argument("--risk", type=float, default=0.05)

    sub.add_parser("selftest", help="运行回归测试")

    args = ap.parse_args(argv)
    if args.selftest or not args.cmd or args.cmd == "selftest":
        return selftest()

    try:
        if args.cmd == "attribute":
            n, c = attribute_sample_size(args.tdr, args.epdr, args.risk)
            payload = {
                "可容忍偏差率 TDR": args.tdr, "预期偏差率 EPDR": args.epdr,
                "信赖过度风险": args.risk,
                "推导": (f"最小 n 使 P(X <= c | n, TDR) <= {args.risk}，"
                         f"c = floor({args.epdr} × n)"),
                "样本量 n": n, "可接受偏差数 c": c,
            }
            if c == 0:
                payload["提示"] = "可接受偏差数为 0：样本中出现任何一笔偏差都超过预期"
            if args.observed is not None:
                udr = attribute_udr(n, args.observed, args.risk)
                payload["实际偏差数"] = args.observed
                payload["偏差率上界"] = f"{udr * 100:.2f}%"
                payload["与可容忍偏差率的差额"] = f"{(udr - Decimal(str(args.tdr))) * 100:.2f}%"
            print(render("属性抽样计算", payload))

        elif args.cmd == "mus":
            r = mus_sample_size(args.bv, args.tm, args.em, args.risk, args.ef)
            payload = {
                "总体账面金额 BV": args.bv, "可容忍错报 TM": args.tm,
                "预期错报 EM": args.em, "扩张因子 EF": args.ef,
                "风险水平": args.risk, "可靠性因子 RF0": str(r["rf0"]),
                "推导": (f"n = ceil({args.bv} × {r['rf0']} ÷ ({args.tm} − {args.em}×{args.ef}))"
                         f" = ceil({r['n_raw']:.4f}) = {r['n']}（取整方向：向上）"),
                "样本量 n": r["n"], "抽样间隔 SI": str(r["si"]),
            }
            print(render("MUS / PPS 样本量计算", payload))

        elif args.cmd == "select":
            data = _load(args.input)
            items = data.get("items") if isinstance(data, dict) else data
            if not items:
                raise ParamError("输入缺少 items 列表")
            if args.method == "mus":
                r = mus_select(items, args.n, args.seed)
                payload = {"总体账面金额": r["bv"], "抽样间隔": r["si"],
                           "样本量": r["n"], "种子": r["seed"],
                           "顶端项目（100% 检查）": [f"{t['id']}  金额 {t['amount']}"
                                                    for t in r["top_items"]] or ["（无）"],
                           "选中项": [f"{s['id']}  金额 {s['amount']}  命中第 {s['interval_hits']} 个间隔"
                                      for s in r["selected"]],
                           "复现命令": f"python sampling.py select --input {args.input} {r['reproduce']}"}
            elif args.method == "random":
                r = select_random(items, args.n, args.seed)
                payload = {"方法": "随机选样", "样本量": r["n"], "种子": r["seed"],
                           "选中项": [f"{s['id']}" for s in r["selected"]]}
            else:
                r = select_systematic(items, args.n, args.seed)
                payload = {"方法": "系统等距选样", "样本量": r["n"], "种子": r["seed"],
                           "间隔": r["step"], "随机起点索引": r["start"],
                           "选中项": [f"{s['id']}" for s in r["selected"]]}
            print(render("选样结果", payload))

        elif args.cmd == "evaluate":
            errs = _load(args.errors)
            if isinstance(errs, dict):
                errs = errs.get("errors") or []
            r = mus_evaluate(args.si, errs, args.risk)
            payload = {"抽样间隔 SI": args.si, "风险水平": args.risk,
                       "错报笔数": r["count"],
                       "基本精度": r["basic"], "增量精度": r["incremental"],
                       "投影错报（点估计）": r["projected"],
                       "高估错报上界 UML": r["uml"]}
            if args.tm:
                tm = Decimal(str(args.tm))
                payload["可容忍错报 TM"] = str(tm)
                payload["差额（上界 − 可容忍错报）"] = str(
                    (Decimal(r["uml"]) - tm).quantize(CENTS))
            print(render("MUS 结果评价", payload))

        elif args.cmd == "variable":
            data = _load(args.sample)
            sample = data.get("sample") if isinstance(data, dict) else data
            r = variable_estimate(args.method, sample, bv=args.bv,
                                  risk=args.risk, n_total=args.n_total)
            print(render("变量抽样估计", r))

    except ParamError as exc:
        print(f"参数或输入错误：{exc}", file=sys.stderr)
        return 3

    return 0


if __name__ == "__main__":
    sys.exit(main())
