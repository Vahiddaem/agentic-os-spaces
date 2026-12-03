#!/usr/bin/env python3
"""Build the four v2 mockups into ../mockups/ (SalesMate example + Brand World, Go-to-Market, Revenue Model)."""
import re, sys
from pathlib import Path
import bm_base as b
from mock_common import honesty_patch, set_purpose
from verticals import BW, GM, RV, CL
from tones import cl_from_bw

OUT = Path(__file__).resolve().parent.parent / 'mockups'
RENAME = {'mb': 'bw', 'cs': 'gm', 'as': 'rv'}
TONE_FROM = {'brand-world.html': 'marketing-branding.html', 'go-to-market.html': 'customer-support.html', 'revenue-model.html': 'artist-studio.html'}

SM_PURPOSE = ('Example of a vertical OS: interactive mockup with invented sample records and scripted replies. Not connected to a live system.',
              'نمونه‌ای از یک سامانهٔ عمودی: پیش‌نمایش تعاملی با رکوردهای ساختگی و پاسخ‌های از پیش نوشته‌شده. به هیچ سامانهٔ زنده‌ای وصل نیست.')


def tone_css(fname, page):
    if page == 'cl':
        old_page, css = b.MOCKUP_TONES[TONE_FROM['brand-world.html']]
        return cl_from_bw(re.sub(r'data-page=%s\b' % old_page, 'data-page=cl', css))
    old_page, css = b.MOCKUP_TONES[TONE_FROM[fname]]
    return re.sub(r'data-page=%s\b' % old_page, 'data-page=%s' % page, css)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    raw = b.SRC.read_text(encoding='utf-8')
    # SalesMate: the original interface, with only the honesty patches
    html = b.apply_page_tones(raw, 'sm', None)
    html = html.replace('<title>SalesMate · Interface reference</title>',
                        '<title>SalesMate · example vertical OS (interactive mockup)</title>', 1)
    html = honesty_patch(html)
    html = set_purpose(html, *SM_PURPOSE)
    (OUT / 'salesmate.html').write_text(html, encoding='utf-8')
    for cfg, page in ((GM, 'gm'), (BW, 'bw'), (CL, 'cl'), (RV, 'rv')):
        h = b.apply_vertical(raw, cfg)
        h = b.apply_page_tones(h, page, tone_css(cfg['file'], page))
        h = honesty_patch(h)
        (OUT / cfg['file']).write_text(h, encoding='utf-8')
    for f in sorted(OUT.glob('*.html')):
        print(f.name, f.stat().st_size)


if __name__ == '__main__':
    build()
