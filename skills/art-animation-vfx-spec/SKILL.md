---
name: art-animation-vfx-spec
description: "Animation and VFX spec: frame counts and timing, loops and frame events, sprite sheets and skeletal rigs, blend modes, particle budgets and a validation script. Use when specifying or reviewing 2D or 3D game animation."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill art-animation-vfx v1.0.1"
---

# Animation and VFX Spec · 动画与特效规格

本技能管"动起来的部分"：**帧动画、骨骼动画、特效贴图与粒子**。产出物是规格表 + 序列帧资产 + 可校验的报告；出图的通用链路与后处理在 2D 资产生成 技能。

**引擎无关**：帧率、帧数、循环点、粒子峰值这些规格与引擎无关；导入与播放器设置按 引擎导入交接 的对照表执行。

## 使用时机

| 用户请求 | 加载 |
|---|---|
| "动作要几帧" / "帧率怎么定" / "循环怎么接" | `references/animation-spec.md` |
| "骨骼怎么拆" / "Spine 怎么导" / "换装怎么做" | `references/animation-spec.md` |
| "打击感怎么做" / "特效预算多少" / "粒子怎么控" | `references/vfx-spec.md` |
| "序列帧对不上" / "少了一帧" / "精灵表怎么排" | `scripts/frame_check.py` |

## 固定工作流程

1. **定档**：先定帧率与帧数（从档位表里取，不凭感觉）。
2. **排节奏**：按预备 / 出手 / 收招三段分配帧数，画关键姿势剪影。
3. **标接口**：`hit_frame` / `cancel_from` / `invincible` 区间 / 挂点，一帧不落地写上。
4. **出资产**：序列帧按 `anim_` 命名连续编号；骨骼项目按部件拆分并导出图集。
5. **校验**：`scripts/frame_check.py` 查缺帧、重号、尺寸混用。
6. **交付**：写进《美术规格与预算》文档的动画与特效两章。

> 收集输入后不在此处停下：缺项按显式假设先行处理并在输出中标注，待确认项统一列在末尾。

## 可执行校验器

```bash
python scripts/frame_check.py <dir> --fps 12 [--json frames.json]
```

只依赖标准库，读 PNG / JPEG 头取尺寸，按「**目录 + 前缀 + 版本**」分组检查：帧号连续性与重号、同组尺寸一致性、2 的幂提示、时长与精灵表估算、类别前缀合法性。分组带目录，所以不同子目录下的同名序列帧互不干扰；同组出现多个版本号会提示新旧混用。`--fps` 必须是大于 0 的有限数值（`nan` / `inf` 会被拒绝并退 1，不会静默跳过时长计算）。

退出码：`0` 通过 / `1` 参数错 / `2` 文件或目录问题（含空目录）/ `3` 校验发现不合规。

## 硬约束

1. **帧率与帧数取档位**：8 / 12 / 15 / 24 / 30 / 60，不取 13、17 这类值。
2. **不给帧事件就不算交付**：攻击类动画必须标 `hit_frame` 与 `cancel_from`。
3. **同组同尺寸**：改尺寸就整组重出，不允许单帧改画布。
4. **循环动作不做根位移**，位移由代码推进。
5. **特效必须写数字**：粒子峰值、贴图张数、生命周期上限，缺一项不算规格。
6. **特效不遮挡判定信息**：命中反馈优先，但不得盖住受击框与关键 UI。
7. **加法与透明混合不混用**：同一特效只用一种叠加方式。
8. **全屏闪光 < 3 次/秒**：光敏安全底线，不接受"就闪一下"。

## References

- `references/animation-spec.md` —— 帧率与帧数档位、三段节奏、循环接缝、帧事件与状态机接口、序列帧命名与精灵表、骨骼拆分与导出、评审维度
- `references/vfx-spec.md` —— 特效分类与交付形态、贴图规格、时长与打击感、亮度与遮挡、粒子预算、接口对齐、评审与事故预防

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
| basis | 文本 | 帧率与帧数取档位：8/12/ | 阻断 |
| checks | 数组（≥4 项） | 不给帧事件就不算交付：攻击类动画必须 | 阻断 |
| evidence | 数组 | 同组同尺寸：改尺寸就整组重出，不允许 | 阻断 |
| conclusion | 文本 | 循环动作不做根位移，位移由代码推进，不得写「视情况而定」 | 阻断 |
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
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，动画与特效规格：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-DEV-20261114-P03.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
