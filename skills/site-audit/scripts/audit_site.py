#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""网页与站点六维体检（零依赖）。

扫描本地 HTML/CSS，检查 SEO 基础、可访问性、响应式、性能画像、视觉一致性、
文档结构六个维度，输出 0-100 评分卡与按 P0/P1/P2 排序的改造清单。

用法：
    python audit_site.py index.html --md report.md
    python audit_site.py ./site --json audit.json --md report.md
    python audit_site.py ./site --strict
    python audit_site.py ./site --only a11y,seo
    python audit_site.py --selftest

退出码：0 通过 / 1 参数错误 / 2 输入不可用 / 3 存在 P0 问题（严格模式）
"""

import argparse
import json
import os
import re
import shutil
import sys
import tempfile
from html.parser import HTMLParser

DIMENSIONS = [
    ("seo", "SEO 基础", 15),
    ("a11y", "可访问性", 25),
    ("responsive", "响应式", 15),
    ("performance", "性能画像", 20),
    ("visual", "视觉一致性", 15),
    ("structure", "文档结构", 10),
]
DIM_NAMES = {k: n for k, n, _ in DIMENSIONS}
DIM_WEIGHTS = {k: w for k, _, w in DIMENSIONS}

VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input",
             "link", "meta", "source", "track", "wbr"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", "__pycache__", ".workbuddy"}


# ------------------------------------------------------------------ 解析

class PageParser(HTMLParser):
    def __init__(self):
        HTMLParser.__init__(self, convert_charrefs=True)
        self.lang = ""
        self.title = ""
        self.metas = {}
        self.canonical = ""
        self.imgs = []
        self.svgs = []
        self.anchors = []
        self.buttons = []
        self.controls = []
        self.label_for = set()
        self.headings = []
        self.main_count = 0
        self.section_count = 0
        self.scripts = []
        self.styles = []
        self.jsonld = 0
        self._stack = []

    # --- 内部：文本收集
    def _push(self, tag, attrs):
        frame = {"tag": tag, "attrs": attrs, "text": []}
        self._stack.append(frame)
        return frame

    def _pop(self, tag):
        for i in range(len(self._stack) - 1, -1, -1):
            if self._stack[i]["tag"] == tag:
                frame = self._stack.pop(i)
                return frame
        return None

    def handle_starttag(self, tag, attrs):
        a = {}
        for k, v in attrs:
            a[k.lower()] = v if v is not None else ""
        if tag == "html":
            self.lang = a.get("lang", "")
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key:
                self.metas[key] = a.get("content", "")
            if a.get("charset"):
                self.metas["__charset"] = a.get("charset")
        elif tag == "link":
            rel = (a.get("rel") or "").lower()
            if "canonical" in rel:
                self.canonical = a.get("href", "")
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "svg":
            self.svgs.append(a)
        elif tag == "a":
            self._push("a", a)
        elif tag == "button":
            self._push("button", a)
        elif tag in ("input", "select", "textarea"):
            self.controls.append((tag, a))
        elif tag == "label":
            if a.get("for"):
                self.label_for.add(a["for"])
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.headings.append((int(tag[1]), a.get("id", "")))
            self._push(tag, a)
        elif tag == "main":
            self.main_count += 1
        elif tag == "section":
            self.section_count += 1
        elif tag == "script":
            self.scripts.append(a)
            if (a.get("type") or "").lower() == "application/ld+json":
                self.jsonld += 1
        elif tag == "style":
            self._push("style", a)
        elif tag == "title":
            self._push("title", a)
        if tag not in VOID_TAGS:
            if tag in ("a", "button", "h1", "h2", "h3", "h4", "h5", "h6", "style", "title"):
                pass
            else:
                self._push(tag, a)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID_TAGS:
            self._pop(tag)

    def handle_endtag(self, tag):
        frame = self._pop(tag)
        if frame is None:
            return
        text = "".join(frame["text"]).strip()
        if tag == "title":
            self.title = text
        elif tag == "a":
            self.anchors.append((frame["attrs"].get("href", ""), text,
                                 frame["attrs"].get("aria-label", "")))
        elif tag == "button":
            self.buttons.append((text, frame["attrs"].get("aria-label", "")))
        elif tag == "style":
            self.styles.append(text)

    def handle_data(self, data):
        for frame in self._stack:
            if frame["tag"] in ("a", "button", "title", "style",
                                "h1", "h2", "h3", "h4", "h5", "h6"):
                frame["text"].append(data)


def read_text(path):
    with open(path, "rb") as fh:
        raw = fh.read()
    for enc in ("utf-8-sig", "utf-8", "gb18030"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def collect_files(target):
    if os.path.isfile(target):
        return [target] if target.lower().endswith((".html", ".htm")) else []
    out = []
    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            if name.lower().endswith((".html", ".htm")):
                out.append(os.path.join(root, name))
    return sorted(out)


def collect_css(target):
    if os.path.isfile(target):
        base = os.path.dirname(target)
        if not base:
            return ""
        root_dir = base
    else:
        root_dir = target
    chunks = []
    for root, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            if name.lower().endswith(".css"):
                try:
                    chunks.append(read_text(os.path.join(root, name)))
                except OSError:
                    pass
    return "\n".join(chunks)


# ------------------------------------------------------------------ 检查

def issue(code, dim, severity, message, fix, penalty):
    return {"code": code, "dimension": dim, "severity": severity,
            "message": message, "fix": fix, "penalty": penalty}


def analyze(page, css, filename):
    issues = []

    # SEO
    title = page.title.strip()
    if not title:
        issues.append(issue("SEO_TITLE_MISSING", "seo", "P0",
                            "页面缺少 title", "补一个 10-60 字符的标题，写清页面主题与品牌", 40))
    elif len(title) < 10 or len(title) > 60:
        issues.append(issue("SEO_TITLE_LENGTH", "seo", "P1",
                            "title 长度 %d 字符（建议 10-60）" % len(title),
                            "压缩或补充标题，把最关键的词放前面", 15))
    desc = page.metas.get("description", "").strip()
    if not desc:
        issues.append(issue("SEO_DESC_MISSING", "seo", "P1",
                            "缺少 meta description", "写 50-160 字符的摘要，含核心关键词与行动提示", 30))
    elif len(desc) < 50 or len(desc) > 160:
        issues.append(issue("SEO_DESC_LENGTH", "seo", "P2",
                            "description 长度 %d 字符（建议 50-160）" % len(desc),
                            "调整到区间内，前 80 字符承载最关键信息", 10))
    if not page.canonical:
        issues.append(issue("SEO_CANONICAL_MISSING", "seo", "P2",
                            "缺少 canonical 链接", "为每页补 link rel=canonical，避免重复内容", 10))
    if not page.metas.get("og:title") or not page.metas.get("og:description"):
        issues.append(issue("SEO_OG_MISSING", "seo", "P2",
                            "缺少 og:title 或 og:description", "补分享卡信息，微信与社交平台分享时才有缩略信息", 10))
    if not page.lang:
        issues.append(issue("SEO_LANG_MISSING", "seo", "P0",
                            "html 缺少 lang 属性", "写 lang=\"zh-CN\"，读屏与翻译依赖此属性", 20))
    if page.jsonld == 0:
        issues.append(issue("SEO_JSONLD_MISSING", "seo", "P2",
                            "未发现结构化数据", "按页面类型加 JSON-LD（组织、产品、文章、面包屑）", 5))

    # 可访问性
    no_alt = [i for i in page.imgs if "alt" not in i]
    if no_alt:
        issues.append(issue("A11Y_IMG_ALT", "a11y", "P0",
                            "%d 张图片缺少 alt 属性" % len(no_alt),
                            "内容图写清「是什么」，纯装饰图写 alt=\"\"", min(40, 8 * len(no_alt))))
    nameless_btn = [b for b in page.buttons if not b[0] and not b[1]]
    if nameless_btn:
        issues.append(issue("A11Y_BUTTON_NAME", "a11y", "P0",
                            "%d 个按钮没有可读名称" % len(nameless_btn),
                            "补可见文字，或加 aria-label 说明动作", min(20, 10 * len(nameless_btn))))
    nameless_svg = [s for s in page.svgs
                    if not s.get("aria-label") and (s.get("role") or "") != "presentation"]
    if nameless_svg:
        issues.append(issue("A11Y_SVG_NAME", "a11y", "P2",
                            "%d 个内联图形缺少可读名称" % len(nameless_svg),
                            "加 aria-label 或 role=\"img\"+title；纯装饰图写 role=\"presentation\"",
                            min(12, 4 * len(nameless_svg))))
    nameless_link = [a for a in page.anchors
                     if not a[1] and not a[2] and not a[0].startswith("mailto:")]
    if nameless_link:
        issues.append(issue("A11Y_LINK_NAME", "a11y", "P1",
                            "%d 个链接没有可读文本" % len(nameless_link),
                            "补链接文字或 aria-label，不要只放图标", min(16, 8 * len(nameless_link))))
    unlabeled = []
    for tag, a in page.controls:
        if a.get("type", "").lower() in ("hidden", "submit", "button", "reset"):
            continue
        if a.get("aria-label") or a.get("aria-labelledby"):
            continue
        if a.get("id") and a["id"] in page.label_for:
            continue
        unlabeled.append(tag)
    if unlabeled:
        issues.append(issue("A11Y_LABEL_MISSING", "a11y", "P0",
                            "%d 个表单控件缺少标签" % len(unlabeled),
                            "为每个控件补 label for，或用 aria-label，输入框里的灰字提示不能替代标签",
                            min(30, 10 * len(unlabeled))))
    has_skip = any(("跳" in a[1]) or ("skip" in (a[2] or "").lower()) for a in page.anchors)
    if not has_skip:
        issues.append(issue("A11Y_SKIP_LINK", "a11y", "P2",
                            "缺少跳到主内容的链接", "在 body 首个元素加跳转链接，键盘用户可直接进入正文", 10))
    if re.search(r"outline\s*:\s*(none|0)", css or ""):
        issues.append(issue("A11Y_FOCUS_HIDDEN", "a11y", "P1",
                            "样式中去掉了焦点轮廓", "改用 :focus-visible 给可见描边，不要直接 outline: none", 15))
    if ("animation" in (css or "") or "transition" in (css or "")) and \
            "prefers-reduced-motion" not in (css or ""):
        issues.append(issue("A11Y_MOTION", "a11y", "P2",
                            "有动效但未适配减少动效偏好", "加 prefers-reduced-motion 媒体查询关闭动画", 5))

    # 响应式
    viewport = page.metas.get("viewport", "")
    if "width=device-width" not in viewport:
        issues.append(issue("RSP_VIEWPORT_MISSING", "responsive", "P0",
                            "缺少 viewport 声明或写法不正确", "写 meta name=viewport content=\"width=device-width, initial-scale=1\"", 50))
    if "@media" not in (css or ""):
        issues.append(issue("RSP_NO_MEDIA_QUERY", "responsive", "P1",
                            "未发现任何媒体查询", "至少加 768px 与 1024px 两个断点，移动优先", 30))
    fixed = [m for m in re.findall(r"(?<!max-)(?<!min-)width\s*:\s*(\d{3,})px", css or "")
             if int(m) > 480]
    if fixed:
        issues.append(issue("RSP_FIXED_WIDTH", "responsive", "P1",
                            "存在 %d 处固定宽度（最大 %dpx）" % (len(fixed), max(int(x) for x in fixed)),
                            "改用 max-width 加百分比，避免窄屏横向滚动", 15))
    if "clamp(" not in (css or ""):
        issues.append(issue("RSP_NO_FLUID_TYPE", "responsive", "P2",
                            "字号未使用流体缩放", "标题用 clamp()，减少断点处手写字号", 5))

    # 性能画像
    no_size = []
    for i in page.imgs:
        if (i.get("width") and i.get("height")) or i.get("style", "").find("aspect-ratio") >= 0:
            continue
        no_size.append(i)
    if no_size:
        issues.append(issue("PRF_IMG_NO_SIZE", "performance", "P1",
                            "%d 张图片未预留尺寸" % len(no_size),
                            "补 width/height 或 aspect-ratio，避免加载时页面跳动", min(24, 6 * len(no_size))))
    no_lazy = [i for i in page.imgs if (i.get("loading") or "").lower() != "lazy"]
    if len(no_lazy) > 1:
        issues.append(issue("PRF_IMG_NO_LAZY", "performance", "P2",
                            "%d 张图片未启用懒加载" % len(no_lazy),
                            "首屏外图片加 loading=\"lazy\"，首屏主图保持立即加载", min(16, 4 * len(no_lazy))))
    blocking = []
    for s in page.scripts:
        src = s.get("src", "")
        if not src:
            continue
        if "defer" in s or "async" in s:
            continue
        if (s.get("type") or "").lower() == "module":
            continue
        blocking.append(src)
    if blocking:
        issues.append(issue("PRF_SCRIPT_BLOCKING", "performance", "P1",
                            "%d 个外部脚本阻塞解析" % len(blocking),
                            "加 defer 属性或移到 body 末尾", 10))
    inline_css = "\n".join(page.styles)
    if len(inline_css) > 20000:
        issues.append(issue("PRF_LARGE_INLINE_CSS", "performance", "P2",
                            "内联样式约 %d 字符" % len(inline_css),
                            "抽到外部 CSS 文件，便于缓存与复用", 10))

    # 视觉一致性（变量定义内的颜色不计入硬编码）
    css_no_vars = re.sub(r"--[A-Za-z0-9-]+\s*:\s*[^;}]+;?", "", css or "")
    hexes = set(re.findall(r"#[0-9a-fA-F]{3,8}\b", css_no_vars))
    rgbs = set(re.findall(r"rgba?\([^)]*\)", css_no_vars))
    color_count = len(hexes) + len(rgbs)
    if color_count > 6:
        issues.append(issue("VIS_HARDCODED_COLOR", "visual", "P1",
                            "样式里出现 %d 种硬编码颜色" % color_count,
                            "收敛到设计 token，颜色只从变量取", min(40, 3 * (color_count - 6))))
    if not re.search(r"--[A-Za-z0-9-]+\s*:", css or ""):
        issues.append(issue("VIS_NO_TOKENS", "visual", "P1",
                            "未发现 CSS 变量", "建立设计 token 层，至少覆盖颜色与字号", 20))
    sizes = re.findall(r"font-size\s*:\s*(\d+)px", css or "")
    if len(set(sizes)) > 8:
        issues.append(issue("VIS_HARDCODED_TYPE", "visual", "P2",
                            "硬编码字号 %d 种" % len(set(sizes)),
                            "收敛到 8 档以内，或改用流体字号变量", 10))
    radii = set(re.findall(r"border-radius\s*:\s*([^;}]+)", css or ""))
    if len(radii) > 4:
        issues.append(issue("VIS_RADIUS_VARIETY", "visual", "P2",
                            "圆角取值 %d 种" % len(radii),
                            "收敛到 3-4 档（小/中/大/胶囊）", 5))

    # 文档结构
    h1s = [h for h in page.headings if h[0] == 1]
    if len(h1s) != 1:
        issues.append(issue("STR_H1_COUNT", "structure", "P0",
                            "h1 数量为 %d（应为 1）" % len(h1s),
                            "首页与每页只保留一个 h1，其余降为 h2", 25))
    levels = [h[0] for h in page.headings]
    skipped = []
    prev = None
    for lv in levels:
        if prev is not None and lv > prev + 1:
            skipped.append((prev, lv))
        prev = lv
    if skipped:
        issues.append(issue("STR_HEADING_SKIP", "structure", "P1",
                            "标题层级跳级 %d 处（如 h%d 直接到 h%d）" % (
                                len(skipped), skipped[0][0], skipped[0][1]),
                            "补齐中间层级，不要用 h4 只为字号更小", 15))
    if page.main_count != 1:
        issues.append(issue("STR_MAIN_COUNT", "structure", "P1",
                            "main 数量为 %d（应为 1）" % page.main_count,
                            "全页只用一个 main 包裹主内容", 20))
    if page.section_count == 0:
        issues.append(issue("STR_NO_SECTION", "structure", "P2",
                            "整页没有 section 划分", "用 section 加 aria-labelledby 划区块，便于扫读与读屏导航", 10))

    for it in issues:
        it["file"] = filename

    scores = {}
    for key, _, _ in DIMENSIONS:
        penalty = sum(i["penalty"] for i in issues if i["dimension"] == key)
        scores[key] = max(0, 100 - penalty)
    total = round(sum(scores[k] * DIM_WEIGHTS[k] for k in scores) / 100.0)
    return issues, scores, total


def audit(target, only=None):
    files = collect_files(target)
    if not files:
        return None
    css_extra = collect_css(target)
    all_issues = []
    per_file = []
    dim_totals = {k: 0 for k, _, _ in DIMENSIONS}
    for path in files:
        page = PageParser()
        try:
            page.feed(read_text(path))
        except Exception:
            page.feed("")
        issues, scores, total = analyze(
            page, "\n".join(page.styles) + "\n" + css_extra, os.path.basename(path))
        if only:
            issues = [i for i in issues if i["dimension"] in only]
            for key in scores:
                if key not in only:
                    scores[key] = None
        all_issues.extend(issues)
        per_file.append({"file": os.path.basename(path), "score": total, "dimensions": scores})
        for key in dim_totals:
            if scores.get(key) is not None:
                dim_totals[key] += scores[key]
    dims = {}
    for key, name, weight in DIMENSIONS:
        if only and key not in only:
            continue
        dims[key] = {"name": name, "weight": weight,
                     "score": round(dim_totals[key] / len(files))}
    total = round(sum(v["score"] * v["weight"] for v in dims.values()) /
                  max(1, sum(v["weight"] for v in dims.values())))
    counts = {"P0": 0, "P1": 0, "P2": 0}
    for i in all_issues:
        counts[i["severity"]] += 1
    order = {"P0": 0, "P1": 1, "P2": 2}
    all_issues.sort(key=lambda i: (order[i["severity"]], i["dimension"], -i["penalty"]))
    return {
        "generatedBy": "audit_site.py",
        "target": os.path.basename(os.path.normpath(target)),
        "scannedFiles": [os.path.basename(f) for f in files],
        "score": {"total": total, "dimensions": dims, "perFile": per_file},
        "counts": counts,
        "issues": all_issues,
    }


# ------------------------------------------------------------------ 输出

def to_markdown(result):
    lines = ["# 站点体检报告", ""]
    lines.append("| 项 | 值 |")
    lines.append("|---|---|")
    lines.append("| 扫描对象 | %s |" % result["target"])
    lines.append("| 页面数 | %d |" % len(result["scannedFiles"]))
    lines.append("| 总分 | %d / 100 |" % result["score"]["total"])
    lines.append("| 问题数 | P0 %d / P1 %d / P2 %d |" % (
        result["counts"]["P0"], result["counts"]["P1"], result["counts"]["P2"]))
    lines.append("")
    lines.append("## 六维评分")
    lines.append("")
    lines.append("| 维度 | 权重 | 得分 |")
    lines.append("|---|---|---|")
    for key, v in result["score"]["dimensions"].items():
        lines.append("| %s | %d%% | %d |" % (v["name"], v["weight"], v["score"]))
    lines.append("")
    lines.append("## 问题清单")
    lines.append("")
    if not result["issues"]:
        lines.append("未发现问题。")
    else:
        lines.append("| 优先级 | 维度 | 检查码 | 文件 | 现象 | 改法 |")
        lines.append("|---|---|---|---|---|---|")
        for i in result["issues"]:
            lines.append("| %s | %s | %s | %s | %s | %s |" % (
                i["severity"], DIM_NAMES[i["dimension"]], i["code"],
                i["file"], i["message"], i["fix"]))
    lines.append("")
    lines.append("## 脚本覆盖不到的项")
    lines.append("")
    lines.append("以下项必须人工判断，本报告不做结论：真实首屏观感、图片质量与版权、")
    lines.append("文案说服力、真实加载性能（LCP/CLS/INP）、交互可用性、视觉调性是否合适。")
    return "\n".join(lines) + "\n"


# ------------------------------------------------------------------ 自检

GOOD_HTML = """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>示例科技：为中小企业提供订单管理</title>
<meta name="description" content="示例科技为中小企业提供订单管理与对账工具，三天完成接入，支持导出与自动对账，帮助财务团队减少手工核对。">
<meta property="og:title" content="示例科技">
<meta property="og:description" content="订单管理与对账工具">
<link rel="canonical" href="https://example.com/">
<script type="application/ld+json">{}</script>
<style>
:root{--color-primary-600:#105acc;--space-4:16px;--text-base:16px}
.container{max-width:1120px;margin-inline:auto;padding-inline:var(--space-4)}
h1{font-size:clamp(31px,5vw,49px)}
@media (min-width:768px){.container{padding-inline:32px}}
@media (prefers-reduced-motion: reduce){*{animation:none}}
</style></head>
<body><a href="#main">跳到主内容</a>
<header><nav aria-label="主导航"><a href="/">首页</a></nav></header>
<main id="main"><section aria-labelledby="t"><h1 id="t">标题</h1>
<img src="a.webp" alt="后台截图" width="800" height="600" loading="lazy">
<form><label for="e">邮箱</label><input id="e" type="email"></form>
<button type="button">提交</button></section></main>
<footer><address>联系</address></footer></body></html>"""

BAD_HTML = """<html><head><title>短</title></head>
<body><div><h1>标题一</h1><h3>跳级</h3><h1>第二个</h1>
<img src="a.png"><img src="b.png">
<button></button><a href="/x"></a>
<input type="text">
<script src="app.js"></script>
<style>body{color:#111;background:#fff}a{outline:none}
.x{width:1200px;font-size:13px}.y{font-size:15px}.z{font-size:17px}
.f1{font-size:11px}.f2{font-size:12px}.f3{font-size:14px}.f4{font-size:18px}
.f5{font-size:19px}.f6{font-size:21px}.f7{font-size:23px}
.r1{border-radius:2px}.r2{border-radius:6px}.r3{border-radius:9px}.r4{border-radius:12px}.r5{border-radius:20px}
.q{color:#222}.w{color:#333}.e{color:#444}.t{color:#555}.y2{color:#666}.u{color:#777}}
</style></div></body></html>"""


def selftest():
    cases = []

    def check(name, cond):
        cases.append((name, bool(cond)))

    codes = lambda html: {i["code"] for i in analyze(PageParserFor(html), CSS_OF(html), "t.html")[0]}

    good = codes(GOOD_HTML)
    check("合格页面无 P0", not any(
        i["severity"] == "P0" for i in analyze(PageParserFor(GOOD_HTML), CSS_OF(GOOD_HTML), "t.html")[0]))
    check("合格页面高分", analyze(PageParserFor(GOOD_HTML), CSS_OF(GOOD_HTML), "t.html")[2] >= 85)
    bad = codes(BAD_HTML)
    check("缺 lang 检出", "SEO_LANG_MISSING" in bad)
    check("标题过短检出", "SEO_TITLE_LENGTH" in bad)
    check("描述缺失检出", "SEO_DESC_MISSING" in bad)
    check("视口缺失检出", "RSP_VIEWPORT_MISSING" in bad)
    check("h1 数量异常检出", "STR_H1_COUNT" in bad)
    check("标题跳级检出", "STR_HEADING_SKIP" in bad)
    check("main 缺失检出", "STR_MAIN_COUNT" in bad)
    check("图片缺 alt 检出", "A11Y_IMG_ALT" in bad)
    check("按钮无名称检出", "A11Y_BUTTON_NAME" in bad)
    check("链接无文本检出", "A11Y_LINK_NAME" in bad)
    check("表单无标签检出", "A11Y_LABEL_MISSING" in bad)
    check("焦点被隐藏检出", "A11Y_FOCUS_HIDDEN" in bad)
    check("图片无尺寸检出", "PRF_IMG_NO_SIZE" in bad)
    check("脚本阻塞检出", "PRF_SCRIPT_BLOCKING" in bad)
    check("硬编码颜色检出", "VIS_HARDCODED_COLOR" in bad)
    check("无 token 检出", "VIS_NO_TOKENS" in bad)
    check("字号过多检出", "VIS_HARDCODED_TYPE" in bad)
    check("圆角过多检出", "VIS_RADIUS_VARIETY" in bad)
    check("固定宽度检出", "RSP_FIXED_WIDTH" in bad)
    check("无媒体查询检出", "RSP_NO_MEDIA_QUERY" in bad)
    check("无流体字号检出", "RSP_NO_FLUID_TYPE" in bad)
    check("坏页面分数更低",
          analyze(PageParserFor(BAD_HTML), CSS_OF(BAD_HTML), "t.html")[2] <
          analyze(PageParserFor(GOOD_HTML), CSS_OF(GOOD_HTML), "t.html")[2])

    tmp = tempfile.mkdtemp(prefix="audit_selftest_")
    try:
        with open(os.path.join(tmp, "index.html"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(GOOD_HTML)
        with open(os.path.join(tmp, "about.html"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(BAD_HTML)
        with open(os.path.join(tmp, "styles.css"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(".x{color:#123456}")
        res = audit(tmp)
        check("目录扫描到两个页面", len(res["scannedFiles"]) == 2)
        check("内联样式参与媒体查询判定",
              not any(i["code"] == "RSP_NO_MEDIA_QUERY" and i["file"] == "index.html"
                      for i in res["issues"]))
        check("内联样式参与变量判定",
              not any(i["code"] == "VIS_NO_TOKENS" and i["file"] == "index.html"
                      for i in res["issues"]))
        check("目录模式有总分", 0 <= res["score"]["total"] <= 100)
        check("问题按优先级排序",
              [i["severity"] for i in res["issues"]] ==
              sorted([i["severity"] for i in res["issues"]], key=lambda s: {"P0": 0, "P1": 1, "P2": 2}[s]))
        check("JSON 可序列化", isinstance(json.dumps(res, ensure_ascii=False), str))
        check("报告含六维表", "## 六维评分" in to_markdown(res))
        check("计数与清单一致",
              res["counts"]["P0"] == len([i for i in res["issues"] if i["severity"] == "P0"]))
        only = audit(tmp, only={"a11y"})
        check("单维度过滤生效", set(only["score"]["dimensions"].keys()) == {"a11y"})
        check("不存在路径返回空", collect_files(os.path.join(tmp, "nope")) == [])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    failed = [n for n, ok in cases if not ok]
    if failed:
        for n in failed:
            print("FAIL %s" % n)
        print("自检未通过：%d/%d 例失败" % (len(failed), len(cases)))
        return 3
    print("自检通过：%d 例" % len(cases))
    return 0


def PageParserFor(html):
    p = PageParser()
    p.feed(html)
    return p


def CSS_OF(html):
    chunks = PageParserFor(html).styles
    return "\n".join(chunks)


# ------------------------------------------------------------------ 入口

def main(argv=None):
    parser = argparse.ArgumentParser(description="网页与站点六维体检")
    parser.add_argument("target", nargs="?", help="HTML 文件或站点目录")
    parser.add_argument("--json", help="输出 JSON 路径")
    parser.add_argument("--md", help="输出 Markdown 报告路径")
    parser.add_argument("--strict", action="store_true", help="存在 P0 即退出码 3")
    parser.add_argument("--only", help="只跑指定维度，逗号分隔：seo,a11y,responsive,performance,visual,structure")
    parser.add_argument("--selftest", action="store_true", help="运行内置自检")
    args = parser.parse_args(argv)

    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass

    if args.selftest:
        return selftest()

    if not args.target:
        print("缺少目标路径", file=sys.stderr)
        return 1
    if not os.path.exists(args.target):
        print("输入不可用：路径不存在 %s" % args.target, file=sys.stderr)
        return 2
    if os.path.isfile(args.target) and not args.target.lower().endswith((".html", ".htm")):
        print("输入不可用：目标不是 HTML 文件（可能是其他类型）", file=sys.stderr)
        return 2

    only = None
    if args.only:
        only = {s.strip() for s in args.only.split(",") if s.strip()}
        unknown = only - set(DIM_WEIGHTS)
        if unknown:
            print("参数错误：未知维度 %s" % "、".join(sorted(unknown)), file=sys.stderr)
            return 1

    result = audit(args.target, only=only)
    if result is None:
        print("输入不可用：目录内没有 HTML 文件", file=sys.stderr)
        return 2

    if args.json:
        with open(args.json, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(result, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
    if args.md:
        with open(args.md, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(to_markdown(result))

    print("扫描 %d 个页面 | 总分 %d/100 | P0 %d / P1 %d / P2 %d" % (
        len(result["scannedFiles"]), result["score"]["total"],
        result["counts"]["P0"], result["counts"]["P1"], result["counts"]["P2"]))
    for key, v in result["score"]["dimensions"].items():
        print("  %-10s %3d 分（权重 %d%%）" % (v["name"], v["score"], v["weight"]))
    if result["counts"]["P0"] and args.strict:
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
