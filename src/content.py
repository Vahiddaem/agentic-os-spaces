"""Landing v3 copy. English from landing-copy-v3.md; Persian from fa_copy.py. CARD quotes stay in quotes.py."""
from __future__ import annotations
import json
from pathlib import Path
from ui import L
from copy_parse import parse
from fa_copy import fa
from quotes import Q, Qc, SIX, FIVE_STEPS  # noqa: F401

COPY = parse()
MVP = json.loads(Path('/workspace/by-hand/district-agents-mvp.json').read_text(encoding='utf-8'))

BRAND = 'Alia Flow'
SLOGAN = ('Your trusted leadership or kingdom partner',
          'شریک مورد اعتماد رهبری یا قلمرو شما')
MOCK_LABEL = ("a preview of the Alia Flow OS we're building",
              'پیش‌نمایشی از سامانهٔ عامل Alia Flow که در حال ساخت آن هستیم')
CONTACT = 'Vahid.daeminanloo@gmail.com'
TEAM = ("Alia Flow's team works through it with you, using our own back-office tools.",
        'تیم Alia Flow این کار را با ابزارهای پشت‌صحنهٔ خود، همراه شما پیش می‌برد.')
TEAM_LONG = ("Alia Flow's team works through it with you, using our own back-office tools. People do the work. Agents help only where the engagement plan says so, and you can see the split for your engagement. A person reviews every outcome an agent touched before you receive it.",
             'تیم Alia Flow این کار را با ابزارهای پشت‌صحنهٔ خود، همراه شما پیش می‌برد. آدم‌ها کار را انجام می‌دهند. عامل‌ها فقط جایی کمک می‌کنند که طرح مشارکت می‌گوید، و تقسیم کار را برای مشارکت خود می‌بینید. یک انسان هر نتیجه‌ای را که عامل به آن دست زده پیش از رسیدن به شما بررسی می‌کند.')

ORDER = ['gm', 'bw', 'cl', 'rv']
LEVEL_NO = {'gm': 1, 'bw': 2, 'cl': 3, 'rv': 4}

# Map mvp level list by id
MVP_BY_ID = {lv['id']: lv for lv in MVP['levels']}


def LF(en):
    """Bilingual span from an English string that exists in the landing-copy map."""
    return L(en, fa(en))


# Shared doors (from the markdown shared section, plus FA)
DOOR_INTRO = (
    'There is no booking link and no self-serve calendar. “Book a 30-minute call” means: send an application. Vahid, with Alia Flow, reads every application and chooses whom to call. A call is not guaranteed by sending the form. Nothing is charged on this page.',
    'پیوند رزرو و تقویم خودخدمت وجود ندارد. «رزرو تماس ۳۰ دقیقه‌ای» یعنی یک درخواست بفرستید. وحید، همراه با Alia Flow، هر درخواست را می‌خواند و انتخاب می‌کند با چه کسی تماس بگیرد. ارسال فرم تضمینی برای تماس نیست. در این صفحه چیزی دریافت نمی‌شود.',
)
FAIL_SEND = (
    'If an application or waitlist sign-up fails to send, write to Vahid.daeminanloo@gmail.com.',
    'اگر ارسال درخواست یا پیوستن به فهرست انتظار ناموفق بود، به Vahid.daeminanloo@gmail.com بنویسید.',
)
DOOR_A = dict(
    badge=('Door A · primary', 'درِ الف · اصلی'),
    title=('We do it with you', 'با شما انجامش می‌دهیم'),
    lead=("Alia Flow's team works through this circle with you, using our own back-office tools, beside your team. You get the outcome of the circle, a written log of every step, and a clear view of what people did and what agents did.",
          'تیم Alia Flow این دایره را با ابزارهای پشت‌صحنهٔ خود، کنار تیم شما، همراهتان پیش می‌برد. نتیجهٔ دایره، دفتر ثبت مکتوب هر گام، و نمای روشنی از کار آدم‌ها و کار عامل‌ها را می‌گیرید.'),
    price=('$15,000 a month.', '۱۵٬۰۰۰ دلار در ماه.'),
    setup=('About three months (about $50,000 for the setup period).',
           'حدود سه ماه (حدود ۵۰٬۰۰۰ دلار برای دورهٔ راه‌اندازی).'),
    after=('After setup: continue by hand at $15,000 a month, or buy the OS (Door B).',
           'پس از راه‌اندازی: دستی با ۱۵٬۰۰۰ دلار در ماه ادامه دهید، یا سامانهٔ عامل را بخرید (درِ ب).'),
    agree=('Written success criteria and a decision date are agreed before work starts. {ph:deliverables} {ph:refund}',
           'معیارهای موفقیت مکتوب و تاریخ تصمیم پیش از شروع کار توافق می‌شوند. {ph:deliverables} {ph:refund}'),
)
DOOR_B = dict(
    badge=('Door B · waitlist only', 'درِ ب · فقط فهرست انتظار'),
    title=('Run it yourself', 'خودتان اجرا کنید'),
    lead=('Join the waitlist for an on-premises Alia Flow OS for your own team.',
          'به فهرست انتظار سامانهٔ عامل Alia Flow نصب‌شده در محل، برای تیم خودتان، بپیوندید.'),
    price=('From $100,000, covering hardware and data-centre setup, OS install, training, and one year of after-sales support.',
           'از ۱۰۰٬۰۰۰ دلار، شامل سخت‌افزار و راه‌اندازی مرکز داده، نصب سامانهٔ عامل، آموزش، و یک سال پشتیبانی پس از فروش.'),
    yearly=('Yearly update fee: a fraction of that price. {ph:yearly}',
            'هزینهٔ به‌روزرسانی سالانه: کسری از آن قیمت. {ph:yearly}'),
    state=('There is no date and no self-serve access today. Joining the waitlist is not a promise that the OS is ready, and not a promise of a date.',
           'امروز نه تاریخی هست و نه دسترسی خودخدمت. پیوستن به فهرست انتظار وعدهٔ آماده بودن سامانه نیست و وعدهٔ تاریخ نیست.'),
)
DATA_STAYS = (
    'The claim that data stays inside your company applies only to the on-premises OS, once it is installed at your site. It is not a claim about Door A, and it is not made for any tool used while we work with you by hand. {ph:data}',
    'ادعا که داده داخل شرکت شما می‌ماند فقط برای سامانهٔ عامل نصب‌شده در محل صدق می‌کند، وقتی در محل شما نصب شده باشد. این ادعا دربارهٔ درِ الف نیست، و برای هیچ ابزاری که هنگام کار دستی با شما به کار می‌رود مطرح نمی‌شود. {ph:data}',
)

HUB_FAQ = [
    (('Is this software I can log into today?', 'آیا این نرم‌افزاری است که امروز بتوانم وارد آن شوم؟'),
     ('Not as a finished product. Door A is a by-hand engagement. The mockup on each circle page is “a preview of the Alia Flow OS we\'re building.” Door B is a waitlist for an on-premises OS; there is no date and no self-serve access today.',
      'نه به‌عنوان محصول تمام‌شده. درِ الف یک مشارکت دستی است. پیش‌نمایش در صفحهٔ هر دایره «پیش‌نمایشی از سامانهٔ عامل Alia Flow که در حال ساخت آن هستیم» است. درِ ب فهرست انتظار برای سامانهٔ عامل نصب‌شده در محل است؛ امروز نه تاریخی هست و نه دسترسی خودخدمت.')),
    (('How do I get a 30-minute call?', 'چطور تماس ۳۰ دقیقه‌ای بگیرم؟'),
     ('There is no booking link. Send an application. Vahid, with Alia Flow, reads it and chooses whom to call. A call is not guaranteed by sending the form.',
      'پیوند رزروی وجود ندارد. یک درخواست بفرستید. وحید، همراه با Alia Flow، آن را می‌خواند و انتخاب می‌کند با چه کسی تماس بگیرد. ارسال فرم تضمینی برای تماس نیست.')),
    (('What does it cost?', 'هزینه‌اش چقدر است؟'),
     ('Door A is $15,000 a month, with about three months’ setup (about $50,000). After setup you can continue by hand at $15,000 a month, or buy the OS. Door B, the on-premises OS, is from $100,000, plus a yearly update fee {ph:yearly}. Nothing is charged on this page.',
      'درِ الف ۱۵٬۰۰۰ دلار در ماه است، با حدود سه ماه راه‌اندازی (حدود ۵۰٬۰۰۰ دلار). پس از راه‌اندازی می‌توانید دستی با ۱۵٬۰۰۰ دلار در ماه ادامه دهید، یا سامانهٔ عامل را بخرید. درِ ب، سامانهٔ عامل نصب‌شده در محل، از ۱۰۰٬۰۰۰ دلار است، به‌اضافهٔ هزینهٔ به‌روزرسانی سالانه {ph:yearly}. در این صفحه چیزی دریافت نمی‌شود.')),
    (('Do I pay on this page?', 'آیا در این صفحه پرداخت می‌کنم؟'),
     ('No.', 'خیر.')),
    (('Who does the work?', 'کار را چه کسی انجام می‌دهد؟'),
     TEAM_LONG),
    (('Where does my data go?', 'دادهٔ من کجا می‌رود؟'),
     DATA_STAYS),
    (('How soon will I hear back?', 'چه‌وقت پاسخ می‌گیرم؟'),
     ('Within a week, we\'ll set up a 30-minute call with you, by phone or online. A call is not guaranteed by sending the form; Vahid, with Alia Flow, chooses whom to call. Nothing has been charged when you apply.',
      'ظرف یک هفته، یک تماس ۳۰ دقیقه‌ای با شما می‌گذاریم، تلفنی یا آنلاین. ارسال فرم تضمینی برای تماس نیست؛ وحید، همراه با Alia Flow، انتخاب می‌کند با چه کسی تماس بگیرد. هنگام درخواست چیزی دریافت نشده است.')),
    (('What if it does not fit?', 'اگر مناسب نباشد چه؟'),
     ('We would say so on the call, before any agreement. {ph:refund}',
      'در تماس، پیش از هر توافق، این را می‌گوییم. {ph:refund}')),
]


def circle(cid):
    return COPY['circles'][cid]


def agents(cid):
    return MVP_BY_ID[cid]['agents']


def thanks_payload():
    """EN/FA thank-you bodies for the browser script, keyed by trial id."""
    out = {}
    for cid in ORDER:
        c = circle(cid)
        out[cid] = {
            'usTitleEn': 'Thanks, your application was received.',
            'usTitleFa': 'سپاس، درخواست شما دریافت شد.',
            'usBodyEn': c['thanks_a'],
            'usBodyFa': fa(c['thanks_a']),
            'wlTitleEn': 'You are on the waitlist.',
            'wlTitleFa': 'شما در فهرست انتظار هستید.',
            'wlBodyEn': c['thanks_b'],
            'wlBodyFa': fa(c['thanks_b']),
        }
    # hub / not-sure / salesmate: shared wording without a circle name in the first line
    out['hub'] = out['not-sure'] = dict(
        usTitleEn='Thanks, your application was received.',
        usTitleFa='سپاس، درخواست شما دریافت شد.',
        usBodyEn='Thanks. Your application has been received. Vahid, with Alia Flow, reads every application and chooses whom to call for 30 minutes. A call is not guaranteed by this form. Within a week, we\'ll set up a 30-minute call with you, by phone or online. A call is not guaranteed by this form. Nothing has been charged.\n\nWhile you wait, you may find it useful to read “Prepare for your 30-minute call” and the questions people often ask, on the circle page that fits you. If we call, those notes will help us use the time well.',
        usBodyFa='سپاس. درخواست شما دریافت شد. وحید، همراه با Alia Flow، هر درخواست را می‌خواند و انتخاب می‌کند با چه کسی برای ۳۰ دقیقه تماس بگیرد. ارسال این فرم تضمینی برای تماس نیست. ظرف یک هفته، یک تماس ۳۰ دقیقه‌ای با شما می‌گذاریم، تلفنی یا آنلاین. ارسال این فرم تضمینی برای تماس نیست. چیزی دریافت نشده است.\n\nدر زمان انتظار، شاید خواندن «آماده‌شدن برای تماس ۳۰ دقیقه‌ای» و پرسش‌هایی که معمولاً پرسیده می‌شود، در صفحهٔ دایره‌ای که به شما می‌خورد، مفید باشد. اگر تماس بگیریم، آن یادداشت‌ها کمک می‌کند از وقت خوب استفاده کنیم.',
        wlTitleEn='You are on the waitlist.',
        wlTitleFa='شما در فهرست انتظار هستید.',
        wlBodyEn='You are on the waitlist for an Alia Flow operating system. We will write when it is ready to hand over to a team’s own people. That is not a promise of a date, and there is no self-serve access today. Nothing has been charged.\n\nThe claim that data stays inside your company applies only once an on-premises OS is installed at your site. If you would rather start by working with us by hand, you can apply for that instead; we still choose whom to call.',
        wlBodyFa='شما در فهرست انتظار یک سامانهٔ عامل Alia Flow هستید. وقتی آمادهٔ تحویل به افراد خود یک تیم باشد برایتان می‌نویسیم. این وعدهٔ تاریخ نیست و امروز دسترسی خودخدمت وجود ندارد. چیزی دریافت نشده است.\n\nادعا که داده داخل شرکت شما می‌ماند فقط وقتی صدق می‌کند که سامانهٔ عامل در محل شما نصب شده باشد. اگر ترجیح می‌دهید ابتدا دستی با ما کار کنید، می‌توانید برای آن درخواست بدهید؛ ما همچنان انتخاب می‌کنیم با چه کسی تماس بگیریم.',
    )
    out['sm'] = out['hub']
    return out
