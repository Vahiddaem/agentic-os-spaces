"""CARD quotes and FT3 steps, carried from the brief into landing v3."""
from ui import L, card, advice

# ------------------------------------------------------------------ CARD quotes (verbatim EN from the brief)
Q = {
    'ft3': ('FT3 · Concierge / Wizard-of-Oz: deliver it by hand first', 'FT3 · Concierge / Wizard-of-Oz: deliver it by hand first',
            'Sell the outcome before building the machine: people deliver it by hand behind a simple front (a form, a phone line, a counter) and log every step, so you learn what customers pay for and automate only the steps that repeat.',
            'نتیجه را پیش از ساختن ماشین بفروشید: آدم‌ها آن را پشت یک پیشخوان ساده (فرم، خط تلفن، پیشخوان) با دست تحویل می‌دهند و هر گام را ثبت می‌کنند، تا بدانید مشتری برای چه پول می‌دهد و فقط گام‌های تکرارشونده را خودکار کنید.'),
    'ec10w': ('EC10 · Watch out', 'EC10 · هشدار',
              'Ask to see the share of work the machine really does, case by case, before paying for an AI saving.',
              'پیش از پرداخت برای «صرفه‌جویی با هوش مصنوعی»، سهم واقعی کاری را که ماشین انجام می‌دهد، مورد به مورد ببینید.'),
    'ec10p': ('EC10 · Policy', 'EC10 · سیاست',
              'No claim about automation is made that the work logs cannot prove.',
              'هیچ ادعایی دربارهٔ خودکارسازی مطرح نمی‌شود که دفترهای ثبت کار نتوانند اثبات کنند.'),
    'ec10s': ('EC10 · Policy', 'EC10 · سیاست',
              'The share of each job done by people is shown to the customer.',
              'سهم هر کار که آدم‌ها انجام می‌دهند به مشتری نشان داده می‌شود.'),
    'ft3stop': ('FT3 · Policy', 'FT3 · سیاست',
                'Hand delivery ends at the agreed number of customers; after that, automate or stop.',
                'تحویل دستی در تعداد توافق‌شدهٔ مشتری پایان می‌یابد؛ پس از آن، خودکار کنید یا متوقف شوید.'),
    'ft3rep': ('FT3 · Policy', 'FT3 · سیاست',
               'Only steps the log shows repeating in most orders may be put forward for automation.',
               'فقط گام‌هایی که دفتر ثبت نشان می‌دهد در بیشتر سفارش‌ها تکرار می‌شوند ممکن است برای خودکارسازی پیشنهاد شوند.'),
    'ft2bar': ('FT2 · Policy, carried over', 'FT2 · سیاست، منتقل‌شده',
               'No trial starts without a written pass bar and kill date.',
               'هیچ آزمایشی بدون آستانهٔ قبولی و تاریخ توقف مکتوب آغاز نمی‌شود.'),
    'ft2refund': ('FT2 · Policy, carried over', 'FT2 · سیاست، منتقل‌شده',
                  'No money is taken for anything that cannot be refunded within a day.',
                  'برای هر چیزی که ظرف یک روز قابل بازپرداخت نباشد، پولی گرفته نمی‌شود.'),
    'gates': ('FT3 · Stays with a person', 'FT3 · در اختیار انسان می‌ماند',
              'Accepting or refusing customers, the stopping point and every refund or redo stay with a person in the role.',
              'پذیرفتن یا نپذیرفتن مشتری، نقطهٔ توقف و هر بازپرداخت یا تکرار کار در اختیار یک انسان در این نقش می‌ماند.'),
    'la6': ('LA6 policy, as quoted in the brief', 'سیاست LA6، به نقل از سند',
            'Every pilot is paid and has written success criteria and a decision date.',
            'هر پایلوت پولی است و معیارهای موفقیت مکتوب و تاریخ تصمیم دارد.'),
    'la10': ('LA10, as quoted in the brief', 'LA10، به نقل از سند',
             'Add a service only when it is good on its own: weak extras borrow the crowd and spend its trust.',
             'خدمتی را فقط وقتی اضافه کنید که به‌تنهایی خوب است: افزوده‌های ضعیف اعتماد جمعیت را قرض می‌گیرند و خرج می‌کنند.'),
    'ailead': ('FT3 · AI lead', 'FT3 · نقش هوش مصنوعی',
               'AI makes hand delivery a better teacher without taking the hand away: agents write the log as the work happens, hear what every customer valued, learn each repeating step by watching, and show the builders which steps to automate and what they truly cost.',
               'هوش مصنوعی تحویل دستی را معلمی بهتر می‌کند بی‌آنکه دست را کنار بزند: عامل‌ها هم‌زمان با کار دفتر ثبت را می‌نویسند، می‌شنوند هر مشتری چه را ارزشمند یافته، هر گام تکرارشونده را با مشاهده می‌آموزند و به سازندگان نشان می‌دهند کدام گام‌ها را خودکار کنند و واقعاً چه هزینه‌ای دارند.'),
    'd46': ('District 46 why (card)', 'چرایی بخش ۴۶ (کارت)',
            'Own the moment instead of renting attention, and fund each event from margin.',
            'به‌جای اجارهٔ توجه، لحظه را در اختیار بگیرید و هر رویداد را از حاشیه سود تأمین کنید.'),
    'd45': ('District 45 why (card)', 'چرایی بخش ۴۵ (کارت)',
            'Champion a belief already rising in the crowd and build the mission into product and policy.',
            'از باوری که در جمع در حال رشد است پشتیبانی کنید و ماموریت را در محصول و سیاست بسازید.'),
    'd29': ('District 29 why (card)', 'چرایی بخش ۲۹ (کارت)',
            'Win one dense beachhead first; prove demand before launch day.',
            'ابتدا یک سرپل متراکم را بگیرید؛ پیش از روز راه‌اندازی تقاضا را ثابت کنید.'),
    'd34': ('District 34 why (card)', 'چرایی بخش ۳۴ (کارت)',
            'Steer by one guiding customer-value metric and a weekly rhythm of trusted experiments.',
            'با یک شاخص راهنمای ارزش مشتری و ریتم هفتگی آزمایش‌های قابل‌اعتماد هدایت کنید.'),
    'd33': ('District 33 why (card)', 'چرایی بخش ۳۳ (کارت)',
            'Charge at the moment value is felt; upgrade when usage hits the cost-pain point.',
            'در لحظه‌ای که ارزش حس می‌شود هزینه بگیرید؛ وقتی مصرف به نقطهٔ درد هزینه می‌رسد ارتقا دهید.'),
    'd57': ('District 57 why (card)', 'چرایی بخش ۵۷ (کارت)',
            'Move from access to outcomes — per action, per resolution — with the outcome defined in the contract.',
            'از دسترسی به نتیجه حرکت کنید — به‌ازای هر اقدام، به‌ازای هر حل‌شدن — با تعریف نتیجه در قرارداد.'),
}


def Qc(k):
    le, lf, en, fa = Q[k]
    return card(le, lf, en, fa)


SIX = [  # the library's six kinds of touchpoint (card, EC10) — verbatim EN
    ('Product', 'محصول', 'the thing itself carries the value: what the customer buys, holds and uses', 'خودِ چیز ارزش را حمل می‌کند: آنچه مشتری می‌خرد، در دست می‌گیرد و به کار می‌برد'),
    ('Service', 'خدمت', 'what is done for the customer before, during and after the sale', 'آنچه پیش، حین و پس از فروش برای مشتری انجام می‌شود'),
    ('Space', 'فضا', 'the place where the customer meets it: a shop, a site, a venue, a counter', 'جایی که مشتری با آن روبه‌رو می‌شود: فروشگاه، سایت، سالن، پیشخوان'),
    ('Communication', 'ارتباط', 'the content and messages that carry it: guides, signs, posts, letters, ads', 'محتوا و پیام‌هایی که آن را می‌رسانند: راهنما، تابلو، پست، نامه، آگهی'),
    ('Human', 'انسان', 'the people who deliver it in person: staff, experts, the team', 'کسانی که حضوری آن را تحویل می‌دهند: کارکنان، متخصصان، تیم'),
    ('Agent', 'عامل', "the AI agents that deliver it on the business's behalf, at any hour", 'عامل‌های هوش مصنوعی که از طرف کسب‌وکار در هر ساعت آن را تحویل می‌دهند'),
]

FIVE_STEPS = [  # FT3 card steps, as in the brief's landing spec
    (('Order the outcome', 'نتیجه را سفارش دهید'), ('You say what you need and by when.', 'می‌گویید چه می‌خواهید و تا کی.')),
    (('A person delivers it', 'یک انسان آن را تحویل می‌دهد'), ('People do the work today. Agents help only where the plan says so.', 'امروز آدم‌ها کار را انجام می‌دهند. عامل‌ها فقط جایی که طرح می‌گوید کمک می‌کنند.')),
    (('Asked what mattered', 'پرسش از آنچه مهم بود'), ('After delivery we ask what mattered most, and keep your answer in your words.', 'پس از تحویل می‌پرسیم چه چیز از همه مهم‌تر بود و پاسخ شما را با کلمات خودتان نگه می‌داریم.')),
    (('Every step logged', 'هر گام ثبت می‌شود'), ('Who did it (person or agent), how long it took, what it cost.', 'چه کسی انجام داد (انسان یا عامل)، چقدر طول کشید، چه هزینه‌ای داشت.')),
    (('Repeated steps automated', 'گام‌های تکراری خودکار می‌شوند'), ('Only steps the log shows repeating in most orders, and only with your agreement.', 'فقط گام‌هایی که دفتر ثبت نشان می‌دهد در بیشتر سفارش‌ها تکرار می‌شوند، و فقط با توافق شما.')),
]

