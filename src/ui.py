"""Bilingual helpers for the v2 pages. Every visible string is written twice (EN, FA) and shown by html[lang]."""
import re
from html import escape

PH = {  # name: (EN label, FA label)  -> rendered as a visible [Vahid fills: ...] marker
    'business': ('business name', 'نام کسب‌وکار'), 'studio': ('studio name', 'نام استودیو'),
    'price': ('price', 'قیمت'), 'weeks': ('weeks', 'تعداد هفته'), 'deliverables': ('exact deliverables', 'خروجی‌های دقیق'),
    'revisions': ('number of revisions', 'تعداد بازبینی‌ها'), 'sessions': ('weekly sessions', 'جلسه‌های هفتگی'),
    'stopping': ('stopping point: customers for this district', 'نقطهٔ توقف: تعداد مشتری این بخش'),
    'places': ('places left before the stopping point', 'جای‌های باقی‌مانده تا نقطهٔ توقف'),
    'booking': ('booking link', 'پیوند رزرو'), 'team': ('team members shown', 'اعضای تیم'),
    'proof_client': ('client, with written permission', 'مشتری، با اجازهٔ کتبی'), 'proof_result': ('result from the log', 'نتیجه از دفتر ثبت'),
    'refund': ('refund / exit terms', 'شرایط بازپرداخت و خروج'), 'data': ('data terms; state only what is true today', 'شرایط داده؛ فقط آنچه امروز درست است'),
    'replydays': ('N', 'N'), 'ownservers': ('only if true when published', 'فقط اگر هنگام انتشار درست باشد'),
    'criteria': ('written success criteria', 'معیارهای موفقیت مکتوب'), 'decision': ('decision date', 'تاریخ تصمیم'),
    'ss_status': ('self-serve OS state: not built / in pilot', 'وضعیت سامانهٔ خودخدمت: ساخته نشده / در آزمایش'),
    'ss_price': ('self-serve price', 'قیمت خودخدمت'), 'ss_onboard': ('what onboarding includes', 'آنچه آغاز به کار شامل می‌شود'),
    'hybrid': ('hybrid offered: yes / no', 'ترکیبی ارائه می‌شود: بله / خیر'),
    'peopleshare': ('people share, from the step log', 'سهم انسان، از دفتر ثبت گام‌ها'),
    'contact': ('contact for failed sends', 'راه تماس هنگام ناموفق بودن ارسال'),
    'os_part': ('which parts of this OS exist in our own tools today', 'کدام بخش‌های این سامانه امروز در ابزارهای خودمان وجود دارد'),
    'sm_status': ('how SalesMate is used today, if at all', 'سامانهٔ سیلزمیت امروز چگونه استفاده می‌شود، اگر استفاده می‌شود'),
    'who': ('Vahid and team', 'وحید و تیم'),
    'cl_scope': ('weeks / price / sessions for Community, Loyalty & Belonging', 'هفته / قیمت / جلسه برای جامعه، وفاداری و تعلق'),
    'cl_deliverables': ('exact deliverables for Community', 'خروجی‌های دقیق برای جامعه'),
    'waitlist_reply': ('waitlist reply, no-date wording if different', 'پاسخ فهرست انتظار، عبارت بدون تاریخ اگر متفاوت است'),
    'osname': ('how, if at all, to name the back-office OS on the page', 'چگونه، اگر اصلاً، سامانهٔ پشت‌صحنه در صفحه نام‌گذاری شود'),
    'needs_ok': ('needs Vahid\'s OK: new required field', 'نیازمند تأیید وحید: فیلد اجباری جدید'),
    'old_spaces': ('keep earlier spaces as secondary pages? yes / no', 'فضاهای پیشین به‌عنوان صفحهٔ فرعی بمانند؟ بله / خیر'),
    'yearly': ('the yearly update fee, as a fraction of the on-premises price', 'هزینهٔ به‌روزرسانی سالانه، به‌صورت کسری از قیمت نصب در محل'),
    'start_l4': ('whether a client may start at Civilization without a prior circle', 'آیا مشتری می‌تواند بدون دایرهٔ پیشین از تمدن شروع کند'),
}


def _ph(name):
    en, fa = PH[name]
    return ('<mark class="ph"><span class="en">[Vahid fills: %s]</span><span class="fa">[وحید پر می‌کند: %s]</span></mark>' % (escape(en), escape(fa)))


def _tok(text, lang):
    """escape text, then expand {ph:name} and {b:...} tokens."""
    parts = re.split(r'(\{ph:[a-z0-9_]+\}|\{b:[^}]*\})', text)
    out = []
    for p in parts:
        m = re.match(r'\{ph:([a-z0-9_]+)\}$', p)
        m2 = re.match(r'\{b:([^}]*)\}$', p)
        if m:
            en, fa = PH[m.group(1)]
            lab = en if lang == 'en' else fa
            pre = '[Vahid fills: ' if lang == 'en' else '[وحید پر می‌کند: '
            out.append('<mark class="ph">%s%s]</mark>' % (pre, escape(lab)))
        elif m2:
            out.append('<b>%s</b>' % escape(m2.group(1)))
        else:
            out.append(escape(p, quote=False))
    return ''.join(out)


def L(en, fa):
    return '<span class="en">%s</span><span class="fa">%s</span>' % (_tok(en, 'en'), _tok(fa, 'fa'))


def attr(en, fa):
    return 'data-en="%s" data-fa="%s"' % (escape(en), escape(fa))


def card(label_en, label_fa, en, fa):
    """CARD quote: English original word for word; FA shows a translation with the English kept beneath."""
    return ('<blockquote class="card-quote"><p class="card-text"><span class="en">%s</span><span class="fa">%s</span></p>'
            '<p class="card-orig fa" lang="en" dir="ltr">%s</p>'
            '<footer><span class="tag">CARD</span> <span class="en">%s</span><span class="fa">%s</span></footer></blockquote>'
            % (escape(en), escape(fa), escape(en), escape(label_en), escape(label_fa)))


def advice(en, fa):
    return '<p class="advice-note"><span class="tag">ADVICE</span> %s</p>' % L(en, fa)
