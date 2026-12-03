#!/usr/bin/env python3
"""Build the v4 mockups (Paper theme, per-circle tonality) (SalesMate example + four circle OS previews) into ../mockups/."""
import copy, json, re
from pathlib import Path
import bm_base as b
from mock_common import honesty_patch, set_purpose
from verticals import BW, GM, RV, CL
from tones import cl_from_bw
from content import MOCK_LABEL, agents as mvp_agents, circle
import tones_v4

OUT = Path(__file__).resolve().parent.parent / 'mockups'
TONE_FROM = {'brand-world.html': 'marketing-branding.html', 'go-to-market.html': 'customer-support.html', 'revenue-model.html': 'artist-studio.html'}

# Official preview label, plus the honesty line already used on the landing pages.
PURPOSE = (
    MOCK_LABEL[0] + ' Scripted preview with invented sample records. Not working software, and not a product you can log into today.',
    MOCK_LABEL[1] + ' پیش‌نمایش از پیش نوشته‌شده با رکوردهای نمونهٔ ساختگی. نرم‌افزار کارکننده نیست و محصولی نیست که امروز بتوانید وارد آن شوید.',
)

FILE = {
    'gm': 'first-harbour.html',
    'bw': 'brand-world.html',
    'cl': 'kingdom.html',
    'rv': 'civilization.html',
}


def tone_css(old_file, page):
    if page == 'cl':
        old_page, css = b.MOCKUP_TONES[TONE_FROM['brand-world.html']]
        return cl_from_bw(re.sub(r'data-page=%s\b' % old_page, 'data-page=cl', css))
    old_page, css = b.MOCKUP_TONES[TONE_FROM[old_file]]
    return re.sub(r'data-page=%s\b' % old_page, 'data-page=%s' % page, css)


def short(name):
    # "The Miss-It Survey · clustering agent" -> "Miss-It Survey"
    s = name.split('·')[0].strip()
    if s.lower().startswith('the '):
        s = s[4:]
    return s[:28]


def patch_cfg(cfg, cid):
    cfg = copy.deepcopy(cfg)
    c = circle(cid)
    cfg['file'] = FILE[cid]
    cfg['title'] = f"{c['name']} · {MOCK_LABEL[0]}"
    cfg['description'] = PURPOSE[0]
    cfg['short'] = c['name'] + ' OS'
    cfg['short_fa'] = c['name_fa']
    cfg['workspace_label'] = (f"Alia Flow · {c['name']}", f"Alia Flow · {c['name_fa']}")
    cfg['workspace_title'] = (c['purpose_line'], c['purpose_line_fa'])
    cfg['workspace_purpose'] = PURPOSE
    cfg['dock'] = (f"{c['name']} tools", f"ابزارهای {c['name_fa']}")
    roster = mvp_agents(cid)
    helpers = list(cfg['helpers'])
    for i, h in enumerate(helpers):
        if i < len(roster):
            a = roster[i]
            # Keep the tool id (h[0]); show the library agent name; use the plain line as the helper description.
            helpers[i] = [h[0], a['name'], a['name'], a.get('plain') or a['name'], a.get('plain') or a['name']]
        else:
            helpers[i] = [h[0],
                          'Preview seat (not an MVP agent)',
                          'صندلی پیش‌نمایش (عامل حداقل نیست)',
                          'This seat is only in the scripted preview. It is not one of the library agents in the minimum set.',
                          'این صندلی فقط در پیش‌نمایش از پیش نوشته‌شده است. یکی از عامل‌های کتابخانه در مجموعهٔ حداقل نیست.']
    cfg['helpers'] = helpers
    shorts_en, shorts_fa = [], []
    for i in range(len(cfg.get('shortNames') or [])):
        if i < len(roster):
            shorts_en.append(short(roster[i]['name']))
            shorts_fa.append(short(roster[i]['name']))
        else:
            shorts_en.append('Preview')
            shorts_fa.append('پیش‌نمایش')
    if shorts_en:
        cfg['shortNames'] = shorts_en
        cfg['shortFa'] = shorts_fa
    return cfg


def to_paper(html, page):
    """Default the mockup to the Paper theme and swap in the v4 tonality for this page."""
    html = html.replace('data-theme="emerald"', 'data-theme="paper"', 1)
    pat = re.compile(r':root\[data-page=%s\]\[data-theme=paper\]\s*\{[^}]*\}' % page)
    if not pat.search(html):
        raise SystemExit('paper block not found for ' + page)
    html = pat.sub(lambda m: tones_v4.mock_block(page).rstrip(), html, count=1)
    bot = re.compile(r':root\[data-page=%s\]\[data-theme=paper\] \.bot-blue\{[^}]*\}' % page)
    h = tones_v4.TONES[page]['head']
    html = bot.sub(lambda m: ':root[data-page=%s][data-theme=paper] .bot-blue{--head:linear-gradient(180deg,%s,%s);--eyes:%s}' % (page, h[0], h[1], tones_v4.TONES[page]['solid']), html, count=1)
    return html


def scrub(h):
    """Visitor wording inside the preview: no internal terms."""
    import re
    pairs = [
        ('Preview seat (not an MVP agent)', 'Open seat (not set up in this preview)'),
        ('صندلی پیش‌نمایش (عامل حداقل نیست)', 'صندلی خالی (در این پیش‌نمایش راه‌اندازی نشده)'),
        ('This seat is only in the scripted preview. It is not one of the library agents in the minimum set.', 'This seat only exists in the scripted preview. It is not set up here.'),
        ('این صندلی فقط در پیش‌نمایش از پیش نوشته‌شده است. یکی از عامل‌های کتابخانه در مجموعهٔ حداقل نیست.', 'این صندلی فقط در پیش‌نمایش از پیش نوشته‌شده وجود دارد و در اینجا راه‌اندازی نشده است.'),
        ('maker:"Library (sample)"', 'maker:"Sample provider"'),
        ('Landing page and demand test', 'Landing page and first-interest check'),
        ('صفحهٔ فرود و آزمون تقاضا', 'صفحهٔ فرود و بررسی علاقهٔ نخست'),
        ('An offer and a test of demand', 'An offer and a check of interest'),
        ('یک پیشنهاد و آزمون تقاضا', 'یک پیشنهاد و بررسی علاقه'),
        (' in this library card,', ''),
    ]
    for a, b_ in pairs:
        h = h.replace(a, b_)
    h = re.sub(r'w\("Library (\w+)","([^"]*?) کتابخانه"\)', r'w("Shared \1","\2 مشترک")', h)
    h = re.sub(r'در این کارت کتابخانه،? ?', '', h)
    return h


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    raw = b.SRC.read_text(encoding='utf-8')
    html = b.apply_page_tones(raw, 'sm', None)
    html = html.replace('<title>SalesMate · Interface reference</title>',
                        f'<title>SalesMate · {MOCK_LABEL[0]}</title>', 1)
    html = honesty_patch(html)
    html = set_purpose(html,
                       MOCK_LABEL[0] + ' Secondary example, with invented sample records and scripted replies. Not connected to a live system.',
                       MOCK_LABEL[1] + ' نمونهٔ فرعی، با رکوردهای ساختگی و پاسخ‌های از پیش نوشته‌شده. به هیچ سامانهٔ زنده‌ای وصل نیست.')
    html = html.replace('data-theme="emerald"', 'data-theme="paper"', 1)
    for cfg, page in ((GM, 'gm'), (BW, 'bw'), (CL, 'cl'), (RV, 'rv')):
        old_file = cfg['file']
        patched = patch_cfg(cfg, page)
        h = b.apply_vertical(raw, patched)
        h = b.apply_page_tones(h, page, tone_css(old_file, page))
        h = honesty_patch(h)
        h = set_purpose(h, *PURPOSE)
        h = to_paper(h, page)
        h = scrub(h)
        (OUT / patched['file']).write_text(h, encoding='utf-8')
    for f in sorted(OUT.glob('*.html')):
        print(f.name, f.stat().st_size)


if __name__ == '__main__':
    build()
