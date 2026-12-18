# 事件库与命名规范

> 事件名是报表的地基，改一次名字等于重做一次历史数据。改编自 coreyhaines31/marketingskills（MIT License, Copyright (c) 2025 Corey Haines）。

## 要看什么

先看阶段，再看事件，最后看属性。一个阶段下的事件不超过十个，属性不超过五个。

## 怎么做

### 命名规范

| 规则 | 说明 | 正确 | 错误 |
|---|---|---|---|
| 对象加动作 | 谁做了什么 | signup_complete | complete |
| 小写加下划线 | 统一风格 | game_start | GameStart |
| 过去式表示已完成 | 完成态才计数 | order_paid | order_pay |
| 不用缩写 | 三个月后还看得懂 | subscription_cancel | sub_cxl |
| 版本不写进名字 | 版本放属性 | paywall_view | paywall_view_v2 |

### 四阶段核心事件

| 阶段 | 事件 | 触发时机 | 关键属性 |
|---|---|---|---|
| 获客 | page_view | 页面曝光 | source、medium、campaign |
| 获客 | cta_click | 主按钮点击 | position、label |
| 激活 | signup_start | 打开注册表单 | method |
| 激活 | signup_complete | 注册成功 | method |
| 激活 | first_value | 首次完成关键动作 | action_name、duration |
| 留存 | session_start | 会话开始 | days_since_signup |
| 留存 | feature_use | 使用某功能 | feature、count |
| 留存 | churn_risk | 连续未活跃达阈值 | inactive_days |
| 营收 | paywall_view | 付费墙曝光 | plan_shown |
| 营收 | order_paid | 支付成功 | plan、amount、currency |
| 营收 | subscription_cancel | 取消订阅 | reason |

### 属性规范

| 属性 | 类型 | 说明 |
|---|---|---|
| source / medium / campaign | 字符串 | 与投放参数一致 |
| plan | 字符串 | 档位标识，不用价格代替 |
| amount | 数值 | 单位统一，币种单列 |
| days_since_signup | 数值 | 用于留存分层 |
| is_first | 布尔 | 是否首次触发 |

### 禁忌

1. 一个动作发两个事件（点击与完成各算一次却名字相同）。
2. 把用户信息写进事件名或属性（手机号、姓名）。
3. 用事件记录页面滚动的每一像素，噪音淹没信号。
4. 同一含义出现中英两套事件名。
5. 事件属性里塞自由文本，无法聚合。

## 硬约束

1. 事件名必须符合对象加动作与过去式两条。
2. 每阶段事件数控制在十个以内。
3. 属性不超过五个，且每个属性有明确取值集合。
4. 不得在事件名或属性中记录个人信息。
5. 命名变更必须保留新旧映射表，历史数据才可对齐。

## 自检清单

- 事件名全部符合对象加动作
- 全部小写加下划线，无缩写
- 完成态事件用过去式
- 每阶段事件不超过十个
- 属性不超过五个且有取值集合
- 无个人信息进事件
- 无同义重复事件
- 命名变更已留映射表
