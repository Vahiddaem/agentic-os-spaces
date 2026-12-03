#!/usr/bin/env python3
"""Build landing v2 (hub, SalesMate example, three new verticals) into /workspace/by-hand/landing-v2/. Nothing is published."""
import re, shutil
from pathlib import Path
from html import escape as esc
from ui import L, attr, card, advice
import content as C

ROOT = Path(__file__).resolve().parent.parent
OLD = Path('/workspace/demo-door/landing')

PAGES = [  # key, file, nav label (en, fa)
    ('hub', 'index.html', ('Overview', 'نمای کلی')),
    ('gm', 'go-to-market-os.html', ('L1 Go-to-Market', 'سطح ۱ ورود به بازار')),
    ('bw', 'brand-world-os.html', ('L2 Brand World', 'سطح ۲ دنیای برند')),
    ('cl', 'community-loyalty-os.html', ('L3 Community & Loyalty', 'سطح ۳ جامعه و وفاداری')),
    ('rv', 'revenue-model-os.html', ('L4 Revenue Model', 'سطح ۴ مدل درآمد')),
    ('sm', 'salesmate.html', ('Example: SalesMate', 'نمونه: سیلزمیت')),
]
KINGDOM = {'bw': ('your own brand world', 'دنیای برند خودتان'), 'gm': ('your own way to your first customers', 'راه خودتان تا مشتریان نخست'),
           'rv': ('your own way of earning', 'شیوهٔ کسب درآمد خودتان'), 'cl': ('your own community of customers who stay and belong', 'جامعهٔ خودتان از مشتریانی که می‌مانند و تعلق دارند'),
           'sm': ('your own sales operation', 'عملیات فروش خودتان')}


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
    return f'''<div class="draft-banner" role="note"><div class="wrap">{L("PREVIEW DRAFT · not published · not approved by Vahid. Items marked {ph:price}-style are values only Vahid can give; nothing here is invented.", "پیش‌نویس پیش‌نمایش · منتشر نشده · تأییدنشده توسط وحید. موردهای علامت‌دار مقادیری‌اند که فقط وحید می‌تواند بدهد؛ هیچ چیز در اینجا ساختگی نیست.")}</div></div>
'''


def header(cur):
    links = ''.join('<a href="%s"%s>%s</a>' % (f, ' aria-current="page"' if k == cur else '', L(*lab)) for k, f, lab in PAGES)
    return f'''<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html"><b>{L("{ph:business}", "{ph:business}")}</b><small>{L("Four districts, one at each level", "چهار بخش، یکی در هر سطح")}</small></a>
    <nav class="nav" aria-label="Pages">{links}</nav>
    <div class="chrome">
      <div class="seg" role="group" aria-label="Appearance"><button type="button" data-theme-set="emerald" aria-pressed="true">Emerald</button><button type="button" data-theme-set="paper">Paper</button></div>
      <div class="seg" role="group" aria-label="Language"><button type="button" data-lang-set="en" aria-pressed="true">EN</button><button type="button" data-lang-set="fa">فا</button></div>
      <a class="btn btn-primary" href="#apply" data-call="header">{L("Book a 30-min call", "رزرو تماس ۳۰ دقیقه‌ای")}</a>
    </div>
  </div>
</header>
<main>
'''


def sec(id_, title, lede, body, cls=''):
    t = f'<h2>{L(*title)}</h2>' if title else ''
    l = f'<p class="lede muted">{L(*lede)}</p>' if lede else ''
    return f'<section class="section {cls}" id="{id_}"><div class="wrap">{t}{l}{body}</div></section>\n'


# ---------------------------------------------------------------- shared blocks
def how_block():
    items = ''.join(f'<div class="step"><em>{i}</em><h3>{L(*a)}</h3><p class="muted">{L(*b)}</p></div>' for i, (a, b) in enumerate(C.FIVE_STEPS, 1))
    body = f'<div class="steps">{items}</div>' + C.Qc('ft3')
    return sec('how', ('How it works', 'چگونه کار می‌کند'),
               ('Five steps, from the FT3 card. The step log is what turns hand work into a build list.', 'پنج گام، از کارت FT3. دفتر ثبت گام‌ها چیزی است که کار دستی را به فهرست ساخت تبدیل می‌کند.'), body)


def honesty_band(people, agents, note_people_share=True):
    ps = ''
    if note_people_share:
        ps = f'<p class="band-foot">{L("People share of this job: {ph:peopleshare}. No percentages until the log supports them.", "سهم انسان از این کار: {ph:peopleshare}. تا وقتی دفتر ثبت پشتوانه نداشته باشد، درصدی نمایش داده نمی‌شود.")}</p>'
    return f'''<div class="honesty-band">
  <div class="col col-people"><span class="eyebrow">{L("What people do", "آنچه آدم‌ها انجام می‌دهند")}</span><p>{L(*people)}</p></div>
  <div class="col col-agents"><span class="eyebrow">{L("What agents do (planned, not yet shown in a log)", "آنچه عامل‌ها انجام می‌دهند (برنامه‌ریزی‌شده؛ هنوز در دفتر ثبت دیده نشده)")}</span><p>{L(*agents)}</p></div>
  {ps}
</div>'''


RULES = [  # (label key) CARD policies, in the order of the brief
    'ft3stop', 'ft3rep', 'ec10p', 'ec10s', 'ft2bar', 'ft2refund']
GATES = [
    (('Accepting or refusing customers', 'پذیرفتن یا نپذیرفتن مشتری'), ('The role accepts or refuses every customer and holds the stopping point.', 'نقش، هر مشتری را می‌پذیرد یا رد می‌کند و نقطهٔ توقف را نگه می‌دارد.')),
    (('Every outcome the agent touched', 'هر نتیجه‌ای که عامل به آن دست زده'), ('A person reviews every outcome the agent touched before the customer receives it.', 'یک انسان هر نتیجه‌ای را که عامل به آن دست زده پیش از رسیدن به مشتری بررسی می‌کند.')),
    (('Agreements', 'توافق‌نامه‌ها'), ('A person approves every agreement before it is sent.', 'یک انسان هر توافق‌نامه را پیش از ارسال تأیید می‌کند.')),
    (('Refunds and redos', 'بازپرداخت و تکرار کار'), ('A person decides every refund or redo.', 'یک انسان دربارهٔ هر بازپرداخت یا تکرار کار تصمیم می‌گیرد.')),
]


def rules_block(short=False):
    keys = ['ft3stop', 'ft3rep', 'ec10p', 'ec10s'] if short else RULES
    quotes = ''.join(C.Qc(k) for k in keys)
    gates = ''.join(f'<li><b>{L(*a)}</b> — {L(*b)}</li>' for a, b in GATES)
    body = (f'<div class="quotes">{quotes}</div><h3 class="sub-h">{L("Human gates", "دروازه‌های انسانی")}</h3><ul class="gates">{gates}</ul>' + C.Qc('gates')
            + f'<p class="policy">{L("You never get an automatic message, signature or charge from this page. Every reply, agreement and payment waits for Vahid\u2019s explicit OK.", "از این صفحه هیچ پیام، امضا یا برداشت خودکاری دریافت نمی‌کنید. هر پاسخ، توافق‌نامه و پرداخت منتظر تأیید صریح وحید می‌ماند.")}</p>')
    return sec('rules', ('Rules we keep', 'قواعدی که رعایت می‌کنیم'),
               ('Quoted word for word from the pattern library. These are the terms of every engagement.', 'عیناً از کتابخانهٔ الگوها نقل شده. این‌ها شرایط هر مشارکت هستند.'), body)


FAQ = [
    (('Is this software?', 'آیا این نرم‌افزار است؟'),
     ('Not as a finished product. The main door is a by-hand service: Vahid and his agents work beside your team. The operating system behind the work is a back-office, and it is handed over only after the repeating steps are ready. {ph:os_part}',
      'نه به‌عنوان یک محصول تمام‌شده. در اصلی یک خدمت دستی است: وحید و عامل‌هایش کنار تیم شما کار می‌کنند. سامانهٔ عامل پشت کار یک پشت‌صحنه است و فقط پس از آماده شدن گام‌های تکراری تحویل داده می‌شود. {ph:os_part}')),
    (('Can I run it myself?', 'آیا می‌توانم خودم اجرا کنم؟'),
     ('You can join the waitlist for a district\u2019s operating system. There is no date and no self-serve access today. We write when it is ready to hand over to a team\u2019s own people. {ph:waitlist_reply}',
      'می‌توانید در فهرست انتظار سامانهٔ عامل یک بخش بنویسید. امروز نه تاریخی هست و نه دسترسی خودخدمت. وقتی آمادهٔ تحویل به افراد خود یک تیم باشد می‌نویسیم. {ph:waitlist_reply}')),
    (('Who does the work?', 'چه کسی کار را انجام می‌دهد؟'),
     ('{ph:who}. Agents assist where the engagement plan says so, and you can see the split for your engagement.',
      '{ph:who}. عامل‌ها جایی که طرح مشارکت می‌گوید کمک می‌کنند و تقسیم کار را برای مشارکت خود می‌بینید.')),
    (('What does it cost?', 'هزینه چقدر است؟'),
     ('{ph:price}, agreed in writing, with success criteria and a decision date. The waitlist is free and takes no payment.', '{ph:price}، به‌صورت مکتوب توافق می‌شود، همراه با معیارهای موفقیت و تاریخ تصمیم. فهرست انتظار رایگان است و پرداختی نمی‌گیرد.')),
    (('Do I pay on this page?', 'آیا در این صفحه پرداخت می‌کنم؟'),
     ('No. Nothing is charged here.', 'خیر. در اینجا چیزی دریافت نمی‌شود.')),
    (('What if it does not fit?', 'اگر مناسب نبود چه؟'),
     ('We say so on the call, before any agreement. {ph:refund}', 'پیش از هر توافق، در تماس می‌گوییم. {ph:refund}')),
    (('Where does my data go?', 'داده‌های من کجا می‌رود؟'),
     ('{ph:data}', '{ph:data}')),
]


def faq_block():
    items = ''.join(f'<details><summary>{L(*q)}</summary><p>{L(*a)}</p></details>' for q, a in FAQ)
    return sec('faq', ('Questions', 'پرسش‌ها'), None, f'<div class="faq">{items}</div>')


def proof_block():
    body = (f'<p class="first-places"><b>{L("First places open.", "نخستین جای‌ها باز است.")}</b> {L("No testimonials, logos, client names or numbers are shown here. Proof appears only when it exists and is approved.", "هیچ توصیه‌نامه، لوگو، نام مشتری یا عددی در اینجا نشان داده نمی‌شود. گواه فقط وقتی نمایش داده می‌شود که وجود داشته باشد و تأیید شده باشد.")}</p>'
            f'<p class="muted ph-row">{L("{ph:proof_client} · {ph:proof_result}", "{ph:proof_client} · {ph:proof_result}")}</p>')
    return sec('proof', ('Proof', 'گواه'), None, body)


def way_select():
    opts = [('', 'Choose one…', 'یکی را انتخاب کنید…'), ('with-us', 'We do it with you', 'با شما انجامش می‌دهیم'), ('run-yourself', 'Run it yourself (waitlist)', 'خودتان اجرا کنید (فهرست انتظار)')]
    return ''.join('<option value="%s" %s>%s</option>' % (k, attr(en, fa), esc(en)) for k, en, fa in opts)


def form_block(vid, hub=False):
    vopts = [('gm', 'Go-to-Market OS (Level 1)', 'ورود به بازار (سطح ۱)'), ('bw', 'Brand World OS (Level 2)', 'دنیای برند (سطح ۲)'),
             ('cl', 'Community, Loyalty & Belonging (Level 3)', 'جامعه، وفاداری و تعلق (سطح ۳)'), ('rv', 'Revenue Model OS (Level 4)', 'مدل درآمد (سطح ۴)'),
             ('sm', 'SalesMate-style example (just looking)', 'نمونهٔ سبک سیلزمیت (فقط می‌بینم)'), ('not-sure', 'Not sure yet', 'هنوز مطمئن نیستم')]
    cur = vid if vid in ('gm', 'bw', 'cl', 'rv', 'sm') else 'not-sure'
    vsel = ''.join('<option value="%s"%s %s>%s</option>' % (k, ' selected' if k == cur else '', attr(en, fa), esc(en)) for k, en, fa in vopts)
    def fld(label, inner, hint=None, extra=''):
        h = f'<small class="muted">{L(*hint)}</small>' if hint else ''
        return f'<label class="field"><span>{L(*label)}{extra}</span>{inner}{h}</label>'
    needs = f' <small class="ph-note">{L("{ph:needs_ok}", "{ph:needs_ok}")}</small>'
    body = f'''<div class="apply-grid">
  <div class="apply-side">
    <h3>{L("Book a 30-min call", "رزرو تماس ۳۰ دقیقه‌ای")}</h3>
    <p class="muted">{L("Talk it through before you apply. Booking link: {ph:booking}", "پیش از درخواست، موضوع را با هم صحبت کنیم. پیوند رزرو: {ph:booking}")}</p>
    <a class="btn btn-primary" href="#apply" data-call="apply-side">{L("Book a 30-min call", "رزرو تماس ۳۰ دقیقه‌ای")}</a>
    <p class="policy" style="margin-top:18px">{L("The waitlist is free and takes no payment. If you choose \\u201cwe do it with you\\u201d, nothing is charged here either; any engagement is agreed in writing first.", "فهرست انتظار رایگان است و پرداختی نمی‌گیرد. اگر «با شما انجامش می‌دهیم» را برگزینید، اینجا هم چیزی دریافت نمی‌شود؛ هر مشارکت ابتدا مکتوب توافق می‌شود.")}</p>
    <p class="policy">{L("No money is taken for anything that cannot be refunded within a day. This page takes no payment and no deposit.", "برای هر چیزی که ظرف یک روز قابل بازپرداخت نباشد، پولی گرفته نمی‌شود. این صفحه هیچ پرداخت یا بیعانه‌ای نمی‌گیرد.")}</p>
  </div>
  <div class="form-card">
    <form id="signup-form" action="#" method="post" novalidate>
      <div class="fields">
        {fld(("Name", "نام"), '<input name="name" type="text" autocomplete="name" maxlength="120" required>')}
        {fld(("Email", "ایمیل"), '<input name="email" type="email" autocomplete="email" maxlength="160" required>')}
        {fld(("Company (optional)", "شرکت (اختیاری)"), '<input name="company" type="text" autocomplete="organization" maxlength="160">')}
        {fld(("Your role (optional)", "نقش شما (اختیاری)"), '<input name="role" type="text" autocomplete="organization-title" maxlength="120">')}
        {fld(("Which way in?", "از کدام راه؟"), f'<select name="way" required>{way_select()}</select>', None, needs)}
        {fld(("Which engagement?", "کدام مشارکت؟"), f'<select name="vertical">{vsel}</select>')}
      </div>
      {fld(("What outcome do you need, and by when?", "چه نتیجه‌ای لازم دارید و تا چه زمانی؟"), '<textarea name="need" maxlength="2000" rows="4"></textarea>', ("A few lines in your own words. Needed for an application; optional for the waitlist. Vahid reads every application himself.", "چند خط با کلمات خودتان. برای درخواست لازم است؛ برای فهرست انتظار اختیاری. وحید هر درخواست را خودش می‌خواند."))}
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
    return sec('apply', ('Apply, join the waitlist, or book a call', 'درخواست، فهرست انتظار، یا رزرو تماس'),
               ('One form. The field \\u201cWhich way in?\\u201d decides which list you join: an application (we do it with you) or the waitlist (run it yourself).', 'یک فرم. پرسش «از کدام راه؟» تعیین می‌کند به کدام فهرست می‌پیوندید: درخواست (با شما انجامش می‌دهیم) یا فهرست انتظار (خودتان اجرا کنید).'), body)


def footer():
    links = ''.join('<a href="%s">%s</a>' % (f, L(*lab)) for k, f, lab in PAGES)
    return f'''</main>
<footer class="site-footer">
  <div class="wrap">
    <p>{L("No money is taken for anything that cannot be refunded within a day. This page takes no payment and no deposit.", "برای هر چیزی که ظرف یک روز قابل بازپرداخت نباشد، پولی گرفته نمی‌شود. این صفحه هیچ پرداخت یا بیعانه‌ای نمی‌گیرد.")}</p>
    <p>{L("There is no finished self-serve product on these pages and no self-serve access today. The mockups are scripted previews with invented sample records. Claims about automation appear only when the work logs can prove them.", "در این صفحه‌ها محصول خودخدمت تمام‌شده‌ای وجود ندارد و امروز دسترسی خودخدمت نیست. پیش‌نمایش‌ها نمونه‌های از پیش نوشته‌شده با رکوردهای ساختگی‌اند. ادعا دربارهٔ خودکارسازی فقط وقتی می‌آید که دفترهای ثبت کار بتوانند آن را اثبات کنند.")}</p>
    <nav>{links}</nav>
  </div>
</footer>
<div class="toast" id="toast" role="status" aria-live="polite" hidden></div>
<script src="v2.js"></script>
</body>
</html>
'''


def mock_block(v_name, mock_file, label_en, label_fa, extra=''):
    body = f'''<div class="try-bar"><span class="badge-mock">{L("Mockup · scripted preview · not working software", "پیش‌نمایش · از پیش نوشته‌شده · نرم‌افزار کارا نیست")}</span><a class="btn" href="{mock_file}" target="_blank" rel="noopener">{L("Open full screen", "باز کردن تمام‌صفحه")} ↗</a></div>
<div class="try-frame"><iframe src="{mock_file}" title="{esc(v_name)} mockup" loading="lazy"></iframe></div>
<p class="caption">{L("Invented sample records. The chat answers with canned sentences and no AI is involved. Nothing here is connected to a live system or reads your data.", "رکوردها ساختگی‌اند. گفت‌وگو با جمله‌های آماده پاسخ می‌دهد و هوش مصنوعی در کار نیست. هیچ چیز به سامانهٔ زنده وصل نیست و داده‌های شما را نمی‌خواند.")}</p>{extra}'''
    return sec('mockup', (label_en, label_fa), ('What the back-office behind this district could look like. It is a mockup, shown so you can judge the idea. It is not a product you can log into today.', 'شکل احتمالی پشت‌صحنهٔ این بخش. این یک پیش‌نمایش است تا ایده را بسنجید. محصولی نیست که امروز بتوان وارد آن شد.'), body)


# ---------------------------------------------------------------- kingdom map (addendum §4)
def kingdom_map(cur=None, link=True):
    items = []
    for k in C.ORDER:
        v = C.V[k]; lvl, ken, kfa = C.LEVELS[k]
        nm = v.get('short') or v['name']
        cls = 'kn is-cur' if k == cur else 'kn'
        cur_a = ' aria-current="true"' if k == cur else ''
        items.append(f'<li class="{cls}" data-v="{k}"{cur_a}><a href="{v["file"]}"><span class="kn-lvl">{L("Level %d" % lvl, "سطح %d" % lvl)}</span><b class="kn-name">{L(ken, kfa)}</b><span class="kn-d">{L(*nm)}</span></a></li>')
    return f'<ol class="kingdom" aria-label="Kingdom map">{"".join(items)}</ol>'


def lit_line():
    return f'<p class="muted kmap-note">{L("A business grows through four levels. One district lights up at each level. Show all four; we count demand for each.", "یک کسب‌وکار از چهار سطح رشد می‌کند. در هر سطح یک بخش روشن می‌شود. هر چهار را نشان می‌دهیم و تقاضا را برای هر یک می‌شماریم.")}</p>'


# ---------------------------------------------------------------- the two doors
def doors(v, back_os=True):
    A, B = C.DOOR_A, C.DOOR_B
    door_a = f'''<article class="way way-dfy door-a" id="way-dfy">
  <span class="way-label">{L(*A['badge'])}</span>
  <h3>{L(*A['label'])}</h3>
  <p class="way-lead">{L(*A['full'])}</p>
  <dl>
    <div><dt>{L("Outcome", "نتیجه")}</dt><dd>{L(*v['outcome'])}</dd></div>
    <div><dt>{L("Rough scope", "دامنهٔ تقریبی")}</dt><dd>{L(*v['band_scope'])}</dd></div>
    <div><dt>{L("Success criteria", "معیارهای موفقیت")}</dt><dd>{L("Written with you before we start: {ph:criteria}", "پیش از شروع با شما نوشته می‌شود: {ph:criteria}")}</dd></div>
    <div><dt>{L("Decision date", "تاریخ تصمیم")}</dt><dd>{L("{ph:decision}", "{ph:decision}")}</dd></div>
    <div><dt>{L("Places", "جای‌ها")}</dt><dd>{L("First places only: {ph:stopping}. Left: {ph:places}.", "فقط نخستین جای‌ها: {ph:stopping}. باقی‌مانده: {ph:places}.")}</dd></div>
    <div><dt>{L("The OS in our own work", "سامانه در کار خودمان")}</dt><dd>{L("The operating system is a back-office used to deliver the work. Which parts exist in our own tools today: {ph:os_part}.", "سامانهٔ عامل یک پشت‌صحنه برای تحویل کار است. کدام بخش‌ها امروز در ابزارهای خودمان وجود دارد: {ph:os_part}.")}</dd></div>
  </dl>
  <div class="way-actions"><a class="btn btn-primary" href="#apply" data-apply="{v['id']}-door-a" data-way="with-us" data-vertical="{v['id']}">{L("Apply for this engagement", "درخواست برای این مشارکت")}</a><a class="btn" href="#apply" data-call="{v['id']}-door-a">{L("Book a 30-min call", "رزرو تماس ۳۰ دقیقه‌ای")}</a></div>
</article>'''
    door_b = f'''<article class="way way-ss door-b" id="way-ss">
  <span class="way-label">{L(*B['badge'])}</span>
  <h3>{L(*B['label'])}</h3>
  <p class="way-lead">{L(*B['full'])}</p>
  <p class="state-chip">{L("Today: waitlist only. No date. No self-serve access. On this page the OS exists only as a mockup.", "امروز: فقط فهرست انتظار. بدون تاریخ. بدون دسترسی خودخدمت. در این صفحه سامانه فقط به‌صورت پیش‌نمایش وجود دارد.")}</p>
  <dl>
    <div><dt>{L("What you would get later", "آنچه بعداً می‌گیرید")}</dt><dd>{L("Access to this district\u2019s operating system for your own team, handed over only when the repeating steps are ready. We say what exists only when the work logs can show it.", "دسترسی به سامانهٔ عامل این بخش برای تیم خودتان، که فقط وقتی گام‌های تکراری آماده شوند تحویل می‌شود. فقط وقتی دفترهای ثبت بتوانند نشانش دهند می‌گوییم چه چیزی وجود دارد.")}</dd></div>
    <div><dt>{L("How the OS is named", "نام‌گذاری سامانه")}</dt><dd>{L("{ph:osname}", "{ph:osname}")}</dd></div>
    <div><dt>{L("When you join", "وقتی می‌پیوندید")}</dt><dd>{L("We thank you and write when it is ready to hand over. {ph:waitlist_reply}", "از شما سپاس‌گزاریم و وقتی آمادهٔ تحویل باشد می‌نویسیم. {ph:waitlist_reply}")}</dd></div>
  </dl>
  <div class="way-actions"><a class="btn" href="#apply" data-waitlist="{v['id']}-door-b" data-way="run-yourself" data-vertical="{v['id']}">{L("Join the waitlist", "پیوستن به فهرست انتظار")}</a></div>
</article>'''
    return f'<div class="ways ways-ab">{door_a}{door_b}</div>'


def journey_block():
    """Addendum: TWO WAYS IN, verbatim, plus the journey line."""
    A, B = C.DOOR_A, C.DOOR_B
    body = f'''<div class="ways ways-ab">
 <article class="way way-dfy door-a"><span class="way-label">{L(*A['badge'])}</span><h3>{L("We do it with you", "با شما انجامش می‌دهیم")}</h3>
  <p class="way-lead">{L(*A['full'])}</p>
  <div class="way-actions"><a class="btn btn-primary" href="#apply" data-call="two-ways-a">{L("Book a 30-min call", "رزرو تماس ۳۰ دقیقه‌ای")}</a><a class="btn" href="#apply" data-apply="two-ways-a" data-way="with-us">{L("Apply", "درخواست")}</a></div></article>
 <article class="way way-ss door-b"><span class="way-label">{L(*B['badge'])}</span><h3>{L("Run it yourself", "خودتان اجرا کنید")}</h3>
  <p class="way-lead">{L(*B['full'])}</p>
  <div class="way-actions"><a class="btn" href="#apply" data-waitlist="two-ways-b" data-way="run-yourself">{L("Join the waitlist", "پیوستن به فهرست انتظار")}</a></div></article>
</div>
<p class="hybrid"><b>{L("The journey.", "مسیر.")}</b> {L("By hand with us first. Then the operating system is handed to your team when the repeating steps are ready. No date.", "ابتدا دستی با ما. سپس وقتی گام‌های تکراری آماده شدند، سامانهٔ عامل به تیم شما تحویل داده می‌شود. بدون تاریخ.")}</p>
{C.Qc('ec10p')}'''
    return sec('ways', ('Two ways in', 'دو راه ورود'),
               ('By hand with us first, then the operating system is handed to your team when the repeating steps are ready. No date.', 'ابتدا دستی با ما، سپس وقتی گام‌های تکراری آماده شدند سامانهٔ عامل به تیم شما تحویل داده می‌شود. بدون تاریخ.'), body)


# ---------------------------------------------------------------- vertical page
def vertical_page(v):
    n, k = v['name'], KINGDOM[v['id']]
    lvl, ken, kfa = C.LEVELS[v['id']]
    title = f'{n[0]} · {{business name}}'
    desc = f'{n[0]} (Level {lvl}, {ken}): we do it with you by hand, or join the waitlist to run it yourself. Preview draft. No claim here is more than the work logs can prove.'
    out = [head(title, desc, v['id']), banner(), header(v['id'])]
    hero = f'''<section class="hero"><div class="wrap hero-grid"><div>
  <span class="eyebrow">{L(n[0] + " · " + v["tag"][0], n[1] + " · " + v["tag"][1])}</span>
  <h1>{L(*v['h1'])}</h1>
  <p class="lead">{L(*v['sub'])}</p>
  <div class="promise-lines"><p>{L("We are not delivering a finished operating system. We run this district with you, and help you build " + k[0] + ".", "ما یک سامانهٔ عامل تمام‌شده تحویل نمی‌دهیم. این بخش را با شما اجرا می‌کنیم و کمک می‌کنیم " + k[1] + " را بسازید.")}</p>
  <p class="muted">{L("For: ", "برای: ")}{L(*v['for_'])}</p></div>
  <div class="hero-actions"><a class="btn btn-primary" href="#apply" data-call="{v['id']}-hero">{L("Book a 30-min call", "رزرو تماس ۳۰ دقیقه‌ای")}</a><a class="btn btn-primary" href="#apply" data-apply="{v['id']}-hero" data-way="with-us" data-vertical="{v['id']}">{L("Apply", "درخواست")}</a><a class="btn" href="#apply" data-waitlist="{v['id']}-hero" data-way="run-yourself" data-vertical="{v['id']}">{L("Join the waitlist", "پیوستن به فهرست انتظار")}</a></div>
  </div><div class="hero-aside"><div class="honesty-box"><span class="eyebrow">{L("Honesty box (EC10)", "جعبهٔ صداقت (EC10)")}</span>
    <p>{L("People do the work in these engagements. Agents help where we say so, and you can see the split for your engagement. There is no finished self-serve product on this page. The operating system is a back-office used to deliver the work, on infrastructure that stays under your control {ph:ownservers}.", "در این مشارکت‌ها آدم‌ها کار را انجام می‌دهند. عامل‌ها جایی که می‌گوییم کمک می‌کنند و تقسیم کار را برای مشارکت خود می‌بینید. در این صفحه محصول خودخدمت تمام‌شده‌ای وجود ندارد. سامانهٔ عامل یک پشت‌صحنه برای تحویل کار است، روی زیرساختی که زیر کنترل شما می‌ماند {ph:ownservers}.")}</p></div></div></div>
  <div class="wrap kmap-wrap">{kingdom_map(v['id'])}</div></section>
'''
    out.append(hero)
    out.append(sec('ways', ('Two ways in to this district', 'دو راه ورود به این بخش'),
                   ('Side by side. Doing it with us leads; the waitlist is for running it yourself later. Nothing is promised by a date.', 'کنار هم. «با شما انجامش می‌دهیم» پیشرو است؛ فهرست انتظار برای اجرای بعدی توسط خودتان است. هیچ چیز با تاریخ وعده داده نمی‌شود.'), doors(v)))
    # WHY (card text)
    why_cards = ''.join(C.Qc(c) for c in v['why_cards'])
    six = ''
    if v['id'] == 'bw':
        li = ''.join(f'<li><b>{L(a, b)}</b> — {L(c, d)}</li>' for a, b, c, d in C.SIX)
        six = f'<h3 class="sub-h">{L("The six kinds of touchpoint (card, EC10)", "شش نوع نقطهٔ تماس (کارت، EC10)")}</h3><ul class="six">{li}</ul>'
    dist = ''
    if v.get('districts'):
        rows = ''.join(f'<div class="dist"><div class="dist-head"><span class="dist-n">{num}</span><h4>{L(*nm)}</h4></div><div class="dist-why"><span class="eyebrow">{L("Why", "چرا")}</span>{C.Qc(w)}</div><div class="dist-risk"><span class="eyebrow">{L("Risk", "ریسک")}</span>{C.Qc(r)}</div></div>' for num, nm, w, r in v['districts'])
        dist = f'<h3 class="sub-h">{L("Four districts, used together as one engagement", "چهار بخش، با هم در یک مشارکت")}</h3><div class="dists">{rows}</div>' + C.Qc('h6')
    why = f'''<div class="quotes">{why_cards}</div>{dist}
<div class="library"><span class="tag">{L("LIBRARY", "کتابخانه")}</span><p>{L(*v['library'])}</p></div>{six}'''
    out.append(sec('why', ('Why this district', 'چرا این بخش'),
                   ('Each district comes from the pattern library. The card lines are quoted word for word.', 'هر بخش از کتابخانهٔ الگوها می‌آید. خطوط کارت‌ها عیناً نقل شده‌اند.'), why))
    # HOW
    deliver = ''.join(f'<li>{L(*d)}</li>' for d in v['deliver'])
    risk = ''
    if v['id'] == 'rv':
        risk = f'<p class="policy">{L("District 57\u2019s own risk applies: Changing fees on the installed base (Unity Runtime Fee) and disputed outcome definitions. Vahid signs every figure, and a person decides every refund or redo.", "ریسک خودِ بخش ۵۷ صدق می‌کند: تغییر کارمزد برای پایگاه مشتریان فعلی (کارمزد زمان اجرای Unity) و تعریف‌های مورد اختلاف از نتیجه. وحید هر عدد را امضا می‌کند و یک انسان دربارهٔ هر بازپرداخت یا تکرار کار تصمیم می‌گیرد.")}</p>'
    how = f'''<div class="how-grid"><div><h3>{L("What you receive (draft scope, Vahid to confirm)", "آنچه دریافت می‌کنید (دامنهٔ پیش‌نویس؛ وحید تأیید می‌کند)")}</h3><ul class="deliver">{deliver}</ul>
<p class="muted">{L("Deliverables are a draft reading of Vahid\u2019s description, not a promise.", "خروجی‌ها خوانشی پیش‌نویس از توصیف وحید هستند، نه یک وعده.")}</p></div>
<div><h3>{L("By hand, then automate", "ابتدا دستی، سپس خودکار")}</h3>{honesty_band(v['people'], v['agents'])}</div></div>
{risk}'''
    out.append(sec('how-it-works', ('How it is delivered', 'چگونه تحویل داده می‌شود'),
                   ('People deliver it, every step is logged, and only what repeats becomes the build list.', 'آدم‌ها آن را تحویل می‌دهند، هر گام ثبت می‌شود و فقط آنچه تکرار می‌شود به فهرست ساخت تبدیل می‌شود.'), how))
    crit = f'''<div class="crit-grid">
 <div class="crit"><h3>{L("Written success criteria", "معیارهای موفقیت مکتوب")}</h3><p>{L("Written with you before any work starts, from your own words. Draft criteria to react to, from the outcome above: " , "پیش از شروع هر کاری، از کلمات خودتان نوشته می‌شود. معیارهای پیش‌نویس برای واکنش، از نتیجهٔ بالا: ")}{L(*v['outcome'])}</p><p>{L("Final criteria: {ph:criteria}", "معیارهای نهایی: {ph:criteria}")}</p></div>
 <div class="crit"><h3>{L("Decision date", "تاریخ تصمیم")}</h3><p>{L("The date we look at the criteria together and decide: {ph:decision}.", "تاریخی که معیارها را با هم بررسی می‌کنیم و تصمیم می‌گیریم: {ph:decision}.")}</p></div>
 <div class="crit"><h3>{L("Stopping point", "نقطهٔ توقف")}</h3><p>{L("A set number of customers is delivered by hand: {ph:stopping}. Places left: {ph:places}. After that: automate or stop.", "تعداد معینی مشتری با دست خدمت می‌گیرند: {ph:stopping}. جای‌های باقی‌مانده: {ph:places}. پس از آن: خودکار کنید یا متوقف شوید.")}</p></div>
</div>{C.Qc('la6')}{C.Qc('la10')}
<p class="muted">{L("We show all four districts, count applications and waitlist sign-ups separately for each, and open or deepen only the district that earns them. A popular waitlist is demand for a later self-serve OS, not a reason to promise one now. Where a place is not yet open, you can still apply; Vahid decides each one.", "هر چهار بخش را نشان می‌دهیم، درخواست‌ها و نام‌نویسی‌های فهرست انتظار را برای هر بخش جدا می‌شماریم و فقط بخشی را باز یا عمیق می‌کنیم که آن‌ها را جذب کند. فهرست انتظار پرطرفدار، تقاضا برای یک سامانهٔ خودخدمت در آینده است، نه دلیلی برای وعده دادن آن اکنون. اگر جایی هنوز باز نشده، باز هم می‌توانید درخواست دهید؛ وحید دربارهٔ هر یک تصمیم می‌گیرد.")}</p>'''
    out.append(sec('success', ('Success criteria, decision date, stopping point', 'معیارهای موفقیت، تاریخ تصمیم، نقطهٔ توقف'),
                   ('Every engagement is paid and has written success criteria and a decision date (LA6). No payment is taken on this page.', 'هر مشارکت پولی است و معیارهای موفقیت مکتوب و تاریخ تصمیم دارد (LA6). در این صفحه پرداختی گرفته نمی‌شود.'), crit))
    out.append(how_block())
    out.append(rules_block())
    out.append(mock_block(n[0], v['mock'], 'The back-office behind this district (mockup)', 'پشت‌صحنهٔ این بخش (پیش‌نمایش)',
                          extra=f'<p class="muted" style="margin-top:12px">{L("For the existing example of a vertical OS, see ", "برای نمونهٔ موجود یک سامانهٔ عمودی، ببینید: ")}<a href="salesmate.html">{L("SalesMate, what a vertical OS looks like", "سیلزمیت، یک سامانهٔ عمودی چه شکلی است")}</a>.</p>'))
    out.append(proof_block())
    out.append(faq_block())
    out.append(form_block(v['id']))
    out.append(footer())
    (ROOT / v['file']).write_text(''.join(out), encoding='utf-8')


# ---------------------------------------------------------------- SalesMate (example vertical OS)
def salesmate_page():
    roles = [('Bid Analyst', 'Identifies the requirements and open questions in a tender.', 'نیازها و پرسش‌های باز یک مناقصه را شناسایی می‌کند.'),
             ('Market Analyst', 'Explains how a change in the sample price index affects the items under review.', 'توضیح می‌دهد تغییر در شاخص قیمت نمونه چگونه بر موارد در حال بررسی اثر می‌گذارد.'),
             ('Sourcing Scout', 'Compares listed parts using their specification and available quote.', 'قطعات فهرست را با مشخصات و قیمت موجود مقایسه می‌کند.'),
             ('Margin Analyst', 'Shows how quantities, cost and selling price affect the offer margin.', 'نشان می‌دهد تعداد، هزینه و قیمت فروش چگونه بر حاشیه سود پیشنهاد اثر می‌گذارد.')]
    rl = ''.join(f'<div class="role"><b>{L(a, a)}</b><small>{L("In the mockup, it would: ", "در پیش‌نمایش، می‌تواند: ")}{L(b, c)}</small></div>' for a, b, c in roles)
    out = [head('SalesMate · what a vertical OS looks like · {business name}', 'SalesMate is shown as an example of a vertical operating system: an interactive mockup with invented sample records. Preview draft.', 'sm'), banner(), header('sm')]
    out.append(f'''<section class="hero"><div class="wrap hero-grid"><div>
  <span class="eyebrow">{L("Secondary · example vertical OS · mockup", "فرعی · نمونهٔ سامانهٔ عمودی · پیش‌نمایش")}</span>
  <h1>{L("SalesMate: what a vertical OS looks like.", "سیلزمیت: یک سامانهٔ عمودی چه شکلی است.")}</h1>
  <p class="lead">{L("A vertical OS is a set of desks and tools set up for one kind of work, where agents would draft and people approve. SalesMate is the existing example, for sales. The four districts (Go-to-Market, Brand World, Community, Loyalty & Belonging, Revenue Model) are the same idea for four other parts of a business. Each is a back-office we use to deliver the work, not a finished product you can log into today.", "سامانهٔ عمودی مجموعه‌ای از میزها و ابزارهای ساخته‌شده برای یک نوع کار است، جایی که عامل‌ها پیش‌نویس می‌کنند و آدم‌ها تأیید می‌کنند. سیلزمیت نمونهٔ موجود برای فروش است. چهار بخش (ورود به بازار، دنیای برند، جامعه، وفاداری و تعلق، مدل درآمد) همین ایده برای چهار بخش دیگر کسب‌وکارند. هر یک پشت‌صحنه‌ای است که برای تحویل کار به کار می‌بریم، نه محصول تمام‌شده‌ای که امروز بتوان واردش شد.")}</p>
  <div class="promise-lines"><p>{L("How SalesMate is used today, if at all: {ph:sm_status}. We say \u201cworking today\u201d only after Vahid confirms it and a log can show it.", "سیلزمیت امروز چگونه استفاده می‌شود، اگر استفاده می‌شود: {ph:sm_status}. عبارت «امروز کار می‌کند» را فقط پس از تأیید وحید و وقتی یک دفتر ثبت آن را نشان دهد به کار می‌بریم.")}</p></div>
  <div class="hero-actions"><a class="btn btn-primary" href="#mockup">{L("See the mockup", "پیش‌نمایش را ببینید")}</a><a class="btn" href="index.html">{L("Back to the four districts", "بازگشت به چهار بخش")}</a></div>
  </div><div class="hero-aside"><div class="honesty-box"><span class="eyebrow">{L("Honesty box (EC10)", "جعبهٔ صداقت (EC10)")}</span><p>{L("This page shows an interface, not a delivered result. The sample records are invented, the chat is scripted, and nothing here reads your data. People approve every step that would go out.", "این صفحه یک رابط را نشان می‌دهد، نه نتیجهٔ تحویل‌شده. رکوردها ساختگی‌اند، گفت‌وگو از پیش نوشته شده و هیچ‌چیز داده‌های شما را نمی‌خواند. هر گامی که قرار است خارج شود را آدم‌ها تأیید می‌کنند.")}</p></div></div></div></section>
''')
    out.append(mock_block('SalesMate', 'mockups/salesmate.html', 'The SalesMate mockup', 'پیش‌نمایش سیلزمیت'))
    out.append(sec('roles', ('Roles shown in the mockup', 'نقش‌های نشان‌داده‌شده در پیش‌نمایش'),
                   ('These are roles in the interface mockup, not staff and not working software. A person approves anything that goes out.', 'این‌ها نقش‌های درون پیش‌نمایش رابط هستند، نه کارکنان و نه نرم‌افزار کارا. هر چیزی که خارج می‌شود را یک انسان تأیید می‌کند.'),
                   f'<div class="roles">{rl}</div>'))
    out.append(sec('kmap', ('The same idea, for four districts', 'همین ایده، برای چهار بخش'), None, kingdom_map() + lit_line()))
    out.append(rules_block(short=True))
    out.append(form_block('sm'))
    out.append(footer())
    (ROOT / 'salesmate.html').write_text(''.join(out), encoding='utf-8')


# ---------------------------------------------------------------- hub
HUB_CARD = {
    'gm': (('A working way to find, win and learn from the first customers, with one number and a weekly rhythm to steer by.', 'راهی کارآمد برای یافتن، جذب و آموختن از مشتریان نخست، با یک عدد و یک ریتم هفتگی برای هدایت.'), '{ph:weeks} weeks · {ph:price} · {ph:sessions}'),
    'bw': (('One brand world that looks, feels and behaves the same at every point where people meet the brand.', 'یک دنیای برند که در هر نقطه‌ای که مردم با برند روبه‌رو می‌شوند یکسان به نظر می‌رسد، حس می‌شود و رفتار می‌کند.'), '{ph:weeks} weeks · {ph:price} · {ph:revisions}'),
    'cl': (('Customers who stay, who belong, and who bring the next ones. A plan for renewal that starts early, a community or council with a real say, and review and referral loops that are asked the same way of everyone, and published whole.', 'مشتریانی که می‌مانند، تعلق دارند و مشتریان بعدی را می‌آورند. طرحی برای تمدید که زود آغاز می‌شود، یک جامعه یا شورا با رأی واقعی، و حلقه‌های بازبینی و معرفی که از همه یکسان پرسیده می‌شود و کامل منتشر می‌شوند.'), '{ph:weeks} weeks, {ph:price}'),
    'rv': (('A chosen way for the business to earn, priced and written so customers can see and check what they pay for.', 'شیوه‌ای برگزیده برای کسب درآمد کسب‌وکار، قیمت‌گذاری و نوشته‌شده تا مشتریان بتوانند آنچه می‌پردازند را ببینند و بررسی کنند.'), '{ph:weeks} weeks · {ph:price}'),
}
HUB_CARD['bw'] = ((C.V['bw']['outcome'][0], C.V['bw']['outcome'][1]), HUB_CARD['bw'][1])
HUB_CARD['gm'] = ((C.V['gm']['outcome'][0], C.V['gm']['outcome'][1]), HUB_CARD['gm'][1])
HUB_CARD['rv'] = ((C.V['rv']['outcome'][0], C.V['rv']['outcome'][1]), HUB_CARD['rv'][1])


def hub_page():
    out = [head('{business name} · four districts, two ways in', 'Four districts of your business, one at each level: go-to-market, brand world, community and loyalty, revenue model. We do it with you by hand, or you join the waitlist to run it yourself later. Preview draft; no claim beyond what the work logs can prove.', 'hub'),
           banner(), header('hub')]
    out.append(f'''<section class="hero"><div class="wrap hero-grid"><div>
  <span class="eyebrow">{L("Draft · by hand first, then handed to your own team", "پیش‌نویس · ابتدا دستی، سپس تحویل به تیم خودتان")}</span>
  <h1>{L("Four districts of your business, one at each level.", "چهار بخش از کسب‌وکار شما، یکی در هر سطح.")} <span class="h1-sub">{L("We run the one you need with you \u2014 and, when it is ready, you run it yourself.", "آن را که لازم دارید با شما اجرا می‌کنیم \u2014 و وقتی آماده شد، خودتان اجرا می‌کنید.")}</span></h1>
  <p class="lead">{L("Start with a by-hand engagement: {ph:studio} designs and runs one district beside your team, logs every step, and shows you what people did and what agents did. The operating system behind that work is a back-office Vahid already uses. It is handed to your team only after the repeating steps are ready \u2014 never promised as a finished product today.", "با یک مشارکت دستی شروع کنید: {ph:studio} یک بخش را کنار تیم شما طراحی و اجرا می‌کند، هر گام را ثبت می‌کند و نشان می‌دهد آدم‌ها چه کردند و عامل‌ها چه کردند. سامانهٔ عامل پشت آن کار، پشت‌صحنه‌ای است که وحید همین حالا به کار می‌برد. فقط پس از آماده شدن گام‌های تکراری به تیم شما تحویل داده می‌شود \u2014 و امروز هرگز به‌عنوان محصول تمام‌شده وعده داده نمی‌شود.")}</p>
  <div class="promise-lines"><p>{L("We are not delivering an operating system as a finished product. We help you use it to build your own kingdom: your way to first customers, your brand world, your community of customers who stay, and your way of earning. How, if at all, to name the back-office OS on the page: {ph:osname}.", "ما سامانهٔ عامل را به‌عنوان محصول تمام‌شده تحویل نمی‌دهیم. کمک می‌کنیم با آن قلمرو خودتان را بسازید: راه خودتان تا مشتریان نخست، دنیای برند، جامعهٔ مشتریانی که می‌مانند و شیوهٔ کسب درآمد. چگونه، اگر اصلاً، سامانهٔ پشت‌صحنه در صفحه نام‌گذاری شود: {ph:osname}.")}</p></div>
  <div class="hero-actions"><a class="btn btn-primary" href="#apply" data-call="hub-hero">{L("Book a 30-min call", "رزرو تماس ۳۰ دقیقه‌ای")}</a><a class="btn btn-primary" href="#apply" data-apply="hub-hero" data-way="with-us">{L("Apply", "درخواست")}</a><a class="btn" href="#apply" data-waitlist="hub-hero" data-way="run-yourself">{L("Join the waitlist", "پیوستن به فهرست انتظار")}</a></div>
  </div><div class="hero-aside"><div class="honesty-box"><span class="eyebrow">{L("Who does the work (EC10)", "چه کسی کار را انجام می‌دهد (EC10)")}</span>
    <p>{L("People do the work in these engagements. Agents help where we say so, and you can see the split for your engagement. There is no finished self-serve product on this page. The operating system is a back-office used to deliver the work, on infrastructure that stays under your control {ph:ownservers}.", "در این مشارکت‌ها آدم‌ها کار را انجام می‌دهند. عامل‌ها جایی که می‌گوییم کمک می‌کنند و تقسیم کار را برای مشارکت خود می‌بینید. در این صفحه محصول خودخدمت تمام‌شده‌ای وجود ندارد. سامانهٔ عامل یک پشت‌صحنه برای تحویل کار است، روی زیرساختی که زیر کنترل شما می‌ماند {ph:ownservers}.")}</p></div>
    {C.Qc('ec10w')}</div></div></section>
''')
    out.append(sec('kingdom', ('The kingdom map: how a business grows', 'نقشهٔ قلمرو: چگونه یک کسب‌وکار رشد می‌کند'),
                   ('Market Port \u2192 Brand Rings \u2192 Continuity Kingdom \u2192 Civilization. One district lights up at each level.', 'بندر بازار \u2192 حلقه‌های برند \u2192 قلمرو تداوم \u2192 تمدن. در هر سطح یک بخش روشن می‌شود.'), kingdom_map() + lit_line()))
    cards = ''
    for k in C.ORDER:
        v = C.V[k]; lvl, ken, kfa = C.LEVELS[k]
        (oe, of), scope = HUB_CARD[k]
        cards += f'''<article class="vcard" data-v="{k}"><span class="eyebrow">{L("Level %d · %s" % (lvl, ken), "سطح %d · %s" % (lvl, kfa))}</span><h3>{L(*v['name'])}</h3>
  <p>{L(oe, of)}</p><p class="muted"><b>{L("For: ", "برای: ")}</b>{L(*v['for_'])}</p>
  <p class="scope"><span class="tag">{L("SCOPE", "دامنه")}</span> {L(scope, scope)}</p>
  <div class="way-actions"><a class="btn btn-primary" href="#apply" data-apply="hub-card-{k}" data-way="with-us" data-vertical="{k}">{L("Do it with us", "با ما انجامش بده")}</a><a class="btn" href="#apply" data-waitlist="hub-card-{k}" data-way="run-yourself" data-vertical="{k}">{L("Join the waitlist", "فهرست انتظار")}</a></div>
  <a class="more" href="{v['file']}">{L("Why, how and both doors", "چرا، چگونه و هر دو در")} →</a></article>'''
    out.append(sec('districts', ('Four districts, one per level', 'چهار بخش، یکی در هر سطح'),
                   ('Each district has its own page with why it exists, how it is delivered, and both doors. \u201cDo it with us\u201d leads.', 'هر بخش صفحهٔ خودش را دارد با اینکه چرا هست، چگونه تحویل می‌شود و هر دو در. «با ما انجامش بده» پیشرو است.'), f'<div class="vgrid vgrid-4">{cards}</div>'))
    out.append(journey_block())
    out.append(sec('who', ('Who does what', 'چه کسی چه می‌کند'),
                   ('For every engagement the plan says which steps people do and which agents help with, and you see the people share. No percentages until the log supports them.', 'برای هر مشارکت، طرح می‌گوید کدام گام‌ها را آدم‌ها انجام می‌دهند و عامل‌ها در کدام کمک می‌کنند و سهم انسان را می‌بینید. تا وقتی دفتر ثبت پشتوانه نداشته باشد درصدی نمایش داده نمی‌شود.'),
                   honesty_band(('{ph:who} deliver each engagement by hand. A person reviews every outcome an agent touched before you receive it.', '{ph:who} هر مشارکت را با دست تحویل می‌دهند. یک انسان هر نتیجه‌ای را که عامل به آن دست زده پیش از رسیدن به شما بررسی می‌کند.'),
                                ('Agents may draft options, comparison tables, review asks or test set-ups where the engagement plan says so. They write the log as the work happens. Steps that repeat become the build list.', 'عامل‌ها ممکن است جایی که طرح مشارکت می‌گوید گزینه‌ها، جدول‌های مقایسه، درخواست‌های بازبینی یا آماده‌سازی آزمون را پیش‌نویس کنند. هم‌زمان با کار، دفتر ثبت را می‌نویسند. گام‌های تکراری فهرست ساخت می‌شوند.')) + C.Qc('ailead')))
    out.append(how_block())
    out.append(sec('demand', ('Measured, then opened one at a time', 'سنجیده‌شده، سپس یکی‌یکی باز می‌شود'),
                   ('We show all four districts, count applications (we do it with you) and waitlist sign-ups (run it yourself) separately for each, and open or deepen only the district that earns them.', 'هر چهار بخش را نشان می‌دهیم، درخواست‌ها (با شما انجامش می‌دهیم) و نام‌نویسی‌های فهرست انتظار (خودتان اجرا کنید) را برای هر بخش جدا می‌شماریم و فقط بخشی را باز یا عمیق می‌کنیم که آن‌ها را جذب کند.'),
                   C.Qc('la10') + C.Qc('la6') + f'<p class="muted">{L("A popular waitlist is demand for a later self-serve OS, not a reason to promise one now.", "فهرست انتظار پرطرفدار، تقاضا برای یک سامانهٔ خودخدمت در آینده است، نه دلیلی برای وعده دادن آن اکنون.")}</p>'))
    out.append(proof_block())
    out.append(rules_block())
    mocks = ''.join(f'<a class="vcard small" data-v="{k}" href="{C.V[k]["file"]}#mockup"><span class="badge-mock">{L("Mockup · not built yet", "پیش‌نمایش · هنوز ساخته نشده")}</span><h3>{L(*C.V[k]["name"])}</h3><p class="muted">{L("Scripted preview of the back-office behind this district.", "پیش‌نمایش از پیش نوشتهٔ پشت‌صحنهٔ این بخش.")}</p></a>' for k in C.ORDER)
    out.append(sec('building-toward', ('What the log is building toward. Mockups, not built yet.', 'آنچه دفتر ثبت به سوی آن می‌سازد. پیش‌نمایش‌ها، هنوز ساخته نشده.'),
                   ('These are scripted previews with invented sample records. They show the idea of a district back-office; they are not working software and nothing in them reads your data.', 'این‌ها پیش‌نمایش‌های از پیش نوشته‌شده با رکوردهای ساختگی‌اند. ایدهٔ پشت‌صحنهٔ هر بخش را نشان می‌دهند؛ نرم‌افزار کارا نیستند و هیچ‌چیز در آن‌ها داده‌های شما را نمی‌خواند.'), f'<div class="vgrid vgrid-4">{mocks}</div>'))
    sec2 = f'''<div class="vgrid"><a class="vcard small" data-v="sm" href="salesmate.html"><span class="badge-mock">{L("Mockup · example", "پیش‌نمایش · نمونه")}</span><h3>{L("SalesMate · what a vertical OS looks like", "سیلزمیت · یک سامانهٔ عمودی چه شکلی است")}</h3><p class="muted">{L("The existing example OS, for sales. Shown so you can judge the idea.", "سامانهٔ نمونهٔ موجود، برای فروش. برای سنجش ایده نشان داده می‌شود.")}</p></a>
<div class="vcard small"><span class="badge-mock">{L("Earlier spaces", "فضاهای پیشین")}</span><h3>{L("Earlier example spaces", "فضاهای نمونهٔ پیشین")}</h3><p class="muted">{L("The earlier example spaces are not shown here; their ideas now live in the four districts. Whether to keep them as secondary pages: {ph:old_spaces}.", "فضاهای نمونهٔ پیشین اینجا نشان داده نمی‌شوند؛ ایده‌هایشان اکنون در چهار بخش است. اینکه آیا به‌عنوان صفحه‌های فرعی نگه داشته شوند: {ph:old_spaces}.")}</p></div></div>'''
    out.append(sec('secondary', ('More examples and earlier spaces', 'نمونه‌های بیشتر و فضاهای پیشین'), ('Secondary. These are not the offer; they show what a vertical OS looks like.', 'فرعی. این‌ها پیشنهاد نیستند؛ نشان می‌دهند یک سامانهٔ عمودی چه شکلی است.'), sec2))
    out.append(faq_block())
    out.append(form_block('hub', hub=True))
    out.append(footer())
    (ROOT / 'index.html').write_text(''.join(out), encoding='utf-8')


def build():
    ROOT.mkdir(parents=True, exist_ok=True)
    css = (OLD / 'shared.css').read_text(encoding='utf-8')
    css = re.sub(r'data-page=mb\b', 'data-page=bw', css)
    css = re.sub(r'data-page=cs\b', 'data-page=gm', css)
    css = re.sub(r'data-page=as\b', 'data-page=rv', css)
    css = re.sub(r'data-space=mb\b', 'data-space=bw', css)
    css = re.sub(r'data-space=cs\b', 'data-space=gm', css)
    css = re.sub(r'data-space=as\b', 'data-space=rv', css)
    # Level 3 tone (indigo / rose), derived from the plum/coral blocks
    from tones import cl_from_bw
    blocks = re.findall(r':root\[data-page=bw\][^{]*\{[^}]*\}', css)
    css += '\n/* cl tone (Community, Loyalty & Belonging) */\n' + '\n'.join(cl_from_bw(b) for b in blocks) + '\n'
    css += '\n' + (Path(__file__).resolve().parent / 'v2.css').read_text(encoding='utf-8')
    (ROOT / 'shared.css').write_text(css, encoding='utf-8')
    shutil.copyfile(Path(__file__).resolve().parent / 'v2.js', ROOT / 'v2.js')
    hub_page(); salesmate_page()
    for k in C.ORDER:
        vertical_page(C.V[k])
    print('built', [p[1] for p in PAGES])


if __name__ == '__main__':
    build()
