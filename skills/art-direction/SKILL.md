---
name: art-direction
description: "Art direction and review: review standards, style anchors and palette, asset inventory, outsourcing brief and PPT module. Use when setting the visual direction for a game or reviewing outsourced art."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill art-direction v1.0.3"
---

# Art Direction · 美术方向与评审

本技能承载「定调 + 评审 + 盘点 + 外包」四件事，产出物都是**文档**（风格提案、评审报告、资产清单、外包 Brief）。要生成图，去 2D 资产生成；要动画、特效、3D 或引擎导入规格，去对应技能。

**引擎无关**：本技能的所有标准与任何引擎无关，引擎差异只出现在 引擎导入交接 的导入设置与预算表里。

## 使用时机

| 用户请求 | 加载 |
|---|---|
| 评审单张图 / 一批资源 / 外包交付 | `references/review.md` |
| 定风格、风格不统一、要色彩板与明度阶梯 | `references/style-control.md` |
| "需要哪些资源" / "还差什么" / "排优先级" | `references/asset-inventory.md` |
| 写外包需求、估产能与报价、做交付验收 | `references/outsourcing.md` |
| **交付美术文档（默认形态）** | `references/deliverables.md` |
| **用户确认要 PPT 之后** | `references/ppt-module.md` + `scripts/build_art_ppt.py` |

## 固定工作流程

**先定调，再评审，再盘点，最后才是产出。**

- 风格锚点未确认时，评审结论只能落在"是否偏离锚点"上，不得凭空给新风格；
- 评审必须给可执行改法，不给"感觉不好看"；
- 盘点只按**玩法依赖**排优先级，不按"好不好看"排；
- 外包 Brief 必须写明验收标准，否则验收时会出现"我觉得没画完 / 我觉得画完了"。

> 收集输入后不在此处停下：缺项按显式假设先行处理并在输出中标注，待确认项统一列在末尾。

## 可执行校验器

| 文件 | 用途 |
|---|---|
| `scripts/build_art_ppt.py` | 美术文档 JSON → 带原生图表与真实色板的 `.pptx`（确认后才跑）。依赖 `python-pptx>=0.6.21`；退出码 1 参数错（含数据文件路径不存在）/ 2 读文件或写盘失败（JSON 非法、IO 错）/ 3 数据校验未通过 |
| `scripts/ppt_kit.py` | 本包内置的 PPT 排版公共底座（勿单独修改） |
| `templates/art-data.example.json` | PPT 数据契约示例（示例内容，非真实项目） |

> 资源后处理与规格校验不另附工具：命名、尺寸、格式、透明边与边缘杂色的判定阈值，见 references/asset-inventory.md 第三节（资源规格）。

## 硬约束

1. **版权红线**：不生成、不模仿受版权保护的角色与 IP；不指定模仿在世艺术家的个人风格。
2. **评审三问**：每条问题必须回答"哪里不对、为什么是问题、改成什么样"，答不全不算问题。
3. **不改已确认设计**：已确认的风格锚点、色号、比例不得擅自回退，改动限定在用户指定范围内。
4. **优先级口径固定**：P0 = 缺了玩法无法验收；P1 = 体验明显下降；P2 = 锦上添花。每个 P0 必须写"阻塞什么"。
5. **默认交付 Markdown 文档；PPT 必须经用户确认后才生成**，顺序不可颠倒，询问只做一次。
6. **外包 Brief 必须有验收标准**：尺寸、格式、透明底、命名、交付份数、修改轮次，缺一项都不算完整 Brief。

## References

- `references/review.md` —— 单图六维评审表、缩略图测试、结论分档、批量评审、常见"不舒服"根因表
- `references/style-control.md` —— 风格锚点模板、色彩板与明度阶梯、三道一致性检查、迭代收敛机制、参考图用法
- `references/asset-inventory.md` —— 十类资产、四段式命名规范、资源规格表、缺口清单、产出批次
- `references/outsourcing.md` —— 外包 Brief 模板、产能与报价估算、验收清单、修改轮次与版权条款要点
- `references/deliverables.md` —— 交付物规范：Markdown 命名与存放、对话里回什么、询问话术
- `references/ppt-module.md` —— PPT 输出模块（**确认后启用**）：页结构、图表选型、数据契约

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
| project | 文本 | 项目或产品名，用于报告标题 | 提示 |
| basis | 文本 | 本轮评审依据：风格锚点版本、色号板编号或上一轮已确认结论 | 阻断 |
| checks | 数组（≥4 项） | 逐条评审结论，每条答全「哪里不对 / 为什么是问题 / 改成什么样」 | 阻断 |
| evidence | 数组 | 每条结论对应的图名与位置（文件名、缩略图编号、直方图） | 阻断 |
| conclusion | 文本 | 分档结论：通过 / 小改 / 重做，写明假设前提，不得写「视情况而定」 | 阻断 |
| assumptions | 数组 | 本轮用到的显式假设 | 提示 |
| deliverables | 数组 | 本轮交付物（评审报告、待改项清单、外包 Brief 等） | 提示 |

可直接复制的模板：

```json
{
  "project": "某二次元塔防手游 · 首轮美术评审",
  "basis": "填本轮评审依据（风格锚点版本 / 色号板编号）",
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
  "conclusion": "填分档结论（通过 / 小改 / 重做），写明假设前提",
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

**场景**：一款二次元塔防手游的首批 15 张资源交上来了，风格锚点只在群里口头说过一次，需要先出一版可复核的评审结论，并把待改项按优先级排给外包。

| 步骤 | 命令 | 实测结果 |
|---|---|---|
| 校验器自检 | `python scripts/verify_delivery.py --selftest` | 退出码 0，自检 9 项，失败 0 项 |
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，美术方向与评审：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-DEV-20261114-P04.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
