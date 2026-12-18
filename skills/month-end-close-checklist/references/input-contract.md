# 输入数据契约

本技能接受一个 JSON 文件，字段如下。字段缺失时按假设补全并标注，不阻塞。

## 字段表

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `checklist_done` | 数字 | 是 | 已完成清单项数 |
| `checklist_total` | 数字 | 是 | 清单总项数 |
| `debit_total` | 数字 | 是 | 借方合计 |
| `credit_total` | 数字 | 是 | 贷方合计 |
| `unresolved_items` | 数组 | 是 | 未决差异事项 |

## 校验规则

| 编号 | 规则 | 判定 |
|---|---|---|
| R1 | 借贷合计必须相等 | 见 `scripts/close_check.py` |
| R2 | 清单完成率不低于八成 | 见 `scripts/close_check.py` |
| R3 | 金额不得为负 | 见 `scripts/close_check.py` |

## 最小可跑示例

```json
{
  "checklist_done": 14,
  "checklist_total": 16,
  "debit_total": 1286400.0,
  "credit_total": 1286400.0,
  "unresolved_items": [
    "往来单位未回函 1 家"
  ]
}
```

> 示例数据仅用于演示口径，不得当作用户真实结论。