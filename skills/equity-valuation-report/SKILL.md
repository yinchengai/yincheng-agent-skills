---
name: equity-valuation-report
description: "Assembles valuation outputs into a structured equity valuation report with charts, assumptions and conclusions. Use when turning valuation numbers into a client-ready report."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill equity-valuation-report v1.0.2"
---

# Equity Valuation Report · 股权估值报告成文

## 定位与边界

本技能只负责「写」：把估值测算环节算出的结果，按估值报告的标准结构组织成文档，并配图表。它不改动测算数字，也不构成投资建议。

## 适用场景（路由表）

| 用户会怎么问 | 加载哪份资料 |
|---|---|
| 报告要包含哪些章节、按什么顺序 | references/01-report-structure.md |
| 数据表格怎么转图表、版式怎么排 | references/02-chart-and-layout.md |
| 帮我把估值结果写成 Word / 报告 | references/01-report-structure.md + references/02-chart-and-layout.md |

## 固定工作流程

1. **接结果**：读取估值引擎交付的输入清单、预测表、倍数表、估值区间、敏感性矩阵。
2. **搭骨架**：按报告结构铺章节（封面→声明→估值结论→企业基本信息→行业与估值图谱→估值模型与测算→收入利润预测→财务分析→关键假设与风险→附件）。
3. **配图表**：把适合图表化的数据表转为图表（营收利润组合图、可比 PE 条形图、敏感性折线图、市场规模柱状图、股权结构饼图），保留元数据类表格。
4. **写正文**：每章先给结论句，再给依据；数值标单位与口径；预测与已实现分开。
5. **交付自检**：确认章节齐全、估值结论与引擎一致、图表编号连续、有无遗漏附件。

> 收集输入后不在此处停下：缺项按显式假设先行处理并在输出中标注，待确认项统一列在末尾。

## 可执行校验器

```bash
python scripts/check_report.py --file "report.md"
```

校验报告是否包含必需的十个章节标题、估值结论是否含区间与取中值、图表编号是否连续。

## 硬约束

1. 报告中的估值结论必须与引擎测算一致，不得二次改动数字。
2. 数据表优先图表化，但元数据表（工商信息、估值方法说明、明细表）保留为表格。
3. 图表必须带编号与标题，数据来源与口径写在图表页。
4. 预测与已实现分开标注；单位统一（万元/亿元）。
5. 结论页必须同时给出估值区间、取中值与所用倍数口径。

## 资料清单

- references/01-report-structure.md
- references/02-chart-and-layout.md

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
| basis | 文本 | 报告中的估值结论必须与引擎测算一致， | 阻断 |
| checks | 数组（≥4 项） | 数据表优先图表化，但元数据表（工商信 | 阻断 |
| evidence | 数组 | 图表必须带编号与标题，数据来源与口径 | 阻断 |
| conclusion | 文本 | 预测与已实现分开标注；单位统一（万元，不得写「视情况而定」 | 阻断 |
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
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，股权估值报告成文：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-FIN-20261114-P10.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
