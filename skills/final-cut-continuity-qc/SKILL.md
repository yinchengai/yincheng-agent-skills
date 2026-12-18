---
name: final-cut-continuity-qc
description: "Final-cut continuity QC: six-point scoring per shot, defect codes, rework tickets and independent recheck. Use when delivering a finished cut or reviewing shot continuity."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill final-cut-qc v1.0.1"
---

# Final Cut Continuity QC · 成片一致性质检

## 本技能提供什么

质检的价值不在「看了一遍」，而在「留下一份别人能复核的记录」。报告必须能被另一个人拿着逐条复现，否则只是主观意见。

检查表见 `references/qc-checklist.md`，缺陷编码见 `references/defect-taxonomy.md`。

## 使用时机路由

| 用户会怎么问 | 加载哪份资料 |
|---|---|
| 逐镜检查怎么查、查几项 | `references/qc-checklist.md` |
| 质检报告要写成什么样 | `references/qc-checklist.md` |
| 缺陷怎么分类、怎么编码 | `references/defect-taxonomy.md` |
| 返工单与复检怎么走 | `references/defect-taxonomy.md` |

## 工作流

### 第 1 步：准备基线

1. 收集四份基线：角色资产包、场景资产包、每镜锁定清单、风格锁定包。
2. 缺任何一份，先补基线再质检，否则没有判定依据。
3. 确认抽检比例：全片逐镜检查，还是按场抽检。

### 第 2 步：逐镜检查

1. 按面部、造型、服装、场景、道具与光位、色调六项依次看。
2. 每项打分，写一句依据，依据必须能被别人验证。
3. 发现缺陷立即编码，不在记忆里攒着。

### 第 3 步：开单与分流

1. A 类直接开返工单，B 类按镜头权重决定，C 类记录。
2. 返工单写清参照物与处置方式。
3. 初检人与复检人不得为同一人。

### 第 4 步：复检与统计

1. 返工后重新走完整六项，不做差异项抽检。
2. 统计一次通过率、平均返工次数、A 类占比三项。
3. 输出质检报告，附缺陷分布与改进建议。

## 硬约束

1. 没有基线不得质检，缺基线时只能出「无法判定」结论。
2. 每条缺陷必须有编码与参照物，缺一视为无效记录。
3. 初检与复检人员必须分离。
4. 复检必须重走六项，不允许只查返工项。
5. 报告中的通过率必须写明分子分母与统计范围。

## 输出物

| 输出物 | 用途 | 最小字段 |
|---|---|---|
| 质检报告 | 放行依据 | 镜号、六项得分、结论、依据 |
| 返工单 | 执行凭证 | 单号、缺陷编码、参照物、处置、复检人 |
| 通过率统计 | 资产质量判断 | 分子、分母、范围、时间 |

## 自检清单

- 四份基线齐备
- 每条缺陷有编码与参照物
- 初检与复检人员分离
- 复检重走六项
- 通过率写明了统计范围

## 资料清单

- `references/qc-checklist.md`：六项检查的执行方法、抽检比例与报告格式。
- `references/defect-taxonomy.md`：缺陷编码体系、严重度与返工复检流程。

> 本文件由银橙AI构建 · 仅授权在 WorkBuddy 平台内经授权账户使用 · 禁止拆包改名再发布

## 首轮交付纪律

**假设先行**：用户只给一句自然语言诉求时直接出结论。缺项用显式假设补全，
在输出中标注「假设：…」，并把待确认项列在末尾；不因为信息不全而停下来追问。

第一轮必须交出这四样：

1. 质检的价值不在「看了一遍」，而在「留下一份别人能复核的记录」。报告必须能被另一个人拿着逐条复现，否则只是主观意见
2. 检查表见 `references/qc-checklist.md`，缺陷编码见 `references/defect-taxonomy.md`
3. 风险与待确认项
4. 风险与待确认项，并附本轮假设清单与待确认项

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
| basis | 文本 | 没有基线不得质检，缺基线时只能出「无 | 阻断 |
| checks | 数组（≥4 项） | 每条缺陷必须有编码与参照物，缺一视为 | 阻断 |
| evidence | 数组 | 初检与复检人员必须分离 | 阻断 |
| conclusion | 文本 | 复检必须重走六项，不允许只查返工项，不得写「视情况而定」 | 阻断 |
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
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，成片一致性质检：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-FILM-20261114-P06.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
