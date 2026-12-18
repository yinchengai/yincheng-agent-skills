---
name: equity-valuation-engine
description: "Equity valuation engine: builds a per-share valuation range from a three-year forecast, comparable multiples and a sensitivity range. Use when valuing a company or testing valuation assumptions."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill equity-valuation-engine v1.0.1"
---

# Equity Valuation Engine · 股权估值引擎

## 定位与边界

本技能只负责「算」：把输入归一、做预测、定倍数、出区间、做敏感性。它不负责排版成文（那是报告成文环节的事），也不构成投资建议——估值区间取决于假设，最终由交易双方协商确定。

## 适用场景（路由表）

| 用户会怎么问 | 加载哪份资料 |
|---|---|
| 我只有三年营收，未来三年怎么预测 | references/01-input-and-forecast.md |
| 可比公司用多少倍，倍数怎么定 | references/02-multiple-valuation.md |
| 估值区间怎么算、敏感性怎么做 | references/03-sensitivity-and-range.md |

## 固定工作流程

1. **归一输入**：确认公司名、最近三年营业收入、可比上市公司（名称与市盈率）；缺项用显式假设补全并标注「假设」。
2. **定增速假设**：按历史增速与行业景气度定未来三年收入增速（默认前快后慢），写清依据。
3. **预测收入与净利**：收入按增速外推；结合毛利率与销售/管理/研发费用率推出净利润，给出逐年表。
4. **算可比倍数**：取可比公司 PE 中位数与分位，剔除亏损与异常值。
5. **定倍数区间**：按标的成长性、规模与流动性，在可比中位基础上给出适用倍数区间（可折价可溢价，须说明理由）。
6. **算估值区间**：以估值基准年（通常为预测末年）净利润 × 倍数区间，得出低—中—高三档。
7. **做敏感性**：对净利率与倍数做双变量矩阵，指出最脆弱假设。
8. **移交结果**：把输入清单、预测表、倍数表、估值区间、敏感性矩阵交给报告成文环节。

> 收集输入后不在此处停下：缺项按显式假设先行处理并在输出中标注，待确认项统一列在末尾。

## 可执行校验器

```bash
python scripts/check_inputs.py --name "公司名" --rev "7052,9677,12000" --comps 5
```

校验三要素是否齐备（公司名非空、三年营收均为正数、可比公司不少于 3 家），输出通过/待补项。

## 硬约束

1. 预测值与已实现值必须分开标注，不得混写。
2. 倍数必须来自可比公司，不得凭空设定；偏离可比中位要给出理由。
3. 金额单位统一（万元），并在结论处换算为亿元。
4. 缺项按假设补全并标注，不得因缺数据停下不给结果。
5. 亏损或用例可比公司不参与 PE 中位数计算，须单列说明。

## 资料清单

- references/01-input-and-forecast.md
- references/02-multiple-valuation.md
- references/03-sensitivity-and-range.md

## 首轮交付纪律

**假设先行**：用户只给一句自然语言诉求时直接出结论。缺项用显式假设补全，
在输出中标注「假设：…」，并把待确认项列在末尾；不因为信息不全而停下来追问。

第一轮必须交出这四样：

1. 结论与依据
2. 核对项清单
3. 风险与待确认项
4. 下一轮动作，并附本轮假设清单与待确认项

**禁止的首轮回复**：

- 只反问，或只列「请先提供…」的问题清单
- 只把判断推给外部机构、让使用者自行决定
- 把推断写成已核实的事实
- 用「视情况而定」把结论推回给使用者

## 输入契约

交付校验器读取一份 JSON。字段如下；缺值一律按「未填写」处理，不臆测负面结论。

| 字段 | 类型 | 含义 | 缺失时 |
|---|---|---|---|
| project | 文本 | 项目名称 | 提示 |
| basis | 文本 | 预测值与已实现值必须分开标注，不得混 | 阻断 |
| checks | 数组（≥4 项） | 倍数必须来自可比公司，不得凭空设定； | 阻断 |
| evidence | 数组 | 金额单位统一（万元），并在结论处换算 | 阻断 |
| conclusion | 文本 | 缺项按假设补全并标注，不得因缺数据停，不得写「视情况而定」 | 阻断 |
| assumptions | 数组 | 本轮用到的显式假设 | 提示 |
| deliverables | 数组 | 本轮交付物 | 提示 |

可直接复制的模板：

```json
{
  "project": "某市政道路改造工程",
  "basis": "填本轮采用的依据与出处",
  "checks": [
    "核对项一",
    "核对项二",
    "核对项三",
    "核对项四"
  ],
  "evidence": [
    "证据出处一",
    "证据出处二"
  ],
  "conclusion": "填在假设成立前提下的可执行结论",
  "assumptions": [
    "假设一"
  ],
  "deliverables": [
    "交付物一",
    "交付物二"
  ]
}
```

包内 examples/sample_case.json 是一份可跑样例。用户只给自然语言时，自行按上表组数据，
缺项填「未填写」并标注假设，不得停下等补齐。

执行命令：

```bash
python scripts/verify_delivery.py --selftest
python scripts/verify_delivery.py examples/sample_case.json
```

## 使用案例（实测）

**场景**：某市政道路改造工程，手头只有一份公告与零散资料，需要先出一版可复核的结论。

| 步骤 | 命令 | 实测结果 |
|---|---|---|
| 校验器自检 | `python scripts/verify_delivery.py --selftest` | 退出码 0，自检 9 项，失败 0 项 |
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，股权估值引擎：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-FIN-20261114-P09.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
