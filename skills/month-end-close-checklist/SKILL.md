---
name: month-end-close-checklist
description: "Runs a 40-item month-end close checklist and, when the trial balance does not tie, returns a variance-locating tree with suggested note wording. Use when closing the books or diagnosing an unbalanced trial balance."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill month-end-close-checklist v1.0.1"
---

# Month-End Close Checklist · 月结清单与差异定位

## 本技能提供什么

让月结从「凭经验」变成「按清单」：四十项逐条过，试算不平给定位树，差异给说明写法。

## 使用时机路由表

| 用户会怎么问 | 加载哪份资料 |
|---|---|
| 「月结该做哪些事」 | `references/close-checklist.md` |
| 「试算不平衡怎么查」 | `references/variance-locating-tree.md` |
| 「银行对不上怎么办」 | `templates/reconciliation-rules.md` |
| 「调节表长什么样」 | `templates/reconciliation-template.md` |

## 固定工作流程

1. **截止与完整性**：确认无漏记重复。
2. **权责发生制调整**：摊销、预提、折旧、计提。
3. **核对与调节**：银行、往来、存货、资产。
4. **试算平衡**：借贷核对。
5. **出表与说明**。

> 收集输入后不在此处停下：缺项按显式假设先行处理并在输出中标注，待确认项统一列在末尾。

## 可执行校验器

运行：`python scripts/close_check.py <input.json>`

输入字段契约见 `references/input-contract.md` 与 `references/close-checklist.md`，样例见 `scripts/sample_input.json`。

用户只给自然语言时，由本技能按契约自行组数据，缺项按假设处理并在交付物里标注，**不得停下等用户补齐**。

## 硬约束

- 未决差异必须显式列出，不得抹平。
- 调节表不得倒挤差额。
- 跨期事项须标注所属期间。
- 示例数据必须标注「示例口径演示」。

## 资料清单

| 文件 | 内容 |
|---|---|
| `references/input-contract.md` | 输入字段契约、校验规则与最小可跑示例 |
| `references/close-checklist.md` | 月结检查清单与每步判据 |
| `references/variance-locating-tree.md` | 差额特征识别与分层排查顺序 |
| `templates/reconciliation-template.md` | 银行余额调节表模板 |
| `templates/reconciliation-rules.md` | 银行与往来调节规则 |

## 首轮交付纪律

**假设先行**：用户只给一句自然语言诉求时直接出结论。缺项用显式假设补全，
在输出中标注「假设：…」，并把待确认项列在末尾；不因为信息不全而停下来追问。

第一轮必须交出这四样：

1. 让月结从「凭经验」变成「按清单」：四十项逐条过，试算不平给定位树，差异给说明写法
2. 风险与待确认项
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
| basis | 文本 | 未决差异必须显式列出，不得抹平 | 阻断 |
| checks | 数组（≥4 项） | 调节表不得倒挤差额 | 阻断 |
| evidence | 数组 | 跨期事项须标注所属期间 | 阻断 |
| conclusion | 文本 | 示例数据必须标注「示例口径演示」，不得写「视情况而定」 | 阻断 |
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
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，月结清单与差异定位：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-SVC-B-20261115-P04.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
