#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ppt_kit.py - shared base for the PPT generator in this pack (single source)

This file is the single canonical source for the bundled PPT builder. Do not edit
copies in other locations; if anything changes here, validate the copies against
the same hash.

Provides:
  - Visual palette and layout parameters (declared per script through configure())
  - OOXML-safe font writing (a:latin / a:ea / a:cs inserted in schema order)
  - Text boxes / paragraphs / page boilerplate / tables / native charts
  - Data contract validation (missing sections are skipped; invalid values are
    reported item by item)
  - Shared command-line shell (read JSON -> validate -> build -> atomic write)

Dependency: python-pptx>=0.6.21
Run `python ppt_kit.py --selftest` to check the shared helpers.
"""

import io
import json
import os
import sys

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Inches, Pt

# ---------- Shared constants (both scripts use the same values) ----------
FONT = 'Microsoft YaHei'
C_TEXT = RGBColor(0x33, 0x33, 0x33)
C_MUTED = RGBColor(0x80, 0x80, 0x80)
C_WARN = RGBColor(0xD4, 0x7A, 0x00)      # risk / pending: orange
C_OK = RGBColor(0x1E, 0x7B, 0x34)        # settled / feasible: green
C_UP = RGBColor(0xC0, 0x00, 0x00)        # CN convention: increase in red
C_DOWN = RGBColor(0x1E, 0x7B, 0x34)      # CN convention: decrease in green
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)

SW, SH = 13.333, 7.5  # 16:9 inches

# ---------- Layout parameters declared by each script via configure() ----------
# Defaults are the financial-report generator's values; other generators override
# them with their own set to keep their original look.
CONFIG = {
    'accent': RGBColor(0x1F, 0x4E, 0x79),
    'title_color': RGBColor(0x1F, 0x2A, 0x44),
    'header_bg': RGBColor(0x1F, 0x4E, 0x79),
    'band_bg': RGBColor(0xF2, 0xF5, 0xF9),
    'title_x': 0.7,
    'title_y': 0.45,
    'title_size': 26,
    'bar_y': 1.28,
    'bar_w': 1.1,
    'table_y': 1.75,
    'chart_y': 1.75,
    'chart_bottom_margin': 1.45,
    'caption_y': SH - 1.32,
    'footer_y': SH - 0.62,
    'footer_h': 0.35,
}

# After configure() these module-level names stay in sync so scripts can do
# `from ppt_kit import C_ACCENT`.
C_ACCENT = CONFIG['accent']
C_TITLE = CONFIG['title_color']
C_HEADER_BG = CONFIG['header_bg']
C_BAND_BG = CONFIG['band_bg']


def configure(**kw):
    """Declare this script's layout parameters. Unknown keys raise, so typos never fail silently."""
    unknown = set(kw) - set(CONFIG)
    if unknown:
        raise KeyError('configure() got unknown key(s): %s' % sorted(unknown))
    CONFIG.update(kw)
    global C_ACCENT, C_TITLE, C_HEADER_BG, C_BAND_BG
    C_ACCENT = CONFIG['accent']
    C_TITLE = CONFIG['title_color']
    C_HEADER_BG = CONFIG['header_bg']
    C_BAND_BG = CONFIG['band_bg']


# ---------- OOXML: write fonts in schema order ----------
# CT_TextCharacterProperties children have a strict order; getting it wrong makes
# PowerPoint show a "needs repair" prompt.
_RPR_ORDER = [
    'a:ln', 'a:noFill', 'a:solidFill', 'a:gradFill', 'a:blipFill', 'a:pattFill', 'a:grpFill',
    'a:effectLst', 'a:effectDag', 'a:highlight', 'a:uLnTx', 'a:uLn', 'a:uFillTx', 'a:uFill',
    'a:latin', 'a:ea', 'a:cs', 'a:sym', 'a:hlinkClick', 'a:hlinkMouseOver', 'a:rtl', 'a:extLst',
]


def _ordered_insert(parent, tag, attrs):
    """Insert <a:tag> into parent at the position required by the OOXML schema."""
    el = parent.find(qn(tag))
    if el is None:
        el = parse_xml('<%s %s/>' % (tag, nsdecls('a')))
        idx = _RPR_ORDER.index(tag)
        anchor = None
        for child in parent:
            full = 'a:' + child.tag.split('}')[-1]
            if full in _RPR_ORDER and _RPR_ORDER.index(full) > idx:
                anchor = child
                break
        if anchor is None:
            parent.append(el)
        else:
            anchor.addprevious(el)
    for k, v in attrs.items():
        el.set(k, v)
    return el


def _cjk_on_rpr(rPr, font=FONT):
    _ordered_insert(rPr, 'a:latin', {'typeface': font})
    _ordered_insert(rPr, 'a:ea', {'typeface': font})
    _ordered_insert(rPr, 'a:cs', {'typeface': font})


def style_run(run, size=14, bold=False, color=C_TEXT, font=FONT):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    _cjk_on_rpr(run._r.get_or_add_rPr(), font)
    return run


def style_chart_cjk(chart, font=FONT):
    """Point all text inside the chart (defRPr / rPr) at the chosen font."""
    for el in chart._chartSpace.iter():
        if el.tag in (qn('a:defRPr'), qn('a:rPr')):
            _cjk_on_rpr(el, font)


# ---------- Text boxes / paragraphs / page boilerplate ----------
def txbox(slide, x, y, w, h):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = 0
    tf.margin_top = tf.margin_bottom = 0
    return tf


def para(tf, text, size=14, bold=False, color=C_TEXT, align=PP_ALIGN.LEFT,
         first=False, space_after=6, line=1.25):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.alignment = align
    p.space_after = Pt(space_after)
    p.line_spacing = line
    style_run(p.add_run(), size, bold, color).text = text
    return p


def accent_bar(slide, x, y, w, h):
    """Short accent bar under the title."""
    bar = slide.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(h))
    bar.fill.solid()
    bar.fill.fore_color.rgb = CONFIG['accent']
    bar.line.fill.background()
    bar.shadow.inherit = False
    return bar


def slide_title(slide, title, sub=None):
    c = CONFIG
    tf = txbox(slide, c['title_x'], c['title_y'], SW - 2 * c['title_x'], 0.75)
    para(tf, title, size=c['title_size'], bold=True, color=c['title_color'], first=True, space_after=2)
    if sub:
        para(tf, sub, size=12, color=C_MUTED, space_after=0)
    accent_bar(slide, c['title_x'], c['bar_y'], c['bar_w'], 0.055)


def new_page(prs, layout, title, sub=None):
    """Add a page and set its title so each section needs one line of boilerplate."""
    slide = prs.slides.add_slide(layout)
    slide_title(slide, title, sub)
    return slide


def footer(slide, text):
    c = CONFIG
    tf = txbox(slide, 0.7, c['footer_y'], SW - 1.4, c['footer_h'])
    para(tf, text, size=9, color=C_MUTED, first=True, space_after=0)


def caption(slide, text, y=None):
    """One-line caption under a chart or table."""
    y = CONFIG['caption_y'] if y is None else y
    tf = txbox(slide, 0.7, y, SW - 1.4, 0.55)
    para(tf, 'In one line: ' + text, size=12.5, color=CONFIG['title_color'], first=True, space_after=0)


# ---------- Tables ----------
def add_table(slide, headers, rows, x=0.7, y=None, w=None, h=None,
              col_w=None, font_size=12, row_h=0.34, cell_color=None, cell_fill=None,
              max_rows=None):
    """cell_color(text, col) -> RGBColor|None controls text colour;
    cell_fill(text, row, col) -> RGBColor|None overrides a cell fill (e.g. colour swatches);
    max_rows: row cap. Extra rows are truncated with a note row, otherwise a long
    table overflows the canvas and covers the footer.
    """
    y = CONFIG['table_y'] if y is None else y
    rows = list(rows)
    if max_rows and len(rows) > max_rows:
        total = len(rows)
        rows = rows[:max_rows]
        if len(headers) >= 2:
            note = ['...', '%d items in total, first %d shown here' % (total, max_rows)]
            note += [''] * (len(headers) - 2)
            rows.append(note)
    w = (SW - 1.4) if w is None else w
    h = (0.34 * (len(rows) + 1)) if h is None else h
    shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(x), Inches(y),
                                   Inches(w), Inches(h))
    tbl = shape.table
    if col_w:
        total = sum(col_w)
        for i, cw in enumerate(col_w):
            tbl.columns[i].width = Inches(w * cw / total)
    for i, hd in enumerate(headers):
        cell = tbl.cell(0, i)
        cell.text = ''
        cell.fill.solid()
        cell.fill.fore_color.rgb = CONFIG['header_bg']
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER if i else PP_ALIGN.LEFT
        style_run(p.add_run(), font_size, True, C_WHITE).text = str(hd)
    for r, row in enumerate(rows, start=1):
        for c, val in enumerate(row):
            cell = tbl.cell(r, c)
            cell.text = ''
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            txt = '' if val is None else str(val)
            if r % 2 == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = CONFIG['band_bg']
            fill = cell_fill(txt, r, c) if cell_fill else None
            if fill is not None:
                cell.fill.solid()
                cell.fill.fore_color.rgb = fill
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if c else PP_ALIGN.LEFT
            color = (cell_color(txt, c) if cell_color else None) or C_TEXT
            style_run(p.add_run(), font_size, False, color).text = txt
    for r in range(len(rows) + 1):
        tbl.rows[r].height = Inches(row_h)
    return tbl


# ---------- Native charts ----------
def add_chart(slide, kind, categories, series, title, number_format='#,##0.00',
              x=0.7, y=None, w=None, h=None, legend=True, pct_labels=False,
              accent_series=False, legend_multiple_only=False):
    """accent_series=True recolours every series with the accent colour (best effort)."""
    y = CONFIG['chart_y'] if y is None else y
    w = (SW - 1.4) if w is None else w
    h = (SH - y - CONFIG['chart_bottom_margin']) if h is None else h
    cd = CategoryChartData()
    cd.categories = [str(c) for c in categories]
    for name, values in series:
        cd.add_series(name, tuple(values))
    chart = slide.shapes.add_chart(kind, Inches(x), Inches(y), Inches(w), Inches(h), cd).chart
    chart.has_title = True
    chart.chart_title.text_frame.text = title
    for p in chart.chart_title.text_frame.paragraphs:
        for r in p.runs:
            style_run(r, 14, True, CONFIG['title_color'])
    chart.has_legend = legend and (not legend_multiple_only or len(series) > 1)
    if chart.has_legend:
        chart.legend.position = XL_LEGEND_POSITION.BOTTOM
        chart.legend.include_in_layout = False
    chart.font.size = Pt(11)   # outside the if: charts without a legend still need the size
    plot = chart.plots[0]
    plot.has_data_labels = True
    if pct_labels:
        plot.data_labels.show_percentage = True
        plot.data_labels.show_value = False
    else:
        plot.data_labels.number_format = number_format
        plot.data_labels.number_format_is_linked = False
        plot.data_labels.font.size = Pt(10)
    if accent_series:
        try:
            for s in plot.series:
                if kind in (XL_CHART_TYPE.LINE, XL_CHART_TYPE.LINE_MARKERS):
                    s.format.line.color.rgb = CONFIG['accent']
                else:
                    s.format.fill.solid()
                    s.format.fill.fore_color.rgb = CONFIG['accent']
        except Exception:
            pass
    try:
        chart.value_axis.tick_labels.number_format = number_format
        chart.value_axis.tick_labels.number_format_is_linked = False
        chart.value_axis.has_major_gridlines = True
    except Exception:
        pass
    style_chart_cjk(chart)
    return chart


# ---------- Data contract validation ----------
class DataError(Exception):
    """Data contract validation failed: list every problem at once, never tolerate silently."""

    def __init__(self, problems):
        self.problems = list(problems)
        super().__init__('data file has %d problem(s)' % len(self.problems))


def _num(v, where, problems, hint=''):
    """Convert a value to float. Convertible strings ('90') pass; others are recorded
    as problems and return None.

    WARNING: this underscore name is a public contract: other generators in this pack
    import `from ppt_kit import _num`. Renaming it or changing its signature breaks
    them; update callers together (this file is the single source).
    """
    if isinstance(v, bool) or v is None:
        problems.append('%s: expected a number, got %s' % (where, type(v).__name__ if v is not None else 'null'))
        return None
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str):
        try:
            return float(v.strip())
        except ValueError:
            problems.append('%s: expected a number, got string %r%s' % (where, v, hint))
            return None
    problems.append('%s: unsupported numeric type %s' % (where, type(v).__name__))
    return None


def num_list(values, where, problems, hint=''):
    if values is None:
        return []
    if not isinstance(values, (list, tuple)):
        problems.append('%s: expected an array, got %s' % (where, type(values).__name__))
        return []
    return [_num(v, '%s[%d]' % (where, i), problems, hint) for i, v in enumerate(values)]


def check_series(cats, values, cats_name, where, problems, hint=''):
    """Validate that categories and values align; return the normalised numeric list."""
    if not isinstance(cats, (list, tuple)):
        problems.append('%s: %s should be an array' % (where, cats_name))
        return []
    nums = num_list(values, where, problems, hint)
    if len(cats) != len(nums):
        problems.append('%s: %s has %d entries but values has %d; the chart would misalign'
                        % (where, cats_name, len(cats), len(nums)))
    return nums


def check_axis(obj, cats_key, vals_key, where, problems, hint=''):
    """Validate a category <-> value pair inside an object: skip if both are missing,
    otherwise normalise the values in place."""
    if not isinstance(obj, dict):
        problems.append('%s: expected an object' % where)
        return
    cats = obj.get(cats_key)
    vals = obj.get(vals_key)
    if cats is None and vals is None:
        return
    obj[vals_key] = check_series(cats, vals, cats_key, '%s.%s' % (where, vals_key), problems, hint)


def check_dict_list(container, key, problems, label=None):
    """Validate that container[key] is an array of objects.

    Checking the container type alone is not enough: a non-dict element makes the
    later `x.get(...)` raise AttributeError ('str' object has no attribute 'get'),
    bypassing main()'s friendly error handling.
    """
    label = label or key
    v = container.get(key)
    if v is None:
        return
    if not isinstance(v, (list, tuple)):
        problems.append('%s: expected an array, got %s' % (label, type(v).__name__))
        return
    for i, x in enumerate(v):
        if not isinstance(x, dict):
            problems.append('%s[%d]: expected an object, got %s' % (label, i, type(x).__name__))


def check_meta(data, problems):
    meta = data.get('meta')
    if meta is not None and not isinstance(meta, dict):
        problems.append('meta: expected an object')


def harden_streams():
    """Force stdout / stderr to UTF-8.

    Windows consoles default to GBK; status glyphs in script output would raise
    UnicodeEncodeError - an error inside error reporting, hiding the real cause.
    """
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8', errors='replace')
        except (AttributeError, ValueError, OSError):
            pass


# ---------- Shared command-line shell ----------
def run_cli(build, default_out_name, doc):
    """Read JSON -> validate -> build -> atomic write, with unified errors and exit codes.

    build(data) -> (prs, skipped)
    default_out_name(data) -> str
    Exit codes: 0 --help / 1 bad arguments / 2 read or write failure / 3 data validation failed
    """
    harden_streams()

    def usage():
        print(doc)
        print()
        print('Usage: python %s <data.json> [out.pptx]' % os.path.basename(sys.argv[0]))
        print('       With only <data.json>, the output name comes from meta.doc_type')
        print('       and is written next to the data file; pass a second argument to override.')
        print('       Add --selftest to run the built-in checks.')

    # --help must be handled before argv parsing, or it is treated as a data file path
    if any(a in ('-h', '--help') for a in sys.argv[1:]):
        usage()
        sys.exit(0)
    if len(sys.argv) < 2:
        usage()
        sys.exit(1)
    src = sys.argv[1]
    if not os.path.exists(src):
        print('ERROR: data file not found: %s' % src)
        print('   (to see usage run: python %s --help)' % os.path.basename(sys.argv[0]))
        sys.exit(1)

    try:
        with open(src, encoding='utf-8') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print('ERROR: data file is not valid JSON: %s' % src)
        print('   near line %d column %d: %s' % (e.lineno, e.colno, e.msg))
        print('   tip: use typographic quotes inside text values so plain double quotes do not break JSON')
        sys.exit(2)
    except OSError as e:
        print('ERROR: cannot read data file: %s (%s)' % (src, e.strerror or e))
        sys.exit(2)

    try:
        prs, skipped = build(data)
    except DataError as e:
        print('ERROR: data validation failed with %d problem(s):' % len(e.problems))
        for i, x in enumerate(e.problems, 1):
            print('   %d) %s' % (i, x))
        print('   Fix them and rerun; if an entire section has no data, delete its key and that page is skipped.')
        sys.exit(3)

    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(
        os.path.dirname(os.path.abspath(src)), default_out_name(data))
    if os.path.isdir(out):
        print('ERROR: output path is a directory, pass a .pptx file name: %s' % out)
        sys.exit(2)
    try:
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    except OSError as e:
        print('ERROR: cannot create output directory: %s (%s)' % (os.path.dirname(out), e.strerror or e))
        sys.exit(2)

    # Write a temp file first, then replace atomically: no half-written file on failure
    # and no concurrent writes truncating each other.
    tmp = out + '.tmp'
    try:
        prs.save(tmp)
        os.replace(tmp, out)
    except PermissionError:
        if os.path.exists(tmp):
            os.remove(tmp)
        print('ERROR: cannot write %s - the file may be open in PowerPoint / WPS.' % out)
        print('   Close the file or save under another name and retry.')
        sys.exit(2)
    except OSError as e:
        if os.path.exists(tmp):
            os.remove(tmp)
        print('ERROR: save failed: %s (%s)' % (out, e.strerror or e))
        sys.exit(2)

    charts = sum(1 for sl in prs.slides for sh in sl.shapes if sh.has_chart)
    print('OK: generated %s' % out)
    print('   slides: %d | native charts: %d | %.1f KB'
          % (len(prs.slides), charts, os.path.getsize(out) / 1024))
    if skipped:
        print('   WARNING: sections skipped for missing data: %s' % '; '.join(skipped))


def new_presentation():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(SW), Inches(SH)
    return prs, prs.slide_layouts[6]


# ---------- Self-test ----------
def selftest():
    """Exercise the shared helpers with in-memory fixtures; exit code 0 pass / 1 fail."""
    saved = dict(CONFIG)
    cases = []

    def case(name, ok):
        cases.append((name, bool(ok)))

    try:
        configure(accent=RGBColor(0x11, 0x22, 0x33))
        case('configure syncs C_ACCENT', C_ACCENT == RGBColor(0x11, 0x22, 0x33))
    except Exception:
        case('configure syncs C_ACCENT', False)
    configure(**saved)
    try:
        configure(no_such_key=1)
        case('configure rejects unknown keys', False)
    except KeyError:
        case('configure rejects unknown keys', True)

    probs = []
    case('_num coerces numeric strings', _num('12.5', 'x', probs) == 12.5 and not probs)
    probs = []
    _num(True, 'a', probs)
    _num(None, 'b', probs)
    case('_num rejects bool and None', len(probs) == 2)

    probs = []
    nums = check_series(['a', 'b'], [1], 'categories', 'chart', probs)
    case('check_series flags length mismatch', len(probs) == 1 and nums == [1.0])

    obj = {'cats': ['a', 'b'], 'vals': ['3', '4']}
    probs = []
    check_axis(obj, 'cats', 'vals', 'axis', probs)
    case('check_axis normalises in place', obj['vals'] == [3.0, 4.0] and not probs)

    probs = []
    check_dict_list({'rows': [{'a': 1}, 'oops']}, 'rows', probs)
    case('check_dict_list flags non-object items', len(probs) == 1)

    prs, blank = new_presentation()
    case('presentation is 16:9', round(prs.slide_width / 914400, 3) == SW and round(prs.slide_height / 914400, 3) == SH)
    s = prs.slides.add_slide(blank)
    slide_title(s, 'Title', 'Subtitle')
    footer(s, 'Footer')
    caption(s, 'caption text')
    add_table(s, ['A', 'B'], [[1, 2], [3, 4]])
    add_chart(s, XL_CHART_TYPE.PIE, ['a', 'b'], [('Series', [1, 2])], 'Chart')
    buf = io.BytesIO()
    prs.save(buf)
    buf.seek(0)
    prs2 = Presentation(buf)
    charts = sum(1 for sl in prs2.slides for sh in sl.shapes if sh.has_chart)
    case('saved deck reopens with its native chart', len(prs2.slides) == 1 and charts == 1)

    s = prs.slides.add_slide(blank)
    tbl = add_table(s, ['A', 'B'], [[1, 2], [3, 4], [5, 6]], max_rows=2)
    texts = [tbl.cell(r, 1).text for r in range(len(tbl.rows))]
    case('max_rows truncates with a notice row', len(tbl.rows) == 4 and 'items in total' in texts[-1])

    failed = 0
    for nm, ok in cases:
        failed += 0 if ok else 1
        print(('[PASS] ' if ok else '[FAIL] ') + nm)
    print('selftest %d cases, %d failed' % (len(cases), failed))
    return 1 if failed else 0


def main(argv):
    if len(argv) == 2 and argv[1] == '--selftest':
        return selftest()
    print('Usage: python ppt_kit.py --selftest')
    return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
