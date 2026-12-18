#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Art document -> PPT generator (native charts + real colour swatches, editable in PowerPoint / WPS)

Usage:
    python build_art_ppt.py <data.json> [output.pptx]
    python build_art_ppt.py --selftest

Dependency:
    pip install python-pptx>=0.6.21

Design principles:
  1. JSON only, never invents content - a section with no data is skipped as a
     whole and recorded on the "next steps and open items" page
  2. Charts are native python-pptx charts, not screenshots - data and styles stay
     editable in PowerPoint after generation
  3. The palette page fills cells with real hex colours, picking a contrasting
     text colour so every swatch stays readable
  4. The style anchor page must include the "taboos" row; it cannot be omitted

Shared base lives in ppt_kit.py in this directory (do not edit a copy; sync by
hash when anything changes).
"""

import io
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE

import ppt_kit as K
from ppt_kit import (DataError, SH, SW, C_MUTED, C_TEXT, C_WHITE, add_chart, add_table,
                     caption, check_dict_list, check_meta, footer, new_page, new_presentation,
                     para, run_cli)

# Layout parameters for this script (teal accent, distinct from other modules in this pack)
K.configure(
    accent=RGBColor(0x1F, 0x6F, 0x6B),
    title_color=RGBColor(0x1B, 0x32, 0x30),
    header_bg=RGBColor(0x1F, 0x6F, 0x6B),
    band_bg=RGBColor(0xED, 0xF5, 0xF4),
    title_y=0.4,
    title_size=25,
    bar_y=1.2,
    table_y=1.6,
    chart_y=1.6,
    chart_bottom_margin=1.4,
    caption_y=SH - 1.28,
    footer_y=SH - 0.58,
    footer_h=0.32,
)
C_ACCENT = K.C_ACCENT
C_TITLE = K.C_TITLE


def _hex_to_rgb(s):
    """'#RRGGBB' / 'RRGGBB' -> RGBColor; invalid input returns None."""
    if not isinstance(s, str):
        return None
    t = s.strip().lstrip('#')
    if len(t) != 6:
        return None
    try:
        return RGBColor.from_string(t.upper())
    except Exception:
        return None


def _contrast_text(s):
    """Choose white or dark text from the swatch luminance so hex labels stay readable."""
    c = _hex_to_rgb(s)
    if c is None:
        return None
    lum = 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]
    return C_WHITE if lum < 140 else C_TEXT


def _chip_fill(txt, row, col):
    """Fill a real swatch colour only in the "Hex" column of the palette page."""
    return _hex_to_rgb(txt) if col == 1 else None


def _cap(y, row_h):
    """How many data rows fit in the available vertical space (header row included).

    Without a cap, a long list pushes the table off the canvas (measured: 30 issues
    produced a 10.54-inch table on a 7.5-inch canvas) while the run still reports
    success - the hardest class of defect to notice.
    """
    avail = K.CONFIG['caption_y'] - y
    return max(1, int(avail / row_h) - 1)


def _footer_text(data):
    meta = data.get('meta', {})
    n_next = len(data.get('next') or [])
    return 'Version %s | %s | %s / %s | open items: %d' % (
        meta.get('version', 'v1'), meta.get('date', 'not stated'),
        meta.get('resolution', 'not stated'), meta.get('platform', 'not stated'), n_next)


DOC_KINDS = ('style-proposal', 'review-report', 'asset-inventory', 'spec-and-budget')
# Four legacy Chinese literals accepted as aliases (v1.0 contract); mapped to the slugs above.
_LEGACY_DOC_KINDS = {
    '\u98ce\u683c\u63d0\u6848': 'style-proposal',
    '\u8bc4\u5ba1\u62a5\u544a': 'review-report',
    '\u8d44\u4ea7\u6e05\u5355': 'asset-inventory',
    '\u89c4\u683c\u4e0e\u9884\u7b97': 'spec-and-budget',
}


def _doc_kind(value):
    """Normalise meta.doc_type to a slug; return None when unsupported."""
    kind = str(value or '').strip()
    if kind in DOC_KINDS:
        return kind
    return _LEGACY_DOC_KINDS.get(kind)


def _default_out_name(data):
    """Default output name follows the four document kinds decided by meta.doc_type."""
    meta = data.get('meta') or {}
    kind = _doc_kind(meta.get('doc_type')) or DOC_KINDS[0]
    return '%s-art-%s.pptx' % (meta.get('project', 'art'), kind)


def coerce(data):
    """Validate and normalise data. Missing sections are skipped; invalid values are
    listed item by item and block generation."""
    p = []
    if not isinstance(data, dict):
        raise DataError(['the top-level value must be a JSON object'])
    check_meta(data, p)

    for key in ('anchors', 'palette', 'luminance', 'assets', 'batches', 'gaps'):
        check_dict_list(data, key, p)

    # next is an array of strings, not an array of objects
    nxt = data.get('next')
    if nxt is not None:
        if not isinstance(nxt, (list, tuple)):
            p.append('next: expected an array, got %s' % type(nxt).__name__)
        else:
            for i, x in enumerate(nxt):
                if not isinstance(x, str):
                    p.append('next[%d]: expected a string, got %s' % (i, type(x).__name__))

    for key in ('palette', 'assets', 'batches'):
        rows = data.get(key)
        if not isinstance(rows, (list, tuple)):
            continue
        w = {'palette': 'hex value', 'assets': 'count', 'batches': 'count'}[key]
        for i, x in enumerate(rows):
            if not isinstance(x, dict):
                continue
            v = x.get('count' if key != 'palette' else 'hex')
            if key == 'palette':
                if v is not None and _hex_to_rgb(v) is None:
                    p.append('palette[%d].hex: expected #RRGGBB, got %r' % (i, v))
            else:
                if v is None:
                    p.append('%s[%d].count: missing %s' % (key, i, w))
                elif isinstance(v, bool) or not isinstance(v, (int, float)):
                    try:
                        x['count'] = float(str(v).strip())
                    except ValueError:
                        p.append('%s[%d].count: expected a number, got %r' % (key, i, v))

    rv = data.get('review')
    if rv is not None and not isinstance(rv, dict):
        p.append('review: expected an object')
    elif isinstance(rv, dict):
        check_dict_list(rv, 'issues', p, 'review.issues')

    meta = data.get('meta')
    if isinstance(meta, dict) and meta.get('accent'):
        c = _hex_to_rgb(meta['accent'])
        if c is None:
            p.append('meta.accent: expected #RRGGBB, got %r' % meta['accent'])
    if isinstance(meta, dict) and meta.get('doc_type') not in (None,) and _doc_kind(meta.get('doc_type')) is None:
        p.append('meta.doc_type: expected one of %s, got %r' % ('/'.join(DOC_KINDS), meta['doc_type']))
    return data, p


def build(data):
    data, problems = coerce(data)
    if problems:
        raise DataError(problems)
    # Set the accent here, not inside coerce: a validation helper should have no
    # side effects, or a previous accent leaks into the next call in the same process
    _acc = _hex_to_rgb((data.get('meta') or {}).get('accent') or '')
    K.configure(accent=_acc or RGBColor(0x1F, 0x6F, 0x6B))
    prs, blank = new_presentation()
    meta = data.get('meta', {})
    skipped = []
    foot = _footer_text(data)

    # 1 Cover
    s = prs.slides.add_slide(blank)
    tf = K.txbox(s, 1.1, 2.15, SW - 2.2, 3.2)
    para(tf, '%s - Art Style Proposal' % meta.get('project', 'Untitled project'), size=40, bold=True,
         color=C_TITLE, first=True, space_after=10)
    para(tf, '%s | %s | %s' % (meta.get('resolution', '-'), meta.get('platform', '-'),
                               meta.get('version', 'v1')), size=14, color=C_MUTED, space_after=18)
    para(tf, meta.get('tagline', '(no one-line style positioning provided)'), size=17, color=C_ACCENT, space_after=8)
    K.accent_bar(s, 1.1, 1.95, 1.6, 0.07)
    footer(s, foot)

    # 2 Style anchors
    an = data.get('anchors') or []
    if an:
        s = new_page(prs, blank, 'Style anchors', 'Copied verbatim from the confirmed document; the "Taboos" row is mandatory')
        add_table(s, ['Item', 'Content'], [[a.get('item', ''), a.get('value', '')] for a in an],
                  col_w=[1, 3], font_size=12.5, row_h=0.42, max_rows=_cap(1.6, 0.42))
        caption(s, data.get('anchors_note', 'Style anchors are the single source of style; every later deliverable and review is based on them.'))
        footer(s, foot)
    else:
        skipped.append('Style anchors')

    # 3 Colour palette (real swatches)
    pal = data.get('palette') or []
    if pal:
        s = new_page(prs, blank, 'Colour palette', 'Hex values go straight into the spec document; never eyeball them')
        rows = [[p.get('name', ''), p.get('hex', ''), p.get('usage', ''), p.get('luminance', '')]
                for p in pal]
        add_table(s, ['Name', 'Hex', 'Usage', 'Luminance band'], rows,
                  col_w=[1, 1, 2, 0.8], font_size=11.5, row_h=0.38,
                  cell_fill=_chip_fill, cell_color=lambda txt, c: _contrast_text(txt) if c == 1 else None,
                  max_rows=_cap(1.6, 0.38))
        caption(s, data.get('palette_note', 'Subject and background luminance must differ by at least 2 bands, or they blur at thumbnail size.'))
        footer(s, foot)
    else:
        skipped.append('Colour palette')

    # 4 Luminance ladder
    lum = data.get('luminance') or []
    if lum:
        s = new_page(prs, blank, 'Luminance ladder', 'Luminance matters more for readability than hue')
        add_table(s, ['Level', 'Luminance range', 'Usage'],
                  [[x.get('level', ''), x.get('range', ''), x.get('usage', '')] for x in lum],
                  col_w=[1, 1, 3], font_size=12, row_h=0.4, max_rows=_cap(1.6, 0.4))
        caption(s, data.get('luminance_note', 'Convert the result to greyscale: subject and background must still separate for the ladder to pass.'))
        footer(s, foot)
    else:
        skipped.append('Luminance ladder')

    # 5 Asset inventory
    ast = data.get('assets') or []
    if ast:
        s = new_page(prs, blank, 'Asset inventory', 'Grouped by category with full spec and atlas grouping')
        rows = [[a.get('category', ''), a.get('count', ''), a.get('priority', ''),
                 a.get('spec', ''), a.get('group', '')] for a in ast]
        add_table(s, ['Category', 'Count', 'Priority', 'Spec highlights', 'Atlas group'], rows,
                  col_w=[0.9, 0.6, 0.7, 2.0, 1.2], font_size=11, row_h=0.36,
                  max_rows=_cap(1.6, 0.36))
        caption(s, data.get('assets_note', 'Assets shown on screen together share one atlas so the first screen never loads unrelated resources.'))
        footer(s, foot)
    else:
        skipped.append('Asset inventory')

    # 6 Asset count distribution (pie chart)
    if ast:
        s = new_page(prs, blank, 'Asset count distribution', 'Which category carries most of the production load')
        add_chart(s, XL_CHART_TYPE.PIE, [a.get('category', '') for a in ast],
                  [('Asset count', [a.get('count') or 0 for a in ast])],
                  'Share of assets by category', pct_labels=True, legend=True)
        caption(s, data.get('assets_chart_note', 'Whichever category has the most assets should have its spec and anchor fixed first.'))
        footer(s, foot)

    # 7 Production batch plan (bar chart + table)
    ba = data.get('batches') or []
    if ba:
        s = new_page(prs, blank, 'Production batch plan', 'Settle the anchor first, then batch; batch 1 ships only 1-2 images')
        add_chart(s, XL_CHART_TYPE.BAR_CLUSTERED, [b.get('batch', '') for b in ba],
                  [('Batch count', [b.get('count') or 0 for b in ba])],
                  'Planned output per batch', legend=False, h=2.6,
                  accent_series=True)
        rows = [[b.get('batch', ''), b.get('content', ''), b.get('count', ''),
                 b.get('goal', '')] for b in ba]
        add_table(s, ['Batch', 'Content', 'Count', 'Purpose'], rows,
                  y=4.4, col_w=[0.7, 3, 0.6, 1.7], font_size=10.5, row_h=0.3,
                  max_rows=_cap(4.4, 0.3))
        caption(s, data.get('batches_note', 'Batch 1 is the baseline; do not mass-produce later batches before it is approved.'))
        footer(s, foot)
    else:
        skipped.append('Production batch plan')

    # 8 Gap list
    gp = data.get('gaps') or []
    if gp:
        s = new_page(prs, blank, 'Gap list', 'Every P0 must state what it blocks')
        rows = [[g.get('asset', ''), g.get('category', ''), g.get('priority', ''),
                 g.get('blocks', ''), g.get('status', '')] for g in gp]
        add_table(s, ['Asset', 'Category', 'Priority', 'Blocks', 'Status'], rows,
                  col_w=[1.4, 0.8, 0.6, 1.6, 0.8], font_size=11, row_h=0.36,
                  max_rows=_cap(1.6, 0.36))
        caption(s, data.get('gaps_note', 'Priority follows gameplay dependency only, not how good it looks.'))
        footer(s, foot)
    else:
        skipped.append('Gap list')

    # 9 Review verdict and rework items
    rv = data.get('review') or {}
    if rv:
        s = new_page(prs, blank, 'Review verdict and rework items', 'Verdict tiers: pass / minor fix / redo')
        tf = K.txbox(s, 0.7, 1.5, SW - 1.4, 0.9)
        para(tf, 'Overall verdict: %s' % rv.get('verdict', '-'), size=15, bold=True,
             color=C_ACCENT, first=True, space_after=3)
        if rv.get('summary'):
            para(tf, rv['summary'], size=12.5, color=C_TEXT, space_after=0)
        issues = rv.get('issues') or []
        if issues:
            rows = [[x.get('asset', ''), x.get('issue', ''), x.get('fix', ''),
                     x.get('priority', '')] for x in issues]
            add_table(s, ['Asset', 'Issue', 'Concrete fix', 'Priority'], rows,
                      y=2.6, col_w=[1.2, 1.6, 2.2, 0.6], font_size=10.5, row_h=0.34,
                      max_rows=_cap(2.6, 0.34))
        caption(s, 'If you cannot state a concrete fix it is not an issue; style judgements must cite the style anchor.')
        footer(s, foot)

    # 10 Next steps and open items
    nx = data.get('next') or []
    s = new_page(prs, blank, 'Next steps and open items', 'Do not start work until these are settled')
    tf = K.txbox(s, 0.7, 1.6, SW - 1.4, 4.0)
    if nx:
        for i, t in enumerate(nx):
            para(tf, '- %s' % t, size=13, color=C_TEXT, first=(i == 0), space_after=8)
    else:
        para(tf, 'No open items for this round.', size=14, first=True)
    if skipped:
        para(tf, 'WARNING: these sections had no data and were left out of the deck; fill them and rebuild: %s' % '; '.join(skipped),
             size=11.5, color=K.C_WARN, space_after=0)
    footer(s, foot)

    return prs, skipped


# ---------- Self-test ----------
def _fixture():
    """Small complete fixture covering all ten pages (fictional demo data)."""
    return {
        'meta': {'project': 'Moonlit Melon Field', 'tagline': 'Ink silhouette + warm lantern accent',
                 'resolution': '720x1280 portrait', 'platform': 'Douyin mini game',
                 'version': 'v1', 'date': '2026-12-18', 'accent': '#C97B3A',
                 'doc_type': 'style-proposal'},
        'anchors': [{'item': 'Art style', 'value': 'Ink-wash silhouette'},
                    {'item': 'Taboo', 'value': 'No gradients, no realistic anatomy'}],
        'palette': [{'name': 'Lantern', 'hex': '#C97B3A', 'usage': 'Lantern, interaction', 'luminance': 'High'},
                    {'name': 'Ink', 'hex': '#2B3A44', 'usage': 'Body colour', 'luminance': 'Mid-low'}],
        'luminance': [{'level': 'Highlight', 'range': '80-95', 'usage': 'Lantern, water glints'}],
        'assets': [{'category': 'Character', 'count': 6, 'priority': 'P0', 'spec': '256x256 PNG alpha', 'group': 'char_atlas'},
                   {'category': 'UI', 'count': 12, 'priority': 'P0', 'spec': '9-slice, 24px margin', 'group': 'ui_atlas'}],
        'batches': [{'batch': 'Batch 1', 'content': '1 hero + 1 monster base', 'count': 2, 'goal': 'Settle anchor'}],
        'gaps': [{'asset': 'char_hero_idle', 'category': 'Character', 'priority': 'P0',
                  'blocks': 'Core loop acceptance', 'status': 'Not started'}],
        'review': {'verdict': 'Minor fix', 'summary': '9 pass, 5 minor fix, 1 redo',
                   'issues': [{'asset': 'ui_btn_primary', 'issue': 'Edge glow pixels',
                               'fix': 'Rebuild without outer glow', 'priority': 'P0'}]},
        'next': ['Produce batch 1 base images', 'Pending: whether tiles must be seamless'],
    }


def selftest():
    """Run contract and end-to-end checks on in-memory fixtures; exit code 0 pass / 1 fail."""
    cases = []

    def case(name, ok):
        cases.append((name, bool(ok)))

    good = _fixture()
    case('valid fixture passes validation', coerce(_fixture())[1] == [])

    bad = _fixture()
    bad['meta']['accent'] = '#XYZ'
    probs = coerce(bad)[1]
    case('bad meta.accent is reported', any('meta.accent' in x for x in probs))

    bad = _fixture()
    bad['meta']['doc_type'] = 'Style Proposal'
    case('unknown doc_type is reported', any('doc_type' in x for x in coerce(bad)[1]))

    bad = _fixture()
    bad['palette'][0]['hex'] = 'red'
    case('bad palette hex is reported', any('palette[0].hex' in x for x in coerce(bad)[1]))

    bad = _fixture()
    bad['assets'][0]['count'] = 'many'
    case('non-numeric count is reported', any('assets[0].count' in x for x in coerce(bad)[1]))

    ok_data = _fixture()
    ok_data['assets'][0]['count'] = '12'
    probs = coerce(ok_data)[1]
    case('numeric string count is normalised', probs == [] and ok_data['assets'][0]['count'] == 12.0)

    bad = _fixture()
    bad['next'] = [1]
    case('non-string next item is reported', any('next[0]' in x for x in coerce(bad)[1]))

    prs, skipped = build(_fixture())
    case('full fixture builds 10 pages', len(prs.slides) == 10)
    charts = [sh.chart.chart_type for sl in prs.slides for sh in sl.shapes if sh.has_chart]
    case('pie + bar charts are native charts', charts == [XL_CHART_TYPE.PIE, XL_CHART_TYPE.BAR_CLUSTERED])

    pal_tbl = [sh.table for sh in prs.slides[2].shapes if sh.has_table][0]
    swatch = pal_tbl.cell(1, 1).fill.fore_color.rgb
    case('palette page uses the real hex swatch', swatch == RGBColor(0xC9, 0x7B, 0x3A))

    buf = io.BytesIO()
    prs.save(buf)
    buf.seek(0)
    reopened = Presentation(buf)
    case('generated deck reopens cleanly', len(reopened.slides) == 10)

    mini = {'meta': {'project': 'Demo'}, 'anchors': [{'item': 'Art style', 'value': 'Ink'}]}
    prs2, skipped2 = build(mini)
    case('missing sections are skipped and listed',
         len(prs2.slides) == 3 and 'Colour palette' in skipped2 and 'Gap list' in skipped2)

    case('legacy doc_type maps to slug',
         _doc_kind('\u98ce\u683c\u63d0\u6848') == 'style-proposal'
         and _default_out_name(_fixture()) == 'Moonlit Melon Field-art-style-proposal.pptx')

    try:
        build({'meta': {'accent': 'oops'}})
        case('DataError raised on invalid data', False)
    except DataError:
        case('DataError raised on invalid data', True)

    failed = 0
    for nm, ok in cases:
        failed += 0 if ok else 1
        print(('[PASS] ' if ok else '[FAIL] ') + nm)
    print('selftest %d cases, %d failed' % (len(cases), failed))
    return 1 if failed else 0


def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--selftest':
        return selftest()
    run_cli(build, _default_out_name, __doc__)


if __name__ == '__main__':
    sys.exit(main())
