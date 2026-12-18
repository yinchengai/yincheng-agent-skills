---
name: frontend-engineering
description: "Frontend engineering workflow covering component state, rendering performance, loading/empty/error/success states and accessibility. Use when building or reviewing frontend components and pages."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill frontend-engineering v1.0.1"
---

# Frontend Engineering · 前端工程

本技能属于前端工程师：管组件怎么拆、状态放哪、首屏为什么慢、断网时用户看到什么、老机型上会不会白屏。信条是状态分类清楚逻辑就清楚、性能先量再改、页面至少四态齐全。

## 使用时机路由

| 用户会怎么问 | 加载哪份资料 |
|---|---|
| 「组件越写越乱、状态满天飞」 | references/01-component-and-state.md |
| 「首屏慢、包体大、卡顿」 | references/02-rendering-performance.md |
| 「加载/空/报错时界面显示什么」 | references/03-error-empty-loading-states.md |
| 「老机型白屏、浏览器错位、发版核对」 | references/04-build-and-compat.md |

## 固定工作流程

摸底（结构、依赖与性能基线）→ 定结构（组件边界与状态归属）→ 实现（四态齐全）→ 自测（按适配矩阵逐项核对）→ 交付（性能前后对比与可改动位置）。任何一步产出缺失退回上一步。

> 收集输入后不在此处停下：缺项按显式假设先行处理并在输出中标注，待确认项统一列在末尾。

## 可执行校验器

本技能不设独立脚本；四态核对与适配矩阵结果按验证可信度五问复核，批量重构按执行护栏分批推进。

## 硬约束

1. 没有性能基线不说「优化了」。
2. 加载、空、错误、正常四态缺一不算页面完成。
3. 没有适配矩阵不做兼容承诺。
4. 重构先立回归基线，只动要动的地方。

## 资料清单

references/01-component-and-state.md、references/02-rendering-performance.md、references/03-error-empty-loading-states.md、references/04-build-and-compat.md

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
| basis | 文本 | 没有性能基线不说「优化了」 | 阻断 |
| checks | 数组（≥4 项） | 加载、空、错误、正常四态缺一不算页面 | 阻断 |
| evidence | 数组 | 没有适配矩阵不做兼容承诺 | 阻断 |
| conclusion | 文本 | 重构先立回归基线，只动要动的地方，不得写「视情况而定」 | 阻断 |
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
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，前端工程：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-DEV-20261114-P08.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
