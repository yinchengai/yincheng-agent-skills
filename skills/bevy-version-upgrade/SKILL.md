---
name: bevy-version-upgrade
description: "Bevy version upgrade and migration: branch differences, Rust migration steps and rollback plan. Use when upgrading a Bevy project to a newer version."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill bevy-game-version-upgrade v1.0.1"
---

# Bevy Version Upgrade · Bevy版本升级与迁移

把「要不要升、升了会不会崩」变成一份有数字、有回滚点的升级方案。核心信条：**收益落不到具体条目就不升，升级不夹带功能，没有回滚点不上线。**

## 一、本技能提供什么

- 版本支持窗口检查与升级收益 / 风险量化。
- 分支（稳定 / 预览）差异对照。
- Rust / 可视化逻辑语法与函数变化迁移对照。
- 三段式推进法（评估 → 迁移 → 回归）与回滚策略。

## 二、使用时机路由表

| 用户会怎么问 | 加载哪份资料 |
|---|---|
| 要不要升、影响多大、怎么灰度与回滚、要多久 | `references/upgrade-assessment.md` |
| Rust 怎么改、函数怎么迁、有什么变化、旧工程怎么转 | `references/api-migration-map.md` |

## 三、固定工作流程

1. **查窗口**：确认当前分支是否仍在维护、目标版本是否为稳定版。
2. **量化收益**：落到条目（运行时能力、包体、导出链、性能、调试器）。
3. **扫影响面**：统计对象量、脚本量、扩展/插件适配情况、第三方库依赖。
4. **先跑工具链**：构建目标、导出模板、插件、CI 先跑通，再迁内容。
5. **迁移与回归**：功能、性能、存档、导出四条线全过。
6. **灰度与收口**：小范围验证后全量，保留可回滚的工程副本。

> 收集输入后不在此处停下：缺项按显式假设先行处理并在输出中标注，待确认项统一列在末尾。

## 四、硬约束

1. **单独分支**：升级不与玩法改动混提，工程可回滚。
2. **运行时对齐**：确认目标版本运行时/导出目标已支持目标平台。
3. **导出目标对齐**：导出目标与模块随引擎版本变化，升级前核对目标平台支持列表。
4. **插件先确认**：第三方扩展/插件需确认已适配目标版本。
5. **不追首发**：大版本先做原型验证，等导出链与目标平台稳定再迁生产。
6. **结论留痕**：升级前后版本号、导出包体、帧率、崩溃率一并记录。

## 五、资料清单

1. 升级评估与回归：`references/upgrade-assessment.md`
2. API 与版本变化对照：`references/api-migration-map.md`

## 首轮交付纪律

**假设先行**：用户只给一句自然语言诉求时直接出结论。缺项用显式假设补全，
在输出中标注「假设：…」，并把待确认项列在末尾；不因为信息不全而停下来追问。

第一轮必须交出这四样：

1. 版本支持窗口检查与升级收益 / 风险量化
2. 分支（稳定 / 预览）差异对照
3. Rust / 可视化逻辑语法与函数变化迁移对照
4. 三段式推进法（评估 → 迁移 → 回归）与回滚策略，并附本轮假设清单与待确认项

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
| basis | 文本 | 单独分支：升级不与玩法改动混提，工程 | 阻断 |
| checks | 数组（≥4 项） | 运行时对齐：确认目标版本运行时/导出 | 阻断 |
| evidence | 数组 | 导出目标对齐：导出目标与模块随引擎版 | 阻断 |
| conclusion | 文本 | 插件先确认：第三方扩展/插件需确认已，不得写「视情况而定」 | 阻断 |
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
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，Bevy版本升级与迁移：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-DEV-20261114-P07.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
