#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""网页设计 token 生成器（零依赖）。

从一个品牌主色推导整套网页设计 token：十级色阶、带微色相中性色、四组语义色、
八级字号阶梯、间距刻度、圆角、阴影、容器与断点，并逐对校验 WCAG 对比度。

用法：
    python design_tokens.py --primary "#1F6FEB" --style tech --out tokens.json --css tokens.css
    python design_tokens.py --primary "#E8552D" --style consumer --report report.md
    python design_tokens.py --primary "#7A5C3E" --style culture --strict
    python design_tokens.py --inspect "#3366CC"
    python design_tokens.py --selftest

退出码：0 通过 / 1 参数错误 / 2 输入不可用 / 3 对比度未达标（严格模式）
"""

import argparse
import json
import sys

SCALE_KEYS = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900]
LIGHTNESS_DELTA = [45, 39, 32, 23, 12, 0, -9, -18, -27, -36]
SAT_FACTOR = [0.45, 0.55, 0.65, 0.78, 0.90, 1.00, 1.02, 1.04, 1.06, 1.08]

NEUTRAL_KEYS = ["0", "50", "100", "200", "300", "400", "500", "600", "700", "800", "900"]
NEUTRAL_L = [100, 97, 94, 90, 84, 74, 60, 44, 34, 22, 12]

SEMANTIC_HUE = {"success": 145, "warning": 38, "danger": 3, "info": 210}
SEMANTIC_SAT = {"success": 55, "warning": 85, "danger": 70, "info": 65}
SEMANTIC_TEXT_L = {"success": 28, "warning": 26, "danger": 30, "info": 27}
SEMANTIC_BG_L = 94
SEMANTIC_BORDER_L = 72

TYPE_SCALE = [
    ("2xs", 10, None, 1.4, "角标、图表刻度"),
    ("xs", 13, None, 1.5, "辅助说明、版权、图注"),
    ("sm", 14, None, 1.6, "表单标签、表格、次要正文"),
    ("base", 16, None, 1.7, "正文基准"),
    ("lg", 20, None, 1.5, "引导段、卡片标题"),
    ("xl", 25, "clamp(20px, 2.2vw, 25px)", 1.3, "区块标题 h3"),
    ("2xl", 31, "clamp(25px, 3vw, 31px)", 1.25, "页面标题 h2"),
    ("3xl", 39, "clamp(31px, 4vw, 39px)", 1.2, "页面标题 h1"),
    ("hero", 49, "clamp(31px, 5.5vw, 49px)", 1.15, "首屏主标题"),
]

SPACING = [
    ("1", 4, "图标与文字间距、标签内边距"),
    ("2", 8, "紧凑元素间距、按钮上下内边距"),
    ("3", 12, "表单行内间距、列表项间距"),
    ("4", 16, "卡片内边距（紧凑）、段落间距"),
    ("6", 24, "卡片内边距（常规）、栅格槽宽"),
    ("8", 32, "区块内分组间距"),
    ("12", 48, "区块间距（移动端）"),
    ("16", 64, "区块间距（桌面）"),
    ("24", 96, "大区块分隔、首屏底部留白"),
]

BREAKPOINTS = [
    ("xs", 480), ("sm", 640), ("md", 768), ("lg", 1024), ("xl", 1280), ("2xl", 1536),
]

STYLE_PRESET = {
    "tech": {"primary": "#1F6FEB", "radius_md": 8, "heading": "sans", "note": "科技理性"},
    "finance": {"primary": "#1F4E79", "radius_md": 6, "heading": "sans", "note": "金融稳重"},
    "consumer": {"primary": "#E8552D", "radius_md": 16, "heading": "sans", "note": "消费活泼"},
    "culture": {"primary": "#7A5C3E", "radius_md": 4, "heading": "serif", "note": "文化清雅"},
    "minimal": {"primary": "#111827", "radius_md": 8, "heading": "sans", "note": "极简中性"},
}

FONT_SANS = '"Inter", "-apple-system", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif'
FONT_SERIF = '"Noto Serif SC", "Songti SC", "SimSun", Georgia, serif'

TEXT_MIN = 4.5
LARGE_TEXT_MIN = 3.0
UI_MIN = 3.0


# ---------------------------------------------------------------- 颜色基础运算

def parse_color(text):
    """解析 #rgb / #rrggbb / rgb(r,g,b) 为 (r, g, b)。"""
    if not isinstance(text, str):
        raise ValueError("颜色必须是字符串")
    s = text.strip().lower()
    if s.startswith("#"):
        body = s[1:]
        if len(body) == 3:
            body = "".join(c * 2 for c in body)
        if len(body) != 6 or any(c not in "0123456789abcdef" for c in body):
            raise ValueError("非法十六进制颜色: %s" % text)
        return (int(body[0:2], 16), int(body[2:4], 16), int(body[4:6], 16))
    if s.startswith("rgb"):
        inner = s[s.find("(") + 1:s.rfind(")")]
        parts = [p.strip() for p in inner.split(",")]
        if len(parts) != 3:
            raise ValueError("rgb() 需要三个分量: %s" % text)
        vals = []
        for p in parts:
            if not p.isdigit():
                raise ValueError("rgb() 分量必须是 0-255 整数: %s" % text)
            v = int(p)
            if v < 0 or v > 255:
                raise ValueError("rgb() 分量越界: %s" % text)
            vals.append(v)
        return tuple(vals)
    raise ValueError("无法识别的颜色格式: %s" % text)


def rgb_to_hex(rgb):
    return "#%02x%02x%02x" % tuple(max(0, min(255, int(round(v)))) for v in rgb)


def rgb_to_hsl(rgb):
    r, g, b = [v / 255.0 for v in rgb]
    mx, mn = max(r, g, b), min(r, g, b)
    l = (mx + mn) / 2.0
    if mx == mn:
        return (0.0, 0.0, l * 100.0)
    d = mx - mn
    s = d / (2.0 - mx - mn) if l > 0.5 else d / (mx + mn)
    if mx == r:
        h = ((g - b) / d) % 6
    elif mx == g:
        h = (b - r) / d + 2
    else:
        h = (r - g) / d + 4
    return (h * 60.0, s * 100.0, l * 100.0)


def hsl_to_rgb(hsl):
    h, s, l = hsl
    h = h % 360.0
    s = max(0.0, min(100.0, s)) / 100.0
    l = max(0.0, min(100.0, l)) / 100.0
    if s == 0:
        v = int(round(l * 255))
        return (v, v, v)
    c = (1 - abs(2 * l - 1)) * s
    hp = h / 60.0
    x = c * (1 - abs(hp % 2 - 1))
    if hp < 1:
        rgb1 = (c, x, 0)
    elif hp < 2:
        rgb1 = (x, c, 0)
    elif hp < 3:
        rgb1 = (0, c, x)
    elif hp < 4:
        rgb1 = (0, x, c)
    elif hp < 5:
        rgb1 = (x, 0, c)
    else:
        rgb1 = (c, 0, x)
    m = l - c / 2
    return tuple(int(round((v + m) * 255)) for v in rgb1)


def _linearize(channel):
    c = channel / 255.0
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def relative_luminance(rgb):
    r, g, b = rgb
    return 0.2126 * _linearize(r) + 0.7152 * _linearize(g) + 0.0722 * _linearize(b)


def contrast_ratio(rgb_a, rgb_b):
    la, lb = relative_luminance(rgb_a), relative_luminance(rgb_b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def hex_contrast(a, b):
    return contrast_ratio(parse_color(a), parse_color(b))


# ---------------------------------------------------------------- token 构造

def build_primary_scale(hsl):
    h, s, l = hsl
    base_l = max(40.0, min(62.0, l))
    out = {}
    for key, delta, factor in zip(SCALE_KEYS, LIGHTNESS_DELTA, SAT_FACTOR):
        lv = max(6.0, min(98.0, base_l + delta))
        sv = max(0.0, min(100.0, s * factor))
        out[str(key)] = rgb_to_hex(hsl_to_rgb((h, sv, lv)))
    return out


def build_neutral_scale(hsl):
    h, s, _ = hsl
    ns = max(2.0, min(6.0, s * 0.12))
    out = {}
    for key, lv in zip(NEUTRAL_KEYS, NEUTRAL_L):
        out[key] = rgb_to_hex(hsl_to_rgb((h, 0.0 if lv >= 99 else ns, lv)))
    return out


def _darken_to_target(fg_hsl, bg_rgb, target):
    """降低前景明度直到对比度达标，返回 (hsl, ratio, adjusted)。"""
    h, s, l = fg_hsl
    ratio = contrast_ratio(hsl_to_rgb((h, s, l)), bg_rgb)
    adjusted = False
    guard = 0
    while ratio < target and l > 4.0 and guard < 60:
        l = max(4.0, l - 2.0)
        adjusted = True
        ratio = contrast_ratio(hsl_to_rgb((h, s, l)), bg_rgb)
        guard += 1
    return (h, s, l), ratio, adjusted


def build_semantic(theme):
    checks = []
    out = {}
    if theme == "light":
        bg_page = parse_color("#ffffff")
        for name, hue in SEMANTIC_HUE.items():
            sat = SEMANTIC_SAT[name]
            bg = hsl_to_rgb((hue, sat * 0.55, SEMANTIC_BG_L))
            border = hsl_to_rgb((hue, sat * 0.62, SEMANTIC_BORDER_L))
            text_hsl, ratio, adjusted = _darken_to_target(
                (hue, sat, SEMANTIC_TEXT_L[name]), bg, TEXT_MIN)
            out[name] = {
                "text": rgb_to_hex(hsl_to_rgb(text_hsl)),
                "bg": rgb_to_hex(bg),
                "border": rgb_to_hex(border),
            }
            checks.append({
                "pair": "%s.text on %s.bg" % (name, name),
                "fg": out[name]["text"], "bg": out[name]["bg"],
                "ratio": round(ratio, 2), "threshold": TEXT_MIN,
                "autoAdjusted": adjusted,
            })
        _ = bg_page
    else:
        for name, hue in SEMANTIC_HUE.items():
            sat = SEMANTIC_SAT[name]
            bg = hsl_to_rgb((hue, sat * 0.45, 17))
            border = hsl_to_rgb((hue, sat * 0.5, 32))
            text = hsl_to_rgb((hue, sat * 0.55, 82))
            ratio = contrast_ratio(text, bg)
            out[name] = {
                "text": rgb_to_hex(text),
                "bg": rgb_to_hex(bg),
                "border": rgb_to_hex(border),
            }
            checks.append({
                "pair": "%s.text on %s.bg (dark)" % (name, name),
                "fg": out[name]["text"], "bg": out[name]["bg"],
                "ratio": round(ratio, 2), "threshold": TEXT_MIN,
                "autoAdjusted": False,
            })
    return out, checks


def build_theme_surfaces(neutral, theme):
    if theme == "light":
        surface = {
            "bg-page": "#ffffff",
            "bg-subtle": neutral["50"],
            "bg-raised": "#ffffff",
            "text-primary": neutral["800"],
            "text-secondary": neutral["700"],
            "text-muted": neutral["600"],
            "border-default": neutral["200"],
            "border-strong": neutral["400"],
        }
        bg = parse_color(surface["bg-page"])
    else:
        surface = {
            "bg-page": neutral["900"],
            "bg-subtle": neutral["800"],
            "bg-raised": neutral["700"],
            "text-primary": neutral["100"],
            "text-secondary": neutral["300"],
            "text-muted": neutral["400"],
            "border-default": neutral["700"],
            "border-strong": neutral["600"],
        }
        bg = parse_color(surface["bg-page"])
    return surface, bg


def pick_scale_key(scale, keys, bg_rgb, threshold):
    """在候选级位里挑第一个达到对比度阈值的，返回 (key, ratio)。"""
    for key in keys:
        ratio = contrast_ratio(parse_color(scale[key]), bg_rgb)
        if ratio >= threshold:
            return key, ratio
    last = keys[-1]
    return last, contrast_ratio(parse_color(scale[last]), bg_rgb)


def build_contrast_report(primary, neutral, surface, semantic, theme, roles):
    bg = parse_color(surface["bg-page"])
    checks = []
    pairs = [
        ("正文 text-primary on bg-page", surface["text-primary"], TEXT_MIN),
        ("次要文字 text-secondary on bg-page", surface["text-secondary"], TEXT_MIN),
        ("弱化文字 text-muted on bg-page", surface["text-muted"], TEXT_MIN),
        ("正文 text-primary on bg-subtle", surface["text-primary"], TEXT_MIN),
        ("链接 link on bg-page", roles["link"], TEXT_MIN),
        ("大字标题 text-primary on bg-page", surface["text-primary"], LARGE_TEXT_MIN),
    ]
    for label, fg, threshold in pairs:
        ratio = contrast_ratio(parse_color(fg), bg)
        checks.append({
            "pair": label, "fg": fg, "bg": surface["bg-page"],
            "ratio": round(ratio, 2), "threshold": threshold,
            "autoAdjusted": False,
        })
    btn_ratio = contrast_ratio(parse_color(roles["buttonText"]), parse_color(roles["buttonBg"]))
    checks.append({
        "pair": "按钮文字 on 按钮底",
        "fg": roles["buttonText"], "bg": roles["buttonBg"],
        "ratio": round(btn_ratio, 2), "threshold": TEXT_MIN,
        "autoAdjusted": roles["buttonKey"] not in ("600",),
    })
    for name, group in semantic.items():
        checks.append({
            "pair": "%s.text on %s.bg" % (name, name),
            "fg": group["text"], "bg": group["bg"],
            "ratio": round(contrast_ratio(parse_color(group["text"]), parse_color(group["bg"])), 2),
            "threshold": TEXT_MIN, "autoAdjusted": False,
        })
    return checks


def build_typography():
    base = 16
    scale = {}
    for name, size, fluid, leading, usage in TYPE_SCALE:
        scale[name] = {
            "px": size,
            "css": fluid or "%dpx" % size,
            "lineHeight": leading,
            "usage": usage,
        }
    return {
        "family": {"sans": FONT_SANS, "serif": FONT_SERIF},
        "basePx": base,
        "ratio": 1.25,
        "scale": scale,
        "weights": {"regular": 400, "medium": 500, "semibold": 600},
    }


def build_spacing():
    return {"unit": 4, "scale": {k: {"px": v, "usage": u} for k, v, u in SPACING}}


def build_radius(style):
    md = STYLE_PRESET[style]["radius_md"]
    return {"sm": max(2, md // 2), "md": md, "lg": md * 2, "pill": 999}


def build_shadow(neutral):
    c = neutral["900"]
    rgb = parse_color(c)
    base = "%d, %d, %d" % rgb
    return {
        "sm": "0 1px 2px rgba(%s, 0.06), 0 1px 3px rgba(%s, 0.08)" % (base, base),
        "md": "0 2px 4px rgba(%s, 0.06), 0 4px 12px rgba(%s, 0.08)" % (base, base),
        "lg": "0 4px 8px rgba(%s, 0.06), 0 12px 32px rgba(%s, 0.10)" % (base, base),
    }


def build_container():
    return {
        "content": 1120,
        "wide": 1240,
        "gutter": {"mobile": 16, "tablet": 32, "desktop": 48},
        "grid": {"desktop": 12, "tablet": 8, "mobile": 4, "gap": 24},
    }


def build_breakpoints():
    return {k: v for k, v in BREAKPOINTS}


def pick_button(primary, neutral, brand_rgb):
    """挑按钮配色：亮色品牌用亮底深字，中深色品牌用深底白字。"""
    deep_text = neutral["900"]
    prefer_light = relative_luminance(brand_rgb) >= 0.40
    if prefer_light:
        for key in ["500", "400", "300", "200"]:
            if contrast_ratio(parse_color(primary[key]), parse_color(deep_text)) >= TEXT_MIN:
                return key, deep_text
    for key in ["600", "700", "800", "900"]:
        if contrast_ratio(parse_color(primary[key]), (255, 255, 255)) >= TEXT_MIN:
            return key, "#ffffff"
    for key in ["500", "400"]:
        if contrast_ratio(parse_color(primary[key]), parse_color(deep_text)) >= TEXT_MIN:
            return key, deep_text
    return "900", "#ffffff"


def build_tokens(primary_hex, style, dark=True):
    rgb = parse_color(primary_hex)
    hsl = rgb_to_hsl(rgb)
    primary = build_primary_scale(hsl)
    neutral = build_neutral_scale(hsl)
    light_surface, light_bg = build_theme_surfaces(neutral, "light")
    semantic_light, sem_checks_light = build_semantic("light")

    link_key, _ = pick_scale_key(primary, ["600", "700", "800", "900"], light_bg, TEXT_MIN)
    button_key, button_text = pick_button(primary, neutral, rgb)
    light_roles = {
        "link": primary[link_key],
        "linkKey": link_key,
        "buttonBg": primary[button_key],
        "buttonKey": button_key,
        "buttonText": button_text,
    }
    light_checks = build_contrast_report(
        primary, neutral, light_surface, semantic_light, "light", light_roles)
    light_checks.extend(sem_checks_light)

    themes = {"light": {"surface": light_surface, "semantic": semantic_light,
                        "roles": light_roles}}
    checks = {"light": light_checks}
    roles = {"light": light_roles}

    if dark:
        dark_surface, dark_bg = build_theme_surfaces(neutral, "dark")
        semantic_dark, sem_checks_dark = build_semantic("dark")
        dark_link_key, _ = pick_scale_key(
            primary, ["400", "300", "200", "100", "50"], dark_bg, TEXT_MIN)
        dark_button_key, dark_button_text = pick_button(primary, neutral, rgb)
        dark_roles = {
            "link": primary[dark_link_key],
            "linkKey": dark_link_key,
            "buttonBg": primary[dark_button_key],
            "buttonKey": dark_button_key,
            "buttonText": dark_button_text,
        }
        dark_checks = build_contrast_report(
            primary, neutral, dark_surface, semantic_dark, "dark", dark_roles)
        dark_checks.extend(sem_checks_dark)
        themes["dark"] = {"surface": dark_surface, "semantic": semantic_dark,
                          "roles": dark_roles}
        checks["dark"] = dark_checks
        roles["dark"] = dark_roles

    return {
        "meta": {
            "generatedBy": "design_tokens.py",
            "primaryInput": primary_hex,
            "primaryAdjusted": max(40.0, min(62.0, hsl[2])) != hsl[2],
            "inputHsl": [round(hsl[0], 1), round(hsl[1], 1), round(hsl[2], 1)],
            "style": style,
            "styleNote": STYLE_PRESET[style]["note"],
            "themes": list(themes.keys()),
            "thresholds": {"text": TEXT_MIN, "largeText": LARGE_TEXT_MIN, "ui": UI_MIN},
        },
        "color": {
            "brand": primary_hex,
            "primary": primary,
            "neutral": neutral,
            "themes": themes,
            "roles": roles,
        },
        "typography": build_typography(),
        "spacing": build_spacing(),
        "radius": build_radius(style),
        "shadow": build_shadow(neutral),
        "container": build_container(),
        "breakpoint": build_breakpoints(),
        "contrast": checks,
    }


# ---------------------------------------------------------------- 输出

def to_css(tokens):
    lines = ["/* 由 design_tokens.py 生成，请勿手改；改主色请重跑脚本 */", ":root {"]
    lines.append("  /* Color · Primary */")
    for k, v in tokens["color"]["primary"].items():
        lines.append("  --color-primary-%s: %s;" % (k, v))
    lines.append("  /* Color · Neutral */")
    for k, v in tokens["color"]["neutral"].items():
        lines.append("  --color-neutral-%s: %s;" % (k, v))
    light = tokens["color"]["themes"]["light"]
    lines.append("  /* Color · Surface */")
    for k, v in light["surface"].items():
        lines.append("  --color-%s: %s;" % (k, v))
    lines.append("  /* Color · Semantic */")
    for name, group in light["semantic"].items():
        for slot, v in group.items():
            lines.append("  --color-%s-%s: %s;" % (name, slot, v))
    lines.append("  /* Color · Role（已按对比度选出级位） */")
    lr = tokens["color"]["roles"]["light"]
    lines.append("  --color-link: %s;" % lr["link"])
    lines.append("  --color-button-bg: %s;" % lr["buttonBg"])
    lines.append("  --color-button-text: %s;" % lr["buttonText"])
    lines.append("  /* Typography */")
    lines.append("  --font-sans: %s;" % tokens["typography"]["family"]["sans"])
    lines.append("  --font-serif: %s;" % tokens["typography"]["family"]["serif"])
    for name, item in tokens["typography"]["scale"].items():
        lines.append("  --text-%s: %s;" % (name, item["css"]))
        lines.append("  --leading-%s: %s;" % (name, item["lineHeight"]))
    lines.append("  /* Spacing */")
    for k, item in tokens["spacing"]["scale"].items():
        lines.append("  --space-%s: %dpx;" % (k, item["px"]))
    lines.append("  /* Radius & Shadow */")
    for k, v in tokens["radius"].items():
        lines.append("  --radius-%s: %dpx;" % (k, v))
    for k, v in tokens["shadow"].items():
        lines.append("  --shadow-%s: %s;" % (k, v))
    lines.append("  /* Container */")
    lines.append("  --container-content: %dpx;" % tokens["container"]["content"])
    lines.append("  --container-wide: %dpx;" % tokens["container"]["wide"])
    lines.append("}")
    if "dark" in tokens["color"]["themes"]:
        dark = tokens["color"]["themes"]["dark"]
        lines.append("")
        lines.append('[data-theme="dark"] {')
        for k, v in dark["surface"].items():
            lines.append("  --color-%s: %s;" % (k, v))
        for name, group in dark["semantic"].items():
            for slot, v in group.items():
                lines.append("  --color-%s-%s: %s;" % (name, slot, v))
        dr = tokens["color"]["roles"]["dark"]
        lines.append("  --color-link: %s;" % dr["link"])
        lines.append("  --color-button-bg: %s;" % dr["buttonBg"])
        lines.append("  --color-button-text: %s;" % dr["buttonText"])
        lines.append("  /* 暗色下阴影减弱，层级改用边框表达 */")
        lines.append("  --shadow-sm: none;")
        lines.append("  --shadow-md: none;")
        lines.append("  --shadow-lg: none;")
        lines.append("}")
    return "\n".join(lines) + "\n"


def to_report(tokens):
    m = tokens["meta"]
    lines = ["# 设计 token 生成报告", ""]
    lines.append("| 项 | 值 |")
    lines.append("|---|---|")
    lines.append("| 输入主色 | %s |" % m["primaryInput"])
    lines.append("| 输入 HSL | H %.1f / S %.1f%% / L %.1f%% |" % tuple(m["inputHsl"]))
    lines.append("| 风格预设 | %s（%s） |" % (m["style"], m["styleNote"]))
    lines.append("| 主题 | %s |" % "、".join(m["themes"]))
    lines.append("| 对比度阈值 | 正文 %.1f:1，大字 %.1f:1，界面 %.1f:1 |" % (
        m["thresholds"]["text"], m["thresholds"]["largeText"], m["thresholds"]["ui"]))
    lines.append("")
    lines.append("## 色阶")
    lines.append("")
    lines.append("| 级位 | 色值 | 典型用途 |")
    lines.append("|---|---|---|")
    usage = {50: "浅底、选中行", 100: "卡片浅底", 200: "分割线", 300: "禁用边框",
             400: "次要按钮悬停", 500: "品牌主色", 600: "主按钮底、链接",
             700: "深色标题", 800: "页脚底", 900: "深色主题背景"}
    for k, v in tokens["color"]["primary"].items():
        lines.append("| %s | %s | %s |" % (k, v, usage.get(int(k), "")))
    lines.append("")
    for theme_name in tokens["meta"]["themes"]:
        block = tokens["contrast"][theme_name]
        lines.append("## 对比度校验 · %s" % ("亮色" if theme_name == "light" else "暗色"))
        lines.append("")
        lines.append("| 组合 | 前景 | 背景 | 实测 | 阈值 | 自动校正 |")
        lines.append("|---|---|---|---|---|---|")
        for c in block:
            lines.append("| %s | %s | %s | %.2f:1 | %.1f:1 | %s |" % (
                c["pair"], c["fg"], c["bg"], c["ratio"], c["threshold"],
                "是" if c["autoAdjusted"] else "否"))
        lines.append("")
    failed = collect_failures(tokens)
    lines.append("## 未达标项")
    lines.append("")
    if failed:
        for f in failed:
            lines.append("- %s：实测 %.2f:1，阈值 %.1f:1" % (f["pair"], f["ratio"], f["threshold"]))
    else:
        lines.append("无。全部组合达到阈值。")
    return "\n".join(lines) + "\n"


def collect_failures(tokens):
    out = []
    for theme_name in tokens["meta"]["themes"]:
        for c in tokens["contrast"][theme_name]:
            if c["ratio"] < c["threshold"]:
                out.append(c)
    return out


def inspect(color):
    rgb = parse_color(color)
    hsl = rgb_to_hsl(rgb)
    lum = relative_luminance(rgb)
    on_white = contrast_ratio(rgb, (255, 255, 255))
    on_black = contrast_ratio(rgb, (0, 0, 0))
    verdict = []
    if on_white >= TEXT_MIN:
        verdict.append("可作白底正文与链接")
    elif on_white >= LARGE_TEXT_MIN:
        verdict.append("仅可作白底大字或非文本装饰")
    else:
        verdict.append("不可承载文字，仅作背景或图形")
    if on_black >= TEXT_MIN:
        verdict.append("可作深底正文")
    print("HEX      %s" % rgb_to_hex(rgb))
    print("RGB      %d, %d, %d" % rgb)
    print("HSL      H %.1f / S %.1f%% / L %.1f%%" % hsl)
    print("相对亮度 %.4f" % lum)
    print("对白底   %.2f:1" % on_white)
    print("对黑底   %.2f:1" % on_black)
    print("判定     %s" % "；".join(verdict))
    return 0


# ---------------------------------------------------------------- 自检

def selftest():
    cases = []

    def check(name, cond):
        cases.append((name, bool(cond)))

    check("hex 六位解析", parse_color("#1f6feb") == (31, 111, 235))
    check("hex 三位展开", parse_color("#abc") == (170, 187, 204))
    check("rgb() 解析", parse_color("rgb(16, 32, 48)") == (16, 32, 48))
    try:
        parse_color("not-a-color")
        check("非法颜色抛错", False)
    except ValueError:
        check("非法颜色抛错", True)
    check("hex 往返一致", rgb_to_hex(parse_color("#3366cc")) == "#3366cc")
    check("hsl->rgb 红色", hsl_to_rgb((0, 100, 50)) == (255, 0, 0))
    check("rgb->hsl 红色色相", abs(rgb_to_hsl((255, 0, 0))[0]) < 0.01)
    check("白色相对亮度为 1", abs(relative_luminance((255, 255, 255)) - 1.0) < 1e-9)
    check("黑色相对亮度为 0", abs(relative_luminance((0, 0, 0))) < 1e-9)
    check("黑白对比度 21", abs(contrast_ratio((0, 0, 0), (255, 255, 255)) - 21.0) < 0.01)
    check("同色对比度 1", abs(contrast_ratio((120, 120, 120), (120, 120, 120)) - 1.0) < 1e-9)
    check("对比度对称", abs(contrast_ratio((10, 20, 30), (200, 210, 220)) -
                       contrast_ratio((200, 210, 220), (10, 20, 30))) < 1e-9)

    t = build_tokens("#1F6FEB", "tech", dark=True)
    primary = t["color"]["primary"]
    check("色阶十级", len(primary) == 10)
    ls = [rgb_to_hsl(parse_color(primary[str(k)]))[2] for k in SCALE_KEYS]
    check("色阶明度单调递减", all(ls[i] > ls[i + 1] for i in range(len(ls) - 1)))
    check("相邻级位差不少于 5", all(ls[i] - ls[i + 1] >= 5 - 1e-6 for i in range(len(ls) - 1)))
    check("500 位保留输入色相", abs(rgb_to_hsl(parse_color(primary["500"]))[0] -
                             rgb_to_hsl(parse_color("#1F6FEB"))[0]) < 1.0)
    sat_neutral = [rgb_to_hsl(parse_color(v))[1] for v in t["color"]["neutral"].values()]
    check("中性色饱和度不超过 8", all(s <= 8.01 for s in sat_neutral))
    check("语义色四组齐全", set(t["color"]["themes"]["light"]["semantic"]) ==
          {"success", "warning", "danger", "info"})
    check("语义色每组三件套", all(set(g) == {"text", "bg", "border"} for g in
                            t["color"]["themes"]["light"]["semantic"].values()))
    check("字号档位九档", len(t["typography"]["scale"]) == 9)
    hero = t["typography"]["scale"]["hero"]["px"]
    base = t["typography"]["scale"]["base"]["px"]
    check("标题正文比不低于 2", hero / base >= 2.0)
    check("间距全为 4 的倍数", all(v["px"] % 4 == 0 for v in t["spacing"]["scale"].values()))
    bps = list(t["breakpoint"].values())
    check("断点升序", all(bps[i] < bps[i + 1] for i in range(len(bps) - 1)))
    check("圆角四档", len(t["radius"]) == 4)
    check("亮色主题对比度全达标", all(c["ratio"] >= c["threshold"] for c in t["contrast"]["light"]))
    check("暗色主题对比度全达标", all(c["ratio"] >= c["threshold"] for c in t["contrast"]["dark"]))
    lr = t["color"]["roles"]["light"]
    dr = t["color"]["roles"]["dark"]
    check("亮色链接角色达标", hex_contrast(lr["link"], "#ffffff") >= TEXT_MIN)
    check("暗色链接角色达标", hex_contrast(dr["link"], t["color"]["themes"]["dark"]["surface"]["bg-page"]) >= TEXT_MIN)
    check("按钮角色对比度达标", hex_contrast(lr["buttonText"], lr["buttonBg"]) >= TEXT_MIN)
    check("暗色按钮角色达标", hex_contrast(dr["buttonText"], dr["buttonBg"]) >= TEXT_MIN)
    check("浅色主色仍选出达标链接", len(collect_failures(build_tokens("#16A34A", "consumer"))) == 0)
    check("近黑主色仍选出达标链接", len(collect_failures(build_tokens("#111827", "minimal"))) == 0)
    check("高亮主色仍选出达标链接", len(collect_failures(build_tokens("#FACC15", "consumer"))) == 0)
    css = to_css(t)
    check("CSS 含主色 500 变量", "--color-primary-500:" in css)
    check("CSS 含暗色块", '[data-theme="dark"] {' in css)
    check("CSS 含字号变量", "--text-hero:" in css)
    js = json.dumps(t, ensure_ascii=False)
    check("JSON 可序列化", isinstance(js, str) and len(js) > 1000)
    check("无未达标项", len(collect_failures(t)) == 0)

    deep = build_tokens("#0A2A4A", "finance", dark=True)
    check("深色主色仍单调", all(
        rgb_to_hsl(parse_color(deep["color"]["primary"][str(SCALE_KEYS[i])]))[2] >
        rgb_to_hsl(parse_color(deep["color"]["primary"][str(SCALE_KEYS[i + 1])]))[2]
        for i in range(9)))

    failed = [name for name, ok in cases if not ok]
    total = len(cases)
    if failed:
        for name in failed:
            print("FAIL %s" % name)
        print("自检未通过：%d/%d 例失败" % (len(failed), total))
        return 3
    print("自检通过：%d 例" % total)
    return 0


# ---------------------------------------------------------------- 入口

def main(argv=None):
    parser = argparse.ArgumentParser(
        description="从品牌主色推导网页设计 token 并校验对比度")
    parser.add_argument("--primary", help="品牌主色，#rrggbb 或 rgb(r,g,b)")
    parser.add_argument("--style", default="tech", choices=sorted(STYLE_PRESET.keys()),
                        help="风格预设，缺省 tech")
    parser.add_argument("--out", help="输出 tokens.json 路径")
    parser.add_argument("--css", help="输出 tokens.css 路径")
    parser.add_argument("--report", help="输出 Markdown 报告路径")
    parser.add_argument("--no-dark", action="store_true", help="只生成亮色主题")
    parser.add_argument("--strict", action="store_true", help="任一对比度不达标即退出码 3")
    parser.add_argument("--inspect", help="只检查单个颜色")
    parser.add_argument("--selftest", action="store_true", help="运行内置自检")
    args = parser.parse_args(argv)

    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass

    if args.selftest:
        return selftest()

    if args.inspect:
        try:
            return inspect(args.inspect)
        except ValueError as exc:
            print("输入不可用：%s" % exc, file=sys.stderr)
            return 2

    primary = args.primary or STYLE_PRESET[args.style]["primary"]
    try:
        parse_color(primary)
    except ValueError as exc:
        print("输入不可用：%s" % exc, file=sys.stderr)
        return 2

    tokens = build_tokens(primary, args.style, dark=not args.no_dark)
    failed = collect_failures(tokens)

    if args.out:
        with open(args.out, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(tokens, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
    if args.css:
        with open(args.css, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(to_css(tokens))
    if args.report:
        with open(args.report, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(to_report(tokens))

    print("主色 %s | 风格 %s | 主题 %s" % (
        tokens["meta"]["primaryInput"], args.style, "、".join(tokens["meta"]["themes"])))
    for theme_name in tokens["meta"]["themes"]:
        block = tokens["contrast"][theme_name]
        worst = min(block, key=lambda c: c["ratio"] / c["threshold"])
        print("%s：%d 组校验，最低 %s = %.2f:1（阈值 %.1f）" % (
            "亮色" if theme_name == "light" else "暗色",
            len(block), worst["pair"], worst["ratio"], worst["threshold"]))
    if failed:
        print("未达标 %d 项：" % len(failed))
        for f in failed:
            print("  - %s %.2f:1 < %.1f:1" % (f["pair"], f["ratio"], f["threshold"]))
        if args.strict:
            return 3
    else:
        print("全部对比度达标")
    return 0


if __name__ == "__main__":
    sys.exit(main())
