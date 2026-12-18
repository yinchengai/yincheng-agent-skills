# 输入数据契约

本技能接受一个 JSON 文件，字段如下。字段缺失时按假设补全并标注，不阻塞。

## 字段表

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `assets` | 数字 | 是 | 资产总计 |
| `liabilities` | 数字 | 是 | 负债合计 |
| `equity` | 数字 | 是 | 所有者权益合计 |
| `net_profit` | 数字 | 是 | 净利润 |
| `closing_cash` | 数字 | 是 | 资产负债表期末货币资金 |
| `cf_closing_cash` | 数字 | 是 | 现金流量表期末现金及现金等价物 |

## 校验规则

| 编号 | 规则 | 判定 |
|---|---|---|
| R1 | 资产等于负债加所有者权益 | 见 `scripts/tie_out_check.py` |
| R2 | 资产负债表期末现金与现金流量表期末现金一致 | 见 `scripts/tie_out_check.py` |
| R3 | 各报表项目金额不得为负（除允许为负的项目） | 见 `scripts/tie_out_check.py` |

## 最小可跑示例

```json
{
  "assets": 1286400.0,
  "liabilities": 520000.0,
  "equity": 766400.0,
  "net_profit": 128400.0,
  "closing_cash": 236800.0,
  "cf_closing_cash": 236800.0
}
```

> 示例数据仅用于演示口径，不得当作用户真实结论。