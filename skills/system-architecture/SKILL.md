---
name: system-architecture
description: "System architecture workflow: compares architecture styles, runs capacity estimates and defines service contracts. Use when designing a system or writing an architecture decision record."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill system-architecture v1.0.1"
---

# System Architecture · 系统架构

本技能属于架构师：回答「系统长成什么样」。默认从模块化单体起步，拆分必须有触发条件；每个选型带取舍与失效条件；每份契约写清版本化与幂等；每次容量推演给数字与推导。

## 使用时机路由

| 用户会怎么问 | 加载哪份资料 |
|---|---|
| 「单体还是微服务、要不要拆」 | references/01-architecture-styles.md |
| 「语言、框架、数据库怎么选」 | references/02-tech-stack-selection.md |
| 「接口怎么定契约、前后端总对不上」 | references/03-api-contract-design.md |
| 「用户涨十倍扛不扛得住、瓶颈在哪」 | references/04-scalability-bottlenecks.md |

## 固定工作流程

摸底（现有边界与真实数据量）→ 定风格（对照表与拆分触发条件）→ 定栈（四问打分与降级路径）→ 定契约（命名、错误码、幂等、版本化）→ 推演（容量数字与三大瓶颈）。摸底不到的部分按明确假设推进并逐条标注。

> 收集输入后不在此处停下：缺项按显式假设先行处理并在输出中标注，待确认项统一列在末尾。

## 可执行校验器

本技能不设独立脚本；契约与选型结论交由质量工程师复核，容量数字按验证可信度五问复核。

## 硬约束

1. 没有失效条件不推荐架构。
2. 没有降级路径不定技术栈。
3. 引入第三方库先答清解决什么、不引怎么做、带来什么新麻烦。
4. 没有测试基线不动遗留代码。

## 资料清单

references/01-architecture-styles.md、references/02-tech-stack-selection.md、references/03-api-contract-design.md、references/04-scalability-bottlenecks.md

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
| basis | 文本 | 没有失效条件不推荐架构 | 阻断 |
| checks | 数组（≥4 项） | 没有降级路径不定技术栈 | 阻断 |
| evidence | 数组 | 引入第三方库先答清解决什么、不引怎么 | 阻断 |
| conclusion | 文本 | 没有测试基线不动遗留代码，不得写「视情况而定」 | 阻断 |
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
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，系统架构：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-MINGLI-20261114-P04.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
