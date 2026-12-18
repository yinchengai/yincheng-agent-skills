---
name: page-build
description: "Frontend skeleton and implementation contract: semantic HTML, layered CSS, responsive fluid typography, motion and performance limits, delivered as a previewable skeleton. Use when building a landing page or web page skeleton."
license: CC-BY-NC-4.0
metadata:
  author: "银橙AI (广州银橙科技有限责任公司)"
  version: "1.0.0"
  source: "WorkBuddy skill page-build v1.0.1"
---

# Page Build · 网页前端骨架与实现规范

本模块负责**证明设计能被实现**。产出的是参考骨架：结构可信、尺寸与设计稿对齐、双击就能在浏览器里看到效果。它的作用是给开发对齐、给评审验证，不是拿来直接上生产。

核心信条：**结构先于样式，样式先于动效。** 语义化标签写错，后面用多少 CSS 都补不回来。

## 一、何时使用

- 页面规格与设计 token 已定，要落成 HTML/CSS
- 需要给开发一份可对齐的骨架，避免「设计稿和实现差 20px」
- 现有页面在移动端错位、字号乱、图片压字
- 需要判断某段 CSS 结构是否合理

以下情况不接：还没有页面规格 → 先补页面规格；还没有 token → 先补设计 token；需要后端、登录、支付 → 交给全栈实现环节。

## 二、输入

| 输入 | 说明 | 必需 |
|---|---|---|
| 页面规格 | `page-spec.json`，含区块序列与栅格占位 | 必需 |
| 设计 token | `tokens.css` 或 `tokens.json` | 必需 |
| 文案与素材 | 真实或占位内容 | 可选（缺则用 `示例内容` 占位并标注） |
| 目标浏览器 | 是否需要兼容旧版 Safari、国产浏览器 | 可选（默认现代浏览器） |

## 三、执行步骤

1. **先搭 landmark 骨架**：`header` / `nav` / `main` / `section` / `footer` 到位，`main` 全页只有一个。标题层级从 `h1` 起连续，不跳级。
2. **按区块顺序填内容**：每个区块一个 `section` 带 `aria-labelledby`，区块内先写内容再写装饰。
3. **接 token**：颜色、字号、间距、圆角、阴影全部引用 CSS 变量，**不出现十六进制与魔法数字**。
4. **布局层**：容器用 `max-width` + `margin-inline: auto`，区块内用 Grid，卡片列表用 `repeat(auto-fit, minmax(260px, 1fr))`。
5. **响应式**：移动优先，只在两个断点加规则（768 / 1024）；表格在窄屏改卡片；导航在窄屏改抽屉。
6. **动效**：只做三类——首屏入场（一次）、悬停反馈、滚动显现；全部包在 `prefers-reduced-motion` 判断里。
7. **性能收口**：图片写 `width` / `height` 或 `aspect-ratio`，首屏外图片 `loading="lazy"`，字体用 `font-display: swap`，首屏不放阻塞脚本。
8. **可访问性自检**：`lang` 属性、图片 `alt`、表单 `label`、焦点可见、跳转链接。

## 四、HTML 结构规范

| 项 | 判据 | 反例 |
|---|---|---|
| 文档语言 | `<html lang="zh-CN">` | 缺 `lang`，读屏软件读成英文 |
| 主区域 | 全页仅一个 `<main>` | 每个区块都用 `main` |
| 标题层级 | `h1` 唯一，`h2`–`h3` 连续不跳级 | 用 `h4` 做小字，只为字号 |
| 区块命名 | `section` 配 `aria-labelledby` 指向自身标题 | 一堆无标题 `div` |
| 导航 | `<nav>` 配 `aria-label`，当前页 `aria-current="page"` | 用 `div` 模拟导航 |
| 按钮与链接 | 跳转用 `a`，触发动作（开抽屉、提交）用 `button` | 用 `div` 加 `onclick` |
| 图片 | 装饰图 `alt=""`，内容图写清「是什么」 | `alt="图片"` 或全缺 |
| 表单 | 每个控件有 `<label for>`，错误用 `aria-describedby` | 只用 `placeholder` 当标签 |
| 图标按钮 | 配 `aria-label` 或可见文字 | 一个只有放大镜图标的按钮无名称 |
| 跳过导航 | 首个可聚焦元素为「跳到主内容」 | 键盘用户要 Tab 20 次才进正文 |

## 五、CSS 分层与命名

固定五层，顺序不能乱：

```css
/* 1. 基础重置：盒模型、图片、表单元素继承字体 */
/* 2. token 引入：@import 或直接内联 tokens.css 的 :root */
/* 3. 基础排版：body 字号、行高、标题层级、链接 */
/* 4. 布局与组件：.container / .stack / .card / .btn */
/* 5. 工具类与媒体查询：极少量，只放真正跨组件复用的 */
```

命名用「块-元素-修饰」的思路（如 `.card` / `.card__title` / `.card--flat`），不用 `div1`、`.red-text` 这类位置或颜色命名。**颜色语义写在 token 名里，不写在类名里**——换成暗色主题时 `.red-text` 就骗人了。

## 六、响应式实现判据

| 项 | 做法 | 不做 |
|---|---|---|
| 断点 | `min-width: 768px` / `min-width: 1024px` | 每个组件一套 `max-width` |
| 字号 | `clamp()` 流体缩放，配 `--text-*` | 每个断点手写一遍字号 |
| 栅格 | Grid `auto-fit` + `minmax` | 写死 12 个 `span` 类 |
| 图片 | `max-width: 100%; height: auto` + `aspect-ratio` | 固定像素宽高 |
| 表格 | 窄屏转卡片（`data-label` + `::before`） | 横向滚动条 |
| 导航 | 窄屏抽屉，主 CTA 保留在页头 | 全部塞进汉堡菜单 |
| 触控 | 可点区域 ≥ 44×44px | 12px 高的小按钮 |

## 七、动效与性能

**动效**：全站不超过 3 类；单次入场不超过 400ms；位移不超过 24px；不用 `animation` 做持续性装饰。

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation: none !important; transition: none !important; }
}
```

**性能硬约束**：

| 项 | 阈值 | 做法 |
|---|---|---|
| 首屏图片 | ≤ 200KB（jpg/webp） | 压缩、按显示尺寸出图、`fetchpriority="high"` |
| 非首屏图片 | 懒加载 | `loading="lazy"` + 预留尺寸 |
| 字体 | ≤ 2 族，≤ 4 字重 | 子集化、`font-display: swap`、预加载首屏字体 |
| 阻塞脚本 | 首屏 0 个 | `defer` 或移到 `body` 末尾 |
| CLS | < 0.1 | 所有图片与嵌入内容预留尺寸 |
| DOM 深度 | ≤ 15 层 | 拆组件，减少包裹 |

## 八、输出

- 单页骨架：`index.html` + `styles.css`（引用 tokens 变量），双击可预览；结构与样式可直接从 `templates/page-skeleton.html.txt` 起手改造
- 结构说明：landmark 清单、标题层级表、区块与规格对应关系
- 响应式说明：两个断点各改了什么
- 占位清单：哪些文案与图片是示例，替换时要注意什么
- 交付边界声明：这是参考骨架，未做跨浏览器实测与生产构建

## 九、硬约束

- **不引入框架与 CDN**：骨架只用原生 HTML/CSS，最多少量内联 JS；不引 Bootstrap、Tailwind、jQuery。
- **不写魔法值**：颜色、间距、字号全部走 token；临时值必须注释原因。
- **不用图片代替文字**：标题、正文、按钮一律真实文本。
- **不承诺生产就绪**：不宣称「可直接上线」；跨浏览器实测、构建压缩、CDN 配置由开发完成。
- **不隐藏可访问性**：`outline: none` 必须配可见替代；不允许为了美观去掉焦点框。
- **不写死内容宽度**：容器用 `max-width`，不写 `width: 1200px`。
- **不留死链占位**：占位链接用 `href="#"` 时注明「待替换」，交付前列出清单。
- **不改已确认结构**：用户确认过的区块顺序与栅格占位不擅自调整。

## 十、资料清单

| 资料 | 内容 |
|---|---|
| `references/frontend-contract.md` | 结构与样式契约：landmark 模板、CSS 分层清单、断点规则、常见实现缺陷与修法、交付自检表 |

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
| basis | 文本 | 不引入框架与CDN：骨架只用原生 | 阻断 |
| checks | 数组（≥4 项） | 不写魔法值：颜色、间距、字号全部走 | 阻断 |
| evidence | 数组 | 不用图片代替文字：标题、正文、按钮一 | 阻断 |
| conclusion | 文本 | 不承诺生产就绪：不宣称「可直接上线」，不得写「视情况而定」 | 阻断 |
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
| 合规样例 | `python scripts/verify_delivery.py examples/sample_case.json` | 退出码 0，网页前端骨架与实现规范：阻断 0 项，提示 0 项 |
| 失败路径 | 自检中缺依据、核对项不足、缺证据、结论写「视情况而定」 | 均被判阻断，规则不是空断言 |

> 上表结果由本包脚本在构建时实跑取得；解包后的独立复跑记录见交付目录的验证报告。

## 能力边界与未覆盖项

- **覆盖**：>。
- **不覆盖**：本技能不替代需持牌的对外专业结论（审计意见、法律意见、投资建议等）；输入数据缺失或超出声明范围时如实说明并停止，不以推测填充。
- **边界判定**：以上述覆盖范围与「何时使用」章节为准；边界外的事项明确告知使用者另行处理。


---

Attribution: 银橙AI · 广州银橙科技有限责任公司 · https://yinchengai.cn/ · Source batch watermark: YCAI-FILM-20261114-P09.
License: CC-BY-NC-4.0 (non-commercial use with attribution; commercial resale or paid redistribution is not permitted).
