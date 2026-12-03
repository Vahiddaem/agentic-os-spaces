#!/usr/bin/env python3
"""Build landing v3 into /workspace/by-hand/landing-v3/. Preview draft only. Nothing is published."""
import json, re, shutil
from pathlib import Path
from html import escape as esc
from ui import L, attr, card, advice
import content as C
from quotes import Qc, SIX, FIVE_STEPS

ROOT = Path(__file__).resolve().parent.parent
OLD = Path('/workspace/demo-door/landing')

PAGES = [
    ('hub', 'index.html', ('Overview', 'نمای کلی')),
    ('gm', 'first-harbour.html', ('First Harbour', 'بندر نخست')),
    ('bw', 'brand-world.html', ('Brand World', 'دنیای برند')),
    ('cl', 'kingdom.html', ('Kingdom', 'قلمرو')),
    ('rv', 'civilization.html', ('Civilization', 'تمدن')),
    ('sm', 'salesmate.html', ('Example: SalesMate', 'نمونه: سیلزمیت')),
]
FILE_OF = {k: f for k, f, _ in PAGES}


def head(title, desc, page):
    return f'''<!doctype html>
<html lang="en" dir="ltr" data-theme="emerald" data-page="{page}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex">
<title>{esc(title)}</title>
<link rel="icon" href="data:,">
<link rel="stylesheet" href="shared.css">
</head>
<body>
'''


def banner():
    return f'''<div class="draft-banner" role="note"><div class="wrap">{L("PREVIEW DRAFT · published on GitHub Pages. Items marked [Vahid fills] are values only Vahid can give; nothing here is invented.", "پیش‌نویس پیش‌نمایش · منتشرشده در GitHub Pages. موردهای علامت‌دار [وحید پر می‌کند] مقادیری‌اند که فقط وحید می‌تواند بدهد؛ هیچ چیز در اینجا ساختگی نیست.")}</div></div>
'''


def header(cur):
    links = ''.join('<a href="%s"%s>%s</a>' % (f, ' aria-current="page"' if k == cur else '', L(*lab))
                    for k, f, lab in PAGES if k != 'sm')
    return f'''<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html"><b>Alia Flow</b><small>{L(*C.SLOGAN)}</small></a>
    <nav class="nav" aria-label="Pages">{links}</nav>
    <div class="chrome">
      <div class="seg" role="group" aria-label="Appearance"><button type="button" data-theme-set="emerald" aria-pressed="true">Emerald</button><button type="button" data-theme-set="paper">Paper</button></div>
      <div class="seg" role="group" aria-label="Language"><button type="button" data-lang-set="en" aria-pressed="true">EN</button><button type="button" data-lang-set="fa">فا</button></div>
      <a class="btn btn-primary" href="#apply" data-apply="header">{L("Apply for a 30-minute call", "درخواست تماس ۳۰ دقیقه‌ای")}</a>
    </div>
  </div>
</header>
<main>
'''


def sec(id_, title, lede, body, cls=''):
    t = f'<h2>{L(*title)}</h2>' if title else ''
    l = f'<p class="lede muted">{L(*lede)}</p>' if lede else ''
    return f'<section class="section {cls}" id="{id_}"><div class="wrap">{t}{l}{body}</div></section>\n'


def footer():
    return f'''</main>
<footer class="site-footer"><div class="wrap">
  <p><b>Alia Flow</b> · {L(*C.SLOGAN)}</p>
  <p>{L("Preview draft. Not published. No booking link. The 30-minute call is an application; Vahid, with Alia Flow, chooses whom to call.", "پیش‌نویس پیش‌نمایش. منتشر نشده. پیوند رزرو وجود ندارد. تماس ۳۰ دقیقه‌ای یک درخواست است؛ وحید، همراه با Alia Flow، انتخاب می‌کند با چه کسی تماس بگیرد.")}</p>
  <p>{L(*C.FAIL_SEND)}</p>
  <p class="muted">{L("SalesMate remains a secondary example of a vertical OS, not one of the four circles.", "سیلزمیت یک نمونهٔ فرعی از سامانهٔ عامل عمودی است، نه یکی از چهار دایره.")} <a href="salesmate.html">{L("Open the example", "باز کردن نمونه")}</a></p>
</div></footer>
<script src="v3.js"></script>
</body></html>
'''


def kingdom_map(cur=None, link=True):
    items = []
    for cid in C.ORDER:
        c = C.circle(cid)
        n, ken = C.LEVEL_NO[cid], (c['name'], c['name_fa'])
        href = FILE_OF[cid] if link else '#'
        cur_cls = ' is-cur' if cid == cur else ''
        inner = f'''<span class="kn-lvl">{L("Circle %s" % n, "دایرهٔ %s" % n)}</span>
        <span class="kn-name">{L(c['name'], c['name_fa'])}</span>
        <span class="kn-d purpose-line">{L(c['purpose_line'], c['purpose_line_fa'])}</span>'''
        if link:
            cell = f'<a href="{href}">{inner}</a>'
        else:
            cell = f'<div>{inner}</div>'
        items.append(f'<li class="kn{cur_cls}" data-v="{cid}">{cell}</li>')
    return f'''<div class="kmap">
  <p class="eyebrow">{L("The four circles", "چهار دایره")}</p>
  <ol class="kingdom">{''.join(items)}</ol>
  <p class="kmap-note muted">{L("Each circle has its own page, colour, and operating-system preview. You can start at the circle that fits; we will say on the call if an earlier circle is needed first.", "هر دایره صفحه، رنگ و پیش‌نمایش سامانهٔ عامل خودش را دارد. می‌توانید از دایره‌ای که مناسب است شروع کنید؛ اگر دایرهٔ پیشین لازم باشد در تماس می‌گوییم.")}</p>
</div>'''


def mock_block(cid):
    c = C.circle(cid)
    return f'''<figure class="os-mock">
  <p class="mock-label"><span class="tag">{L("PREVIEW", "پیش‌نمایش")}</span> {L(*C.MOCK_LABEL)}</p>
  <p class="muted mock-note">{L("A scripted preview with invented sample records. It is not working software, and it is not a product you can log into today. The agents shown are the minimum library set for this circle.", "پیش‌نمایشی از پیش نوشته‌شده با رکوردهای نمونهٔ ساختگی. نرم‌افزار کارکننده نیست و محصولی نیست که امروز بتوانید وارد آن شوید. عامل‌های نشان‌داده‌شده حداقل مجموعهٔ کتابخانه برای این دایره‌اند.")}</p>
  <iframe title="{esc(C.MOCK_LABEL[0])}" src="{esc(c['mock'])}" loading="lazy"></iframe>
</figure>'''


def agent_cards(cid):
    rows = []
    for a in C.agents(cid):
        cite = f"{a['card']} · {a['district']} · {a['slot']}"
        method = esc(a.get('does_verbatim') or '')
        gate = esc(a.get('gate_verbatim') or '')
        plain = esc(a.get('plain') or '')
        added = ''
        if a.get('added_in'):
            added = f'<p class="muted added">{L("Added after the first minimum cut, to cover the circle purpose.", "پس از برش نخست حداقل، برای پوشش هدف دایره افزوده شد.")}</p>'
        rows.append(f'''<article class="agent-card">
  <h3>{esc(a['name'])}</h3>
  <p class="plain muted">{plain}</p>
  <blockquote class="card-quote"><p class="card-text" lang="en" dir="ltr">{method}</p>
    <footer><span class="tag">LIBRARY</span> {esc(cite)}</footer></blockquote>
  <p class="gate"><b>{L("Human gate", "دروازهٔ انسانی")}</b> — <span lang="en" dir="ltr">{gate}</span></p>
  {added}
</article>''')
    return f'''<div class="agents-mvp">{''.join(rows)}</div>
<p class="muted">{L("Every agent is quoted from a library card. None of these agents are built or working on this page.", "هر عامل از یک کارت کتابخانه نقل شده است. هیچ‌کدام از این عامل‌ها در این صفحه ساخته یا در حال کار نیستند.")}</p>'''


def doors():
    A, B = C.DOOR_A, C.DOOR_B
    return f'''<div class="ways ways-ab">
  <article class="way door-a">
    <span class="way-label">{L(*A['badge'])}</span>
    <h3>{L(*A['title'])}</h3>
    <p class="way-lead">{L(*A['lead'])}</p>
    <dl>
      <div><dt>{L("Price", "قیمت")}</dt><dd>{L(*A['price'])}</dd></div>
      <div><dt>{L("Setup", "راه‌اندازی")}</dt><dd>{L(*A['setup'])}</dd></div>
      <div><dt>{L("After setup", "پس از راه‌اندازی")}</dt><dd>{L(*A['after'])}</dd></div>
    </dl>
    <p class="muted">{L(*A['agree'])}</p>
    <div class="way-actions"><a class="btn btn-primary" href="#apply" data-apply="door-a" data-way="with-us">{L("Apply for a 30-minute call", "درخواست تماس ۳۰ دقیقه‌ای")}</a></div>
  </article>
  <article class="way way-ss door-b">
    <span class="way-label">{L(*B['badge'])}</span>
    <h3>{L(*B['title'])}</h3>
    <p class="way-lead">{L(*B['lead'])}</p>
    <dl>
      <div><dt>{L("Price", "قیمت")}</dt><dd>{L(*B['price'])}</dd></div>
      <div><dt>{L("Yearly update fee", "هزینهٔ به‌روزرسانی سالانه")}</dt><dd>{L(*B['yearly'])}</dd></div>
    </dl>
    <p class="muted">{L(*B['state'])}</p>
    <p class="muted">{L(*C.DATA_STAYS)}</p>
    <div class="way-actions"><a class="btn" href="#apply" data-waitlist="door-b" data-way="run-yourself">{L("Join the waitlist", "پیوستن به فهرست انتظار")}</a></div>
  </article>
</div>
<p class="hybrid">{L(*C.DOOR_INTRO)}</p>'''


def faq_block(items, title=None, lede=None):
    bits = ''.join(f'<details><summary>{L(*q) if isinstance(q, tuple) else C.LF(q)}</summary><p>{L(*a) if isinstance(a, tuple) else C.LF(a)}</p></details>'
                   for q, a in items)
    return sec('faq', title or ('Questions people often ask', 'پرسش‌هایی که معمولاً پرسیده می‌شود'), lede, f'<div class="faq">{bits}</div>')


def prepare_block(c):
    intro = C.LF(c['prep_intro']) if c['prep_intro'] else L(
        'If we call you, thirty minutes goes further if you have thought about these. You do not have to answer them all in the form.',
        'اگر با شما تماس بگیریم، سی دقیقه بیشتر پیش می‌رود اگر به این‌ها فکر کرده باشید. لازم نیست همه را در فرم پاسخ دهید.')
    items = ''.join(f'<li>{C.LF(x)}</li>' for x in c['prep'])
    return sec('prepare', ('Prepare for your 30-minute call', 'آماده‌شدن برای تماس ۳۰ دقیقه‌ای'), None,
               f'<p>{intro}</p><ul class="prepare">{items}</ul>')


def way_select():
    opts = [('', 'Choose one…', 'یکی را انتخاب کنید…'),
            ('with-us', 'We do it with you (apply for a 30-minute call)', 'با شما انجامش می‌دهیم (درخواست تماس ۳۰ دقیقه‌ای)'),
            ('run-yourself', 'Run it yourself (waitlist)', 'خودتان اجرا کنید (فهرست انتظار)')]
    return ''.join('<option value="%s" %s>%s</option>' % (k, attr(en, fa), esc(en)) for k, en, fa in opts)


def form_block(vid, hub=False):
    vopts = [
        ('gm', 'First Harbour (Circle 1)', 'بندر نخست (دایرهٔ ۱)'),
        ('bw', 'Brand World (Circle 2)', 'دنیای برند (دایرهٔ ۲)'),
        ('cl', 'Kingdom (Circle 3)', 'قلمرو (دایرهٔ ۳)'),
        ('rv', 'Civilization (Circle 4)', 'تمدن (دایرهٔ ۴)'),
        ('sm', 'SalesMate-style example (just looking)', 'نمونهٔ سبک سیلزمیت (فقط می‌بینم)'),
        ('not-sure', 'Not sure yet', 'هنوز مطمئن نیستم'),
    ]
    cur = vid if vid in ('gm', 'bw', 'cl', 'rv', 'sm') else 'not-sure'
    vsel = ''.join('<option value="%s"%s %s>%s</option>' % (k, ' selected' if k == cur else '', attr(en, fa), esc(en))
                   for k, en, fa in vopts)

    def fld(label, inner, hint=None, extra=''):
        h = f'<small class="muted">{L(*hint)}</small>' if hint else ''
        return f'<label class="field"><span>{L(*label)}{extra}</span>{inner}{h}</label>'

    body = f'''<div class="apply-grid">
  <div class="apply-side">
    <h3>{L("Apply for a 30-minute call", "درخواست تماس ۳۰ دقیقه‌ای")}</h3>
    <p>{L("There is no booking link. This form is the application. Vahid, with Alia Flow, reads every application and chooses whom to call. A call is not guaranteed by sending the form.", "پیوند رزرو وجود ندارد. این فرم همان درخواست است. وحید، همراه با Alia Flow، هر درخواست را می‌خواند و انتخاب می‌کند با چه کسی تماس بگیرد. ارسال فرم تضمینی برای تماس نیست.")}</p>
    <p class="muted">{L(*C.FAIL_SEND)}</p>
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
      {fld(("What outcome do you need, and by when?", "چه نتیجه‌ای لازم دارید و تا چه زمانی؟"),
           '<textarea name="need" maxlength="2000" rows="4"></textarea>',
           ("A few lines in your own words. Needed for an application; optional for the waitlist.",
            "چند خط با کلمات خودتان. برای درخواست لازم است؛ برای فهرست انتظار اختیاری."))}
      {fld(("When do you need it? (optional)", "کی لازم دارید؟ (اختیاری)"), '<input name="when" type="text" maxlength="120">')}
      <label class="hp" aria-hidden="true">Leave blank<input name="website" type="text" tabindex="-1" autocomplete="off"></label>
      <div class="form-status" id="form-status" role="alert" aria-live="assertive" hidden></div>
      <div class="form-actions"><button class="btn btn-primary" type="submit" id="submit-btn" data-en="Send" data-fa="ارسال">{L("Send", "ارسال")}</button></div>
    </form>
    <div class="thanks" id="thanks" hidden tabindex="-1" role="status">
      <h3 id="thanks-title"></h3>
      <p id="thanks-body"></p>
    </div>
  </div>
</div>'''
    title = ('Apply for a 30-minute call, or join the waitlist', 'درخواست تماس ۳۰ دقیقه‌ای، یا پیوستن به فهرست انتظار')
    lede = ('The form is the only door to a possible 30-minute call. Nothing is charged here.',
            'این فرم تنها راه ورود به یک تماس ۳۰ دقیقه‌ایِ احتمالی است. اینجا چیزی دریافت نمی‌شود.')
    return sec('apply', title, lede, body)


def honesty_short():
    return f'''<div class="honesty-box"><span class="eyebrow">{L("Honesty (EC10)", "صداقت (EC10)")}</span>
  <p>{L(*C.TEAM_LONG)}</p>
  {Qc('ec10p')}{Qc('ec10s')}{Qc('gates')}
</div>'''


def vertical_page(cid):
    c = C.circle(cid)
    n = C.LEVEL_NO[cid]
    title = f"{c['name']} · Alia Flow"
    desc = f"{c['name']}: {c['purpose_line']} Preview draft. Alia Flow."
    out = [head(title, desc, cid), banner(), header(cid)]
    hero = f'''<section class="hero"><div class="wrap hero-grid"><div>
  <span class="eyebrow">{L("Circle %s" % n, "دایرهٔ %s" % n)}</span>
  <h1>{L(c['name'], c['name_fa'])}<span class="h1-sub purpose-line">{L(c['purpose_line'], c['purpose_line_fa'])}</span></h1>
  <p class="lead">{C.LF(c['purpose'])}</p>
  <p>{L("For: ", "برای: ")}{C.LF(c['for_'])}</p>
  <div class="hero-actions">
    <a class="btn btn-primary" href="#apply" data-apply="{cid}-hero" data-way="with-us" data-vertical="{cid}">{L("Apply for a 30-minute call", "درخواست تماس ۳۰ دقیقه‌ای")}</a>
    <a class="btn" href="#apply" data-waitlist="{cid}-hero" data-way="run-yourself" data-vertical="{cid}">{L("Join the waitlist", "پیوستن به فهرست انتظار")}</a>
  </div>
  </div><div class="hero-aside">{honesty_short()}</div></div>
  <div class="wrap kmap-wrap">{kingdom_map(cid)}</div></section>
'''
    out.append(hero)
    deliv = ''.join(f'<li>{C.LF(x)}</li>' for x in c['deliver'])
    rec = f'''<p class="muted">{L("Draft, from the agent loop. Vahid to confirm exact deliverables if these drafts change.", "پیش‌نویس، از حلقهٔ عامل‌ها. وحید باید خروجی‌های دقیق را اگر این پیش‌نویس‌ها عوض شوند تأیید کند.")} {L("{ph:deliverables}", "{ph:deliverables}")}</p>
<ul class="deliver">{deliv}</ul>
<p>{L(*C.TEAM)}</p>'''
    out.append(sec('receive', ('What you receive', 'آنچه دریافت می‌کنید'), None, rec))
    out.append(sec('ways', ('Two ways in, and the price', 'دو راه ورود، و قیمت'),
                   ('Doing it with us leads. The waitlist is for running an on-premises OS yourself later. Nothing is promised by a date.',
                    '«با شما انجامش می‌دهیم» پیشرو است. فهرست انتظار برای اجرای بعدی سامانهٔ عامل در محل توسط خودتان است. هیچ چیز با تاریخ وعده داده نمی‌شود.'),
                   doors()))
    out.append(sec('os', ('The operating system we are building', 'سامانهٔ عاملی که می‌سازیم'),
                   C.MOCK_LABEL, mock_block(cid) + '<h3 class="sub-h">' + L('Agents in this preview', 'عامل‌های این پیش‌نمایش') + '</h3>' + agent_cards(cid)))
    if cid == 'bw':
        li = ''.join(f'<li><b>{L(a, b)}</b> — {L(c2, d)}</li>' for a, b, c2, d in SIX)
        out.append(sec('touchpoints', ('The six kinds of touchpoint (card, EC10)', 'شش نوع نقطهٔ تماس (کارت، EC10)'), None, f'<ul class="six">{li}</ul>'))
    out.append(faq_block([(q, a) for q, a in c['faqs']]))
    out.append(prepare_block(c))
    out.append(form_block(cid))
    out.append(footer())
    (ROOT / c['file']).write_text(''.join(out), encoding='utf-8')


def hub_page():
    title = 'Alia Flow · Your trusted leadership or kingdom partner'
    desc = 'Alia Flow: four circles. We work through one with you by hand, or join the waitlist for an on-premises OS. Preview draft.'
    out = [head(title, desc, 'hub'), banner(), header('hub')]
    cards = []
    for cid in C.ORDER:
        c = C.circle(cid)
        n = C.LEVEL_NO[cid]
        cards.append(f'''<a class="vcard" data-v="{cid}" href="{c['file']}">
  <span class="kn-lvl">{L("Circle %s" % n, "دایرهٔ %s" % n)}</span>
  <h3 class="v-h1">{L(c['name'], c['name_fa'])}</h3>
  <p class="purpose-line">{L(c['purpose_line'], c['purpose_line_fa'])}</p>
  <p class="scope">{C.LF(c['for_'])}</p>
  <span class="more">{L("Open this circle", "باز کردن این دایره")}</span>
</a>''')
    hero = f'''<section class="hero"><div class="wrap hero-grid"><div>
  <span class="eyebrow">{L("Four circles, one partner", "چهار دایره، یک شریک")}</span>
  <h1>Alia Flow<span class="h1-sub">{L(*C.SLOGAN)}</span></h1>
  <p class="lead">{L("We work through a circle with you, by hand, using our own back-office tools. Or you can join the waitlist for an on-premises Alia Flow OS. There is no booking link: apply for a 30-minute call, and Vahid, with Alia Flow, chooses whom to call.", "یک دایره را با شما، با دست، با ابزارهای پشت‌صحنهٔ خود پیش می‌بریم. یا می‌توانید به فهرست انتظار سامانهٔ عامل Alia Flow نصب‌شده در محل بپیوندید. پیوند رزرو وجود ندارد: برای تماس ۳۰ دقیقه‌ای درخواست دهید و وحید، همراه با Alia Flow، انتخاب می‌کند با چه کسی تماس بگیرد.")}</p>
  <div class="hero-actions">
    <a class="btn btn-primary" href="#apply" data-apply="hub-hero" data-way="with-us">{L("Apply for a 30-minute call", "درخواست تماس ۳۰ دقیقه‌ای")}</a>
    <a class="btn" href="#apply" data-waitlist="hub-hero" data-way="run-yourself">{L("Join the waitlist", "پیوستن به فهرست انتظار")}</a>
  </div>
  </div><div class="hero-aside">{honesty_short()}</div></div>
  <div class="wrap kmap-wrap">{kingdom_map()}</div></section>
'''
    out.append(hero)
    out.append(sec('circles', ('Choose a circle', 'یک دایره برگزینید'),
                   ('Each circle has a purpose, a page, and a preview of the Alia Flow OS we are building.',
                    'هر دایره یک هدف، یک صفحه، و پیش‌نمایشی از سامانهٔ عامل Alia Flow که می‌سازیم دارد.'),
                   f'<div class="vgrid vgrid-4">{"".join(cards)}</div>'))
    out.append(sec('ways', ('Two ways in, and the price', 'دو راه ورود، و قیمت'),
                   None, doors()))
    steps = ''.join(f'<div class="step"><em>{i}</em><h3>{L(*a)}</h3><p class="muted">{L(*b)}</p></div>' for i, (a, b) in enumerate(FIVE_STEPS, 1))
    out.append(sec('how', ('How a by-hand engagement works', 'یک مشارکت دستی چگونه پیش می‌رود'),
                   ('Five steps, from the FT3 card. The step log is what turns hand work into a build list.',
                    'پنج گام، از کارت FT3. دفتر ثبت گام‌ها چیزی است که کار دستی را به فهرست ساخت تبدیل می‌کند.'),
                   f'<div class="steps">{steps}</div>{Qc("ft3")}'))
    out.append(faq_block(C.HUB_FAQ))
    out.append(form_block('hub', hub=True))
    sec2 = f'''<div class="vgrid"><a class="vcard small" data-v="sm" href="salesmate.html"><span class="badge-mock">{L("Mockup · example", "پیش‌نمایش · نمونه")}</span><h3>{L("SalesMate · what a vertical OS looks like", "سیلزمیت · یک سامانهٔ عمودی چه شکلی است")}</h3><p class="muted">{L("A secondary example, for sales. Not one of the four circles.", "نمونه‌ای فرعی، برای فروش. یکی از چهار دایره نیست.")}</p></a></div>'''
    out.append(sec('secondary', ('A secondary example', 'یک نمونهٔ فرعی'), None, sec2))
    out.append(footer())
    (ROOT / 'index.html').write_text(''.join(out), encoding='utf-8')


def salesmate_page():
    title = 'SalesMate · example · Alia Flow'
    desc = 'Secondary example of a vertical OS. Not one of the four Alia Flow circles. Preview draft.'
    out = [head(title, desc, 'sm'), banner(), header('sm')]
    hero = f'''<section class="hero"><div class="wrap hero-grid"><div>
  <span class="eyebrow">{L("Secondary example", "نمونهٔ فرعی")}</span>
  <h1>{L("SalesMate", "سیلزمیت")}<span class="h1-sub">{L("What a vertical operating system looks like. Not one of the four circles.", "یک سامانهٔ عامل عمودی چه شکلی است. یکی از چهار دایره نیست.")}</span></h1>
  <p class="lead">{L(*C.MOCK_LABEL)}. {L("Invented sample records and scripted replies. Not a product you can log into today.", "رکوردهای نمونهٔ ساختگی و پاسخ‌های از پیش نوشته‌شده. محصولی نیست که امروز بتوانید وارد آن شوید.")}</p>
  <div class="hero-actions">
    <a class="btn btn-primary" href="#apply" data-apply="sm-hero" data-way="with-us" data-vertical="sm">{L("Apply for a 30-minute call", "درخواست تماس ۳۰ دقیقه‌ای")}</a>
    <a class="btn" href="index.html">{L("Back to the four circles", "بازگشت به چهار دایره")}</a>
  </div>
  </div><div class="hero-aside">{honesty_short()}</div></div>
  <div class="wrap kmap-wrap">{kingdom_map()}</div></section>
'''
    out.append(hero)
    out.append(sec('os', C.MOCK_LABEL, None, f'''<figure class="os-mock">
  <p class="mock-label"><span class="tag">{L("PREVIEW", "پیش‌نمایش")}</span> {L(*C.MOCK_LABEL)}</p>
  <iframe title="{esc(C.MOCK_LABEL[0])}" src="mockups/salesmate.html" loading="lazy"></iframe>
</figure>'''))
    out.append(sec('ways', ('Two ways in, and the price', 'دو راه ورود، و قیمت'), None, doors()))
    out.append(form_block('sm'))
    out.append(footer())
    (ROOT / 'salesmate.html').write_text(''.join(out), encoding='utf-8')


def build_css():
    css = (OLD / 'shared.css').read_text(encoding='utf-8')
    css = re.sub(r'data-page=mb\b', 'data-page=bw', css)
    css = re.sub(r'data-page=cs\b', 'data-page=gm', css)
    css = re.sub(r'data-page=as\b', 'data-page=rv', css)
    css = re.sub(r'data-space=mb\b', 'data-space=bw', css)
    css = re.sub(r'data-space=cs\b', 'data-space=gm', css)
    css = re.sub(r'data-space=as\b', 'data-space=rv', css)
    from tones import cl_from_bw
    blocks = re.findall(r':root\[data-page=bw\][^{]*\{[^}]*\}', css)
    css += '\n/* cl tone (Kingdom) */\n' + '\n'.join(cl_from_bw(b) for b in blocks) + '\n'
    css += '\n' + (Path(__file__).resolve().parent / 'v2.css').read_text(encoding='utf-8')
    css += '\n' + (Path(__file__).resolve().parent / 'v3.css').read_text(encoding='utf-8')
    (ROOT / 'shared.css').write_text(css, encoding='utf-8')


def build_js():
    src = (Path(__file__).resolve().parent / 'v3.js').read_text(encoding='utf-8')
    payload = json.dumps(C.thanks_payload(), ensure_ascii=False)
    if '/*THANKS*/' not in src:
        raise SystemExit('v3.js missing /*THANKS*/ marker')
    src = src.replace('/*THANKS*/', payload)
    (ROOT / 'v3.js').write_text(src, encoding='utf-8')


def build():
    ROOT.mkdir(parents=True, exist_ok=True)
    build_css()
    build_js()
    hub_page()
    salesmate_page()
    for cid in C.ORDER:
        vertical_page(cid)
    print('built', [p[1] for p in PAGES])


if __name__ == '__main__':
    build()
