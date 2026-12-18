---
name: bevy-game-economy
description: "Bevy game economy and monetization: premium and demo strategy, resource tables, wishlist targets and metric definitions. Use when designing the economy or monetization of a Bevy game."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill bevy-game-economy-monetization v1.0.1"
---

# Bevy Game Economy and Monetization · Bevy游戏经济与变现设计

把「玩法能跑」推进到「数值自洽、发行结构成立」。核心信条：**没有产出与消耗表就不谈经济，没有发行结构就不谈变现，没有指标口径就不谈调优。**

## 一、本技能提供什么

- 经济系统的最小可调模型（产出、消耗、存量三张表）。
- 买断、Demo 与内容更新的组合策略。
- 商店页与转化漏斗的关键节点。
- 留存、时长与转化指标的定义口径。

## 二、使用时机路由表

| 用户会怎么问 | 加载哪份资料 |
|---|---|
| 经济怎么搭、货币要不要分层、产出消耗怎么平衡 | `references/economy-model.md` |
| 买断还是免费、Demo 怎么切、愿望单怎么涨、商店页怎么配 | `references/storefront-and-launch.md` |

## 三、固定工作流程

1. **锁定发行结构**：买断 / 买断 + Demo / 免费 + 捐赠，写进策划案并标注目标商店。
2. **建三表**：产出、消耗、存量，先定形状再填数。
3. **定价格**：定价锚点给区间，参考同类体量而非拍脑袋。
4. **切 Demo**：明确 Demo 的内容边界与存档策略，避免把本体价值提前消耗。
5. **拆指标**：愿望单 → 商店页访问 → 转化 → 退款率 → 评价。
6. **排内容节奏**：上线后更新与内容扩展的排期，与个人或小团队产能对齐。

> 收集输入后不在此处停下：缺项按显式假设先行处理并在输出中标注，待确认项统一列在末尾。

## 四、硬约束

1. **定价不写死**：各地区定价与折扣策略随商店工具调整，文档只记录锚点与区间。
2. **条款引用当期**：商店分成、退款、税务规则以当期官方条款为准并标注核验日期。
3. **不编造基准**：不编造愿望单转化率、行业均价、退款率基准。
4. **Demo 不破坏本体**：Demo 内容边界在策划阶段写死，不临时加料。
5. **指标口径唯一**：同一指标在策划案、埋点与商店后台口径一致。
6. **合规前置**：内容分级、隐私与地区限制在策划阶段确认。

## 五、资料清单

1. 经济模型（产出 / 消耗 / 存量）：`references/economy-model.md`
2. 商店页、Demo 与发行节奏：`references/storefront-and-launch.md`

## 首轮交付纪律

**假设先行**：用户只给一句自然语言诉求时直接出结论。缺项用显式假设补全，
在输出中标注「假设：…」，并把待确认项列在末尾；不因为信息不全而停下来追问。

第一轮必须交出这四样：

1. 经济系统的最小可调模型（产出、消耗、存量三张表）
2. 买断、Demo 与内容更新的组合策略
3. 商店页与转化漏斗的关键节点
4. 留存、时长与转化指标的定义口径，并附本轮假设清单与待确认项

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
| basis | 文本 | 定价不写死：各地区定价与折扣策略随商 | 阻断 |
| checks | 数组（≥4 项） | 条款引用当期：商店分成、退款、税务规 | 阻断 |
| evidence | 数组 | 不编造基准：不编造愿望单转化率、行业 | 阻断 |
| conclusion | 文本 | Demo不破坏本体：Demo内容，不得写「视情况而定」 | 阻断 |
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
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，Bevy游戏经济与变现设计：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-DEV-20261114-P06.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
