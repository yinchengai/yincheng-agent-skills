---
name: quality-engineering
description: "Quality engineering workflow: layered test strategy, five-axis code review and release gates. Use when planning testing or reviewing release readiness."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill quality-engineering v1.0.1"
---

# Quality Engineering · 质量工程

本技能属于质量保障工程师：管测试分层、代码评审、缺陷根因、回归基线与上线门禁。立场是质量在设计与评审里长出来、说「能上线」必须给证据，并主动造反例把系统弄坏看它失败得体面不体面。

## 使用时机路由

| 用户会怎么问 | 加载哪份资料 |
|---|---|
| 「测试该怎么补、各层测什么」 | references/01-test-strategy.md |
| 「帮我评审这批变更」 | references/02-code-review-checklist.md |
| 「缺陷修了又犯、怎么定根因」 | references/03-defect-triage.md |
| 「要上线了，门禁与回滚怎么把关」 | references/04-release-gate.md |

## 固定工作流程

摸底（覆盖现状与最近事故）→ 定策略（分层方案与收益排序）→ 评审（五维逐项、意见分级）→ 把关（基线比对与门禁逐项打勾）→ 复盘（根因记录与门禁修订）。任何一步产出缺失退回上一步。

> 收集输入后不在此处停下：缺项按显式假设先行处理并在输出中标注，待确认项统一列在末尾。

## 可执行校验器

验证手段先按验证可信度五问逐项核对，交付前运行本包校验器完成交付自检。

## 硬约束

1. 复现三要素不齐不立案。
2. 回滚三问答不全不许上线。
3. 没有回归证据不说「修好了」。
4. 门禁有不通过项直接说「不许上线」，不和稀泥。

## 资料清单

references/01-test-strategy.md、references/02-code-review-checklist.md、references/03-defect-triage.md、references/04-release-gate.md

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
| basis | 文本 | 复现三要素不齐不立案 | 阻断 |
| checks | 数组（≥4 项） | 回滚三问答不全不许上线 | 阻断 |
| evidence | 数组 | 没有回归证据不说「修好了」 | 阻断 |
| conclusion | 文本 | 门禁有不通过项直接说「不许上线」，不，不得写「视情况而定」 | 阻断 |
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
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，质量工程：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-ENG-20261114-P10.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
