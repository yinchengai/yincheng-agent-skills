---
name: eval-regression
description: "Evaluation dataset and regression workflow: four-dimension scorecard with a veto dimension, positive/negative/boundary cases, recomputable checkpoints and pass-rate regression reports. Use when evaluating LLM or agent behaviour changes."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill eval-dataset-regression v1.0.1"
---

# Eval Dataset Regression · 评测集与行为回归

结构自检只能证明包结构对。本技能证明行为对：改动后同口径复跑，通过率与逐条得分写进交付证据。

## 一、何时使用

| 用户问题 | 加载资料 |
| --- | --- |
| 评分卡权重与及格线 | `references/01-scorecard.md` |
| 用例怎么设计 | `references/02-eval-cases.md` |
| 检查点与期望值怎么写 | `references/03-checkpoints.md` |
| 回归报告怎么出 | `references/04-regression-report.md` |

## 二、否决项

合规准确维度为否决项，出现失效条款引用、程序倒置或口径错误时整条用例判不及格。

## 三、三类覆盖

正例、负例、边界缺一不可；边界用例从法定时限与比例阈值处构造。

## 四、只改不跑等于没验证

评测闸判据为通过率不低于基线且无新增失败用例。

## 固定工作流程

1. 确认评分卡与基线通过率；
2. 按三类用例准备输入与检查点；
3. 跑评测脚本并逐条评分；
4. 出回归报告与通过率对比；
5. 未通过则退回补正。

> 收集输入后不在此处停下：缺项按显式假设先行处理并在输出中标注，待确认项统一列在末尾。

## References

- `references/01-scorecard.md` — 四维评分卡与及格线
- `references/02-eval-cases.md` — 正例、负例与边界用例
- `references/03-checkpoints.md` — 可复算检查点与期望值
- `references/04-regression-report.md` — 回归报告与通过率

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
| basis | 文本 | 依据与出处 | 阻断 |
| checks | 数组（≥4 项） | 逐条核对项 | 阻断 |
| evidence | 数组 | 证据与出处 | 阻断 |
| conclusion | 文本 | 结论与前提，不得写「视情况而定」 | 阻断 |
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
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，评测集与行为回归：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-SVC-D-20261115-P01.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
