# 设计 token 生成报告

| 项 | 值 |
|---|---|
| 输入主色 | #1F6FEB |
| 输入 HSL | H 216.5 / S 83.6% / L 52.2% |
| 风格预设 | tech（科技理性） |
| 主题 | light、dark |
| 对比度阈值 | 正文 4.5:1，大字 3.0:1，界面 3.0:1 |

## 色阶

| 级位 | 色值 | 典型用途 |
|---|---|---|
| 50 | #f5f7fa | 浅底、选中行 |
| 100 | #dee6f3 | 卡片浅底 |
| 200 | #c1d2ed | 分割线 |
| 300 | #96b7e9 | 禁用边框 |
| 400 | #5f95e8 | 次要按钮悬停 |
| 500 | #1f6feb | 品牌主色 |
| 600 | #105acc | 主按钮底、链接 |
| 700 | #0b47a3 | 深色标题 |
| 800 | #073479 | 页脚底 |
| 900 | #04214e | 深色主题背景 |

## 对比度校验 · 亮色

| 组合 | 前景 | 背景 | 实测 | 阈值 | 自动校正 |
|---|---|---|---|---|---|
| 正文 text-primary on bg-page | #35373b | #ffffff | 11.93:1 | 4.5:1 | 否 |
| 次要文字 text-secondary on bg-page | #51565c | #ffffff | 7.41:1 | 4.5:1 | 否 |
| 弱化文字 text-muted on bg-page | #696f77 | #ffffff | 5.07:1 | 4.5:1 | 否 |
| 正文 text-primary on bg-subtle | #35373b | #ffffff | 11.93:1 | 4.5:1 | 否 |
| 链接 link on bg-page | #105acc | #ffffff | 6.26:1 | 4.5:1 | 否 |
| 大字标题 text-primary on bg-page | #35373b | #ffffff | 11.93:1 | 3.0:1 | 否 |
| 按钮文字 on 按钮底 | #ffffff | #105acc | 6.26:1 | 4.5:1 | 否 |
| success.text on success.bg | #206f41 | #ebf4ef | 5.49:1 | 4.5:1 | 否 |
| warning.text on warning.bg | #7b510a | #f7f2e9 | 6.23:1 | 4.5:1 | 否 |
| danger.text on danger.bg | #821c17 | #f6eaea | 8.40:1 | 4.5:1 | 否 |
| info.text on info.bg | #184572 | #eaf0f5 | 8.57:1 | 4.5:1 | 否 |
| success.text on success.bg | #206f41 | #ebf4ef | 5.49:1 | 4.5:1 | 否 |
| warning.text on warning.bg | #7b510a | #f7f2e9 | 6.23:1 | 4.5:1 | 否 |
| danger.text on danger.bg | #821c17 | #f6eaea | 8.40:1 | 4.5:1 | 否 |
| info.text on info.bg | #184572 | #eaf0f5 | 8.57:1 | 4.5:1 | 否 |

## 对比度校验 · 暗色

| 组合 | 前景 | 背景 | 实测 | 阈值 | 自动校正 |
|---|---|---|---|---|---|
| 正文 text-primary on bg-page | #eff0f1 | #1d1e20 | 14.62:1 | 4.5:1 | 否 |
| 次要文字 text-secondary on bg-page | #d4d6d9 | #1d1e20 | 11.46:1 | 4.5:1 | 否 |
| 弱化文字 text-muted on bg-page | #b9bcc1 | #1d1e20 | 8.76:1 | 4.5:1 | 否 |
| 正文 text-primary on bg-subtle | #eff0f1 | #1d1e20 | 14.62:1 | 4.5:1 | 否 |
| 链接 link on bg-page | #5f95e8 | #1d1e20 | 5.52:1 | 4.5:1 | 否 |
| 大字标题 text-primary on bg-page | #eff0f1 | #1d1e20 | 14.62:1 | 3.0:1 | 否 |
| 按钮文字 on 按钮底 | #ffffff | #105acc | 6.26:1 | 4.5:1 | 否 |
| success.text on success.bg | #c3dfcf | #21362a | 9.09:1 | 4.5:1 | 否 |
| warning.text on warning.bg | #e7d7bc | #3c301b | 9.10:1 | 4.5:1 | 否 |
| danger.text on danger.bg | #e3c1bf | #391f1e | 9.11:1 | 4.5:1 | 否 |
| info.text on info.bg | #c1d1e2 | #1f2b38 | 9.23:1 | 4.5:1 | 否 |
| success.text on success.bg (dark) | #c3dfcf | #21362a | 9.09:1 | 4.5:1 | 否 |
| warning.text on warning.bg (dark) | #e7d7bc | #3c301b | 9.10:1 | 4.5:1 | 否 |
| danger.text on danger.bg (dark) | #e3c1bf | #391f1e | 9.11:1 | 4.5:1 | 否 |
| info.text on info.bg (dark) | #c1d1e2 | #1f2b38 | 9.23:1 | 4.5:1 | 否 |

## 未达标项

无。全部组合达到阈值。
