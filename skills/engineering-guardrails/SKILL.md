---
name: engineering-guardrails
description: "Engineering guardrails for batch or irreversible changes: baseline, rollback, checkpoints and verification credibility. Use when preparing large refactors, bulk migrations or agent-driven code changes."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill engineering-guardrails v1.0.1"
---

# Engineering Guardrails · 工程护栏

本技能在批量作业、下结论、复盘三类场景复用，管三件容易被跳过的事：批量改动别做坏、下结论前验证手段本身可信、踩坑以判断为单位入册。各环节说明里的「批量改动」「要说试过了」「复盘入册」三类门禁都指向这里。

## 使用时机路由

| 用户会怎么问 | 加载哪份资料 |
|---|---|
| 「一次改很多文件、覆盖已有产物」 | references/01-execution-guardrails.md |
| 「试过了能跑、修好了（要说结论之前）」 | references/02-verification-integrity.md |
| 「这次踩坑了、以后怎么不再犯」 | references/03-judgment-ledger.md |
| 「交付前代码里有没有脏东西」 | references/04-code-hygiene.md |

## 固定工作流程

判批（单点、批量、不可逆）→ 留底（改前基线与回滚方式）→ 分批（每五项或每阶段一检查点）→ 验证（五问加造反例）→ 清理（临时探针与脏物）→ 入册（判断回溯）。覆盖类操作先答能否撤回、怎么撤回、撤回多久。

> 收集输入后不在此处停下：缺项按显式假设先行处理并在输出中标注，待确认项统一列在末尾。

## 可执行校验器

交付前运行 scripts/scan_code_hygiene.py：扫描标记残留、疑似密钥、本机绝对路径与超长文件。有发现项先处置再交付；消音必须登记理由与期限。

## 硬约束

1. 同类对象有几个就核对几个，只核对第一个不得声称通过。
2. 验证五问答不全不下结论，改口「未验证」。
3. 踩坑以判断为单位入册；成果未达成的一律不入册。
4. 交付前临时探针清干净，并在原样状态重跑验收。

## 资料清单

references/01-execution-guardrails.md、references/02-verification-integrity.md、references/03-judgment-ledger.md、references/04-code-hygiene.md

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
| basis | 文本 | 同类对象有几个就核对几个，只核对第一 | 阻断 |
| checks | 数组（≥4 项） | 验证五问答不全不下结论，改口「未验证 | 阻断 |
| evidence | 数组 | 踩坑以判断为单位入册；成果未达成的一 | 阻断 |
| conclusion | 文本 | 交付前临时探针清干净，并在原样状态重，不得写「视情况而定」 | 阻断 |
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
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，工程护栏：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-GOV-20261114-P06.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
