# 前端骨架契约

本手册是 `page-build` 技能的判据库。分五部分：骨架模板、CSS 分层清单、断点规则、常见缺陷与修法、交付自检表。

## 一、骨架模板

最小可用页面结构。缩进与顺序照抄，区块按页面规格往里填：

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>页面标题：一句话说明这是什么</title>
  <meta name="description" content="八十到一百二十字的页面摘要，含核心关键词。">
  <link rel="stylesheet" href="tokens.css">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <a class="skip-link" href="#main">跳到主内容</a>

  <header class="site-header">
    <div class="container site-header__inner">
      <a class="logo" href="/" aria-label="返回首页">品牌名</a>
      <nav aria-label="主导航">
        <ul class="nav">
          <li><a href="/product">产品</a></li>
          <li><a href="/price-page">定价</a></li>
          <li><a href="/about">关于</a></li>
        </ul>
      </nav>
      <a class="btn btn--primary" href="#demo">预约演示</a>
    </div>
  </header>

  <main id="main">
    <section class="hero" aria-labelledby="hero-title">
      <div class="container hero__grid">
        <div class="hero__copy">
          <h1 id="hero-title">一句话说清价值主张</h1>
          <p class="hero__sub">四十字以内的补充说明，回答「凭什么信你」。</p>
          <a class="btn btn--primary btn--lg" href="#demo">预约演示</a>
        </div>
        <figure class="hero__media">
          <img src="hero.webp" alt="产品后台截图，显示订单看板" width="960" height="640" fetchpriority="high">
        </figure>
      </div>
    </section>

    <section class="section" aria-labelledby="cap-title">
      <div class="container">
        <h2 id="cap-title">三项核心能力</h2>
        <ul class="card-grid">
          <li class="card">
            <h3 class="card__title">能力一</h3>
            <p>一句话说明它解决什么问题。</p>
          </li>
        </ul>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="container">
      <nav aria-label="页脚导航">...</nav>
      <address>邮箱、电话、地址</address>
      <small>版权与备案号</small>
    </div>
  </footer>
</body>
</html>
```

**三条硬判据**：`main` 只有一个；`h1` 只有一个且是首屏主张；每个 `section` 都有 `aria-labelledby` 指向自己的标题。

## 二、CSS 分层清单

| 层 | 内容 | 允许出现的值 |
|---|---|---|
| 1 重置 | 盒模型、`img` 块级化、表单继承字体、`ul` 去符号 | 无颜色、无字号 |
| 2 token | `tokens.css` 的 `:root` 与暗色块 | 只有变量定义 |
| 3 基础排版 | `body` 字号行高、`h1`–`h3`、`a`、`p` 间距 | 只引用变量 |
| 4 布局 | `.container`、`.section`、`.stack`、栅格 | 只引用变量 |
| 5 组件 | `.btn`、`.card`、`.nav`、`.form` | 只引用变量 |
| 6 工具与媒体查询 | 极少量工具类、两个断点 | 只引用变量 |

常用布局类：

```css
.container { width: 100%; max-width: var(--container-content); margin-inline: auto; padding-inline: var(--space-4); }
@media (min-width: 768px) { .container { padding-inline: var(--space-8); } }
@media (min-width: 1024px) { .container { padding-inline: var(--space-12); } }

.section { padding-block: var(--space-12); }
@media (min-width: 1024px) { .section { padding-block: var(--space-16); } }

.card-grid { display: grid; gap: var(--space-6); grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); }
```

## 三、断点规则

| 断点 | 变化 | 不该在这里做的事 |
|---|---|---|
| 基准（< 768） | 单列、字号用 `clamp()` 下限、CTA 可吸底 | 隐藏核心内容 |
| 768 起 | 双列出现、容器边距 32px、三列变两列 | 引入新的导航结构 |
| 1024 起 | 容器封顶 1120px、边距 48px、完整栅格 | 再改字号档位 |
| 1280 起 | 只做留白与最大宽度微调 | 新增布局 |

**只用两个断点**（768 / 1024）覆盖绝大多数站点。加到四五个断点，通常说明布局依赖手工微调而不是栅格。

## 四、常见缺陷与修法

| 现象 | 根因 | 修法 |
|---|---|---|
| 移动端出现横向滚动条 | 固定宽度元素或负边距溢出 | 全局 `img, video { max-width: 100%; }`，排查 `width: 1200px` 与 `100vw` 用法 |
| 图片加载时页面跳动 | 未预留尺寸 | 加 `width` / `height` 或 `aspect-ratio: 16 / 9` |
| 中文标题在手机断行难看 | 用 `px` 固定字号 | 改 `clamp()`，并加 `text-wrap: balance` |
| 卡片高度参差 | 各自 `min-height` | 用 Grid `align-items: stretch`，卡片 `height: 100%` |
| 表格在手机上挤成一团 | 直接压缩列宽 | 窄屏改「标签-值」卡片，用 `data-label` + `::before` |
| 暗色主题下边框看不见 | 边框用了固定浅灰 | 边框绑 `--color-border-default`，暗色块重新赋值 |
| 键盘 Tab 看不到焦点 | `outline: none` | 用 `:focus-visible` 给 2px 描边 + 2px 偏移 |
| 滚动动画在低端机卡顿 | 用 `top` / `height` 做动画 | 只动 `transform` 与 `opacity` |
| 首屏出现大字闪烁 | 网络字体未做替换 | `font-display: swap` + 预加载首屏字体 |
| 点按钮没反应（移动端） | 用了 `div` 绑定 click | 改 `<button type="button">` |
| 表单错误提示读屏读不到 | 无 `aria-describedby` | 错误文本加 `id`，控件用 `aria-describedby` 关联，并 `aria-invalid="true"` |
| 弹层打开后背景还能滚动 | 未锁定滚动 | 打开时给 `body` 加 `overflow: hidden`，关闭时移除 |

## 五、交付自检表

逐条核对，任一条不过就不交付：

- `<html lang>` 已写，`<title>` 唯一且含页面主题
- `main` 只有一个，`h1` 只有一个
- 标题层级连续，没有为字号跳级
- 每个 `section` 有 `aria-labelledby` 且指向存在的 `id`
- 所有内容图有 `alt`，装饰图 `alt=""`
- 所有表单控件有 `label`，错误提示用 `aria-describedby` 关联
- 首个可聚焦元素是「跳到主内容」
- 键盘可走完主流程，焦点框可见
- 窄屏无横向滚动条
- 所有图片有尺寸或 `aspect-ratio`，非首屏图 `loading="lazy"`
- 颜色、间距、字号全部来自 token，无十六进制魔法值
- 动效不超过 3 类，且被 `prefers-reduced-motion` 覆盖
- 占位文案与占位链接已集中列出
- 已声明这是参考骨架，未做跨浏览器实测
