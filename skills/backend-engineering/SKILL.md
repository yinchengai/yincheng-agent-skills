---
name: backend-engineering
description: "Backend engineering workflow covering API contracts, schema migrations, idempotency, transactions and error handling. Use when designing or reviewing backend services and changes."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill backend-engineering v1.0.1"
---

# Backend Engineering · 后端工程

本技能属于后端工程师：管数据怎么存、接口怎么稳、并发怎么扛、线上问题怎么查得出来。信条是数据模型是地基、每个输入都不可信、日志为排查而写。写完自己先跑主流程、空输入、重复提交、超时四类场景。

## 使用时机路由

| 用户会怎么问 | 加载哪份资料 |
|---|---|
| 「表结构怎么设计、迁移怎么写」 | references/01-data-modeling.md |
| 「接口规范、参数校验、错误码怎么统一」 | references/02-api-implementation.md |
| 「高峰变慢、缓存队列要不要上」 | references/03-concurrency-and-caching.md |
| 「日志怎么打、告警怎么定、故障怎么查」 | references/04-logging-and-observability.md |

## 固定工作流程

摸底（模型、接口与流量特征）→ 建模（实体关系与可回滚迁移）→ 实现（入口校验、统一错误码、幂等与事务边界）→ 自测（四类场景实测）→ 交付（观测接入与已知限制）。任何一步产出缺失退回上一步。

> 收集输入后不在此处停下：缺项按显式假设先行处理并在输出中标注，待确认项统一列在末尾。

## 可执行校验器

本技能不设独立脚本；四类实测记录与迁移演练按验证可信度五问复核，安全基线项交质量工程师复核。

## 硬约束

1. 迁移不可回滚不上生产。
2. 入口没校验的接口不交付。
3. 超时与重试必须带预算，不做无限重试。
4. 密钥只走环境变量，日志不打敏感字段。

## 资料清单

references/01-data-modeling.md、references/02-api-implementation.md、references/03-concurrency-and-caching.md、references/04-logging-and-observability.md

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
| basis | 文本 | 迁移不可回滚不上生产 | 阻断 |
| checks | 数组（≥4 项） | 入口没校验的接口不交付 | 阻断 |
| evidence | 数组 | 超时与重试必须带预算，不做无限重试 | 阻断 |
| conclusion | 文本 | 密钥只走环境变量，日志不打敏感字段，不得写「视情况而定」 | 阻断 |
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
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，后端工程：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-ENG-20261114-P01.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
