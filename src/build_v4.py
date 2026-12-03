#!/usr/bin/env python3
"""Build landing v4 into /workspace/by-hand/landing-v4/. Not published. Copy speaks to the visitor."""
import json, shutil
from pathlib import Path
from html import escape as esc
from ui import L, attr
import content as C
import cv4 as V
import tones_v4

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

PAGES = [
    ('hub', 'index.html', ('Alia Flow', 'Alia Flow')),
    ('gm', 'first-harbour.html', None),
    ('bw', 'brand-world.html', None),
    ('cl', 'kingdom.html', None),
    ('rv', 'civilization.html', None),
]
FILE_OF = {k: f for k, f, _ in PAGES}


def name_pair(cid):
    c = C.circle(cid)
    return (c['name'], c['name_fa'])


def t(pair):
    return L(*pair)


def head(title, desc, page):
    return f'''<!doctype html>
<html lang="en" dir="ltr" data-theme="paper" data-page="{page}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{esc(desc)}">
<title>{esc(title)}</title>
<link rel="icon" href="data:,">
<link rel="stylesheet" href="shared.css">
</head>
<body>
'''


def bot(cls=''):
    return f'<span class="bot-face bot-blue {cls}" aria-hidden="true"><i></i><i></i></span>'


def shaped(kind, inner, cls='', tag='div', extra=''):
    """SalesMate polygon surface (cut-card / cut-board / cut-bar) with a drop-shadow outline."""
    return f'<{tag} class="sh {cls}" {extra}><span class="sh-bg" aria-hidden="true"><i class="cut-{kind}"></i></span>{inner}</{tag}>'


def header(cur):
    links = []
    for k, f, lab in PAGES:
        label = ('Alia Flow', 'Alia Flow') if k == 'hub' else name_pair(k)
        links.append('<a href="%s"%s>%s</a>' % (f, ' aria-current="page"' if k == cur else '', t(label)))
    return f'''<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html">{bot()}<span class="brand-txt"><b>Alia Flow</b><small>{t(C.SLOGAN)}</small></span></a>
    <nav class="nav" aria-label="Pages">{''.join(links)}</nav>
    <div class="chrome">
      <div class="seg" role="group" aria-label="Language"><button type="button" data-lang-set="en" aria-pressed="true">EN</button><button type="button" data-lang-set="fa">فا</button></div>
      <a class="btn btn-sm primary cut" data-cut="btn" href="#apply" data-apply="header">{t(V.WITH_US['cta'])}</a>
    </div>
  </div>
</header>
<main>
'''


def sec(id_, kicker, title, intro, body, cls=''):
    k = f'<span class="kicker">{t(kicker)}</span>' if kicker else ''
    h = f'<h2>{t(title)}</h2>' if title else ''
    i = f'<p class="intro">{t(intro)}</p>' if intro else ''
    return f'<section class="sec {cls}" id="{id_}"><div class="wrap">{k}{h}{i}{body}</div></section>\n'


def footer():
    links = ''.join('<a href="%s">%s</a>' % (f, t(('Alia Flow', 'Alia Flow') if k == 'hub' else name_pair(k))) for k, f, _ in PAGES)
    return f'''</main>
<footer class="site-footer"><div class="wrap">
  <p><b>Alia Flow</b> · {t(C.SLOGAN)}</p>
  <p>{t(('There is no booking link. The form is your application, and we choose whom to call. Nothing is charged on these pages.', 'پیوند رزرو وجود ندارد. فرم همان درخواست شماست و ما انتخاب می‌کنیم با چه کسی تماس بگیریم. در این صفحه‌ها چیزی دریافت نمی‌شود.'))}</p>
  <p>{t(V.FAIL_SEND_FA)}</p>
  <p>{t(('The Alia Flow OS previews are scripted samples with invented records. They are not working software.', 'پیش‌نمایش‌های سامانهٔ عامل Alia Flow نمونه‌های از پیش نوشته‌شده با رکوردهای ساختگی‌اند. نرم‌افزار کارکننده نیستند.'))}</p>
  <div class="links">{links}</div>
</div></footer>
<div class="toast" id="toast" role="status" aria-live="polite" hidden></div>
<script src="shapes.js"></script>
<script src="v4.js"></script>
</body></html>
'''


def kmap(cur=None):
    items = []
    for i, cid in enumerate(C.ORDER, 1):
        c = C.circle(cid)
        cls = f'tone-{cid}' + (' is-cur' if cid == cur else '')
        cur_attr = ' aria-current="page"' if cid == cur else ''
        items.append(f'''<li class="{cls}"><a href="{FILE_OF[cid]}" data-cta="map-{cid}"{cur_attr}><span class="dot">{i}</span><span><span class="nm">{t(name_pair(cid))}</span><span class="pl">{L(c['purpose_line'], c['purpose_line_fa'])}</span></span></a></li>''')
    return f'<ol class="kmap">{"".join(items)}</ol>'


def board(cur=None):
    inner = f'''<h2>{t(('The four circles', 'چهار دایره'))}</h2>
<div class="board-tag">{bot()}<span>Alia Flow</span></div>
{kmap(cur)}'''
    return shaped('board', inner, 'board')


def tiles(cards, cls='', cut='card'):
    out = []
    for i, c in enumerate(cards, 1):
        title, body = c[0], c[1]
        dec = ''
        if len(c) > 2:
            dec = f'<p class="decides"><b>{t(V.DECIDES)}</b>{t(c[2])}</p>'
        out.append(f'<article class="cut tile {cls}" data-cut="{cut}"><span class="no">{i:02d}</span><h3>{t(title)}</h3><p>{t(body)}</p>{dec}</article>')
    return ''.join(out)


def stages(items):
    out = []
    for i, (title, body) in enumerate(items, 1):
        out.append(f'<li class="stage"><span class="num">{i}</span><h3>{t(title)}</h3><p>{t(body)}</p></li>')
    return f'<ol class="stages">{"".join(out)}</ol>'


def faq_block(items, title=('Questions people often ask', 'پرسش‌هایی که معمولاً پرسیده می‌شود')):
    bits = ''.join(f'<details><summary>{t(q)}</summary><p>{t(a)}</p></details>' for q, a in items)
    return sec('faq', ('Questions', 'پرسش‌ها'), title, None, f'<div class="faq">{bits}</div>')


def ways():
    parts = []
    for key, d, kind in (('A', V.WITH_US, 'with'), ('B', V.RUN_YOURSELF, 'run')):
        dl = ''.join(f'<div><dt>{L(r[0], r[1])}</dt><dd>{L(r[2], r[3])}</dd></div>' for r in d['rows'])
        if kind == 'with':
            btn = f'<a class="btn primary cut" data-cut="btn" href="#apply" data-apply="way-with-us" data-way="with-us">{t(d["cta"])}</a>'
        else:
            btn = f'<a class="btn cut" data-cut="btn" href="#apply" data-waitlist="way-run-yourself" data-way="run-yourself">{t(d["cta"])}</a>'
        inner = f'''<div class="chip-slot cut-chip">{t(d['badge'])}</div>
<h3>{t(d['title'])}</h3>
<p>{t(d['lead'])}</p>
<dl>{dl}</dl>
<p class="foot">{t(d['foot'])}</p>
<div class="way-actions">{btn}</div>'''
        parts.append(shaped('card', inner, 'way'))
    return f'<div class="grid g2">{"".join(parts)}</div><p class="callrule">{t(V.CALL_RULE)}</p>'


def way_select():
    opts = [('', 'Choose one…', 'یکی را انتخاب کنید…'),
            ('with-us', 'Work with us (apply for a 30-minute call)', 'کار با ما (درخواست تماس ۳۰ دقیقه‌ای)'),
            ('run-yourself', 'Run it yourself (waitlist)', 'خودتان اجرا کنید (فهرست انتظار)')]
    return ''.join('<option value="%s" %s>%s</option>' % (k, attr(en, fa), esc(en)) for k, en, fa in opts)


def form_block(vid):
    vopts = [
        ('gm', 'First Harbour (Circle 1)', 'بندر نخست (دایرهٔ ۱)'),
        ('bw', 'Brand World (Circle 2)', 'دنیای برند (دایرهٔ ۲)'),
        ('cl', 'Kingdom (Circle 3)', 'قلمرو (دایرهٔ ۳)'),
        ('rv', 'Civilization (Circle 4)', 'تمدن (دایرهٔ ۴)'),
        ('not-sure', 'Not sure yet', 'هنوز مطمئن نیستم'),
    ]
    cur = vid if vid in ('gm', 'bw', 'cl', 'rv') else 'not-sure'
    vsel = ''.join('<option value="%s"%s %s>%s</option>' % (k, ' selected' if k == cur else '', attr(en, fa), esc(en)) for k, en, fa in vopts)

    def fld(label, inner, hint=None):
        h = f'<small class="muted">{L(*hint)}</small>' if hint else ''
        return f'<label class="field"><span>{L(*label)}</span>{inner}{h}</label>'

    body = f'''<div class="apply-grid">
  <div class="apply-side">
    <h3>{L("Apply for a 30-minute call", "درخواست تماس ۳۰ دقیقه‌ای")}</h3>
    <p>{L("There is no booking link. This form is the application. We read every application and choose whom to call. A call is not guaranteed by sending the form.", "پیوند رزرو وجود ندارد. این فرم همان درخواست است. ما هر درخواست را می‌خوانیم و انتخاب می‌کنیم با چه کسی تماس بگیریم. ارسال فرم تضمینی برای تماس نیست.")}</p>
    <p>{L(*V.FAIL_SEND_FA)}</p>
    <p class="policy">{L("Nothing is charged on this page. The waitlist is free. If you apply to work with us, any engagement is agreed in writing first.", "در این صفحه چیزی دریافت نمی‌شود. فهرست انتظار رایگان است. اگر برای کار با ما درخواست دهید، هر مشارکت ابتدا مکتوب توافق می‌شود.")}</p>
  </div>
  <div class="form-card">
    <form id="signup-form" action="#" method="post" novalidate>
      <div class="fields">
        {fld(("Name", "نام"), '<input name="name" type="text" autocomplete="name" maxlength="120" required>')}
        {fld(("Email", "ایمیل"), '<input name="email" type="email" autocomplete="email" maxlength="160" required>')}
        {fld(("Company (optional)", "شرکت (اختیاری)"), '<input name="company" type="text" autocomplete="organization" maxlength="160">')}
        {fld(("Your role (optional)", "نقش شما (اختیاری)"), '<input name="role" type="text" autocomplete="organization-title" maxlength="120">')}
        {fld(("Which way in?", "از کدام راه؟"), f'<select name="way" required>{way_select()}</select>')}
        {fld(("Which circle?", "کدام دایره؟"), f'<select name="vertical">{vsel}</select>')}
      </div>
      <div style="height:14px"></div>
      {fld(("What outcome do you need, and by when?", "چه نتیجه‌ای لازم دارید و تا چه زمانی؟"),
           '<textarea name="need" maxlength="2000" rows="4"></textarea>',
           ("A few lines in your own words. Needed for an application; optional for the waitlist.",
            "چند خط با کلمات خودتان. برای درخواست لازم است؛ برای فهرست انتظار اختیاری."))}
      {fld(("When do you need it? (optional)", "کی لازم دارید؟ (اختیاری)"), '<input name="when" type="text" maxlength="120">')}
      <label class="hp" aria-hidden="true">{L("Leave blank", "خالی بگذارید")}<input name="website" type="text" tabindex="-1" autocomplete="off"></label>
      <div class="form-status" id="form-status" role="alert" aria-live="assertive" hidden></div>
      <div class="form-actions"><button class="btn primary cut" data-cut="btn" type="submit" id="submit-btn" data-en="Send" data-fa="ارسال">{L("Send", "ارسال")}</button></div>
    </form>
    <div class="thanks" id="thanks" hidden tabindex="-1" role="status">
      <h3 id="thanks-title"></h3>
      <p id="thanks-body"></p>
    </div>
  </div>
</div>'''
    return f'''<section class="sec alt" id="apply"><div class="wrap">
<span class="kicker">{L("Apply", "درخواست")}</span>
<h2>{L("Apply for a 30-minute call, or join the waitlist", "درخواست تماس ۳۰ دقیقه‌ای، یا پیوستن به فهرست انتظار")}</h2>
<p class="intro">{L("The form is the only way to ask for a call. Nothing is charged here.", "فرم تنها راه درخواست تماس است. اینجا چیزی دریافت نمی‌شود.")}</p>
<div class="cut apply" data-cut="panel" style="margin-top:36px">{body}</div>
</div></section>
'''


def pillars(items):
    lis = ''.join(f'<li><b>{i:02d}</b><span>{t(x)}</span></li>' for i, x in enumerate(items, 1))
    return f'<ul class="pillars">{lis}</ul>'


def agent_list(cid):
    rows = ''.join(f'<div class="agent"><b>{bot()}<span>{L(n, fn)}</span></b><p>{L(p, fp)}</p></div>' for n, fn, _fs, p, fp in V.agent_rows(cid))
    return f'<div class="agent-list">{rows}</div>'


def os_board(cid):
    c = C.circle(cid)
    inner = f'''<div class="board-tag">{bot()}<span>Alia Flow OS</span></div>
<p class="mock-label"><span class="tag">{L("PREVIEW", "پیش‌نمایش")}</span> {t(C.MOCK_LABEL)}</p>
<iframe title="{esc(C.MOCK_LABEL[0])}" src="{esc(c['mock'])}" loading="lazy"></iframe>
<p class="os-note">{t(V.OS_NOTE)}</p>
{agent_list(cid)}'''
    return shaped('board', inner, 'os-board')


def circle_page(cid):
    c = C.circle(cid)
    d = V.CIRC[cid]
    n = C.LEVEL_NO[cid]
    nm = name_pair(cid)
    title = f"{c['name']} · Alia Flow"
    out = [head(title, c['purpose_line'], cid), header(cid)]
    hero = f'''<section class="hero" id="top"><div class="wrap">
  <div class="hero-grid">
    <div>
      <span class="kicker">{L("Circle %d of 4 · Alia Flow" % n, "دایرهٔ %d از ۴ · Alia Flow" % n)}</span>
      <h1>{t(nm)}</h1>
      <p class="desc">{L(c['purpose_line'], c['purpose_line_fa'])}</p>
      <p class="lede">{t(d['lede'])}</p>
      <div class="actions">
        <a class="btn primary cut" data-cut="btn" href="#apply" data-apply="hero" data-call="hero">{t(V.WITH_US['cta'])} <span class="arr">→</span></a>
        <a class="btn cut" data-cut="btn" href="#how" data-cta="see-how">{L("See how it works", "ببینید چگونه کار می‌کند")} <span class="arr">→</span></a>
      </div>
    </div>
    {board(cid)}
  </div>
  {pillars(d['chips'])}
</div></section>
<nav class="subnav" aria-label="{esc(c['name'])}"><div class="wrap">
  <a href="#why">{L("Why", "چرا")}</a><a href="#how">{L("How", "چگونه")}</a><a href="#what">{L("What", "چه")}</a><a href="#os">{L("The OS", "سامانهٔ عامل")}</a><a href="#ways">{L("Ways in", "راه‌های ورود")}</a><a href="#faq">{L("Questions", "پرسش‌ها")}</a><a href="#apply">{L("Apply", "درخواست")}</a>
</div></nav>
'''
    out.append(hero)
    w = d['why']
    out.append(sec('why', ('Why', 'چرا'), w['h'], w['intro'], f'<div class="grid g3">{tiles(w["cards"], "problem")}</div>'))
    h = d['how']
    out.append(sec('how', ('How', 'چگونه'), h['h'], h['intro'], stages(h['stages']), 'alt'))
    wt = d['what']
    cols = 'g2' if len(wt['cards']) == 4 else 'g3'
    who = shaped('bar', f'<span class="kicker">{L("Who this is for", "این برای چه کسانی است")}</span><p>{t(V.FOR[cid])}</p>', 'who')
    out.append(sec('what', ('What', 'چه'), (f"What you get from {c['name']}", f"آنچه از {c['name_fa']} دریافت می‌کنید"), wt['intro'],
                   f'<div class="grid {cols}">{tiles(wt["cards"])}</div>{who}'))
    out.append(sec('os', ('The Alia Flow OS', 'سامانهٔ عامل Alia Flow'),
                   (f"The {c['name']} operating system", f"سامانهٔ عامل {c['name_fa']}"), None, os_board(cid), 'alt'))
    out.append(sec('ways', ('Ways in', 'راه‌های ورود'), ('Two ways in, and the price', 'دو راه ورود، و قیمت'), None, ways()))
    out.append(faq_block(V.faqs(cid)))
    intro, items = V.prep(cid)
    prep = f'<p class="intro" style="margin-top:14px">{t(intro)}</p><ul class="prepare">' + ''.join(f'<li><span>{t(x)}</span></li>' for x in items) + '</ul>'
    out.append(sec('prepare', ('Before the call', 'پیش از تماس'), ('Prepare for your 30-minute call', 'آماده‌شدن برای تماس ۳۰ دقیقه‌ای'), None, prep, 'alt'))
    out.append(form_block(cid))
    out.append(footer())
    (ROOT / c['file']).write_text(''.join(out), encoding='utf-8')


def hub_page():
    H = V.HUB
    title = 'Alia Flow · Your trusted leadership or kingdom partner'
    out = [head(title, C.SLOGAN[0] + '. Four circles: First Harbour, Brand World, Kingdom, Civilization.', 'hub'), header('hub')]
    out.append(f'''<section class="hero" id="top"><div class="wrap">
  <div class="hero-grid">
    <div>
      <span class="kicker">{t(H['kicker'])}</span>
      <h1>Alia Flow</h1>
      <p class="desc">{t(C.SLOGAN)}</p>
      <p class="lede">{t(H['lede'])}</p>
      <div class="actions">
        <a class="btn primary cut" data-cut="btn" href="#apply" data-apply="hero" data-call="hero">{t(V.WITH_US['cta'])} <span class="arr">→</span></a>
        <a class="btn cut" data-cut="btn" href="#circles" data-cta="meet-circles">{L("Meet the four circles", "با چهار دایره آشنا شوید")} <span class="arr">→</span></a>
      </div>
    </div>
    {board(None)}
  </div>
  {pillars(H['pillars'])}
</div></section>
''')
    folds = []
    for i, cid in enumerate(C.ORDER, 1):
        c = C.circle(cid)
        inner = f'''<div class="chip-slot cut-chip">{L("Circle %d" % i, "دایرهٔ %d" % i)}</div>
<h3>{t(name_pair(cid))}</h3>
<p class="purpose">{L(c['purpose_line'], c['purpose_line_fa'])}</p>
<p class="for">{t(V.FOR[cid])}</p>
<div class="go"><a class="textlink" href="{FILE_OF[cid]}" data-cta="circle-{cid}">{L("Explore " + c['name'], "آشنایی با " + c['name_fa'])} <span class="arr">→</span></a></div>'''
        folds.append(shaped('card', inner, f'fold tone-{cid}', tag='article'))
    out.append(sec('circles', ('The four circles', 'چهار دایره'), H['circles_h'], H['circles_intro'], f'<div class="grid g2">{"".join(folds)}</div>'))
    tl = []
    for cid in C.ORDER:
        names = ''.join(f'<li>{bot()}<span>{L(n, fn)}</span></li>' for n, fn, _fs, _p, _fp in V.agent_rows(cid))
        k = len(V.agent_rows(cid))
        cnt = (f'{k} agents in the preview', f'{k} عامل در پیش‌نمایش')
        tl.append(f'''<article class="cut tile ostile tone-{cid}" data-cut="card"><h3>{t(name_pair(cid))}</h3><p class="cnt">{t(cnt)}</p><ul>{names}</ul><a class="textlink" href="{FILE_OF[cid]}#os" data-cta="os-{cid}">{L("See the preview", "دیدن پیش‌نمایش")} <span class="arr">→</span></a></article>''')
    out.append(sec('os', ('The Alia Flow OS', 'سامانهٔ عامل Alia Flow'), H['os_h'], H['os_intro'], f'<div class="grid g4">{"".join(tl)}</div>', 'alt'))
    out.append(sec('how', ('How it starts', 'چگونه آغاز می‌شود'), H['how_h'], H['how_intro'], stages(H['how'])))
    out.append(sec('principles', ('How we work', 'چگونه کار می‌کنیم'), H['gov_h'], H['gov_intro'], f'<div class="grid g4">{tiles(H["gov"], cut="card")}</div>', 'alt'))
    out.append(sec('ways', ('Ways in', 'راه‌های ورود'), H['ways_h'], None, ways()))
    out.append(faq_block(V.HUB_FAQ))
    out.append(form_block('hub'))
    out.append(footer())
    (ROOT / 'index.html').write_text(''.join(out), encoding='utf-8')


def build_css():
    parts = [
        '/* Alia Flow landing v4. Paper theme. Fonts + tokens: SalesMate design system. Shapes: SalesMate polygons + cut outlines. */',
        (HERE / 'fonts.css').read_text(encoding='utf-8'),
        tones_v4.css(),
        (HERE / 'shapes.css').read_text(encoding='utf-8'),
        (HERE / 'v4.css').read_text(encoding='utf-8'),
    ]
    (ROOT / 'shared.css').write_text('\n'.join(parts), encoding='utf-8')


def build_js():
    src = (HERE / 'v4.js').read_text(encoding='utf-8')
    if '/*THANKS*/' not in src:
        raise SystemExit('v4.js missing /*THANKS*/ marker')
    (ROOT / 'v4.js').write_text(src.replace('/*THANKS*/', json.dumps(V.thanks_payload(), ensure_ascii=False)), encoding='utf-8')
    shutil.copy(HERE / 'shapes.js', ROOT / 'shapes.js')


def build():
    build_css()
    build_js()
    hub_page()
    for cid in C.ORDER:
        circle_page(cid)
    print('built', [p[1] for p in PAGES])


if __name__ == '__main__':
    build()
