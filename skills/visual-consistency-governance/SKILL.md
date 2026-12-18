---
name: visual-consistency-governance
description: "Turns visual consistency into decidable rules: six weighted check dimensions, asset lock timing, rework thresholds, recheck rules and final sign-off. Use when governing visual consistency across a series or team."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill consistency-governance v1.0.2"
---

# Visual Consistency Governance · 一致性治理与终审

## 本技能提供什么

一套可以直接写进生产流程的一致性规则，而不是「注意保持一致」这类空话。它回答三个问题：拿什么比、比到什么程度算过、没过怎么办。

规则细节见 `references/consistency-spec.md`，门槛与返工单见 `references/rework-threshold.md`。

## 使用时机路由

| 用户会怎么问 | 加载哪份资料 |
|---|---|
| 一致性到底查哪几项、每项看什么 | `references/consistency-spec.md` |
| 这一镜能不能过、差多少算不合格 | `references/rework-threshold.md` |
| 返工单怎么写、复检怎么判 | `references/rework-threshold.md` |
| 几个人结论打架、以谁为准 | 本文件的工作流第三节 |

## 工作流

### 第 1 步：确认项目基线

1. 问清成片形态：真人拍摄、纯AI生成、还是混合。
2. 问清交付标准：竖屏短剧、横屏、还是平台定制规格。
3. 问清可用资产：有没有角色设定卡、场景参考图、既有成片片段。
4. 三项缺任何一项，先由对应成员补齐，不进入判定。

### 第 2 步：落规范

1. 按六个维度逐项写判定依据，每项必须可量化（色值、数量、位置、朝向）。
2. 标注每个维度的责任成员，避免出现「都管等于没人管」。
3. 写明资产锁定时点：开拍前锁角色、进场前锁场景、生成前锁分镜。
4. 产出《一致性规范手册》，一页纸为限，超出说明颗粒度太细。

### 第 3 步：裁决与放行

1. 成员结论冲突时，以「可复现的参照物」为准，不以资历或声音大小为准。
2. 无法判定时，判为不通过，并写明缺哪份参照物。
3. 放行结论必须写清三件事：过了几项、跳过了几项、跳过项的风险是什么。
4. 连续两次判不准的同一问题，停止判定，改判为资产缺失，退回资产层重做。

## 硬约束

1. 判定依据必须可量化，禁止使用「差不多」「感觉不对」这类表述。
2. 没有参照物的维度不得判为通过，只能判为待补。
3. 放行结论必须包含跳过项清单，不得只写通过。
4. 同一问题连续两次裁决不一致，必须升级为资产问题处理。
5. 规范手册超过两页视为颗粒度失控，须拆分为主规范与分维度附表。

## 输出物

| 输出物 | 用途 | 最小字段 |
|---|---|---|
| 一致性规范手册 | 全流程执行依据 | 六维度、权重、责任角色、锁定时点 |
| 放行结论 | 单镜检查结论 | 镜号、通过项、跳过项、风险说明 |
| 争议裁决记录 | 复盘与追责 | 争议点、参照物、结论、依据 |

## 自检清单

- 六个维度都写了可量化判定依据
- 每个维度都有唯一责任成员
- 资产锁定时点写成了具体动作，不是原则
- 放行结论包含跳过项与风险说明
- 争议裁决记录了参照物与依据

## 资料清单

- `references/consistency-spec.md`：六个维度的定义、判定依据与交付接口。
- `references/rework-threshold.md`：差异分级、评分权重、返工门槛与复检规则。

> 本文件由银橙AI构建 · 仅授权在 WorkBuddy 平台内经授权账户使用 · 禁止拆包改名再发布

## 首轮交付纪律

**假设先行**：用户只给一句自然语言诉求时直接出结论。缺项用显式假设补全，
在输出中标注「假设：…」，并把待确认项列在末尾；不因为信息不全而停下来追问。

第一轮必须交出这四样：

1. 一致性规范手册：六维度、权重、责任成员与资产锁定时点，一页纸为限
2. 逐镜放行结论：通过项、跳过项与跳过项的风险说明
3. 返工单：缺陷编码、参照物、等级与处置，缺项视为无效单
4. 风险与待确认项，附本轮假设清单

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
| basis | 文本 | 本轮判定所依的规范版本与出处 | 阻断 |
| checks | 数组（≥4 项） | 逐维度核对结果，六维度至少覆盖四项 | 阻断 |
| evidence | 数组 | 每项核对所附的参照物与截图出处 | 阻断 |
| conclusion | 文本 | 本镜终审结论：通过、有条件通过或不通过 | 阻断 |
| assumptions | 数组 | 本轮用到的显式假设 | 提示 |
| deliverables | 数组 | 本轮交付物 | 提示 |

可直接复制的模板：

```json
{
  "project": "竖屏短剧《夜行》第 3 集",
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

**场景**：竖屏短剧《夜行》第 3 集，手头只有角色设定卡与分镜清单，需要先出一版可复核的放行结论。

| 步骤 | 命令 | 实测结果 |
|---|---|---|
| 校验器自检 | `python scripts/verify_delivery.py --selftest` | 退出码 0，自检 9 项，失败 0 项 |
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，一致性治理与终审：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-FILM-20261114-P04.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
