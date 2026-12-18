---
name: art-3d-production-spec
description: "3D asset production spec: poly budgets and topology, UV and texel density, units and axes, LOD and collision, PBR channels and baking. Use when specifying or reviewing 3D game assets."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill art-3d-production v1.0.2"
---

# 3D Asset Production Spec · 3D资产规格

本技能管 3D 侧的**规格与验收**：模型能不能进引擎、贴图对不对、预算够不够。产出物是规格表与评审结论；不涉及绑定与动画制作细节（动画接口按动画规格处理），引擎导入设置按导入交接口径执行。

**引擎无关**：面数、UV、贴图密度、PBR 通道这些规格与引擎无关；差异只在导入器的单位、朝向与压缩设置上。

## 使用时机

| 用户请求 | 加载 |
|---|---|
| "面数给多少" / "拓扑怎么走" / "UV 怎么展" | `references/model-spec.md` |
| "单位 / 朝向 / 原点怎么定" / "LOD 做几级" / "碰撞体怎么给" | `references/model-spec.md` |
| "PBR 贴图怎么出" / "通道怎么打包" / "法线反了" | `references/texture-pbr.md` |
| "贴图分辨率给多大" / "材质参数怎么取" / "烘焙怎么交" | `references/texture-pbr.md` |

## 固定工作流程

1. **先算预算**：按目标平台与同屏数量定总面数与总显存（用导入交接口径的预算工具），再分配到单件资产。
2. **定规格**：面数、LOD、UV 利用率、贴图分辨率与密度、单位与轴向。
3. **出资产**：白模定比例 → 拓扑与 UV → 烘焙 → 材质 → 导出。
4. **评审核对**：按本技能两张表的评审维度逐项打勾，不通过不进引擎。
5. **交接**：交付清单 + 导入设置按导入交接口径执行。

> 收集输入后不在此处停下：缺项按显式假设先行处理并在输出中标注，待确认项统一列在末尾。

## 硬约束

1. **预算先行**：先给面数与显存数字，再定单件规格；不允许"先做再看跑不跑得动"。
2. **单位与轴向必须写进规格**：单位（1 单位 = 1 米）、上方向（Y-up / Z-up）、前向轴、原点位置、是否应用变换，五项缺一不可。
3. **禁止拿渲染网格当碰撞体**：碰撞与遮挡体单独交付。
4. **色彩空间不能错**：基础色与自发光为 sRGB，其余为线性；交付表逐张标注。
5. **贴图密度全项目统一**：同档 texel density，避免同一场景清晰度割裂。
6. **法线格式写死一种**：OpenGL 或 DirectX，与目标引擎一致。
7. **高模不导出**：高模只用于烘焙，交付只交低模与烘焙贴图。
8. **不承诺"生成即可商用"**：AI 生成的贴图与概念图需人工精修与合规确认。

## References

- `references/model-spec.md` —— 面数预算档位、拓扑与法线、UV 规则、单位朝向原点、LOD 与碰撞代理、命名、评审与事故预防
- `references/texture-pbr.md` —— PBR 通道与色彩空间、通道打包、分辨率与贴图密度、法线格式、材质参数区间、烘焙导出、评审与事故预防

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
| basis | 文本 | 预算先行：先给面数与显存数字，再定单 | 阻断 |
| checks | 数组（≥4 项） | 单位与轴向必须写进规格：单位（1单 | 阻断 |
| evidence | 数组 | 禁止拿渲染网格当碰撞体：碰撞与遮挡体 | 阻断 |
| conclusion | 文本 | 色彩空间不能错：基础色与自发光为s，不得写「视情况而定」 | 阻断 |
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
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，3D资产规格：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-DEV-20261114-P02.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
