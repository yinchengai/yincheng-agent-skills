# Design Token Generation Report

| Item | Value |
|---|---|
| Input primary | #1F6FEB |
| Input HSL | H 216.5 / S 83.6% / L 52.2% |
| Style preset | tech (technical and rational) |
| Themes | light, dark |
| Contrast thresholds | body 4.5:1, large text 3.0:1, UI 3.0:1 |

## Color ramp

| Step | Value | Typical use |
|---|---|---|
| 50 | #f5f7fa | light background, selected row |
| 100 | #dee6f3 | light card background |
| 200 | #c1d2ed | dividers |
| 300 | #96b7e9 | disabled borders |
| 400 | #5f95e8 | secondary button hover |
| 500 | #1f6feb | brand primary |
| 600 | #105acc | primary button background, links |
| 700 | #0b47a3 | dark headings |
| 800 | #073479 | footer background |
| 900 | #04214e | dark theme background |

## Contrast checks · light

| Pair | Foreground | Background | Measured | Threshold | Auto-adjusted |
|---|---|---|---|---|---|
| body text-primary on bg-page | #35373b | #ffffff | 11.93:1 | 4.5:1 | No |
| secondary text-secondary on bg-page | #51565c | #ffffff | 7.41:1 | 4.5:1 | No |
| muted text-muted on bg-page | #696f77 | #ffffff | 5.07:1 | 4.5:1 | No |
| body text-primary on bg-subtle | #35373b | #ffffff | 11.93:1 | 4.5:1 | No |
| link on bg-page | #105acc | #ffffff | 6.26:1 | 4.5:1 | No |
| large heading text-primary on bg-page | #35373b | #ffffff | 11.93:1 | 3.0:1 | No |
| button text on button background | #ffffff | #105acc | 6.26:1 | 4.5:1 | No |
| success.text on success.bg | #206f41 | #ebf4ef | 5.49:1 | 4.5:1 | No |
| warning.text on warning.bg | #7b510a | #f7f2e9 | 6.23:1 | 4.5:1 | No |
| danger.text on danger.bg | #821c17 | #f6eaea | 8.40:1 | 4.5:1 | No |
| info.text on info.bg | #184572 | #eaf0f5 | 8.57:1 | 4.5:1 | No |
| success.text on success.bg | #206f41 | #ebf4ef | 5.49:1 | 4.5:1 | No |
| warning.text on warning.bg | #7b510a | #f7f2e9 | 6.23:1 | 4.5:1 | No |
| danger.text on danger.bg | #821c17 | #f6eaea | 8.40:1 | 4.5:1 | No |
| info.text on info.bg | #184572 | #eaf0f5 | 8.57:1 | 4.5:1 | No |

## Contrast checks · dark

| Pair | Foreground | Background | Measured | Threshold | Auto-adjusted |
|---|---|---|---|---|---|
| body text-primary on bg-page | #eff0f1 | #1d1e20 | 14.62:1 | 4.5:1 | No |
| secondary text-secondary on bg-page | #d4d6d9 | #1d1e20 | 11.46:1 | 4.5:1 | No |
| muted text-muted on bg-page | #b9bcc1 | #1d1e20 | 8.76:1 | 4.5:1 | No |
| body text-primary on bg-subtle | #eff0f1 | #1d1e20 | 14.62:1 | 4.5:1 | No |
| link on bg-page | #5f95e8 | #1d1e20 | 5.52:1 | 4.5:1 | No |
| large heading text-primary on bg-page | #eff0f1 | #1d1e20 | 14.62:1 | 3.0:1 | No |
| button text on button background | #ffffff | #105acc | 6.26:1 | 4.5:1 | No |
| success.text on success.bg | #c3dfcf | #21362a | 9.09:1 | 4.5:1 | No |
| warning.text on warning.bg | #e7d7bc | #3c301b | 9.10:1 | 4.5:1 | No |
| danger.text on danger.bg | #e3c1bf | #391f1e | 9.11:1 | 4.5:1 | No |
| info.text on info.bg | #c1d1e2 | #1f2b38 | 9.23:1 | 4.5:1 | No |
| success.text on success.bg (dark) | #c3dfcf | #21362a | 9.09:1 | 4.5:1 | No |
| warning.text on warning.bg (dark) | #e7d7bc | #3c301b | 9.10:1 | 4.5:1 | No |
| danger.text on danger.bg (dark) | #e3c1bf | #391f1e | 9.11:1 | 4.5:1 | No |
| info.text on info.bg (dark) | #c1d1e2 | #1f2b38 | 9.23:1 | 4.5:1 | No |

## Failing pairs

None. All tested pairs meet their thresholds.
