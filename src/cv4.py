"""Landing v4 copy. Everything speaks to the visitor. EN/FA pairs. Built on content.py (parsed copy) cleaned by clean_v4."""
import content as C
import clean_v4 as K
from fa_copy import fa as _fa

def clean_pair(en_s):
    return (K.en(en_s), K.fa_(_fa(en_s)))

ORDER = C.ORDER
DECIDES = ('A person decides', 'یک انسان تصمیم می‌گیرد')

# ---- shared: how a call is requested, ways in ----
CALL_RULE = ('There is no booking link. The form is your application, and the 30-minute call is what we offer when we read it. We read every application and choose whom to call. Nothing is charged on this page.',
             'پیوند رزرو وجود ندارد. فرم همان درخواست شماست و تماس ۳۰ دقیقه‌ای چیزی است که پس از خواندن درخواست پیشنهاد می‌کنیم. ما هر درخواست را می‌خوانیم و انتخاب می‌کنیم با چه کسی تماس بگیریم. در این صفحه چیزی دریافت نمی‌شود.')
FAIL_SEND = C.FAIL_SEND
FAIL_SEND_FA = ('If an application or waitlist sign-up fails to send, write to Vahid.daeminanloo@gmail.com.', C.FAIL_SEND[1])

WITH_US = dict(
    badge=('Work with us', 'کار با ما'),
    title=('We do it with you', 'با شما انجامش می‌دهیم'),
    lead=("Alia Flow's team works through your circle with you, beside your team, using our own back-office tools. You get the outcome of the circle, a written log of every step, and a clear view of what people did and what agents did.",
          'تیم Alia Flow دایرهٔ شما را در کنار تیم شما و با ابزارهای پشت‌صحنهٔ خودمان پیش می‌برد. نتیجهٔ دایره، یک گزارش مکتوب از هر گام، و تصویری روشن از کار آدم‌ها و کار عامل‌ها را دریافت می‌کنید.'),
    rows=[('Price', 'قیمت', '$15,000 a month.', '۱۵٬۰۰۰ دلار در ماه.'),
          ('Setup', 'راه‌اندازی', 'About three months, about $50,000 for the setup period.', 'حدود سه ماه، حدود ۵۰٬۰۰۰ دلار برای دورهٔ راه‌اندازی.'),
          ('After setup', 'پس از راه‌اندازی', 'Continue by hand at $15,000 a month, or buy the OS.', 'دستی با ۱۵٬۰۰۰ دلار در ماه ادامه دهید، یا سامانهٔ عامل را بخرید.')],
    foot=('Success criteria and a decision date are agreed in writing before work starts, and you can ask for our refund and exit terms at any time. We tell you on the call where your files are kept while we work together.',
          'معیارهای موفقیت و تاریخ تصمیم پیش از شروع کار مکتوب توافق می‌شوند، و می‌توانید هر زمان شرایط بازپرداخت و خروج ما را بخواهید. در تماس می‌گوییم تا زمانی که با هم کار می‌کنیم فایل‌های شما کجا نگهداری می‌شود.'),
    cta=('Apply for a 30-minute call', 'درخواست تماس ۳۰ دقیقه‌ای'),
)
RUN_YOURSELF = dict(
    badge=('Run it yourself · waitlist', 'خودتان اجرا کنید · فهرست انتظار'),
    title=('An Alia Flow OS on your own servers', 'سامانهٔ عامل Alia Flow روی سرورهای خودتان'),
    lead=('Join the waitlist for an on-premises Alia Flow OS that your own team runs.',
          'به فهرست انتظار سامانهٔ عامل Alia Flow نصب‌شده در محل بپیوندید، سامانه‌ای که تیم خودتان آن را اجرا می‌کند.'),
    rows=[('Price', 'قیمت', 'From $100,000, covering hardware and data-centre setup, OS install, training, and one year of after-sales support.',
           'از ۱۰۰٬۰۰۰ دلار، شامل سخت‌افزار و راه‌اندازی مرکز داده، نصب سامانهٔ عامل، آموزش، و یک سال پشتیبانی پس از فروش.'),
          ('Yearly update fee', 'هزینهٔ به‌روزرسانی سالانه', 'A fraction of that price, quoted on request.', 'کسری از آن قیمت، که در صورت درخواست اعلام می‌شود.')],
    foot=('There is no date and no self-serve access today. Joining the waitlist is not a promise that the OS is ready, and not a promise of a date. Once an on-premises OS is installed at your site, your data stays inside your company. That applies to the on-premises OS only, not to the work we do with you by hand.',
          'امروز نه تاریخی هست و نه دسترسی خودخدمت. پیوستن به فهرست انتظار وعدهٔ آماده بودن سامانه یا وعدهٔ تاریخ نیست. پس از نصب سامانهٔ عامل در محل شما، داده‌های شما داخل شرکت شما می‌مانند. این فقط دربارهٔ سامانهٔ عامل نصب‌شده در محل است، نه کاری که دستی با شما انجام می‌دهیم.'),
    cta=('Join the waitlist', 'پیوستن به فهرست انتظار'),
)
DATA_NOTE = ('Once an on-premises OS is installed at your site, your data stays inside your company. That applies to the on-premises OS only, not to the work we do with you by hand.',
             'پس از نصب سامانهٔ عامل در محل شما، داده‌های شما داخل شرکت شما می‌مانند. این فقط دربارهٔ سامانهٔ عامل نصب‌شده در محل است، نه کاری که دستی با شما انجام می‌دهیم.')

# ---- hub ----
HUB = dict(
    kicker=('Alia Flow · four circles', 'Alia Flow · چهار دایره'),
    lede=('Four circles take you from a product with no business yet to a whole domain of new ventures. Choose the circle that fits you. We work through it with you by hand, and we are building an operating system for each circle that you can run on your own servers.',
          'چهار دایره شما را از محصولی که هنوز کسب‌وکاری ندارد تا یک حوزهٔ کامل از سرمایه‌گذاری‌های تازه همراهی می‌کنند. دایره‌ای را برگزینید که به شما می‌خورد. ما آن را دستی همراه شما پیش می‌بریم، و برای هر دایره سامانهٔ عاملی می‌سازیم که بتوانید روی سرورهای خودتان اجرا کنید.'),
    pillars=[('People do the work', 'آدم‌ها کار را انجام می‌دهند'), ('Every step is logged', 'هر گام ثبت می‌شود'), ('A person decides', 'یک انسان تصمیم می‌گیرد')],
    circles_h=('One partner. Four circles.', 'یک شریک. چهار دایره.'),
    circles_intro=('Each circle has its own purpose, its own operating system and its own page. Each builds on the one before it, and you can start where you are.',
                   'هر دایره هدف، سامانهٔ عامل و صفحهٔ خودش را دارد. هر دایره بر دایرهٔ پیش از خود بنا می‌شود، و می‌توانید از جایی که هستید شروع کنید.'),
    os_h=('An operating system for every circle', 'یک سامانهٔ عامل برای هر دایره'),
    os_intro=('Each circle has its own Alia Flow OS, built around the work of that circle. The previews are scripted and use invented sample records. They are not working software, and you cannot log into them today.',
              'هر دایره سامانهٔ عامل Alia Flow خودش را دارد، ساخته‌شده پیرامون کار همان دایره. پیش‌نمایش‌ها از پیش نوشته شده‌اند و رکوردهای نمونهٔ ساختگی دارند. نرم‌افزار کارکننده نیستند و امروز نمی‌توانید وارد آن‌ها شوید.'),
    how_h=('From first message to first work', 'از نخستین پیام تا نخستین کار'),
    how_intro=('A short path, with no booking link and nothing charged along the way until we agree work in writing.',
               'مسیری کوتاه، بدون پیوند رزرو، و بدون دریافت هیچ مبلغی تا زمانی که کار را مکتوب توافق کنیم.'),
    how=[(('Apply', 'درخواست بدهید'), ('Tell us what outcome you need, and by when. The form takes a few minutes.', 'بنویسید چه نتیجه‌ای لازم دارید و تا چه زمانی. پر کردن فرم چند دقیقه طول می‌کشد.')),
         (('We read it', 'ما می‌خوانیم'), ('We read every application and choose whom to call.', 'ما هر درخواست را می‌خوانیم و انتخاب می‌کنیم با چه کسی تماس بگیریم.')),
         (('A 30-minute call', 'یک تماس ۳۰ دقیقه‌ای'), ('If we choose to call you, we set it up within a week, by phone or online.', 'اگر تصمیم بگیریم با شما تماس بگیریم، ظرف یک هفته، تلفنی یا آنلاین، آن را ترتیب می‌دهیم.')),
         (('A written plan', 'یک طرح مکتوب'), ('If we both want to go ahead, success criteria and a decision date are agreed in writing before work starts.', 'اگر هر دو بخواهیم ادامه دهیم، معیارهای موفقیت و تاریخ تصمیم پیش از شروع کار مکتوب توافق می‌شوند.'))],
    gov_h=('People do the work. People decide.', 'آدم‌ها کار را انجام می‌دهند. آدم‌ها تصمیم می‌گیرند.'),
    gov_intro=("Alia Flow's team works through each circle with you, using our own back-office tools.",
               'تیم Alia Flow هر دایره را با ابزارهای پشت‌صحنهٔ خودمان همراه شما پیش می‌برد.'),
    gov=[(('People do the work', 'آدم‌ها کار را انجام می‌دهند'), ('Agents help only where the engagement plan says so.', 'عامل‌ها فقط جایی کمک می‌کنند که طرح مشارکت می‌گوید.')),
         (('You see the split', 'تقسیم کار را می‌بینید'), ('For your engagement you can see what people did and what agents did.', 'برای مشارکت خود می‌توانید ببینید آدم‌ها چه کردند و عامل‌ها چه کردند.')),
         (('A person reviews', 'یک انسان بررسی می‌کند'), ('A person reviews every outcome an agent touched before you receive it.', 'یک انسان هر نتیجه‌ای را که عامل به آن دست زده پیش از رسیدن به شما بررسی می‌کند.')),
         (('Honest about what exists', 'صادق دربارهٔ آنچه هست'), ('We are taking our first clients. We show no client logos, testimonials or results until clients agree to share them, and the OS is a preview, not yet a product you can log into.', 'ما در حال پذیرفتن نخستین مشتریان هستیم. تا وقتی مشتریان با نشان‌دادن موافقت نکنند لوگو، توصیه‌نامه یا نتیجه‌ای نشان نمی‌دهیم، و سامانهٔ عامل پیش‌نمایش است، نه هنوز محصولی که بتوانید وارد آن شوید.'))],
    ways_h=('Two ways in', 'دو راه ورود'),
    ways_intro=CALL_RULE,
)
def _cp(pair):
    return (K.en(pair[0]), K.fa_(pair[1]))


def _hf(i):
    q, a = C.HUB_FAQ[i]
    return (q, _cp(a))


HUB_FAQ = [
    (('Is this software I can log into today?', 'آیا این نرم‌افزاری است که امروز بتوانم وارد آن شوم؟'),
     ('Not as a finished product. Working with us is a by-hand engagement. The preview on each circle page is “a preview of the Alia Flow OS we\'re building.” The waitlist is for an on-premises OS; there is no date and no self-serve access today.',
      'نه به‌عنوان محصول تمام‌شده. کار با ما یک مشارکت دستی است. پیش‌نمایش در صفحهٔ هر دایره «پیش‌نمایشی از سامانهٔ عامل Alia Flow که در حال ساخت آن هستیم» است. فهرست انتظار برای سامانهٔ عامل نصب‌شده در محل است؛ امروز نه تاریخی هست و نه دسترسی خودخدمت.')),
    (('Which circle should I start with?', 'از کدام دایره شروع کنم؟'),
     ('Start with the circle that matches where you are: First Harbour for a product that needs to reach market, Brand World for building the world around an offer, Kingdom for owning a domain and its community, Civilization for funding ventures that serve it. If you are not sure, choose “Not sure yet” in the form and we will say on the call.',
      'از دایره‌ای شروع کنید که با جایگاه شما می‌خواند: بندر نخست برای محصولی که باید به بازار برسد، دنیای برند برای ساختن دنیایی پیرامون یک پیشنهاد، قلمرو برای در اختیار گرفتن یک حوزه و جامعهٔ آن، تمدن برای تأمین مالی سرمایه‌گذاری‌هایی که به آن خدمت می‌کنند. اگر مطمئن نیستید، در فرم «هنوز مطمئن نیستم» را برگزینید و در تماس می‌گوییم.')),
    _hf(1), _hf(2), _hf(3),
    (('Who does the work?', 'کار را چه کسی انجام می‌دهد؟'), C.TEAM_LONG),
    (('Where does my data go?', 'دادهٔ من کجا می‌رود؟'),
     ('While we work with you by hand, we tell you on the call where your files are kept. ' + DATA_NOTE[0],
      'تا زمانی که دستی با شما کار می‌کنیم، در تماس می‌گوییم فایل‌های شما کجا نگهداری می‌شود. ' + DATA_NOTE[1])),
    _hf(6), _hf(7),
]


def P(en_s, fa_s):
    return (en_s, fa_s)

CIRC = {}

CIRC['gm'] = dict(
    lede=P('You have a product. Alia Flow works with you to find who would miss it, win your first paying partners, deliver by hand and learn, and steer each week by one number.',
           'شما محصولی دارید. Alia Flow با شما کار می‌کند تا بفهمید چه کسانی جای آن را خالی حس می‌کنند، نخستین شریکان پرداخت‌کننده را بیاورید، دستی تحویل دهید و بیاموزید، و هر هفته با یک عدد مسیر را تنظیم کنید.'),
    chips=[P('Find who would miss it', 'بیابید چه کسانی جایش را خالی حس می‌کنند'), P('Win first partners', 'نخستین شریکان را بیاورید'), P('Steer by one number', 'با یک عدد مسیر را تنظیم کنید')],
    why=dict(h=P('A good product is not yet a business.', 'یک محصول خوب هنوز یک کسب‌وکار نیست.'),
             intro=P('The product exists. What is missing is a clear picture of who needs it, a first set of partners who will pay, and a single figure the whole team trusts.',
                     'محصول وجود دارد. آنچه کم است تصویری روشن از کسانی است که به آن نیاز دارند، نخستین مجموعهٔ شریکانی که پرداخت می‌کنند، و یک عدد که کل تیم به آن اعتماد دارد.'),
             cards=[(P('Unclear who needs it', 'روشن نیست چه کسی به آن نیاز دارد'), P('Without a reading of who would be very disappointed if the product went away, effort and spend aim at the wrong people.', 'بدون خوانشی از اینکه چه کسانی اگر محصول نباشد بسیار ناامید می‌شوند، تلاش و هزینه به سمت آدم‌های اشتباه می‌رود.')),
                    (P('No first partners', 'هیچ شریک نخستی نیست'), P('A launch stays a hope until a small set of partners has agreed a pilot with a price and a decision date.', 'راه‌اندازی تا وقتی که مجموعه‌ای کوچک از شریکان پایلوتی با قیمت و تاریخ تصمیم نپذیرفته‌اند، یک امید می‌ماند.')),
                    (P('Nothing to steer by', 'چیزی برای تنظیم مسیر نیست'), P('When every person steers by a different figure, no one can tell whether the week went well.', 'وقتی هر کس با عددی متفاوت مسیر را می‌سنجد، هیچ‌کس نمی‌تواند بگوید هفته خوب گذشت یا نه.'))]),
    how=dict(h=P('From a product to its first paying partners.', 'از یک محصول تا نخستین شریکان پرداخت‌کننده.'),
             intro=P('Four steps, worked through with you by hand. Every step goes into a written log, so you can see what repeats and what does not.',
                     'چهار گام، که دستی همراه شما پیش می‌رود. هر گام در یک گزارش مکتوب ثبت می‌شود تا ببینید چه چیزی تکرار می‌شود و چه چیزی نه.'),
             stages=[(P('Find who would miss it', 'بیابید چه کسانی جایش را خالی حس می‌کنند'), P('Read what people actually do and say, and name the group that would be very disappointed without the product.', 'بخوانید مردم واقعاً چه می‌کنند و چه می‌گویند، و گروهی را نام ببرید که بدون محصول بسیار ناامید می‌شود.')),
                     (P('Choose first partners', 'نخستین شریکان را برگزینید'), P('Pick a small set of partners and agree pilots with a price and a decision date.', 'مجموعه‌ای کوچک از شریکان را انتخاب کنید و پایلوت‌هایی با قیمت و تاریخ تصمیم توافق کنید.')),
                     (P('Deliver by hand, and learn', 'دستی تحویل دهید و بیاموزید'), P('Deliver the work with us and log each step. Steps that start to repeat become candidates to automate.', 'کار را با ما تحویل دهید و هر گام را ثبت کنید. گام‌هایی که تکرار می‌شوند نامزد خودکارشدن می‌شوند.')),
                     (P('Steer by one number', 'با یک عدد مسیر را تنظیم کنید'), P('Keep a weekly living model of the business, so the team steers by the same figure.', 'هر هفته یک مدل زندهٔ کسب‌وکار نگه دارید تا تیم با همان یک عدد مسیر را تنظیم کند.'))]),
    what=dict(intro=P('Four outcomes, agreed in writing before work starts.', 'چهار نتیجه، که پیش از شروع کار مکتوب توافق می‌شوند.'),
              cards=[(P('Who would miss it', 'چه کسانی جایش را خالی حس می‌کنند'), P('A reading of who would be very disappointed if the product went away, drawn from what people actually do and say.', 'خوانشی از اینکه چه کسانی اگر محصول نباشد بسیار ناامید می‌شوند، برگرفته از آنچه مردم واقعاً می‌کنند و می‌گویند.'), P('Only you call a fit “not yet.”', 'فقط شما می‌توانید بگویید تناسب «هنوز نه» است.')),
                     (P('First partners and pilots', 'نخستین شریکان و پایلوت‌ها'), P('A chosen set of first partners, and pilots that each have a price and a decision date.', 'مجموعه‌ای برگزیده از نخستین شریکان، و پایلوت‌هایی که هرکدام قیمت و تاریخ تصمیم دارند.'), P('Founders sign every pilot.', 'بنیان‌گذاران هر پایلوت را امضا می‌کنند.')),
                     (P('Delivered by hand, with a log', 'دستی تحویل‌شده، با گزارش'), P('The work delivered by hand, a written log of every step, and a view of which steps have started to repeat.', 'کار دستی تحویل داده می‌شود، با گزارشی مکتوب از هر گام و تصویری از اینکه کدام گام‌ها شروع به تکرار کرده‌اند.'), P('A person reviews every outcome an agent touched before a customer receives it.', 'یک انسان هر نتیجه‌ای را که عامل به آن دست زده پیش از رسیدن به مشتری بررسی می‌کند.')),
                     (P('One number, one weekly model', 'یک عدد، یک مدل هفتگی'), P('One number, and a weekly living model of the business, so the team steers by the same figure.', 'یک عدد، و یک مدل زندهٔ هفتگی از کسب‌وکار، تا تیم با همان رقم مسیر را تنظیم کند.'), P('A person approves every figure released to investors.', 'یک انسان هر رقمی را که به سرمایه‌گذاران داده می‌شود تأیید می‌کند.'))]),
)

CIRC['bw'] = dict(
    lede=P('You have, or are building, a way to market. Alia Flow works with you to build a brand world around it: the belief, the voices that live it, and the space, services, products, fashion and communication that carry it.',
           'شما راهی به بازار دارید یا در حال ساختن آن هستید. Alia Flow با شما کار می‌کند تا دنیایی از برند پیرامون آن بسازید: باور، صداهایی که آن را زندگی می‌کنند، و فضا، خدمت، محصول، مد و ارتباطی که آن را حمل می‌کنند.'),
    chips=[P('Choose a belief you can keep', 'باوری را برگزینید که نگهش می‌دارید'), P('Gather the voices that live it', 'صداهایی را گرد آورید که آن را زندگی می‌کنند'), P('Line up every touchpoint', 'هر نقطهٔ تماس را هم‌راستا کنید')],
    why=dict(h=P('A promise is only as good as its weakest touchpoint.', 'یک وعده فقط به اندازهٔ ضعیف‌ترین نقطهٔ تماسش خوب است.'),
             intro=P('People meet your offer in a product, a service, a space, a message. When those pieces are made apart, they feel like different brands, and the purpose can be quietly stripped away.',
                     'مردم پیشنهاد شما را در یک محصول، یک خدمت، یک فضا یا یک پیام می‌بینند. وقتی این تکه‌ها جدا از هم ساخته می‌شوند، مثل برندهای متفاوت حس می‌شوند و هدف می‌تواند بی‌صدا تهی شود.'),
             cards=[(P('Pieces that do not line up', 'تکه‌هایی که هم‌راستا نیستند'), P('Space, service, product and communication are designed apart, so people feel several brands instead of one.', 'فضا، خدمت، محصول و ارتباط جدا از هم طراحی می‌شوند، پس مردم چند برند حس می‌کنند، نه یکی.')),
                    (P('A belief that has not been tested', 'باوری که آزموده نشده'), P('A belief chosen on a good day may not survive pressure, a boycott or lost sales.', 'باوری که در یک روز خوب برگزیده شده ممکن است از فشار، تحریم یا فروش ازدست‌رفته جان به در نبرد.')),
                    (P('A purpose that can be stripped', 'هدفی که می‌شود تهی‌اش کرد'), P('Without clear limits, a deal can slowly empty the purpose of its meaning before anyone notices.', 'بدون حدود روشن، یک معامله می‌تواند پیش از آنکه کسی متوجه شود هدف را آهسته از معنا تهی کند.'))]),
    how=dict(h=P('From a belief to a world people can walk into.', 'از یک باور تا دنیایی که مردم می‌توانند واردش شوند.'),
             intro=P('Four steps, worked through with you by hand. A person approves every format, story, design and identity change.',
                     'چهار گام، که دستی همراه شما پیش می‌رود. یک انسان هر قالب، داستان، طرح و تغییر هویت را تأیید می‌کند.'),
             stages=[(P('Choose the belief', 'باور را برگزینید'), P('Play out the year ahead, with pressure and lost sales, and keep only the belief you would stand behind.', 'سال پیش رو را با فشار و فروش ازدست‌رفته بازی کنید و فقط باوری را نگه دارید که پشتش می‌ایستید.')),
                     (P('Gather the voices', 'صداها را گرد آورید'), P('Collect what the people who live the belief say, in their own words, with their consent.', 'آنچه کسانی که باور را زندگی می‌کنند می‌گویند، با کلمات خودشان و با رضایتشان، گرد آورید.')),
                     (P('Create the touchpoints', 'نقاط تماس را بسازید'), P('Shape space, services, products, fashion and communication together, so they line up.', 'فضا، خدمت، محصول، مد و ارتباط را با هم شکل دهید تا هم‌راستا شوند.')),
                     (P('Hold the limits', 'حدود را نگه دارید'), P('Set what the purpose will allow, and flag any deal that would strip it before it is made.', 'تعیین کنید هدف چه چیزی را مجاز می‌داند، و هر معامله‌ای را که آن را تهی می‌کند پیش از بسته شدن علامت بزنید.'))]),
    what=dict(intro=P('Seven outcomes, agreed in writing before work starts.', 'هفت نتیجه، که پیش از شروع کار مکتوب توافق می‌شوند.'),
              cards=[(P('A belief you can stand behind', 'باوری که پشتش می‌ایستید'), P('A belief chosen after playing out the year ahead, with pressure, boycotts and lost sales, so you keep only what you would keep.', 'باوری که پس از بازی‌کردن سال پیش رو، با فشار، تحریم و فروش ازدست‌رفته، برگزیده می‌شود تا فقط چیزی را نگه دارید که نگه می‌دارید.'), P('You choose the belief; a simulation only informs the choice.', 'شما باور را برمی‌گزینید؛ شبیه‌سازی فقط به انتخاب اطلاع می‌دهد.')),
                     (P('The voices that live it', 'صداهایی که آن را زندگی می‌کنند'), P('A living archive of what the people who live the belief say, in their own words, tied to the product.', 'آرشیوی زنده از آنچه کسانی که باور را زندگی می‌کنند با کلمات خودشان می‌گویند، گره‌خورده به محصول.'), P('Nothing is published without their consent.', 'هیچ چیز بدون رضایت آن‌ها منتشر نمی‌شود.')),
                     (P('A format that lines up', 'قالبی که هم‌راستا می‌شود'), P('A walkable model of the format, shaped with the crowd before it is signed off, so product, service, space, communication, people and agents line up.', 'مدلی قابل‌قدم‌زدن از قالب، شکل‌گرفته با جمع پیش از امضا، تا محصول، خدمت، فضا، ارتباط، آدم‌ها و عامل‌ها هم‌راستا شوند.'), P('You decide the crowd served and sign off each format.', 'شما جمع خدمت‌شونده را تعیین می‌کنید و هر قالب را امضا می‌کنید.')),
                     (P('A communication-studio charter', 'منشور استودیوی ارتباط'), P('A charter drawn from the stories the scene already makes and still asks for, so you fill a gap instead of crowding out their work.', 'منشوری برگرفته از داستان‌هایی که صحنه همین حالا می‌سازد و هنوز طلب می‌کند، تا جای خالی را پر کنید نه اینکه کار خودشان را کنار بزنید.'), P('You own the charter and every story it stops.', 'منشور و هر داستانی که متوقف می‌شود با شماست.')),
                     (P('Designs that spread', 'طرح‌هایی که گسترش می‌یابند'), P('A way to spread approved designs across a product range: characters extended into toys, clothing, games, parks and partnerships.', 'راهی برای گستراندن طرح‌های تأییدشده در یک طیف محصول: شخصیت‌هایی که به اسباب‌بازی، پوشاک، بازی، پارک و شراکت گسترش می‌یابند.'), P('A person approves which designs spread.', 'یک انسان تأیید می‌کند کدام طرح‌ها گسترش یابند.')),
                     (P('Identity changes, tested', 'تغییرهای هویت، آزموده'), P('Changes to the badge or identity tested with a panel of core members first.', 'تغییرهای نشان یا هویت ابتدا با یک پانل از اعضای هسته آزموده می‌شوند.'), P('A person approves any change to the badge.', 'یک انسان هر تغییر نشان را تأیید می‌کند.')),
                     (P('A map of what the purpose allows', 'نقشهٔ آنچه هدف اجازه می‌دهد'), P('A standing map of what the purpose will allow, so deals that would strip it are flagged before they are made.', 'نقشه‌ای ثابت از آنچه هدف اجازه می‌دهد، تا معامله‌هایی که آن را تهی می‌کنند پیش از بسته شدن علامت‌گذاری شوند.'), P('The trustees set the limits and decide every block.', 'امنا حدود را می‌گذارند و دربارهٔ هر مسدودسازی تصمیم می‌گیرند.'))]),
)

CIRC['cl'] = dict(
    lede=P('You have a value proposition. Alia Flow works with you to draw its whole domain, the jobs people try to finish and the openings others can build, and to bring contributors and users into a community you own.',
           'شما یک گزارهٔ ارزش دارید. Alia Flow با شما کار می‌کند تا کل حوزهٔ آن را ترسیم کنید، یعنی کارهایی که مردم می‌کوشند به پایان برسانند و گشایش‌هایی که دیگران می‌توانند بسازند، و مشارکت‌کنندگان و کاربران را به جامعه‌ای بیاورید که مالکش هستید.'),
    chips=[P('Draw the whole domain', 'کل حوزه را ترسیم کنید'), P('Welcome contributors and users', 'به مشارکت‌کنندگان و کاربران خوشامد بگویید'), P('Own the hub', 'مالک کانون باشید')],
    why=dict(h=P('Whoever owns the domain owns the relationship.', 'هر که مالک حوزه باشد مالک رابطه است.'),
             intro=P('If the map of your value proposition and the community around it live on someone else’s platform, you rent the place where your customers and partners meet.',
                     'اگر نقشهٔ گزارهٔ ارزش شما و جامعهٔ پیرامون آن روی پلتفرم دیگری باشد، شما جایی را اجاره می‌کنید که مشتریان و شریکانتان در آن می‌بینند.'),
             cards=[(P('A domain no one has drawn', 'حوزه‌ای که کسی ترسیم نکرده'), P('Without a complete picture of the jobs people try to finish, you cannot see where they get stuck or who could build the missing part.', 'بدون تصویری کامل از کارهایی که مردم می‌کوشند به پایان برسانند، نمی‌توانید ببینید کجا گیر می‌کنند یا چه کسی می‌تواند بخش گم‌شده را بسازد.')),
                    (P('Contributors with no way in', 'مشارکت‌کنندگانی بی‌راه ورود'), P('People who could make parts of the domain have no welcome, no say, and no route from idea to something that can be made.', 'کسانی که می‌توانند بخش‌هایی از حوزه را بسازند خوشامدی، حق رأیی و راهی از ایده تا چیزی که ساخته شود ندارند.')),
                    (P('A hub you do not own', 'کانونی که مالکش نیستید'), P('Without your own place for members to gather, the community that grows the domain grows someone else’s.', 'بدون جایی از آنِ خودتان برای گردآمدن اعضا، جامعه‌ای که حوزه را رشد می‌دهد، از آنِ دیگری رشد می‌کند.'))]),
    how=dict(h=P('From a map to a community you own.', 'از یک نقشه تا جامعه‌ای که مالکش هستید.'),
             intro=P('Four steps, worked through with you by hand. A person decides who is invited, what is published and which partners are approved.',
                     'چهار گام، که دستی همراه شما پیش می‌رود. یک انسان تصمیم می‌گیرد چه کسی دعوت شود، چه چیزی منتشر شود و کدام شریکان تأیید شوند.'),
             stages=[(P('Draw the domain', 'حوزه را ترسیم کنید'), P('Map the jobs and the openings, the parts others can build.', 'کارها و گشایش‌ها، یعنی بخش‌هایی که دیگران می‌توانند بسازند، را نقشه کنید.')),
                     (P('Welcome people in', 'مردم را خوشامد بگویید'), P('Introduce each new member to someone nearby, and give stakeholders a real say.', 'هر عضو تازه را به کسی در نزدیکی معرفی کنید و به ذی‌نفعان حق رأی واقعی بدهید.')),
                     (P('Make ideas makeable', 'ایده‌ها را ساختنی کنید'), P('Return ideas as the nearest version that can actually be made, for the contributor to accept or improve.', 'ایده‌ها را به‌شکل نزدیک‌ترین نسخه‌ای که واقعاً ساختنی است بازگردانید تا مشارکت‌کننده بپذیرد یا بهبود دهد.')),
                     (P('Find clusters early', 'خوشه‌ها را زود پیدا کنید'), P('Spot groups by topic and town, and get a starter kit or a venue to the first organiser before the group fades.', 'گروه‌ها را بر اساس موضوع و شهر ببینید و پیش از آنکه گروه محو شود یک بستهٔ آغاز یا یک مکان به نخستین برگزارکننده برسانید.'))]),
    what=dict(intro=P('Six outcomes, agreed in writing before work starts.', 'شش نتیجه، که پیش از شروع کار مکتوب توافق می‌شوند.'),
              cards=[(P('A map of the domain', 'نقشهٔ حوزه'), P('A map of the jobs customers try to finish with what you offer today, and of where they get stuck: the openings others can build on, so you own the hub.', 'نقشه‌ای از کارهایی که مشتریان می‌کوشند با آنچه امروز پیشنهاد می‌کنید به پایان برسانند، و از جایی که گیر می‌کنند: گشایش‌هایی که دیگران می‌توانند روی آن بسازند، تا شما مالک کانون باشید.'), P('A person approves or refuses every partner and every change to the published specifications.', 'یک انسان هر شریک و هر تغییر در مشخصات منتشرشده را تأیید یا رد می‌کند.')),
                     (P('A welcome for every member', 'خوشامدی برای هر عضو'), P('An introduction for each new member to someone nearby who offered to welcome them, until they have found their place.', 'معرفی هر عضو تازه به کسی در نزدیکی که پیشنهاد خوشامدگویی داده، تا زمانی که جای خود را پیدا کند.'), P('A person charters or closes a chapter and decides any use of the membership list.', 'یک انسان شعبه‌ای را تأسیس یا می‌بندد و دربارهٔ هر استفاده از فهرست اعضا تصمیم می‌گیرد.')),
                     (P('A council with a real say', 'شورایی با حق رأی واقعی'), P('A council whose members cover the range of situations decisions will touch, not only the largest.', 'شورایی که اعضای آن گسترهٔ موقعیت‌هایی را که تصمیم‌ها به آن‌ها برمی‌خورد پوشش می‌دهند، نه فقط بزرگ‌ترین‌ها.'), P('You invite every member.', 'شما هر عضو را دعوت می‌کنید.')),
                     (P('Ideas made makeable', 'ایده‌های ساختنی‌شده'), P('Community ideas returned as the nearest version that can actually be made, with what changed and why, for the contributor to accept or improve.', 'ایده‌های جامعه به‌شکل نزدیک‌ترین نسخهٔ ساختنی بازمی‌گردند، با اینکه چه چیزی تغییر کرد و چرا، تا مشارکت‌کننده بپذیرد یا بهبود دهد.'), P('An engineer signs off every design for safety before production.', 'یک مهندس هر طرح را پیش از تولید از نظر ایمنی امضا می‌کند.')),
                     (P('Clusters found early', 'خوشه‌هایی که زود پیدا می‌شوند'), P('Clusters of contributors and users found by topic and town, with a starter kit or a venue offer reaching the first organiser before the cluster fades.', 'خوشه‌هایی از مشارکت‌کنندگان و کاربران بر اساس موضوع و شهر پیدا می‌شوند، و بستهٔ آغاز یا پیشنهاد مکان پیش از محو شدن خوشه به نخستین برگزارکننده می‌رسد.'), P('A person sets house rules, decides removals, and decides any use of member content beyond consent.', 'یک انسان قوانین خانه را می‌گذارد، دربارهٔ حذف‌ها تصمیم می‌گیرد، و دربارهٔ هر استفاده از محتوای اعضا فراتر از رضایتشان تصمیم می‌گیرد.')),
                     (P('What buyers actually see', 'آنچه خریداران واقعاً می‌بینند'), P('A regular reading of what a buyer finds first when they look: how recent, how real, how well answered.', 'خوانشی منظم از آنچه خریدار هنگام جست‌وجو ابتدا پیدا می‌کند: چقدر تازه، چقدر واقعی، چقدر خوب پاسخ‌داده‌شده.'), P('A person approves every reply in the company’s name that admits fault or offers redress.', 'یک انسان هر پاسخ به نام شرکت را که خطا را می‌پذیرد یا جبران پیشنهاد می‌کند تأیید می‌کند.'))]),
)

CIRC['rv'] = dict(
    lede=P('You have a domain worth building on. Alia Flow works with you to attract ventures from inside and outside, prove or end each bet on evidence, match founders by the work they do, and fund them without giving away the keys.',
           'شما حوزه‌ای دارید که ارزش ساختن روی آن را دارد. Alia Flow با شما کار می‌کند تا سرمایه‌گذاری‌هایی از درون و بیرون جذب کنید، هر شرط را بر پایهٔ شواهد ثابت یا تمام کنید، بنیان‌گذاران را بر پایهٔ کاری که می‌کنند جور کنید، و بی‌آنکه کلیدها را واگذار کنید تأمین مالی‌شان کنید.'),
    chips=[P('Attract ventures', 'سرمایه‌گذاری‌ها را جذب کنید'), P('Prove or end each bet', 'هر شرط را ثابت یا تمام کنید'), P('Fund without losing control', 'بی‌از‌دست‌دادن کنترل تأمین مالی کنید')],
    why=dict(h=P('Good ventures need more than good money.', 'سرمایه‌گذاری‌های خوب به چیزی بیش از پول خوب نیاز دارند.'),
             intro=P('Ventures that serve your domain need honest evidence, the right founders and funding that keeps control where it belongs.',
                     'سرمایه‌گذاری‌هایی که به حوزهٔ شما خدمت می‌کنند به شواهد صادقانه، بنیان‌گذاران درست، و تأمین مالی‌ای نیاز دارند که کنترل را همان‌جا نگه دارد که باید باشد.'),
             cards=[(P('Bets that never end', 'شرط‌هایی که تمام نمی‌شوند'), P('Without a gate written before the sprint, a weak bet carries on because no one wants to be the one to stop it.', 'بدون دروازه‌ای که پیش از اسپرینت نوشته شده، یک شرط ضعیف ادامه می‌یابد چون هیچ‌کس نمی‌خواهد کسی باشد که آن را متوقف می‌کند.')),
                    (P('Founders found by interview', 'بنیان‌گذاران برگزیده با مصاحبه'), P('Founders chosen by interview alone are a guess. Working on a real bet shows who fits.', 'بنیان‌گذارانی که فقط با مصاحبه برگزیده می‌شوند یک حدس‌اند. کار روی یک شرط واقعی نشان می‌دهد چه کسی مناسب است.')),
                    (P('Funding that costs control', 'تأمینی که کنترل را می‌برد'), P('Money raised the usual way can quietly give away votes. The price in control is rarely shown.', 'پولی که به شیوهٔ معمول جمع می‌شود می‌تواند بی‌صدا رأی‌ها را واگذار کند. بهای آن در کنترل کمتر نشان داده می‌شود.'))]),
    how=dict(h=P('From a domain to ventures that serve it.', 'از یک حوزه تا سرمایه‌گذاری‌هایی که به آن خدمت می‌کنند.'),
             intro=P('Four steps, worked through with you by hand. A person makes every kill-or-continue decision, founder match, allocation and share issue.',
                     'چهار گام، که دستی همراه شما پیش می‌رود. یک انسان هر تصمیم توقف-یا-ادامه، هر جورسازی بنیان‌گذار، هر تخصیص و هر انتشار سهم را می‌گیرد.'),
             stages=[(P('Define the result', 'نتیجه را تعریف کنید'), P('State the result, and how much of it the business really caused, before it is put on sale.', 'نتیجه را بیان کنید، و اینکه کسب‌وکار واقعاً چقدر از آن را سبب شده، پیش از آنکه به فروش گذاشته شود.')),
                     (P('Prove or end each bet', 'هر شرط را ثابت یا تمام کنید'), P('Argue each bet for and against from sprint evidence, against a gate written before the sprint.', 'هر شرط را از شواهد اسپرینت، له و علیه، در برابر دروازه‌ای که پیش از اسپرینت نوشته شده بحث کنید.')),
                     (P('Match founders by work', 'بنیان‌گذاران را با کار جور کنید'), P('Give candidates a rough working version of a bet that passes, and let them choose by using it for a paid week.', 'به نامزدها نسخهٔ کاری خامی از شرطی که عبور کرده بدهید و بگذارید با استفاده از آن در یک هفتهٔ پرداخت‌شده انتخاب کنند.')),
                     (P('Fund from inside and outside', 'از درون و بیرون تأمین کنید'), P('Rank capital requests by return, view the cash you can afford, and price each way to raise money in votes given up.', 'درخواست‌های سرمایه را بر پایهٔ بازده رتبه‌بندی کنید، نقدینگی‌ای را که می‌توانید خرج کنید ببینید، و هر راه جمع‌کردن پول را بر حسب رأی‌های واگذارشده قیمت‌گذاری کنید.'))]),
    what=dict(intro=P('Six outcomes, agreed in writing before work starts.', 'شش نتیجه، که پیش از شروع کار مکتوب توافق می‌شوند.'),
              cards=[(P('A result, and what caused it', 'یک نتیجه، و آنچه سبب آن شد'), P('A defined result, with a reading of how much of it the business really caused, before it is put on sale.', 'نتیجه‌ای تعریف‌شده، با خوانشی از اینکه کسب‌وکار واقعاً چقدر از آن را سبب شده، پیش از آنکه به فروش گذاشته شود.'), P('You decide every result put on sale and its price.', 'شما دربارهٔ هر نتیجهٔ به‌فروش‌گذاشته و قیمتش تصمیم می‌گیرید.')),
                     (P('Bets argued for and against', 'شرط‌هایی که له و علیه بحث می‌شوند'), P('A weekly review in which each bet is argued for and against from its sprint evidence, against a gate written before the sprint began.', 'بازبینی هفتگی که در آن هر شرط از شواهد اسپرینت، له و علیه، در برابر دروازه‌ای که پیش از شروع اسپرینت نوشته شده بحث می‌شود.'), P('You open every sprint and make every kill-or-continue decision.', 'شما هر اسپرینت را باز می‌کنید و هر تصمیم توقف-یا-ادامه را می‌گیرید.')),
                     (P('Founders matched by working', 'بنیان‌گذاران جورشده با کار'), P('A rough working version of each bet that passes, so candidate founders from inside or outside can choose by using and improving it for a paid week.', 'نسخهٔ کاری خامی از هر شرطی که عبور کند، تا نامزدهای بنیان‌گذاری از درون یا بیرون بتوانند با استفاده و بهبود آن در یک هفتهٔ پرداخت‌شده انتخاب کنند.'), P('You make every founder match and every seed investment.', 'شما هر جورسازی بنیان‌گذار و هر سرمایه‌گذاری بذری را انجام می‌دهید.')),
                     (P('Capital requests ranked', 'درخواست‌های سرمایه رتبه‌بندی‌شده'), P('Capital requests from the ventures ranked by return.', 'درخواست‌های سرمایهٔ سرمایه‌گذاری‌ها بر پایهٔ بازده رتبه‌بندی می‌شوند.'), P('A person decides the allocations.', 'یک انسان دربارهٔ تخصیص‌ها تصمیم می‌گیرد.')),
                     (P('Cash you can afford to spend', 'نقدینگی‌ای که می‌توانید خرج کنید'), P('A monthly view of the cash the business can actually afford to spend, with teams bidding for a share.', 'نمایی ماهانه از نقدینگی‌ای که کسب‌وکار واقعاً می‌تواند خرج کند، با پیشنهادگذاری تیم‌ها برای سهمی از آن.'), P('A person decides every cut that ends a job or a contract.', 'یک انسان دربارهٔ هر کاهشی که یک شغل یا قرارداد را پایان می‌دهد تصمیم می‌گیرد.')),
                     (P('Funding priced in control', 'تأمین مالی قیمت‌گذاری‌شده در کنترل'), P('A list of ways to raise the same money, each priced in votes given up, so founders choose by the cost in control, not only the cost in money.', 'فهرستی از راه‌های جمع‌کردن همان پول، هرکدام بر حسب رأی‌های واگذارشده قیمت‌گذاری شده، تا بنیان‌گذاران بر پایهٔ بهای کنترل انتخاب کنند، نه فقط بهای پول.'), P('The founders decide every funding step and every issue of shares.', 'بنیان‌گذاران دربارهٔ هر گام تأمین مالی و هر انتشار سهم تصمیم می‌گیرند.'))]),
)

# who it is for (cleaned from the v3 copy)
FOR = {
    'gm': ('Someone with a product but no business yet, going to market.', 'کسی که محصولی دارد اما هنوز کسب‌وکاری ندارد و به سوی بازار می‌رود.'),
    'bw': ('A team that has, or is building, a go-to-market, and now needs a brand world, with fashion, space, products, services and communication, so every touchpoint delivers the promise.', 'تیمی که راهی به بازار دارد یا در حال ساختن آن است، و اکنون به دنیای برند نیاز دارد، با مد، فضا، محصول، خدمت و ارتباط، تا هر نقطهٔ تماس وعده را تحویل دهد.'),
    'cl': ('A team ready to own the whole domain of its value proposition as a clear, complete framework, and to attract contributors for each part and users into a community, so you create and own the hub.', 'تیمی که آماده است کل حوزهٔ گزارهٔ ارزش خود را به‌شکل چارچوبی روشن و کامل در اختیار بگیرد و برای هر بخش مشارکت‌کننده و کاربر را به جامعه‌ای بیاورد، تا شما کانون را بسازید و مالکش باشید.'),
    'rv': ('Companies investing internally or externally in new ventures that serve the Kingdom community and that domain.', 'شرکت‌هایی که درون یا بیرون خود در سرمایه‌گذاری‌های تازه‌ای سرمایه می‌گذارند که به جامعهٔ قلمرو و آن حوزه خدمت می‌کنند.'),
}
OS_NOTE = ('This is the operating system we are building to carry these steps. The preview is scripted and uses invented sample records. It is not working software, and you cannot log into it today.',
           'این سامانهٔ عاملی است که برای پیش‌بردن این گام‌ها می‌سازیم. پیش‌نمایش از پیش نوشته شده و رکوردهای نمونهٔ ساختگی دارد. نرم‌افزار کارکننده نیست و امروز نمی‌توانید وارد آن شوید.')


def faqs(cid):
    c = C.circle(cid)
    out = []
    for q, a in c['faqs']:
        out.append(((K.en(q), K.fa_(_fa(q))), (K.en(a), K.fa_(_fa(a)))))
    return out


def prep(cid):
    c = C.circle(cid)
    intro = c['prep_intro'] or 'If we call you, thirty minutes goes further if you have thought about these. You do not have to answer them all in the form.'
    return clean_pair(intro), [clean_pair(x) for x in c['prep']]


def thanks_payload():
    out = {}
    usT = ('Thanks, your application was received.', 'سپاس، درخواست شما دریافت شد.')
    wlT = ('You are on the waitlist.', 'شما در فهرست انتظار هستید.')
    tail_en = ' Nothing has been charged.\n\nWhile you wait, you may find it useful to read “Prepare for your 30-minute call” and the questions people often ask, on the circle page that fits you. If we call, those notes will help us use the time well.'
    tail_fa = ' چیزی دریافت نشده است.\n\nدر زمان انتظار، شاید خواندن «آماده‌شدن برای تماس ۳۰ دقیقه‌ای» و پرسش‌هایی که معمولاً پرسیده می‌شود، در صفحهٔ دایره‌ای که به شما می‌خورد، مفید باشد. اگر تماس بگیریم، آن یادداشت‌ها کمک می‌کند از وقت خوب استفاده کنیم.'
    for cid in ORDER:
        c = C.circle(cid)
        out[cid] = dict(
            usTitleEn=usT[0], usTitleFa=usT[1],
            usBodyEn=f"Thanks. Your application for {c['name']} has been received. We read every application and choose whom to call. Within a week, we'll set up a 30-minute call with you, by phone or online, if we choose to call you." + tail_en,
            usBodyFa=f"سپاس. درخواست شما برای {c['name_fa']} دریافت شد. ما هر درخواست را می‌خوانیم و انتخاب می‌کنیم با چه کسی تماس بگیریم. ظرف یک هفته، یک تماس ۳۰ دقیقه‌ای با شما می‌گذاریم، تلفنی یا آنلاین، اگر تصمیم بگیریم با شما تماس بگیریم." + tail_fa,
            wlTitleEn=wlT[0], wlTitleFa=wlT[1],
            wlBodyEn=f"You are on the waitlist for the {c['name']} operating system. We will write when it is ready to hand over to a team’s own people. That is not a promise of a date, and there is no self-serve access today. Nothing has been charged.\n\nOnce an on-premises OS is installed at your site, your data stays inside your company. If you would rather start by working with us by hand, you can apply for that instead; we still choose whom to call.",
            wlBodyFa=f"شما در فهرست انتظار سامانهٔ عامل {c['name_fa']} هستید. وقتی آمادهٔ تحویل به افراد خود یک تیم باشد برایتان می‌نویسیم. این وعدهٔ تاریخ نیست و امروز دسترسی خودخدمت وجود ندارد. چیزی دریافت نشده است.\n\nپس از نصب سامانهٔ عامل در محل شما، داده‌های شما داخل شرکت شما می‌مانند. اگر ترجیح می‌دهید ابتدا دستی با ما کار کنید، می‌توانید برای آن درخواست بدهید؛ ما همچنان انتخاب می‌کنیم با چه کسی تماس بگیریم.",
        )
    out['hub'] = out['not-sure'] = dict(
        usTitleEn=usT[0], usTitleFa=usT[1],
        usBodyEn='Thanks. Your application has been received. We read every application and choose whom to call. Within a week, we\'ll set up a 30-minute call with you, by phone or online, if we choose to call you.' + tail_en,
        usBodyFa='سپاس. درخواست شما دریافت شد. ما هر درخواست را می‌خوانیم و انتخاب می‌کنیم با چه کسی تماس بگیریم. ظرف یک هفته، یک تماس ۳۰ دقیقه‌ای با شما می‌گذاریم، تلفنی یا آنلاین، اگر تصمیم بگیریم با شما تماس بگیریم.' + tail_fa,
        wlTitleEn=wlT[0], wlTitleFa=wlT[1],
        wlBodyEn='You are on the waitlist for an Alia Flow operating system. We will write when it is ready to hand over to a team’s own people. That is not a promise of a date, and there is no self-serve access today. Nothing has been charged.\n\nOnce an on-premises OS is installed at your site, your data stays inside your company. If you would rather start by working with us by hand, you can apply for that instead; we still choose whom to call.',
        wlBodyFa='شما در فهرست انتظار یک سامانهٔ عامل Alia Flow هستید. وقتی آمادهٔ تحویل به افراد خود یک تیم باشد برایتان می‌نویسیم. این وعدهٔ تاریخ نیست و امروز دسترسی خودخدمت وجود ندارد. چیزی دریافت نشده است.\n\nپس از نصب سامانهٔ عامل در محل شما، داده‌های شما داخل شرکت شما می‌مانند. اگر ترجیح می‌دهید ابتدا دستی با ما کار کنید، می‌توانید برای آن درخواست بدهید؛ ما همچنان انتخاب می‌کنیم با چه کسی تماس بگیریم.',
    )
    return out


# agents shown in the OS section: bilingual name + plain line
import agent_fa as _agent_fa

def display_name(a):
    name = a['name'].split(' \u00b7 ')[0]
    if 'founder match' in a['name']:
        name += ' (founder match)'
    elif 'for / against' in a['name']:
        name += ' (weekly review)'
    return name

def agent_rows(cid):
    rows = []
    for a in C.agents(cid):
        name = display_name(a)
        plain = a['plain'].replace(' in this library card,', '').replace('in this library card, ', '')
        fa_name, fa_short, fa_plain = _agent_fa.pack(name)
        rows.append((name, fa_name, fa_short, plain, fa_plain))
    return rows
