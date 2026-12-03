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
    return s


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
    from cv4 import agent_rows
    rows = agent_rows(cid)
    helpers = []
    shorts_en, shorts_fa = [], []
    for i, (name, fa_name, fa_short, plain, fa_plain) in enumerate(rows):
        hid = cfg['helpers'][i][0] if i < len(cfg['helpers']) else ('agent%s' % i)
        helpers.append([hid, name, fa_name, plain, fa_plain])
        shorts_en.append(short(name))
        shorts_fa.append(fa_short)
    cfg['helpers'] = helpers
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


def wire_lang_and_agents(h, helpers):
    """Sync language with the parent landing page, and keep only the real agents."""
    old = "const state = {lang:'en', card:0, tool:null, chat:false, agent:'sales', dialog:null, process:false, step:0};"
    new = (
        "const state = {lang:'en', card:0, tool:null, chat:false, agent:" + repr(helpers[0][0]) + ", dialog:null, process:false, step:0};\n"
        "  (function syncLang(){ let lang='en'; try { const q=new URLSearchParams(location.search).get('lang');"
        " if(q==='fa'||q==='en') lang=q; else if(window.parent&&window.parent!==window){ const pl=window.parent.document&&window.parent.document.documentElement.lang; if(pl==='fa'||pl==='en') lang=pl; } } catch(e) {}"
        " state.lang=lang; document.documentElement.lang=lang; document.documentElement.dir=lang==='fa'?'rtl':'ltr'; })();"
    )
    if old not in h:
        raise SystemExit('state init not found')
    h = h.replace(old, new, 1)
    h = h.replace("helpers.find(row=>row[0]===id) || helpers[5]", "helpers.find(row=>row[0]===id) || helpers[0]")
    hook_js = (
        "window.SalesmateSetLang=function(lang){ if(lang!=='en'&&lang!=='fa')return;"
        " state.lang=lang; document.documentElement.lang=lang; document.documentElement.dir=lang==='fa'?'rtl':'ltr';"
        " if(typeof render==='function') render(); if(window.SalesmatePanels&&window.SalesmatePanels.refresh) window.SalesmatePanels.refresh(); };"
    )
    # inject just before the last IIFE close of the workspace script
    marker = "  window.SalesmateWorkspace = "
    if marker not in h and "})();" in h:
        # append before last </script> in file
        idx = h.rfind("</script>")
        h = h[:idx] + hook_js + "\n" + h[idx:]
    else:
        # try to place at end of last script by replacing a unique trailer
        trailer = "})();\n    </script>"
        # more reliable: insert before the final })(); of the last script
        last = h.rfind("})();")
        if last < 0:
            raise SystemExit('no IIFE close to hook lang')
        h = h[:last] + hook_js + "\n" + h[last:]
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
        h = h.replace('${esc(info.company)}', '${esc(local(info.company))}', 1)
        h = h.replace("fact.textContent=summary.customer+' · '+summary.requestId;",
                      "fact.textContent=(Array.isArray(summary.customer)?pick(...summary.customer):summary.customer)+' · '+summary.requestId;", 1)
        h = wire_lang_and_agents(h, patched['helpers'])
        (OUT / patched['file']).write_text(h, encoding='utf-8')
    for f in sorted(OUT.glob('*.html')):
        print(f.name, f.stat().st_size)


if __name__ == '__main__':
    build()
