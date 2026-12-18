---
name: art-engine-handoff
description: "Cross-engine art handoff: import settings per engine, units and axes, texture budgets, compression and acceptance checklist. Use when delivering art assets across Unity, Godot or Unreal."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill art-engine-handoff v1.0.1"
---

# Cross-Engine Art Handoff · 跨引擎交付与预算

本技能管"资产进引擎"这一步：**导入设置怎么设、预算够不够、压缩怎么选**。产出物是导入设置表 + 预算报告。

**本技能是唯一按引擎差异化落地的地方**；其他技能（风格、评审、2D、动画、3D）的规格一律与引擎无关，替换引擎时只需要改本技能的设置表。

## 使用时机

| 用户请求 | 加载 |
|---|---|
| "进 Unity / UE / Godot / Cocos 怎么设" | `references/engine-import.md` |
| "压缩格式选哪个、图集怎么分" | `references/engine-import.md` |
| "法线是不是反了" / "单位不对" / "朝向不对" | `references/engine-import.md` |
| "显存够不够" / "draw call 预算多少" / "包体会多大" | `references/performance-budget.md` |
| "帮我算一下这批贴图占多少内存" | `scripts/asset_budget.py` |

## 固定工作流程

1. **确认四项**：目标引擎与版本、机型档位、同屏对象数、平台（含小游戏平台）。
2. **先算预算**：六项预算给数值，留 ≥ 20% 余量。
3. **倒推规格**：按预算反推单件分辨率、面数与粒子数，不是先做再算。
4. **写导入设置表**：按 `engine-import.md` 的对照逐项填，包含 sRGB、mipmap、过滤、压缩、九宫格与图集。
5. **试算与验收**：`scripts/asset_budget.py` 算纹理内存 → 真机跑最重场景 → 对比预算表。
6. **交付**：写进《美术规格与预算》文档的导入与预算两章。

> 收集输入后不在此处停下：缺项按显式假设先行处理并在输出中标注，待确认项统一列在末尾。

## 可执行校验器

```bash
python scripts/asset_budget.py <manifest.json> [--target-mb 250] [--json report.json]
```

零依赖（仅标准库）。按压缩格式每像素字节数计算占用，mipmap 乘 4/3，图集按列 × (帧宽 + 2 × 间距) 推算尺寸；输出每项占比、按格式聚合、合计与余量、超支处置建议。

两条输入口径：`padding` 必须是整数像素（`2.5` 这类小数直接拒绝并退 3，不做静默取整，否则算出的字节数偏小、预算虚低）；尺寸超过 2048 或单贴图非 2 的幂会给提示，但**不改预算合计、不改退出码**，避免把"尺寸建议"混成"预算失败"。

退出码：`0` 在预算内 / `1` 参数错 / `2` 清单不可用 / `3` 超预算或数据不合法。

## 硬约束

1. **预算先行**：先有六项预算数字，再定单件规格。
2. **不许用模拟器数据当验收结论**：必须真机，且注明机型与实测日期。
3. **留 ≥ 20% 余量**：不留余量，后期加内容就要回炉全套规格。
4. **mipmap 按用途定**：UI / 精灵 / 特效贴图关闭，3D 场景与模型贴图开启。
5. **法线格式写死一种**：OpenGL 或 DirectX，与引擎一致；绿通道翻转在导入设置里解决。
6. **单位缩放与轴向转换在导入设置里做**，不手动改模型。
7. **压缩格式按平台选**：选错等于没压缩；无法压缩时才用 RGBA32 兜底。
8. **引擎设置以对应版本官方文档为准**：本技能的对照表给方向与判据，具体菜单路径不硬编码。

## References

- `references/engine-import.md` —— 与引擎无关的三件事、2D 贴图与精灵对照、3D 模型与材质对照、UI 与动画导入、小游戏额外约束、导入前检查表
- `references/performance-budget.md` —— 六项预算分层与档位参考值、从预算倒推规格的算法、压缩格式选型、Draw Call 控制、真机验收、超支原因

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
| basis | 文本 | 预算先行：先有六项预算数字，再定单件 | 阻断 |
| checks | 数组（≥4 项） | 不许用模拟器数据当验收结论：必须真机 | 阻断 |
| evidence | 数组 | 留≥20%余量：不留余量，后期 | 阻断 |
| conclusion | 文本 | mipmap按用途定：UI/精，不得写「视情况而定」 | 阻断 |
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
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，跨引擎交付与预算：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-DEV-20261114-P05.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
