"""Vertical configs for the three new mockups: Brand World OS, Go-to-Market OS, Revenue Model OS."""
import bm_base as b
from mock_common import mk

CIRCLE = b.shared_circle_roles


def vpairs(e, f, x):
    """Build swap pairs from vocab dicts e (EN), f (FA) and explicit extras x: {source: (en, fa)}."""
    E = lambda s: s.format(**e)
    F = lambda s: s.format(**f)
    T = [
        ('Market segment', '{Family}', '{Family}'), ('Price index', '{Index}', '{Index}'),
        ('Weekly price index', 'Weekly sample {index}', '{Index} هفتگی (نمونه)'),
        ('View related parts', 'View related {parts}', 'مشاهدهٔ {parts} مرتبط'), ('View parts', 'View {parts}', 'مشاهدهٔ {parts}'),
        ('Manufacturer', '{Maker}', '{Maker}'), ('All manufacturers', 'All {makers}', 'همهٔ {makers}'),
        ('Platforms and families', '{Families}', '{Families}'), ('Family', '{Family}', '{Family}'), ('All families', 'All {families}', 'همهٔ {families}'),
        ('Parts', '{Parts}', '{Parts}'), ('Part', '{Part}', '{Part}'), ('All parts', 'All {parts}', 'همهٔ {parts}'),
        ('Part name', '{Part} name', 'نام {part}'), ('Part number', '{Part} ID', 'شناسهٔ {part}'), ('Save part', 'Save {part}', 'ذخیرهٔ {part}'),
        ('Search parts', 'Search {parts}', 'جست‌وجوی {parts}'), ('No parts match these filters.', 'No {parts} match these filters.', 'هیچ {part} با این فیلترها مطابقت ندارد.'),
        ('New custom item', 'New custom {part}', '{part} سفارشی جدید'), ('Custom item', 'Custom {part}', '{part} سفارشی'),
        ('Parts Research', '{Part} research', 'پژوهش {part}'), ('Start parts research', 'Start {part} research', 'شروع پژوهش {part}'),
        ('Candidate part', 'Candidate {part}', '{part} نامزد'), ('Add part', 'Add {part}', 'افزودن {part}'),
        ('Add to LOM', 'Add to {config}', 'افزودن به {config}'), ('Open LOM Builder', 'Open {lom}', 'باز کردن {lom}'), ('LOM Builder', '{Lom}', '{Lom}'),
        ('Configuration', '{Config}', '{Config}'), ('Duplicate configuration', 'Duplicate {config}', 'کپی {config}'),
        ('Configuration copied.', '{Config} copied.', '{config} کپی شد.'),
        ('Tender assessment', '{Tender} assessment', 'ارزیابی {tender}'), ('Tender view', '{Tender} view', 'نمای {tender}'),
        ('Tender', '{Tender}', '{Tender}'), ('Tenders', '{Tenders}', '{Tenders}'),
        ('View request in Tenders', 'View request in {Tenders}', 'مشاهدهٔ درخواست در {Tenders}'),
        ('Keep this reference to find the request in Tenders.', 'Keep this reference to find the request in {Tenders}.', 'این مرجع را نگه دارید تا درخواست را در {Tenders} بیابید.'),
        ('Open the brief in the tender workspace.', 'Open the {tender} in the {lom_ws} workspace.', '{tender} را در فضای {lom_ws} باز کنید.'),
        ('This request is available for manual parts research. Its attachment has not been read.',
         'This {tender} is available for manual {part} research. Its attachment has not been read.',
         'این {tender} برای پژوهش دستی {part} در دسترس است. پیوست آن خوانده نشده است.'),
        ('Add catalog parts to build this configuration.', 'Add catalog {parts} to build this {config}.', '{parts} فهرست را بیفزایید تا این {config} ساخته شود.'),
        ('Offer', '{Offer}', '{Offer}'), ('Compare offers', 'Compare {offers}', 'مقایسهٔ {offers}'), ('Review selected offer', 'Review selected {offer}', 'بررسی {offer} منتخب'),
        ('Offer review', '{Review}', '{Review}'), ('Selected configuration for ', 'Selected {config} for ', '{config} منتخب برای '),
        ('Parts cost', '{Parts} cost', 'هزینهٔ {parts}'), ('Our items', 'Our {parts}', '{Parts} ما'), ('Global items', 'Library {parts}', '{Parts} کتابخانه'),
        ('Part removed.', '{Part} removed.', '{part} حذف شد.'), ('Custom part saved.', 'Custom {part} saved.', '{part} سفارشی ذخیره شد.'),
        ('Enter a unique part number using letters, digits, hyphens or periods.',
         'Enter a unique {part} ID using letters, digits, hyphens or periods.', 'یک شناسهٔ یکتای {part} با حروف، ارقام، خط تیره یا نقطه وارد کنید.'),
        ('Market', '{Hpx}', '{Hpx}'), ('HPX Radar', '{Hpx}', '{Hpx}'), ('Sample price index', 'Sample {index}', '{Index} نمونه'),
        ('Unit price · USD', '{unit_label}', '{unit_label}'), ('Unit price', '{unit_short}', '{unit_short}'),
        ('Lead time · days', '{days_label}', '{days_label}'), ('Lead time', '{days_short}', '{days_short}'),
        ('Offer price · USD', '{offer_price}', '{offer_price}'), ('Gross margin', '{margin}', '{margin}'), ('Margin', '{margin_short}', '{margin_short}'),
        ('Cost', '{cost}', '{cost}'), ('Line cost', '{cost} per line', '{cost} هر ردیف'), ('Quality index', '{quality}', '{quality}'),
        ('Delivery', '{delivery}', '{delivery}'), ('Delivery limit', '{limit}', '{limit}'),
        ('This configuration exceeds the 18-day delivery limit.', 'This {config} exceeds the 18-day {limit_l}.', 'این {config} از {limit_l} ۱۸ روزه فراتر می‌رود.'),
        ('This configuration meets the 18-day delivery limit.', 'This {config} meets the 18-day {limit_l}.', 'این {config} در {limit_l} ۱۸ روزه می‌گنجد.'),
        ('Requested delivery', 'Requested {date_word}', '{date_word} درخواستی'), ('Requested delivery date', 'Requested {date_word} date', 'تاریخ {date_word} درخواستی'),
        ('Configured cost · ', 'Configured {cost_l} · ', '{cost_l} پیکربندی‌شده · '),
    ]
    entries = []
    for src, te, tf in T:
        entries.append((src, E(te), F(tf)))
    done = {s for s, _, _ in entries}
    for src, (en, fa) in x.items():
        entries = [t for t in entries if t[0] != src]
        entries.append((src, en, fa))
    return mk(entries)


def fa_frames(f, kind):
    return f


# ---------------------------------------------------------------- Brand World OS (bw)
BW_E = dict(Part='Asset', part='asset', Parts='Assets', parts='assets', Maker='Owner', maker='owner', makers='owners',
    Family='Touchpoint', family='touchpoint', Families='Touchpoints', families='touchpoints',
    Tender='Brief', Tenders='Briefs', tender='brief', Offer='Plan', offer='plan', offers='plans', Config='Plan', config='plan',
    lom='world builder', Lom='World builder', lom_ws='brand world', Index='Consistency index', index='consistency index',
    Hpx='Pulse', Review='Touchpoint review', unit_label='Build estimate · USD (sample)', unit_short='Build estimate',
    days_label='Time to ready · days', days_short='Time to ready', offer_price='Plan price · USD (sample)',
    margin='Budget headroom', margin_short='Headroom', cost='Build cost', quality='Fit index', delivery='Rollout',
    limit='Rollout limit', limit_l='rollout limit', date_word='rollout', cost_l='build cost')
BW_F = dict(Part='دارایی', part='دارایی', Parts='دارایی‌ها', parts='دارایی‌ها', Maker='مسئول', maker='مسئول', makers='مسئولان',
    Family='نقطهٔ تماس', family='نقطهٔ تماس', Families='نقاط تماس', families='نقاط تماس',
    Tender='بریف', Tenders='بریف‌ها', tender='بریف', Offer='طرح', offer='طرح', offers='طرح‌ها', Config='طرح', config='طرح',
    lom='سازندهٔ دنیای برند', Lom='سازندهٔ دنیای برند', lom_ws='دنیای برند', Index='شاخص هماهنگی', index='شاخص هماهنگی',
    Hpx='نبض', Review='بررسی نقاط تماس', unit_label='برآورد ساخت · دلار (نمونه)', unit_short='برآورد ساخت',
    days_label='زمان آماده‌شدن · روز', days_short='زمان آماده‌شدن', offer_price='قیمت طرح · دلار (نمونه)',
    margin='فاصلهٔ بودجه', margin_short='فاصله', cost='هزینهٔ ساخت', quality='شاخص تناسب', delivery='استقرار',
    limit='سقف استقرار', limit_l='سقف استقرار', date_word='استقرار', cost_l='هزینهٔ ساخت')

BW_X = {
    'Week 1 = 100 · Sample quote basket': ('Week 1 = 100 · Invented sample basket', 'هفتهٔ ۱ = ۱۰۰ · سبد نمونهٔ ساختگی'),
    'Changes in parts prices over time.': ('Changes in the sample consistency index over time.', 'تغییرات شاخص هماهنگی نمونه در گذر زمان.'),
    'Supplier quotes': ('Asset estimates', 'برآورد دارایی‌ها'),
    'Quoted prices and lead times for catalog parts.': ('Sample estimates and time to ready for catalog assets.', 'برآورد نمونه و زمان آماده‌شدن دارایی‌های فهرست.'),
    'Matching parts, spares and compatible replacements.': ('Matching brand assets for each touchpoint.', 'دارایی‌های برند همسو برای هر نقطهٔ تماس.'),
    'A complete equipment configuration with a materials list.': ('A complete brand-world plan with an asset list.', 'یک طرح کامل دنیای برند با فهرست دارایی‌ها.'),
    'A response to your specification, schedule and evaluation criteria.': ('A response to your brief, schedule and review criteria.', 'پاسخی به بریف، زمان‌بندی و معیارهای بررسی شما.'),
    'Equipment sourcing and tender response': ('Brand world planning and review', 'طرح‌ریزی و بررسی دنیای برند'),
    'Get the right equipment for the job.': ('Get one brand world that holds at every touchpoint.', 'یک دنیای برند بگیرید که در هر نقطهٔ تماس پابرجاست.'),
    'Start with a part number, a system specification or a tender. Put the parts, quantities and delivery requirements together in one request.':
        ('Start with an asset ID, a brand note or a brief. Put the assets, touchpoints and rollout dates together in one request.',
         'با شناسهٔ دارایی، یادداشت برند یا بریف شروع کنید. دارایی‌ها، نقاط تماس و تاریخ استقرار را در یک درخواست بگذارید.'),
    'Research matching parts and compare an offer.': ('Research matching assets and compare a plan.', 'دارایی‌های همسو را بررسی و طرح‌ها را مقایسه کنید.'),
    'Describe your requirement or choose a tender PDF. Include your delivery date if you have one.':
        ('Describe your brief or choose a PDF. Include your rollout date if you have one.', 'بریف خود را شرح دهید یا یک PDF انتخاب کنید. اگر تاریخ استقرار دارید بنویسید.'),
    'Required switches': ('Touchpoints in scope', 'نقاط تماس در دامنه'), 'Optical links': ('Brand assets', 'دارایی‌های برند'),
    'Sample sales pipeline': ('Sample rollout pipeline', 'خط لولهٔ نمونهٔ استقرار'),
    'Qualified': ('In review', 'در بررسی'), 'Proposals': ('Plans', 'طرح‌ها'), 'Won': ('Rolled out', 'مستقرشده'),
    'Orders won': ('Touchpoints rolled out', 'نقاط تماس مستقرشده'), 'Proposal win rate': ('Plan approval rate', 'نرخ تأیید طرح'),
    'Revenue · USD': ('Sample spend · USD', 'هزینهٔ نمونه · دلار'), 'Revenue · USD thousands': ('Sample spend · USD thousands', 'هزینهٔ نمونه · هزار دلار'),
    'Six period revenue trend in thousands of dollars': ('Six-period sample spend trend in thousands of dollars', 'روند شش‌دوره‌ای هزینهٔ نمونه به هزار دلار'),
    'One clarification remains. Confirm the acceptance test window before submission.':
        ('One clarification remains. Confirm who approves the brand world before the plan is shared.', 'یک ابهام باقی است. پیش از اشتراک طرح، تأییدکنندهٔ دنیای برند را مشخص کنید.'),
    'SalesMate · Local preview. Only the attachment name is used. Entries are cleared when this page reloads.':
        ('Brand World OS · Mockup, not built yet. Only the attachment name is used. Invented sample records. Entries are cleared when this page reloads.',
         'سامانهٔ دنیای برند · پیش‌نمایش؛ هنوز ساخته نشده. فقط نام پیوست استفاده می‌شود. رکوردها ساختگی‌اند. با بارگذاری مجدد، اطلاعات پاک می‌شود.'),
}

BW = {
    'file': 'brand-world.html', 'title': 'Brand World OS · interactive mockup (not built yet)',
    'description': 'Interactive mockup of a Brand World vertical operating system. Invented sample records, scripted replies. Not a finished product and not connected to any system.',
    'short': 'Brand World OS', 'short_fa': 'سامانهٔ دنیای برند',
    'workspace_label': ('Brand World OS · Mockup', 'سامانهٔ دنیای برند · پیش‌نمایش'),
    'workspace_title': ('One brand world, at every touchpoint.', 'یک دنیای برند، در هر نقطهٔ تماس.'),
    'workspace_purpose': ('Interactive mockup, not built yet. Invented sample records and scripted replies. A person approves anything that goes out.',
                          'پیش‌نمایش تعاملی؛ هنوز ساخته نشده. رکوردها ساختگی و پاسخ‌ها از پیش نوشته‌شده‌اند. هر خروجی را یک انسان تأیید می‌کند.'),
    'customer_title': 'Client brand room', 'dock': ('Brand World tools', 'ابزارهای دنیای برند'),
    'process': ('Touchpoint review', 'بررسی نقاط تماس'),
    'helpers': [
        ['bid', 'Brief Reader', 'خوانندهٔ بریف', 'Would draft the questions a brand brief still leaves open, for a person to answer.', 'پرسش‌هایی را که بریف برند باز گذاشته پیش‌نویس می‌کند تا انسان پاسخ دهد.'],
        ['market', 'Consistency Scout', 'ردیاب هماهنگی', 'Would compare sample touchpoints with the identity and mark where they drift.', 'نقاط تماس نمونه را با هویت می‌سنجد و انحراف‌ها را نشان می‌دهد.'],
        ['sourcing', 'Asset Librarian', 'کتابدار دارایی‌ها', 'Would keep the sample assets (identity, tokens, guides) in one list.', 'دارایی‌های نمونه (هویت، توکن‌ها، راهنماها) را در یک فهرست نگه می‌دارد.'],
        ['solutions', 'Touchpoint Planner', 'برنامه‌ریز نقاط تماس', 'Would order the six kinds of touchpoint (product, service, space, communication, human, agent) and show the trade-offs.', 'شش نوع نقطهٔ تماس (محصول، خدمت، فضا، ارتباط، انسان، عامل) را مرتب می‌کند و بده‌بستان‌ها را نشان می‌دهد.'],
        ['margin', 'Governance Keeper', 'نگهبان حکمرانی', 'Would keep the sample brand rules and flag changes a person must approve.', 'قواعد نمونهٔ برند را نگه می‌دارد و تغییراتی را که تأیید انسان می‌خواهد نشان می‌دهد.'],
        ['sales', 'World Lead', 'راهبر دنیای برند', 'Would help the user move from a brief to one reviewable brand-world plan.', 'به کاربر کمک می‌کند از بریف به یک طرح قابل‌بررسی دنیای برند برسد.'],
        ['delivery', 'Rollout Steward', 'مباشر استقرار', 'Would prepare the checklist to confirm before a touchpoint goes out.', 'فهرست موارد تأییدنیاز پیش از انتشار هر نقطهٔ تماس را آماده می‌کند.'],
        ['coach', 'Review Coach', 'مربی بازبینی', 'Would summarise the alternatives and the decision a reviewer must make.', 'گزینه‌ها و تصمیمی را که بازبین باید بگیرد خلاصه می‌کند.'],
    ] + CIRCLE('Identity Lead', 'راهبر هویت', 'Would help the team pick which open brief to handle first.', 'به تیم کمک می‌کند اولویت بریف‌های باز را مشخص کند.'),
    'shortNames': ['Brief', 'Consistency', 'Assets', 'Planner', 'Rules', 'World Lead', 'Rollout', 'Coach', 'Identity Lead', 'Facilitator', 'Rep Link', 'Secretary'],
    'shortFa': ['بریف', 'هماهنگی', 'دارایی‌ها', 'برنامه', 'قواعد', 'راهبر', 'استقرار', 'مربی', 'راهبر هویت', 'تسهیل‌گر', 'نماینده', 'دبیر'],
    'tools': {
        'hpx': ['Pulse', 'نبض', 'market', 'Consistency signals', 'نشانه‌های هماهنگی'],
        'families': ['Touchpoints', 'نقاط تماس', 'solutions', 'Catalog', 'کاتالوگ'],
        'parts': ['Assets', 'دارایی‌ها', 'sourcing', 'Catalog', 'کاتالوگ'],
        'tenders': ['Briefs', 'بریف‌ها', 'bid', 'Plan preparation', 'آماده‌سازی طرح'],
        'lom': ['World builder', 'سازندهٔ دنیا', 'solutions', 'Plan preparation', 'آماده‌سازی طرح'],
        'performance': ['Rollout', 'استقرار', 'margin', 'Governance', 'حکمرانی'],
        'requester': ['Client view', 'نمای مشتری', 'sales', 'Engagement catalog', 'فهرست مشارکت‌ها'],
    },
    'cards': [
        ['tenders', 'Sample brand brief', 'بریف برند نمونه', 'A sample brand world for a made-up company. Invented sample.', 'یک دنیای برند نمونه برای شرکتی ساختگی. نمونهٔ ساختگی.'],
        ['lom', 'Plan comparison', 'مقایسهٔ طرح‌ها', 'Adjust quantities and compare two brand-world plans side by side.', 'تعداد را تنظیم کنید و دو طرح دنیای برند را کنار هم بسنجید.'],
        ['performance', 'Rollout and governance', 'استقرار و حکمرانی', 'Read the sample rollout and budget indicators together.', 'شاخص‌های نمونهٔ استقرار و بودجه را کنار هم ببینید.'],
        ['families', 'Six touchpoints', 'شش نقطهٔ تماس', 'Explore the six kinds of touchpoint in the sample catalog.', 'شش نوع نقطهٔ تماس را در فهرست نمونه مرور کنید.'],
        ['parts', 'Asset catalog', 'کاتالوگ دارایی‌ها', 'Filter the asset list and inspect a sample estimate.', 'فهرست دارایی‌ها را فیلتر و یک برآورد نمونه را بررسی کنید.'],
        ['hpx', 'Consistency signals', 'نشانه‌های هماهنگی', 'Explore a sample index. This is invented data, not a measurement.', 'یک شاخص نمونه را ببینید. این داده ساختگی است، نه اندازه‌گیری.'],
    ],
    'steps': [['tenders', 'Brief', 'بریف'], ['parts', 'Assets', 'دارایی‌ها'], ['lom', 'Plan', 'طرح'], ['lom', 'Review', 'بازبینی']],
    'fixtures': {
        'partSeeds': [
            {'id': 'ID1', 'name': ['Identity set and design tokens', 'مجموعهٔ هویت و توکن‌های طراحی'], 'family': 'communication', 'maker': 'Studio (sample)', 'unit': 2400, 'days': 10, 'quality': 94, 'scope': 'ours'},
            {'id': 'ID2', 'name': ['Compact identity set', 'مجموعهٔ هویت فشرده'], 'family': 'communication', 'maker': 'Library (sample)', 'unit': 900, 'days': 6, 'quality': 82, 'scope': 'global'},
            {'id': 'PR1', 'name': ['Packaging and label system', 'سامانهٔ بسته‌بندی و برچسب'], 'family': 'product', 'maker': 'Studio (sample)', 'unit': 1800, 'days': 12, 'quality': 90, 'scope': 'ours'},
            {'id': 'SP1', 'name': ['Counter and signage kit', 'کیت پیشخوان و تابلو'], 'family': 'space', 'maker': 'Studio (sample)', 'unit': 1500, 'days': 14, 'quality': 88, 'scope': 'ours'},
            {'id': 'SV1', 'name': ['Service script and tone guide', 'متن خدمت و راهنمای لحن'], 'family': 'service', 'maker': 'Studio (sample)', 'unit': 700, 'days': 7, 'quality': 91, 'scope': 'ours'},
            {'id': 'HM1', 'name': ['Staff brand guide', 'راهنمای برند برای کارکنان'], 'family': 'human', 'maker': 'Library (sample)', 'unit': 600, 'days': 5, 'quality': 86, 'scope': 'global'},
            {'id': 'AG1', 'name': ['Agent voice guide', 'راهنمای صدای عامل'], 'family': 'agent', 'maker': 'Library (sample)', 'unit': 500, 'days': 22, 'quality': 80, 'scope': 'global'},
        ],
        'families': {'product': ['Product', 'محصول'], 'service': ['Service', 'خدمت'], 'space': ['Space', 'فضا'],
                     'communication': ['Communication', 'ارتباط'], 'human': ['Human', 'انسان'], 'agent': ['Agent', 'عامل']},
        'sample': {'id': 'BW-204', 'company': ('Sample company (mockup)', 'شرکت نمونه (پیش‌نمایش)'), 'title': ['Sample brand world, first touchpoints', 'دنیای برند نمونه، نخستین نقاط تماس'],
                   'text': ['Make the identity, the shop counter, the service script and the staff guide look and feel like one brand. Rollout within 18 days. Invented brief for this mockup.',
                            'هویت، پیشخوان فروشگاه، متن خدمت و راهنمای کارکنان را یک‌پارچه کنید. استقرار ظرف ۱۸ روز. بریف ساختگی برای این پیش‌نمایش.'],
                   'service': 'world', 'file': 'sample-brand-brief.pdf'},
        'options': [
            {'id': 'balanced', 'name': ['Full touchpoint plan', 'طرح کامل نقاط تماس'], 'price': 7200, 'lines': [['ID1', 1], ['PR1', 1], ['SP1', 1], ['SV1', 1], ['HM1', 1]]},
            {'id': 'economy', 'name': ['Compact plan', 'طرح فشرده'], 'price': 2700, 'lines': [['ID2', 1], ['SV1', 1], ['AG1', 1]]},
        ],
        'requirements': [
            ['Identity and design tokens', 'هویت و توکن‌های طراحی', 'Page 1, §2', 'صفحهٔ ۱، بخش ۲'],
            ['Counter and signage in the shop', 'پیشخوان و تابلو در فروشگاه', 'Page 1, §2', 'صفحهٔ ۱، بخش ۲'],
            ['Service script and staff guide', 'متن خدمت و راهنمای کارکنان', 'Page 2, §1', 'صفحهٔ ۲، بخش ۱'],
            ['Rollout within 18 days', 'استقرار ظرف ۱۸ روز', 'Page 2, §3', 'صفحهٔ ۲، بخش ۳'],
        ],
        'checkSeeds': [
            ['Scope', 'دامنه', 'One company, five touchpoints', 'یک شرکت، پنج نقطهٔ تماس'],
            ['Quantities', 'تعداد', 'One identity set, one of each kit', 'یک مجموعهٔ هویت، یک کیت از هر نوع'],
            ['Touchpoints', 'نقاط تماس', 'Product, space, service, human, communication', 'محصول، فضا، خدمت، انسان، ارتباط'],
            ['Visuals and affordances', 'ظاهر و امکانات', 'Line up across every touchpoint', 'در همهٔ نقاط تماس هم‌راستا باشند'],
            ['Approval', 'تأیید', 'A person signs off before anything goes out', 'پیش از انتشار، یک انسان تأیید می‌کند'],
            ['Rollout', 'استقرار', '18-day limit', 'حداکثر ۱۸ روز'],
            ['Tone', 'لحن', 'Warm, plain language', 'لحن گرم و ساده'],
            ['Alternatives', 'جایگزین‌ها', 'Equivalent assets accepted', 'دارایی هم‌ارز پذیرفته می‌شود'],
            ['Review criteria', 'معیار بررسی', 'Fit and timing', 'تناسب و زمان'],
            ['Governance', 'حکمرانی', 'Confirm who approves brand changes', 'تأییدکنندهٔ تغییرات برند مشخص شود'],
        ],
        'services': {'world': ['Brand world plan', 'طرح دنیای برند'], 'assets': ['Assets and guides', 'دارایی‌ها و راهنماها'], 'brief': ['Brand brief', 'بریف برند']},
        'trends': {
            'product': [100, 99, 101, 103, 102, 104, 106, 105, 107, 109, 108, 110],
            'service': [100, 100, 102, 101, 103, 105, 104, 106, 108, 107, 109, 111],
            'space': [100, 98, 99, 101, 100, 102, 103, 102, 104, 105, 104, 106],
            'communication': [100, 101, 103, 104, 106, 105, 107, 109, 110, 112, 111, 113],
            'human': [100, 99, 98, 100, 101, 100, 102, 103, 102, 104, 105, 106],
            'agent': [100, 100, 99, 99, 101, 102, 101, 103, 102, 103, 105, 104],
        },
    },
    'metrics': (6, 5),
}
BW['pairs'] = vpairs(BW_E, BW_F, BW_X)


# ---------------------------------------------------------------- Go-to-Market OS (gm)
GM_E = dict(Part='Experiment', part='experiment', Parts='Experiments', parts='experiments', Maker='Owner', maker='owner', makers='owners',
    Family='Loop stage', family='loop stage', Families='Loop stages', families='loop stages',
    Tender='Brief', Tenders='Briefs', tender='brief', Offer='Plan', offer='plan', offers='plans', Config='Loop', config='loop',
    lom='loop builder', Lom='Loop builder', lom_ws='go-to-market', Index='Signal index', index='signal index',
    Hpx='Signals', Review='Weekly review', unit_label='Test cost · USD (sample)', unit_short='Test cost',
    days_label='Days to read · days', days_short='Days to read', offer_price='Plan cost · USD (sample)',
    margin='Spend headroom', margin_short='Headroom', cost='Test cost', quality='Evidence index', delivery='Test window',
    limit='Test window', limit_l='test window', date_word='start', cost_l='test cost')
GM_F = dict(Part='آزمایش', part='آزمایش', Parts='آزمایش‌ها', parts='آزمایش‌ها', Maker='مسئول', maker='مسئول', makers='مسئولان',
    Family='مرحلهٔ حلقه', family='مرحلهٔ حلقه', Families='مراحل حلقه', families='مراحل حلقه',
    Tender='بریف', Tenders='بریف‌ها', tender='بریف', Offer='طرح', offer='طرح', offers='طرح‌ها', Config='حلقه', config='حلقه',
    lom='سازندهٔ حلقه', Lom='سازندهٔ حلقه', lom_ws='ورود به بازار', Index='شاخص سیگنال', index='شاخص سیگنال',
    Hpx='سیگنال‌ها', Review='بازبینی هفتگی', unit_label='هزینهٔ آزمون · دلار (نمونه)', unit_short='هزینهٔ آزمون',
    days_label='روز تا خواندن نتیجه · روز', days_short='روز تا نتیجه', offer_price='هزینهٔ طرح · دلار (نمونه)',
    margin='فاصلهٔ هزینه', margin_short='فاصله', cost='هزینهٔ آزمون', quality='شاخص شواهد', delivery='بازهٔ آزمون',
    limit='بازهٔ آزمون', limit_l='بازهٔ آزمون', date_word='شروع', cost_l='هزینهٔ آزمون')
GM_X = {
    'Week 1 = 100 · Sample quote basket': ('Week 1 = 100 · Invented sample basket', 'هفتهٔ ۱ = ۱۰۰ · سبد نمونهٔ ساختگی'),
    'Changes in parts prices over time.': ('Changes in the sample signal index over time.', 'تغییرات شاخص سیگنال نمونه در گذر زمان.'),
    'Supplier quotes': ('Experiment costs', 'هزینهٔ آزمایش‌ها'),
    'Quoted prices and lead times for catalog parts.': ('Sample costs and days to read for catalog experiments.', 'هزینهٔ نمونه و روز تا نتیجه برای آزمایش‌های فهرست.'),
    'Matching parts, spares and compatible replacements.': ('Matching experiments for each loop stage.', 'آزمایش‌های همسو برای هر مرحلهٔ حلقه.'),
    'A complete equipment configuration with a materials list.': ('A complete first-customer loop with a list of experiments.', 'یک حلقهٔ کامل مشتریان نخست با فهرست آزمایش‌ها.'),
    'A response to your specification, schedule and evaluation criteria.': ('A response to your brief, schedule and review criteria.', 'پاسخی به بریف، زمان‌بندی و معیارهای بررسی شما.'),
    'Equipment sourcing and tender response': ('First-customer planning and weekly review', 'طرح‌ریزی مشتریان نخست و بازبینی هفتگی'),
    'Get the right equipment for the job.': ('Find, win and learn from your first customers.', 'مشتریان نخست را پیدا کنید، جذب کنید و از آن‌ها بیاموزید.'),
    'Start with a part number, a system specification or a tender. Put the parts, quantities and delivery requirements together in one request.':
        ('Start with a beachhead idea, an offer or a brief. Put the experiments, weekly rhythm and start date together in one request.',
         'با ایدهٔ سرپل، پیشنهاد یا بریف شروع کنید. آزمایش‌ها، ریتم هفتگی و تاریخ شروع را در یک درخواست بگذارید.'),
    'Research matching parts and compare an offer.': ('Research matching experiments and compare a plan.', 'آزمایش‌های همسو را بررسی و طرح‌ها را مقایسه کنید.'),
    'Describe your requirement or choose a tender PDF. Include your delivery date if you have one.':
        ('Describe your brief or choose a PDF. Include your start date if you have one.', 'بریف خود را شرح دهید یا یک PDF انتخاب کنید. اگر تاریخ شروع دارید بنویسید.'),
    'Required switches': ('Beachhead segments', 'بخش‌های سرپل'), 'Optical links': ('Weekly experiments', 'آزمایش‌های هفتگی'),
    'Sample sales pipeline': ('Sample customer pipeline', 'خط لولهٔ نمونهٔ مشتریان'),
    'Qualified': ('Talking', 'در گفت‌وگو'), 'Proposals': ('Trials', 'آزمون‌ها'), 'Won': ('Paying', 'پرداخت‌کننده'),
    'Orders won': ('First customers', 'مشتریان نخست'), 'Proposal win rate': ('Trial-to-paying rate', 'نرخ آزمون به پرداخت'),
    'Revenue · USD': ('Sample revenue · USD', 'درآمد نمونه · دلار'), 'Revenue · USD thousands': ('Sample revenue · USD thousands', 'درآمد نمونه · هزار دلار'),
    'Six period revenue trend in thousands of dollars': ('Six-period sample revenue trend in thousands of dollars', 'روند شش‌دوره‌ای درآمد نمونه به هزار دلار'),
    'One clarification remains. Confirm the acceptance test window before submission.':
        ('One clarification remains. Confirm which number the team steers by before the weekly review.', 'یک ابهام باقی است. پیش از بازبینی هفتگی، عددی را که تیم با آن هدایت می‌شود مشخص کنید.'),
    'SalesMate · Local preview. Only the attachment name is used. Entries are cleared when this page reloads.':
        ('Go-to-Market OS · Mockup, not built yet. Only the attachment name is used. Invented sample records. Entries are cleared when this page reloads.',
         'سامانهٔ ورود به بازار · پیش‌نمایش؛ هنوز ساخته نشده. فقط نام پیوست استفاده می‌شود. رکوردها ساختگی‌اند. با بارگذاری مجدد، اطلاعات پاک می‌شود.'),
}
GM = {
    'file': 'go-to-market.html', 'title': 'Go-to-Market OS · interactive mockup (not built yet)',
    'description': 'Interactive mockup of a Go-to-Market vertical operating system. Invented sample records, scripted replies. Not a finished product and not connected to any system.',
    'short': 'Go-to-Market OS', 'short_fa': 'سامانهٔ ورود به بازار',
    'workspace_label': ('Go-to-Market OS · Mockup', 'سامانهٔ ورود به بازار · پیش‌نمایش'),
    'workspace_title': ('Your first customers, on a weekly rhythm.', 'مشتریان نخست شما، با ریتم هفتگی.'),
    'workspace_purpose': ('Interactive mockup, not built yet. Invented sample records and scripted replies. A named person signs off everything that reaches a customer.',
                          'پیش‌نمایش تعاملی؛ هنوز ساخته نشده. رکوردها ساختگی و پاسخ‌ها از پیش نوشته‌شده‌اند. هر آنچه به مشتری می‌رسد را یک فرد نام‌برده تأیید می‌کند.'),
    'customer_title': 'Founder desk', 'dock': ('Go-to-Market tools', 'ابزارهای ورود به بازار'),
    'process': ('Weekly review', 'بازبینی هفتگی'),
    'helpers': [
        ['bid', 'Brief Reader', 'خوانندهٔ بریف', 'Would draft the open questions in a founder brief, for a person to answer.', 'پرسش‌های باز یک بریف بنیان‌گذار را پیش‌نویس می‌کند تا انسان پاسخ دهد.'],
        ['market', 'Signal Scout', 'ردیاب سیگنال', 'Would gather references from the sample material, not from a live market survey.', 'منابع را از مواد نمونه جمع می‌کند، نه از پیمایش زندهٔ بازار.'],
        ['sourcing', 'Experiment Librarian', 'کتابدار آزمایش‌ها', 'Would keep the sample experiments and their results in one list.', 'آزمایش‌های نمونه و نتایجشان را در یک فهرست نگه می‌دارد.'],
        ['solutions', 'Loop Planner', 'برنامه‌ریز حلقه', 'Would lay out the first acquisition loop from the sample experiments and explain the trade-offs.', 'حلقهٔ جذب نخست را از آزمایش‌های نمونه می‌چیند و بده‌بستان‌ها را توضیح می‌دهد.'],
        ['margin', 'Spend Checker', 'بررسی‌کنندهٔ هزینه', 'Would show how sample test costs add up against the weekly budget.', 'نشان می‌دهد هزینهٔ آزمون‌های نمونه چگونه با بودجهٔ هفتگی جمع می‌شود.'],
        ['sales', 'GTM Lead', 'راهبر ورود به بازار', 'Would help the user move from a brief to a reviewable first-customer plan.', 'به کاربر کمک می‌کند از بریف به طرح قابل‌بررسی مشتریان نخست برسد.'],
        ['delivery', 'Test Steward', 'مباشر آزمون', 'Would prepare the checklist to confirm before a test starts or a message goes out.', 'فهرست موارد تأییدنیاز پیش از شروع آزمون یا ارسال پیام را آماده می‌کند.'],
        ['coach', 'Review Coach', 'مربی بازبینی', 'Would summarise the week and the decision a named person must take.', 'هفته و تصمیمی را که یک فرد نام‌برده باید بگیرد خلاصه می‌کند.'],
    ] + CIRCLE('Rhythm Lead', 'راهبر ریتم', 'Would help the team choose which test to read first.', 'به تیم کمک می‌کند کدام آزمون را اول بخواند.'),
    'shortNames': ['Brief', 'Signals', 'Experiments', 'Loop', 'Spend', 'GTM Lead', 'Tests', 'Coach', 'Rhythm Lead', 'Facilitator', 'Rep Link', 'Secretary'],
    'shortFa': ['بریف', 'سیگنال', 'آزمایش‌ها', 'حلقه', 'هزینه', 'راهبر', 'آزمون', 'مربی', 'راهبر ریتم', 'تسهیل‌گر', 'نماینده', 'دبیر'],
    'tools': {
        'hpx': ['Signals', 'سیگنال‌ها', 'market', 'North Star signals', 'سیگنال‌های ستارهٔ شمال'],
        'families': ['Loop stages', 'مراحل حلقه', 'solutions', 'Catalog', 'کاتالوگ'],
        'parts': ['Experiments', 'آزمایش‌ها', 'sourcing', 'Catalog', 'کاتالوگ'],
        'tenders': ['Briefs', 'بریف‌ها', 'bid', 'Loop preparation', 'آماده‌سازی حلقه'],
        'lom': ['Loop builder', 'سازندهٔ حلقه', 'solutions', 'Loop preparation', 'آماده‌سازی حلقه'],
        'performance': ['Weekly review', 'بازبینی هفتگی', 'margin', 'Rhythm', 'ریتم'],
        'requester': ['Founder view', 'نمای بنیان‌گذار', 'sales', 'Engagement catalog', 'فهرست مشارکت‌ها'],
    },
    'cards': [
        ['tenders', 'Sample founder brief', 'بریف نمونهٔ بنیان‌گذار', 'A product with few customers and an unclear route to the next ones. Invented sample.', 'محصولی با مشتریان اندک و مسیر نامعلوم تا مشتریان بعدی. نمونهٔ ساختگی.'],
        ['lom', 'Loop comparison', 'مقایسهٔ حلقه‌ها', 'Adjust quantities and compare two first-customer loops side by side.', 'تعداد را تنظیم کنید و دو حلقهٔ مشتریان نخست را کنار هم بسنجید.'],
        ['performance', 'Weekly review', 'بازبینی هفتگی', 'Read the sample pipeline and spend indicators together.', 'شاخص‌های نمونهٔ خط لوله و هزینه را کنار هم ببینید.'],
        ['families', 'Loop stages', 'مراحل حلقه', 'Explore Find fit, Launch & ignition, Acquire and Growth rhythm in the sample catalog.', 'مراحل یافتن تناسب، راه‌اندازی، جذب و ریتم رشد را در فهرست نمونه مرور کنید.'],
        ['parts', 'Experiment catalog', 'کاتالوگ آزمایش‌ها', 'Filter the experiment list and inspect a sample cost.', 'فهرست آزمایش‌ها را فیلتر و یک هزینهٔ نمونه را بررسی کنید.'],
        ['hpx', 'North Star signals', 'سیگنال‌های ستارهٔ شمال', 'Explore a sample index. This is invented data, not a measurement.', 'یک شاخص نمونه را ببینید. این داده ساختگی است، نه اندازه‌گیری.'],
    ],
    'steps': [['tenders', 'Brief', 'بریف'], ['parts', 'Experiments', 'آزمایش‌ها'], ['lom', 'Loop', 'حلقه'], ['lom', 'Review', 'بازبینی']],
    'fixtures': {
        'partSeeds': [
            {'id': 'FT1', 'name': ['Beachhead interview round', 'دور مصاحبهٔ سرپل'], 'family': 'fit', 'maker': 'Founder (sample)', 'unit': 300, 'days': 7, 'quality': 92, 'scope': 'ours'},
            {'id': 'FT2', 'name': ['Wide survey', 'نظرسنجی گسترده'], 'family': 'fit', 'maker': 'Library (sample)', 'unit': 180, 'days': 12, 'quality': 70, 'scope': 'global'},
            {'id': 'LA1', 'name': ['Landing page and demand test', 'صفحهٔ فرود و آزمون تقاضا'], 'family': 'launch', 'maker': 'Founder (sample)', 'unit': 400, 'days': 8, 'quality': 90, 'scope': 'ours'},
            {'id': 'LA2', 'name': ['Waiting-list drive', 'کمپین فهرست انتظار'], 'family': 'launch', 'maker': 'Library (sample)', 'unit': 250, 'days': 14, 'quality': 80, 'scope': 'global'},
            {'id': 'AC1', 'name': ['Founder-led outreach loop', 'حلقهٔ ارتباط به رهبری بنیان‌گذار'], 'family': 'acquire', 'maker': 'Founder (sample)', 'unit': 500, 'days': 10, 'quality': 91, 'scope': 'ours'},
            {'id': 'AC2', 'name': ['Paid test, one channel', 'آزمون پولی، یک کانال'], 'family': 'acquire', 'maker': 'Library (sample)', 'unit': 900, 'days': 21, 'quality': 78, 'scope': 'global'},
            {'id': 'GR1', 'name': ['Weekly review rhythm', 'ریتم بازبینی هفتگی'], 'family': 'growth', 'maker': 'Founder (sample)', 'unit': 150, 'days': 5, 'quality': 93, 'scope': 'ours'},
        ],
        'families': {'fit': ['Find fit', 'یافتن تناسب'], 'launch': ['Launch & ignition', 'راه‌اندازی و جرقه'], 'acquire': ['Acquire', 'جذب'], 'growth': ['Growth rhythm', 'ریتم رشد']},
        'sample': {'id': 'GM-204', 'company': ('Sample founder (mockup)', 'بنیان‌گذار نمونه (پیش‌نمایش)'), 'title': ['Sample first-customer plan', 'طرح نمونهٔ مشتریان نخست'],
                   'text': ['Choose a beachhead, test the offer, start one acquisition loop and agree one number to steer by. Start within 18 days. Invented brief for this mockup.',
                            'یک سرپل برگزینید، پیشنهاد را بیازمایید، یک حلقهٔ جذب آغاز کنید و بر یک عدد توافق کنید. شروع ظرف ۱۸ روز. بریف ساختگی برای این پیش‌نمایش.'],
                   'service': 'plan', 'file': 'sample-founder-brief.pdf'},
        'options': [
            {'id': 'balanced', 'name': ['Beachhead and first loop', 'سرپل و حلقهٔ نخست'], 'price': 1900, 'lines': [['FT1', 1], ['LA1', 1], ['AC1', 1], ['GR1', 1]]},
            {'id': 'economy', 'name': ['Lean start', 'شروع کم‌هزینه'], 'price': 650, 'lines': [['FT2', 1], ['LA2', 1], ['GR1', 1]]},
        ],
        'requirements': [
            ['One chosen beachhead', 'یک سرپل برگزیده', 'Page 1, §2', 'صفحهٔ ۱، بخش ۲'],
            ['An offer and a test of demand', 'یک پیشنهاد و آزمون تقاضا', 'Page 1, §2', 'صفحهٔ ۱، بخش ۲'],
            ['A first acquisition loop', 'نخستین حلقهٔ جذب', 'Page 2, §1', 'صفحهٔ ۲، بخش ۱'],
            ['Start within 18 days', 'شروع ظرف ۱۸ روز', 'Page 2, §3', 'صفحهٔ ۲، بخش ۳'],
        ],
        'checkSeeds': [
            ['Scope', 'دامنه', 'One product, one beachhead', 'یک محصول، یک سرپل'],
            ['Quantities', 'تعداد', 'One loop, three weekly experiments', 'یک حلقه، سه آزمایش هفتگی'],
            ['Segments', 'بخش‌ها', 'One dense group of first customers', 'یک گروه متراکم از مشتریان نخست'],
            ['North Star', 'ستارهٔ شمال', 'One number to steer by', 'یک عدد برای هدایت'],
            ['Approval', 'تأیید', 'A named person signs off what reaches a customer', 'یک فرد نام‌برده هر آنچه به مشتری می‌رسد را تأیید می‌کند'],
            ['Start', 'شروع', '18-day limit', 'حداکثر ۱۸ روز'],
            ['Rhythm', 'ریتم', 'One review each week', 'یک بازبینی در هر هفته'],
            ['Alternatives', 'جایگزین‌ها', 'Equivalent experiments accepted', 'آزمایش هم‌ارز پذیرفته می‌شود'],
            ['Review criteria', 'معیار بررسی', 'Evidence and timing', 'شواهد و زمان'],
            ['Roles', 'نقش‌ها', 'Confirm who does what between people and agents', 'مشخص شود چه کسی میان آدم‌ها و عامل‌ها چه می‌کند'],
        ],
        'services': {'plan': ['First-customer plan', 'طرح مشتریان نخست'], 'tests': ['Tests and experiments', 'آزمون‌ها و آزمایش‌ها'], 'brief': ['Founder brief', 'بریف بنیان‌گذار']},
        'trends': {
            'fit': [100, 101, 99, 102, 103, 102, 105, 106, 105, 108, 109, 110],
            'launch': [100, 98, 99, 101, 103, 104, 103, 106, 107, 109, 108, 111],
            'acquire': [100, 100, 102, 101, 104, 106, 105, 108, 110, 109, 112, 114],
            'growth': [100, 101, 101, 103, 102, 104, 106, 105, 107, 108, 110, 111],
        },
    },
    'metrics': (1, 3),
}
GM['pairs'] = vpairs(GM_E, GM_F, GM_X)

# ---------------------------------------------------------------- Revenue Model OS (rv)
RV_E = dict(Part='Component', part='component', Parts='Components', parts='components', Maker='Owner', maker='owner', makers='owners',
    Family='Model', family='model', Families='Models', families='models',
    Tender='Pricing brief', Tenders='Pricing briefs', tender='pricing brief', Offer='Plan set', offer='plan set', offers='plan sets', Config='Plan set', config='plan set',
    lom='plan builder', Lom='Plan builder', lom_ws='pricing', Index='Price-signal index', index='price-signal index',
    Hpx='Price signals', Review='Model review', unit_label='Price point · USD (sample)', unit_short='Price point',
    days_label='Days to test · days', days_short='Days to test', offer_price='Plan price · USD (sample)',
    margin='Gross margin', margin_short='Margin', cost='Cost to serve', quality='Evidence index', delivery='Test window',
    limit='Test window', limit_l='test window', date_word='start', cost_l='cost to serve')
RV_F = dict(Part='مؤلفه', part='مؤلفه', Parts='مؤلفه‌ها', parts='مؤلفه‌ها', Maker='مسئول', maker='مسئول', makers='مسئولان',
    Family='مدل', family='مدل', Families='مدل‌ها', families='مدل‌ها',
    Tender='بریف قیمت‌گذاری', Tenders='بریف‌های قیمت‌گذاری', tender='بریف قیمت‌گذاری', Offer='مجموعه طرح', offer='مجموعه طرح', offers='مجموعه‌های طرح', Config='مجموعه طرح', config='مجموعه طرح',
    lom='سازندهٔ طرح', Lom='سازندهٔ طرح', lom_ws='قیمت‌گذاری', Index='شاخص نشانهٔ قیمت', index='شاخص نشانهٔ قیمت',
    Hpx='نشانه‌های قیمت', Review='بازبینی مدل', unit_label='نقطهٔ قیمت · دلار (نمونه)', unit_short='نقطهٔ قیمت',
    days_label='روز تا آزمون · روز', days_short='روز تا آزمون', offer_price='قیمت مجموعه طرح · دلار (نمونه)',
    margin='حاشیه سود ناخالص', margin_short='حاشیه', cost='هزینهٔ ارائه', quality='شاخص شواهد', delivery='بازهٔ آزمون',
    limit='بازهٔ آزمون', limit_l='بازهٔ آزمون', date_word='شروع', cost_l='هزینهٔ ارائه')
RV_X = {
    'Week 1 = 100 · Sample quote basket': ('Week 1 = 100 · Invented sample basket', 'هفتهٔ ۱ = ۱۰۰ · سبد نمونهٔ ساختگی'),
    'Changes in parts prices over time.': ('Changes in the sample price-signal index over time.', 'تغییرات شاخص نشانهٔ قیمت نمونه در گذر زمان.'),
    'Supplier quotes': ('Component prices', 'قیمت مؤلفه‌ها'),
    'Quoted prices and lead times for catalog parts.': ('Sample price points and days to test for catalog components.', 'نقطهٔ قیمت نمونه و روز تا آزمون برای مؤلفه‌های فهرست.'),
    'Matching parts, spares and compatible replacements.': ('Matching components for each pricing model.', 'مؤلفه‌های همسو برای هر مدل قیمت‌گذاری.'),
    'A complete equipment configuration with a materials list.': ('A complete plan set with a list of components.', 'یک مجموعه طرح کامل با فهرست مؤلفه‌ها.'),
    'A response to your specification, schedule and evaluation criteria.': ('A response to your pricing brief, schedule and review criteria.', 'پاسخی به بریف قیمت‌گذاری، زمان‌بندی و معیارهای بررسی شما.'),
    'Equipment sourcing and tender response': ('Revenue model options and review', 'گزینه‌ها و بازبینی مدل درآمد'),
    'Get the right equipment for the job.': ('Choose how the business earns, in a form customers can check.', 'شیوهٔ کسب درآمد را برگزینید، به شکلی که مشتری بتواند بررسی کند.'),
    'Start with a part number, a system specification or a tender. Put the parts, quantities and delivery requirements together in one request.':
        ('Start with a component ID, a pricing question or a pricing brief. Put the components, quantities and test dates together in one request.',
         'با شناسهٔ مؤلفه، پرسش قیمت‌گذاری یا بریف شروع کنید. مؤلفه‌ها، تعداد و تاریخ آزمون را در یک درخواست بگذارید.'),
    'Research matching parts and compare an offer.': ('Research matching components and compare plan sets.', 'مؤلفه‌های همسو را بررسی و مجموعه‌های طرح را مقایسه کنید.'),
    'Describe your requirement or choose a tender PDF. Include your delivery date if you have one.':
        ('Describe your pricing brief or choose a PDF. Include your start date if you have one.', 'بریف قیمت‌گذاری را شرح دهید یا یک PDF انتخاب کنید. اگر تاریخ شروع دارید بنویسید.'),
    'Required switches': ('Models in scope', 'مدل‌ها در دامنه'), 'Optical links': ('Plans to test', 'طرح‌ها برای آزمون'),
    'Sample sales pipeline': ('Sample revenue pipeline', 'خط لولهٔ نمونهٔ درآمد'),
    'Qualified': ('Drafted', 'پیش‌نویس‌شده'), 'Proposals': ('Priced', 'قیمت‌گذاری‌شده'), 'Won': ('Agreed', 'توافق‌شده'),
    'Orders won': ('Plans agreed', 'طرح‌های توافق‌شده'), 'Proposal win rate': ('Plan agreement rate', 'نرخ توافق طرح'),
    'Revenue · USD': ('Sample revenue · USD', 'درآمد نمونه · دلار'), 'Revenue · USD thousands': ('Sample revenue · USD thousands', 'درآمد نمونه · هزار دلار'),
    'Six period revenue trend in thousands of dollars': ('Six-period sample revenue trend in thousands of dollars', 'روند شش‌دوره‌ای درآمد نمونه به هزار دلار'),
    'One clarification remains. Confirm the acceptance test window before submission.':
        ('One clarification remains. Confirm how the contract defines a result before the plan set is shared.', 'یک ابهام باقی است. پیش از اشتراک مجموعه طرح، تعریف قرارداد از «نتیجه» را مشخص کنید.'),
    'SalesMate · Local preview. Only the attachment name is used. Entries are cleared when this page reloads.':
        ('Revenue Model OS · Mockup, not built yet. Only the attachment name is used. Invented sample records. Entries are cleared when this page reloads.',
         'سامانهٔ مدل درآمد · پیش‌نمایش؛ هنوز ساخته نشده. فقط نام پیوست استفاده می‌شود. رکوردها ساختگی‌اند. با بارگذاری مجدد، اطلاعات پاک می‌شود.'),
}
RV = {
    'file': 'revenue-model.html', 'title': 'Revenue Model OS · interactive mockup (not built yet)',
    'description': 'Interactive mockup of a Revenue Model vertical operating system. Invented sample records, scripted replies. Not a finished product and not connected to any system.',
    'short': 'Revenue Model OS', 'short_fa': 'سامانهٔ مدل درآمد',
    'workspace_label': ('Revenue Model OS · Mockup', 'سامانهٔ مدل درآمد · پیش‌نمایش'),
    'workspace_title': ('How you earn, in a form customers can check.', 'شیوهٔ کسب درآمد، به شکلی که مشتری بتواند بررسی کند.'),
    'workspace_purpose': ('Interactive mockup, not built yet. Invented sample records and scripted replies. A person signs every figure.',
                          'پیش‌نمایش تعاملی؛ هنوز ساخته نشده. رکوردها ساختگی و پاسخ‌ها از پیش نوشته‌شده‌اند. هر عدد را یک انسان امضا می‌کند.'),
    'customer_title': 'Pricing room', 'dock': ('Revenue Model tools', 'ابزارهای مدل درآمد'),
    'process': ('Model review', 'بازبینی مدل'),
    'helpers': [
        ['bid', 'Brief Reader', 'خوانندهٔ بریف', 'Would draft the open questions in a pricing brief, for a person to answer.', 'پرسش‌های باز یک بریف قیمت‌گذاری را پیش‌نویس می‌کند تا انسان پاسخ دهد.'],
        ['market', 'Price Scout', 'ردیاب قیمت', 'Would gather references from the sample material, not from a live market survey.', 'منابع را از مواد نمونه جمع می‌کند، نه از پیمایش زندهٔ بازار.'],
        ['sourcing', 'Component Librarian', 'کتابدار مؤلفه‌ها', 'Would keep the sample pricing components in one list.', 'مؤلفه‌های نمونهٔ قیمت‌گذاری را در یک فهرست نگه می‌دارد.'],
        ['solutions', 'Model Planner', 'برنامه‌ریز مدل', 'Would build comparison tables of usage, outcome and per-person-plus-AI-use models, and show the trade-offs.', 'جدول مقایسهٔ مدل‌های مصرفی، نتیجه‌محور و «به‌ازای فرد به‌علاوهٔ مصرف هوش مصنوعی» می‌سازد و بده‌بستان‌ها را نشان می‌دهد.'],
        ['margin', 'Margin Checker', 'بررسی‌کنندهٔ حاشیه', 'Would show how quantities, cost to serve and price move the sample margin.', 'نشان می‌دهد تعداد، هزینهٔ ارائه و قیمت حاشیهٔ نمونه را چگونه جابه‌جا می‌کنند.'],
        ['sales', 'Revenue Lead', 'راهبر درآمد', 'Would help the user move from a pricing brief to a reviewable plan set. A person signs every figure.', 'به کاربر کمک می‌کند از بریف به مجموعه طرح قابل‌بررسی برسد. هر عدد را یک انسان امضا می‌کند.'],
        ['delivery', 'Contract Steward', 'مباشر قرارداد', 'Would prepare the checklist for contract wording: what counts as a result, and who decides disputes.', 'فهرست واژگان قرارداد را آماده می‌کند: چه چیز نتیجه به‌شمار می‌آید و چه کسی اختلاف را حل می‌کند.'],
        ['coach', 'Review Coach', 'مربی بازبینی', 'Would summarise the options and the decision a reviewer must make.', 'گزینه‌ها و تصمیمی را که بازبین باید بگیرد خلاصه می‌کند.'],
    ] + CIRCLE('Pricing Lead', 'راهبر قیمت‌گذاری', 'Would help the team choose which pricing question to handle first.', 'به تیم کمک می‌کند کدام پرسش قیمت‌گذاری را اول بررسی کند.'),
    'shortNames': ['Brief', 'Prices', 'Components', 'Models', 'Margin', 'Revenue Lead', 'Contract', 'Coach', 'Pricing Lead', 'Facilitator', 'Rep Link', 'Secretary'],
    'shortFa': ['بریف', 'قیمت', 'مؤلفه‌ها', 'مدل‌ها', 'حاشیه', 'راهبر', 'قرارداد', 'مربی', 'راهبر قیمت', 'تسهیل‌گر', 'نماینده', 'دبیر'],
    'tools': {
        'hpx': ['Price signals', 'نشانه‌های قیمت', 'market', 'Sample signals', 'نشانه‌های نمونه'],
        'families': ['Models', 'مدل‌ها', 'solutions', 'Catalog', 'کاتالوگ'],
        'parts': ['Components', 'مؤلفه‌ها', 'sourcing', 'Catalog', 'کاتالوگ'],
        'tenders': ['Pricing briefs', 'بریف‌های قیمت‌گذاری', 'bid', 'Plan preparation', 'آماده‌سازی طرح'],
        'lom': ['Plan builder', 'سازندهٔ طرح', 'solutions', 'Plan preparation', 'آماده‌سازی طرح'],
        'performance': ['Model review', 'بازبینی مدل', 'margin', 'Revenue operations', 'عملیات درآمد'],
        'requester': ['Client view', 'نمای مشتری', 'sales', 'Engagement catalog', 'فهرست مشارکت‌ها'],
    },
    'cards': [
        ['tenders', 'Sample pricing brief', 'بریف نمونهٔ قیمت‌گذاری', 'A business with customers but unclear plans and contract terms. Invented sample.', 'کسب‌وکاری با مشتری اما طرح‌ها و شرایط قرارداد نامشخص. نمونهٔ ساختگی.'],
        ['lom', 'Plan comparison', 'مقایسهٔ طرح‌ها', 'Adjust quantities and compare two plan sets side by side.', 'تعداد را تنظیم کنید و دو مجموعه طرح را کنار هم بسنجید.'],
        ['performance', 'Model review', 'بازبینی مدل', 'Read the sample revenue and margin indicators together.', 'شاخص‌های نمونهٔ درآمد و حاشیه را کنار هم ببینید.'],
        ['families', 'Pricing models', 'مدل‌های قیمت‌گذاری', 'Explore usage-based, outcome-based and per-person-plus-AI-use models.', 'مدل‌های مصرفی، نتیجه‌محور و «به‌ازای فرد به‌علاوهٔ مصرف هوش مصنوعی» را مرور کنید.'],
        ['parts', 'Component catalog', 'کاتالوگ مؤلفه‌ها', 'Filter the component list and inspect a sample price point.', 'فهرست مؤلفه‌ها را فیلتر و یک نقطهٔ قیمت نمونه را بررسی کنید.'],
        ['hpx', 'Price signals', 'نشانه‌های قیمت', 'Explore a sample index. This is invented data, not a measurement.', 'یک شاخص نمونه را ببینید. این داده ساختگی است، نه اندازه‌گیری.'],
    ],
    'steps': [['tenders', 'Pricing brief', 'بریف قیمت‌گذاری'], ['parts', 'Components', 'مؤلفه‌ها'], ['lom', 'Plan set', 'مجموعه طرح'], ['lom', 'Review', 'بازبینی']],
    'fixtures': {
        'partSeeds': [
            {'id': 'US1', 'name': ['Usage plan with prepaid credits', 'طرح مصرفی با اعتبار پیش‌پرداخت'], 'family': 'usage', 'maker': 'Studio (sample)', 'unit': 90, 'days': 14, 'quality': 88, 'scope': 'ours'},
            {'id': 'US2', 'name': ['Metered usage, no minimum', 'مصرف سنجشی، بدون حداقل'], 'family': 'usage', 'maker': 'Library (sample)', 'unit': 60, 'days': 21, 'quality': 76, 'scope': 'global'},
            {'id': 'MP1', 'name': ['Middle plan that frames the best plan', 'طرح میانی که طرح برتر را معقول جلوه می‌دهد'], 'family': 'usage', 'maker': 'Studio (sample)', 'unit': 150, 'days': 10, 'quality': 90, 'scope': 'ours'},
            {'id': 'OC1', 'name': ['Per-outcome fee with a defined result', 'کارمزد به‌ازای نتیجهٔ تعریف‌شده'], 'family': 'outcome', 'maker': 'Studio (sample)', 'unit': 250, 'days': 15, 'quality': 91, 'scope': 'ours'},
            {'id': 'OC2', 'name': ['Outcome fee with a cap', 'کارمزد نتیجه‌محور با سقف'], 'family': 'outcome', 'maker': 'Library (sample)', 'unit': 200, 'days': 12, 'quality': 84, 'scope': 'global'},
            {'id': 'ST1', 'name': ['Per person plus AI use', 'به‌ازای فرد به‌علاوهٔ مصرف هوش مصنوعی'], 'family': 'seat', 'maker': 'Studio (sample)', 'unit': 120, 'days': 9, 'quality': 87, 'scope': 'ours'},
        ],
        'families': {'usage': ['Usage-based', 'مصرف‌محور'], 'outcome': ['Outcome-based', 'نتیجه‌محور'], 'seat': ['Per person plus AI use', 'به‌ازای فرد به‌علاوهٔ مصرف هوش مصنوعی']},
        'sample': {'id': 'RV-204', 'company': ('Sample company (mockup)', 'شرکت نمونه (پیش‌نمایش)'), 'title': ['Sample pricing for a service', 'قیمت‌گذاری نمونه برای یک خدمت'],
                   'text': ['Choose how the business earns, set plans and prices, and write what counts as a result into the contract. Test within 18 days. Invented brief for this mockup.',
                            'شیوهٔ کسب درآمد را برگزینید، طرح‌ها و قیمت‌ها را تعیین کنید و آنچه نتیجه به‌شمار می‌آید را در قرارداد بنویسید. آزمون ظرف ۱۸ روز. بریف ساختگی برای این پیش‌نمایش.'],
                   'service': 'model', 'file': 'sample-pricing-brief.pdf'},
        'options': [
            {'id': 'balanced', 'name': ['Three-plan model', 'مدل سه‌طرحی'], 'price': 610, 'lines': [['US1', 1], ['MP1', 1], ['OC1', 1]]},
            {'id': 'economy', 'name': ['Single usage plan', 'یک طرح مصرفی'], 'price': 95, 'lines': [['US2', 1]]},
        ],
        'requirements': [
            ['Options for how the business earns', 'گزینه‌هایی برای شیوهٔ کسب درآمد', 'Page 1, §2', 'صفحهٔ ۱، بخش ۲'],
            ['A recommended model with plans and prices', 'مدل پیشنهادی با طرح‌ها و قیمت‌ها', 'Page 1, §2', 'صفحهٔ ۱، بخش ۲'],
            ['Contract wording for what counts as a result', 'واژگان قرارداد برای آنچه نتیجه به‌شمار می‌آید', 'Page 2, §1', 'صفحهٔ ۲، بخش ۱'],
            ['A test plan, within 18 days', 'یک طرح آزمون، ظرف ۱۸ روز', 'Page 2, §3', 'صفحهٔ ۲، بخش ۳'],
        ],
        'checkSeeds': [
            ['Scope', 'دامنه', 'One service, three plans', 'یک خدمت، سه طرح'],
            ['Quantities', 'تعداد', 'One of each component', 'یک عدد از هر مؤلفه'],
            ['Models', 'مدل‌ها', 'Usage, outcome and per-person plus AI use', 'مصرفی، نتیجه‌محور و به‌ازای فرد به‌علاوهٔ مصرف هوش مصنوعی'],
            ['Result definition', 'تعریف نتیجه', 'Written into the contract', 'در قرارداد نوشته می‌شود'],
            ['Approval', 'تأیید', 'A person signs every figure', 'هر عدد را یک انسان امضا می‌کند'],
            ['Test', 'آزمون', '18-day limit', 'حداکثر ۱۸ روز'],
            ['Installed base', 'مشتریان فعلی', 'No fee change without notice', 'بدون اطلاع، هیچ کارمزدی تغییر نمی‌کند'],
            ['Alternatives', 'جایگزین‌ها', 'Equivalent components accepted', 'مؤلفهٔ هم‌ارز پذیرفته می‌شود'],
            ['Review criteria', 'معیار بررسی', 'Evidence and clarity', 'شواهد و وضوح'],
            ['Disputes', 'اختلاف‌ها', 'Confirm who decides a disputed result', 'مشخص شود چه کسی دربارهٔ نتیجهٔ مورد اختلاف تصمیم می‌گیرد'],
        ],
        'services': {'model': ['Revenue model', 'مدل درآمد'], 'plans': ['Plans and prices', 'طرح‌ها و قیمت‌ها'], 'brief': ['Pricing brief', 'بریف قیمت‌گذاری']},
        'trends': {
            'usage': [100, 101, 103, 102, 104, 106, 105, 107, 109, 108, 110, 112],
            'outcome': [100, 99, 100, 102, 101, 103, 104, 106, 105, 107, 108, 109],
            'seat': [100, 100, 101, 100, 102, 103, 102, 104, 105, 104, 106, 107],
        },
    },
    'metrics': (3, 2),
}
RV['pairs'] = vpairs(RV_E, RV_F, RV_X)

# ---------------------------------------------------------------- Community, Loyalty & Belonging (cl) · Level 3
import copy

CL_E = dict(Part='Practice', part='practice', Parts='Practices', parts='practices', Maker='Owner', maker='owner', makers='owners',
    Family='District', family='district', Families='Districts', families='districts',
    Tender='Brief', Tenders='Briefs', tender='brief', Offer='Plan', offer='plan', offers='plans', Config='Programme', config='programme',
    lom='programme builder', Lom='Programme builder', lom_ws='belonging', Index='Belonging signal', index='belonging signal',
    Hpx='Signals', Review='Belonging review', unit_label='Run cost · USD (sample)', unit_short='Run cost',
    days_label='Days to start · days', days_short='Days to start', offer_price='Programme cost · USD (sample)',
    margin='Budget headroom', margin_short='Headroom', cost='Run cost', quality='Evidence index', delivery='Start window',
    limit='Start window', limit_l='start window', date_word='start', cost_l='run cost')
CL_F = dict(Part='رویهٔ کار', part='رویهٔ کار', Parts='رویه‌های کار', parts='رویه‌های کار', Maker='مسئول', maker='مسئول', makers='مسئولان',
    Family='بخش', family='بخش', Families='بخش‌ها', families='بخش‌ها',
    Tender='بریف', Tenders='بریف‌ها', tender='بریف', Offer='طرح', offer='طرح', offers='طرح‌ها', Config='برنامه', config='برنامه',
    lom='سازندهٔ برنامه', Lom='سازندهٔ برنامه', lom_ws='تعلق', Index='نشانهٔ تعلق', index='نشانهٔ تعلق',
    Hpx='نشانه‌ها', Review='بازبینی تعلق', unit_label='هزینهٔ اجرا · دلار (نمونه)', unit_short='هزینهٔ اجرا',
    days_label='روز تا شروع · روز', days_short='روز تا شروع', offer_price='هزینهٔ برنامه · دلار (نمونه)',
    margin='فاصلهٔ بودجه', margin_short='فاصله', cost='هزینهٔ اجرا', quality='شاخص شواهد', delivery='بازهٔ شروع',
    limit='بازهٔ شروع', limit_l='بازهٔ شروع', date_word='شروع', cost_l='هزینهٔ اجرا')
CL_X = {
    'Week 1 = 100 · Sample quote basket': ('Week 1 = 100 · Invented sample basket', 'هفتهٔ ۱ = ۱۰۰ · سبد نمونهٔ ساختگی'),
    'Changes in parts prices over time.': ('Changes in the sample belonging signal over time.', 'تغییرات نشانهٔ تعلق نمونه در گذر زمان.'),
    'Supplier quotes': ('Practice costs', 'هزینهٔ رویه‌ها'),
    'Quoted prices and lead times for catalog parts.': ('Sample run costs and days to start for catalog practices.', 'هزینهٔ اجرای نمونه و روز تا شروع برای رویه‌های فهرست.'),
    'Matching parts, spares and compatible replacements.': ('Matching practices for each district.', 'رویه‌های همسو برای هر بخش.'),
    'A complete equipment configuration with a materials list.': ('A complete belonging programme with a list of practices.', 'یک برنامهٔ کامل تعلق با فهرست رویه‌ها.'),
    'A response to your specification, schedule and evaluation criteria.': ('A response to your brief, schedule and review criteria.', 'پاسخی به بریف، زمان‌بندی و معیارهای بررسی شما.'),
    'Equipment sourcing and tender response': ('Renewal, council and review planning', 'طرح‌ریزی تمدید، شورا و بازبینی'),
    'Get the right equipment for the job.': ('Customers who stay, who belong, and who bring the next ones.', 'مشتریانی که می‌مانند، تعلق دارند و مشتریان بعدی را می‌آورند.'),
    'Start with a part number, a system specification or a tender. Put the parts, quantities and delivery requirements together in one request.':
        ('Start with a renewal worry, a review problem or a council idea. Put the practices, weekly rhythm and start date together in one request.',
         'با نگرانی تمدید، مشکل بازبینی‌ها یا ایدهٔ شورا شروع کنید. رویه‌ها، ریتم هفتگی و تاریخ شروع را در یک درخواست بگذارید.'),
    'Research matching parts and compare an offer.': ('Research matching practices and compare a plan.', 'رویه‌های همسو را بررسی و طرح‌ها را مقایسه کنید.'),
    'Describe your requirement or choose a tender PDF. Include your delivery date if you have one.':
        ('Describe your brief or choose a PDF. Include your start date if you have one.', 'بریف خود را شرح دهید یا یک PDF انتخاب کنید. اگر تاریخ شروع دارید بنویسید.'),
    'Required switches': ('Renewal practices', 'رویه‌های تمدید'), 'Optical links': ('Review and referral practices', 'رویه‌های بازبینی و معرفی'),
    'Sample sales pipeline': ('Sample belonging pipeline', 'خط لولهٔ نمونهٔ تعلق'),
    'Qualified': ('Asked', 'پرسیده‌شده'), 'Proposals': ('Replied', 'پاسخ‌داده‌شده'), 'Won': ('Published', 'منتشرشده'),
    'Orders won': ('Reviews published (sample)', 'بازبینی‌های منتشرشده (نمونه)'), 'Proposal win rate': ('Reply rate', 'نرخ پاسخ'),
    'Revenue · USD': ('Sample renewals · USD', 'تمدیدهای نمونه · دلار'), 'Revenue · USD thousands': ('Sample renewals · USD thousands', 'تمدیدهای نمونه · هزار دلار'),
    'Six period revenue trend in thousands of dollars': ('Six-period sample renewal trend in thousands of dollars', 'روند شش‌دوره‌ای تمدید نمونه به هزار دلار'),
    'One clarification remains. Confirm the acceptance test window before submission.':
        ('One clarification remains. Confirm that every customer is asked the same way before the review goes out.', 'یک ابهام باقی است. پیش از ارسال بازبینی، تأیید کنید که از همهٔ مشتریان یکسان پرسیده می‌شود.'),
    'SalesMate · Local preview. Only the attachment name is used. Entries are cleared when this page reloads.':
        ('Community, Loyalty & Belonging · Mockup, not built yet. Only the attachment name is used. Invented sample records. Entries are cleared when this page reloads.',
         'جامعه، وفاداری و تعلق · پیش‌نمایش؛ هنوز ساخته نشده. فقط نام پیوست استفاده می‌شود. رکوردها ساختگی‌اند. با بارگذاری مجدد، اطلاعات پاک می‌شود.'),
}
CL = copy.deepcopy(GM)
CL.update({
    'file': 'community-loyalty.html', 'title': 'Community, Loyalty & Belonging · interactive mockup (not built yet)',
    'description': 'Interactive mockup of a Community, Loyalty & Belonging vertical operating system. Invented sample records, scripted replies. Not a finished product and not connected to any system.',
    'short': 'Community & Belonging', 'short_fa': 'جامعه و تعلق',
    'workspace_label': ('Community, Loyalty & Belonging · Mockup', 'جامعه، وفاداری و تعلق · پیش‌نمایش'),
    'workspace_title': ('Customers who stay, who belong, and who bring the next ones.', 'مشتریانی که می‌مانند، تعلق دارند و مشتریان بعدی را می‌آورند.'),
    'workspace_purpose': ('Interactive mockup, not built yet. Invented sample records and scripted replies. A named person sends everything that reaches a customer.',
                          'پیش‌نمایش تعاملی؛ هنوز ساخته نشده. رکوردها ساختگی و پاسخ‌ها از پیش نوشته‌شده‌اند. هر آنچه به مشتری می‌رسد را یک فرد نام‌برده می‌فرستد.'),
    'customer_title': 'Owner desk', 'dock': ('Belonging tools', 'ابزارهای تعلق'),
    'process': ('Belonging review', 'بازبینی تعلق'),
})
CL['helpers'] = [
    ['bid', 'Brief Reader', 'خوانندهٔ بریف', 'Would draft the open questions in an owner\u2019s brief, for a person to answer.', 'پرسش‌های باز بریف یک مالک را پیش‌نویس می‌کند تا انسان پاسخ دهد.'],
    ['market', 'Voice Scout', 'ردیاب صدای مشتری', 'Would gather what customers said from the sample material, not from a live survey.', 'آنچه مشتریان گفته‌اند را از مواد نمونه جمع می‌کند، نه از پیمایش زنده.'],
    ['sourcing', 'Practice Librarian', 'کتابدار رویه‌ها', 'Would keep the sample practices and their notes in one list.', 'رویه‌های نمونه و یادداشت‌هایشان را در یک فهرست نگه می‌دارد.'],
    ['solutions', 'Programme Planner', 'برنامه‌ریز', 'Would lay out an early renewal plan, a council and a review loop from the sample practices, and explain the trade-offs.', 'یک طرح تمدید زودهنگام، یک شورا و یک حلقهٔ بازبینی را از رویه‌های نمونه می‌چیند و بده‌بستان‌ها را توضیح می‌دهد.'],
    ['margin', 'Spend Checker', 'بررسی‌کنندهٔ هزینه', 'Would show how sample run costs add up against the budget.', 'نشان می‌دهد هزینهٔ اجرای نمونه چگونه با بودجه جمع می‌شود.'],
    ['sales', 'Belonging Lead', 'راهبر تعلق', 'Would help the user move from a brief to a reviewable belonging plan.', 'به کاربر کمک می‌کند از بریف به طرح قابل‌بررسی تعلق برسد.'],
    ['delivery', 'Ask Steward', 'مباشر درخواست‌ها', 'Would prepare the same review ask for every customer, for a person to send. It never filters who is asked or what they say.', 'یک درخواست بازبینی یکسان برای همهٔ مشتریان آماده می‌کند تا انسان بفرستد. هرگز نه فیلتر می‌کند چه کسی پرسیده شود و نه آنچه می‌گویند.'],
    ['coach', 'Council Coach', 'مربی شورا', 'Would draft a client-council agenda and the decision a named person must take.', 'دستور جلسهٔ شورای مشتریان و تصمیمی را که یک فرد نام‌برده باید بگیرد پیش‌نویس می‌کند.'],
] + CIRCLE('Renewal Lead', 'راهبر تمدید', 'Would help the team choose which account to talk to first.', 'به تیم کمک می‌کند با کدام مشتری ابتدا گفت‌وگو کند.')
CL['shortNames'] = ['Brief', 'Voices', 'Practices', 'Programme', 'Spend', 'Belonging Lead', 'Council', 'Coach', 'Renewal Lead', 'Facilitator', 'Rep Link', 'Secretary']
CL['shortFa'] = ['بریف', 'صداها', 'رویه‌ها', 'برنامه', 'هزینه', 'راهبر تعلق', 'شورا', 'مربی', 'راهبر تمدید', 'تسهیل‌گر', 'نماینده', 'دبیر']
CL['tools'] = {
    'hpx': ['Signals', 'نشانه‌ها', 'market', 'Belonging signals', 'نشانه‌های تعلق'],
    'families': ['Districts', 'بخش‌ها', 'solutions', 'Catalog', 'کاتالوگ'],
    'parts': ['Practices', 'رویه‌ها', 'sourcing', 'Catalog', 'کاتالوگ'],
    'tenders': ['Briefs', 'بریف‌ها', 'bid', 'Programme preparation', 'آماده‌سازی برنامه'],
    'lom': ['Programme builder', 'سازندهٔ برنامه', 'solutions', 'Programme preparation', 'آماده‌سازی برنامه'],
    'performance': ['Belonging review', 'بازبینی تعلق', 'margin', 'Rhythm', 'ریتم'],
    'requester': ['Owner view', 'نمای مالک', 'sales', 'Engagement catalog', 'فهرست مشارکت‌ها'],
}
CL['cards'] = [
    ['tenders', 'Sample owner brief', 'بریف نمونهٔ مالک', 'A business that wins first customers but loses them at renewal. Invented sample.', 'کسب‌وکاری که مشتریان نخست را می‌گیرد اما هنگام تمدید از دست می‌دهد. نمونهٔ ساختگی.'],
    ['lom', 'Programme comparison', 'مقایسهٔ برنامه‌ها', 'Adjust the practices and compare two belonging programmes side by side.', 'رویه‌ها را تنظیم کنید و دو برنامهٔ تعلق را کنار هم بسنجید.'],
    ['performance', 'Belonging review', 'بازبینی تعلق', 'Read the sample renewal and review indicators together.', 'شاخص‌های نمونهٔ تمدید و بازبینی را کنار هم ببینید.'],
    ['families', 'Districts', 'بخش‌ها', 'Explore Renewal, Expansion, Advocacy and Partnership & community in the sample catalog.', 'تمدید، گسترش، حمایت و مشارکت و جامعه را در فهرست نمونه مرور کنید.'],
    ['parts', 'Practice catalog', 'کاتالوگ رویه‌ها', 'Filter the practice list and inspect a sample run cost.', 'فهرست رویه‌ها را فیلتر و یک هزینهٔ اجرای نمونه را بررسی کنید.'],
    ['hpx', 'Belonging signals', 'نشانه‌های تعلق', 'Explore a sample index. This is invented data, not a measurement.', 'یک شاخص نمونه را ببینید. این داده ساختگی است، نه اندازه‌گیری.'],
]
CL['steps'] = [['tenders', 'Brief', 'بریف'], ['parts', 'Practices', 'رویه‌ها'], ['lom', 'Programme', 'برنامه'], ['lom', 'Review', 'بازبینی']]
CL['fixtures'] = {
    'partSeeds': [
        {'id': 'RN1', 'name': ['Early health-score warning', 'هشدار زودهنگام با امتیاز سلامت'], 'family': 'fit', 'maker': 'Owner (sample)', 'unit': 300, 'days': 7, 'quality': 92, 'scope': 'ours'},
        {'id': 'RN2', 'name': ['Renewal call at the last week', 'تماس تمدید در هفتهٔ آخر'], 'family': 'fit', 'maker': 'Library (sample)', 'unit': 120, 'days': 5, 'quality': 60, 'scope': 'global'},
        {'id': 'EX1', 'name': ['Usage review with accounts that see value', 'بازبینی مصرف با مشتریانی که ارزش را می‌بینند'], 'family': 'launch', 'maker': 'Owner (sample)', 'unit': 350, 'days': 9, 'quality': 88, 'scope': 'ours'},
        {'id': 'EX2', 'name': ['Blanket upgrade email', 'ایمیل ارتقای همگانی'], 'family': 'launch', 'maker': 'Library (sample)', 'unit': 90, 'days': 4, 'quality': 55, 'scope': 'global'},
        {'id': 'AD1', 'name': ['Same-way review ask', 'درخواست بازبینی یکسان از همه'], 'family': 'acquire', 'maker': 'Owner (sample)', 'unit': 250, 'days': 6, 'quality': 91, 'scope': 'ours'},
        {'id': 'AD2', 'name': ['Case study an AI assistant can quote', 'مطالعهٔ موردی که دستیار هوشمند بتواند نقل کند'], 'family': 'acquire', 'maker': 'Library (sample)', 'unit': 600, 'days': 15, 'quality': 82, 'scope': 'global'},
        {'id': 'PT1', 'name': ['Client council with a real say', 'شورای مشتریان با رأی واقعی'], 'family': 'growth', 'maker': 'Owner (sample)', 'unit': 450, 'days': 14, 'quality': 90, 'scope': 'ours'},
    ],
    'families': {'fit': ['14 · Renewal', '۱۴ · تمدید'], 'launch': ['15 · Expansion', '۱۵ · گسترش'], 'acquire': ['16 · Advocacy', '۱۶ · حمایت'], 'growth': ['17 · Partnership & community', '۱۷ · مشارکت و جامعه']},
    'sample': {'id': 'CL-204', 'company': ('Sample owner (mockup)', 'مالک نمونه (پیش‌نمایش)'), 'title': ['Sample belonging plan', 'طرح نمونهٔ تعلق'],
               'text': ['Warn early before renewal, set up a client council with a real say and ask every customer for a review the same way. Start within 18 days. Invented brief for this mockup.',
                        'پیش از تمدید زود هشدار دهید، شورای مشتریان با رأی واقعی برپا کنید و از همهٔ مشتریان یکسان بازبینی بخواهید. شروع ظرف ۱۸ روز. بریف ساختگی برای این پیش‌نمایش.'],
               'service': 'plan', 'file': 'sample-owner-brief.pdf'},
    'options': [
        {'id': 'balanced', 'name': ['Renew, ask and listen', 'تمدید، پرسش و شنیدن'], 'price': 2100, 'lines': [['RN1', 1], ['AD1', 1], ['PT1', 1], ['EX1', 1]]},
        {'id': 'economy', 'name': ['Lean start', 'شروع کم‌هزینه'], 'price': 550, 'lines': [['RN1', 1], ['AD1', 1]]},
    ],
    'requirements': [
        ['Renewal warned early', 'تمدید زودهنگام هشدار داده می‌شود', 'Page 1, §2', 'صفحهٔ ۱، بخش ۲'],
        ['Every customer asked the same way', 'از همهٔ مشتریان یکسان پرسیده می‌شود', 'Page 1, §3', 'صفحهٔ ۱، بخش ۳'],
        ['A client council with a real say', 'شورای مشتریان با رأی واقعی', 'Page 2, §1', 'صفحهٔ ۲، بخش ۱'],
        ['Start within 18 days', 'شروع ظرف ۱۸ روز', 'Page 2, §3', 'صفحهٔ ۲، بخش ۳'],
    ],
    'checkSeeds': [
        ['Scope', 'دامنه', 'One business, one customer base', 'یک کسب‌وکار، یک پایگاه مشتری'],
        ['Quantities', 'تعداد', 'One programme, three practices', 'یک برنامه، سه رویه'],
        ['Customers', 'مشتریان', 'Every customer asked the same way', 'از همهٔ مشتریان یکسان پرسیده می‌شود'],
        ['Reviews', 'بازبینی‌ها', 'Published whole, good and bad', 'کامل منتشر می‌شوند، خوب و بد'],
        ['Approval', 'تأیید', 'A named person sends what reaches a customer', 'یک فرد نام‌برده هر آنچه به مشتری می‌رسد را می‌فرستد'],
        ['Start', 'شروع', '18-day limit', 'حداکثر ۱۸ روز'],
        ['Rhythm', 'ریتم', 'One review each week', 'یک بازبینی در هر هفته'],
        ['Alternatives', 'جایگزین‌ها', 'Equivalent practices accepted', 'رویهٔ هم‌ارز پذیرفته می‌شود'],
        ['Review criteria', 'معیار بررسی', 'Evidence and timing', 'شواهد و زمان'],
        ['Roles', 'نقش‌ها', 'Confirm who does what between people and agents', 'مشخص شود چه کسی میان آدم‌ها و عامل‌ها چه می‌کند'],
    ],
    'services': {'plan': ['Belonging plan', 'طرح تعلق'], 'tests': ['Reviews and referrals', 'بازبینی‌ها و معرفی‌ها'], 'brief': ['Owner brief', 'بریف مالک']},
    'trends': {
        'fit': [100, 100, 101, 103, 102, 105, 106, 107, 109, 108, 111, 112],
        'launch': [100, 99, 101, 100, 103, 104, 106, 105, 108, 109, 110, 112],
        'acquire': [100, 101, 102, 104, 103, 106, 108, 109, 111, 110, 113, 115],
        'growth': [100, 100, 102, 101, 103, 105, 104, 107, 108, 110, 111, 113],
    },
}
CL['metrics'] = (1, 3)
CL['pairs'] = vpairs(CL_E, CL_F, CL_X)
