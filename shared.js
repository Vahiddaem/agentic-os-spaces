/* Public storefront for Agentic OS spaces. Browser-local demo until SIGNUP_ENDPOINT is set. */
(() => {
  'use strict';

  /* ---- Config for Vahid: one place to plug a real capture endpoint ----
     Leave empty to store sign-ups only in this browser (localStorage).
     When ready, set to a form endpoint that accepts a POST (Formspree, Formsubmit ajax, or your own).
     Examples:
       const SIGNUP_ENDPOINT = 'https://formspree.io/f/xxxxxxxx';
       const SIGNUP_ENDPOINT = 'https://formsubmit.co/ajax/you@example.com';
     A page may also set window.SIGNUP_ENDPOINT before this file loads.
  */
  const SIGNUP_ENDPOINT = window.SIGNUP_ENDPOINT || 'https://formsubmit.co/ajax/45x7jjvm@mail.grokbot.com';

  const EVENT_KEY = 'demoDoor.public.events.v1';
  const SIGNUP_KEY = 'demoDoor.public.signups.v1';
  const PREF_KEY = 'demoDoor.public.prefs.v1';

  const filmShots = [
    ['0:00–0:20', 'The Monday pile', 'A sales lead facing follow-ups, tender emails and pipeline notes.', 'Human'],
    ['0:20–0:50', 'The space opens', 'The Agentic OS space: a team of agent faces beside the people, work cards in a deck.', 'Agents + human'],
    ['0:50–1:30', 'A tender arrives', 'An agent reads the tender, drafts the offer; the human reviews and approves.', 'Agent drafts, human gates'],
    ['1:30–2:10', 'Working together', 'Chat in context: the human asks, the agent answers; hand-offs between agents.', 'Agents + human'],
    ['2:10–2:35', 'On your own servers', 'The same space running on-premise. Caption: “On-premise testing is planned for early 2027.”', 'Agents'],
    ['2:35–3:00', 'The honest close', 'Caption: “Other spaces are not built yet. Tell us which one you want.” Show the early-access buttons.', 'Human']
  ];

  const bot = (form, tone) =>
    '<span class="bot-face bot-' + form + ' bot-' + tone + '" aria-hidden="true"><i></i><i></i></span>';

  const pages = {
    hub: {
      id: 'hub', trialId: 'hub',
      title: ['Spaces on your own servers', 'فضاها روی سرورهای خودتان']
    },
    sm: {
      id: 'sm', trialId: 'sm', code: 'DD-01', built: true,
      name: ['SalesMate', 'سیلزمیت'],
      headline: [
        'SalesMate: agents and people running your sales operation together, on your own servers.',
        'سیلزمیت: عامل‌ها و آدم‌ها با هم عملیات فروش را روی سرورهای خودتان پیش می‌برند.'
      ],
      promise: [
        'Agents handle the follow-ups, offers and pipeline notes; your team approves every step.',
        'عامل‌ها پیگیری‌ها، پیشنهادها و یادداشت‌های قیف فروش را انجام می‌دهند؛ تیم شما هر گام را تأیید می‌کند.'
      ],
      promise2: [
        'Working today in our own setup. Available for pilots and early access. The on-premise version is still in testing, so it is not generally available yet. No payment is taken.',
        'امروز در محیط خودمان کار می‌کند. برای پایلوت و دسترسی زودهنگام در دسترس است. نسخهٔ درون‌سازمانی هنوز در حال آزمون است و به‌طور عمومی عرضه نشده. پولی گرفته نمی‌شود.'
      ],
      cta: ['Join the early-access list', 'به فهرست دسترسی زودهنگام بپیوندید'],
      audience: [
        'For sales and revenue-operations leads at small and mid-sized B2B firms that want their sales data to stay on their own servers.',
        'برای مدیران فروش و عملیات درآمد در شرکت‌های متوسط که می‌خواهند دادهٔ فروش روی سرور خودشان بماند.'
      ],
      status: ['Available for pilots and early access', 'برای پایلوت و دسترسی زودهنگام در دسترس است'],
      agents: [
        ['bid', 'round', 'silver', 'Bid Analyst', 'تحلیلگر مناقصه', 'Identifies the requirements and open questions in a tender.', 'الزامات و پرسش‌های باز مناقصه را مشخص می‌کند.'],
        ['market', 'wide', 'blue', 'Market Analyst', 'تحلیلگر بازار', 'Explains how a change in the sample price index affects the items under review.', 'تأثیر تغییر شاخص قیمت نمونه را بر اقلام در حال بررسی توضیح می‌دهد.'],
        ['sourcing', 'round', 'mint', 'Sourcing Scout', 'پژوهشگر تأمین', 'Compares listed parts using their specification and available quote.', 'قطعات فهرست‌شده را با مشخصات و قیمت پیشنهادی مقایسه می‌کند.'],
        ['solutions', 'wide', 'mint', 'Solutions Architect', 'طراح راهکار', 'Combines compatible components and explains the trade-offs.', 'قطعات سازگار را ترکیب می‌کند و تفاوت‌ها را توضیح می‌دهد.'],
        ['margin', 'narrow', 'silver', 'Margin Analyst', 'تحلیلگر حاشیه سود', 'Shows how quantities, cost and selling price affect the offer margin.', 'اثر تعداد، بها و قیمت فروش را بر حاشیه سود نشان می‌دهد.'],
        ['sales', 'round', 'mint', 'SalesMate', 'دستیار فروش', 'Helps the team move from a requirement to a clear, reviewable offer.', 'به تیم کمک می‌کند از یک نیاز به پیشنهادی روشن و قابل بررسی برسد.'],
        ['delivery', 'wide', 'silver', 'Delivery Steward', 'هماهنگ‌کننده تحویل', 'Summarizes delivery assumptions to confirm before fulfilment.', 'فرض‌های تحویل را پیش از انجام سفارش خلاصه می‌کند.'],
        ['coach', 'narrow', 'silver', 'Deal Coach', 'مربی فروش', 'Summarizes the alternatives and highlights the decision that needs a reviewer.', 'گزینه‌ها را خلاصه می‌کند و تصمیمی را که به بازبین نیاز دارد نشان می‌دهد.']
      ],
      samples: [
        ['tender', 'Sample tender', 'مناقصهٔ نمونه', 'Studio network refresh', 'نوسازی شبکه استودیو', 'Four switches and eight optical links, due within 18 days. Invented sample, not a customer record.', 'چهار سوئیچ و هشت پیوند نوری، مهلت ۱۸ روز. دادهٔ ساختگی است، نه پروندهٔ مشتری.'],
        ['offer', 'Sample offer', 'پیشنهاد نمونه', 'Studio standard configuration', 'پیکربندی استاندارد استودیو', 'A draft offer the team can review side by side with a value alternative.', 'پیشنهاد پیش‌نویسی که تیم می‌تواند کنار گزینهٔ اقتصادی بررسی کند.'],
        ['note', 'Sample note', 'یادداشت نمونه', 'Delivery assumptions', 'فرض‌های تحویل', 'Buyer installs the hardware. Lead time to be confirmed before the offer goes out.', 'خریدار سخت‌افزار را نصب می‌کند. زمان تحویل پیش از ارسال پیشنهاد باید تأیید شود.']
      ],
      plans: [
        ['one-space', 'One sales space', 'یک فضای فروش', 300, 'A configured sales space for your team, on your servers once the on-premise version is ready. Today this is early access and pilots.', 'یک فضای فروش پیکربندی‌شده برای تیمتان؛ پس از آماده شدن نسخهٔ درون‌سازمانی روی سرورهای شما. امروز دسترسی زودهنگام و پایلوت است.'],
        ['pilot', 'Paid pilot', 'پایلوت پولی', null, 'A scoped pilot with written success criteria, agreed with you. No charge is taken on this page.', 'پایلوت محدود با معیار موفقیت مکتوب، با توافق شما. در این صفحه پولی گرفته نمی‌شود.']
      ]
    },
    mb: {
      id: 'mb', trialId: 'mb', code: 'DD-02', built: false,
      name: ['Marketing & Branding space', 'فضای بازاریابی و برند'],
      headline: [
        'A marketing and branding team of agents that works beside yours, on your own servers.',
        'تیم بازاریابی و برندی از عامل‌ها که کنار تیم شما، روی سرورهای خودتان کار می‌کند.'
      ],
      promise: [
        'Briefs, campaign drafts and brand-consistency checks from agents that follow your style guide, with your people approving what goes out.',
        'بریف‌ها، پیش‌نویس کمپین و بررسی هماهنگی با برند، از عامل‌هایی که راهنمای سبک شما را دنبال می‌کنند؛ تیم شما آنچه منتشر می‌شود را تأیید می‌کند.'
      ],
      promise2: [
        'Not built yet. Early access means we will invite you first if we build it. Asking for early access costs nothing.',
        'هنوز ساخته نشده است. دسترسی زودهنگام یعنی اگر بسازیم، نخست شما را دعوت می‌کنیم. درخواست دسترسی هزینه‌ای ندارد.'
      ],
      cta: ['Ask for early access', 'درخواست دسترسی زودهنگام'],
      audience: [
        'For heads of marketing, brand teams and small agencies who want drafts and brand checks without sending client material to outside services.',
        'برای مدیران بازاریابی، تیم‌های برند و آژانس‌های کوچک که می‌خواهند پیش‌نویس و بررسی برند بدون ارسال مواد مشتری به خدمات بیرونی انجام شود.'
      ],
      status: ['Not built yet · promise page', 'هنوز ساخته نشده · صفحهٔ وعده'],
      agents: [
        ['brief', 'round', 'mint', 'Brief Writer', 'نویسندهٔ بریف', 'Turns a briefing note into a first draft for a person to edit.', 'یادداشت بریف را به پیش‌نویس اول برای ویرایش انسان تبدیل می‌کند.'],
        ['brand', 'wide', 'blue', 'Brand Guardian', 'نگهبان برند', 'Checks drafts against your style guide before anything is approved.', 'پیش‌نویس‌ها را پیش از تأیید با راهنمای سبک شما می‌سنجد.'],
        ['campaign', 'wide', 'mint', 'Campaign Planner', 'برنامه‌ریز کمپین', 'Lays out campaign steps from the brief you provide.', 'مراحل کمپین را از بریف شما می‌چیند.'],
        ['research', 'round', 'silver', 'Research Scout', 'پژوهشگر', 'Gathers references from material you already hold, not from a live market survey.', 'منابع را از موادی که خودتان دارید جمع می‌کند، نه از پیمایش زندهٔ بازار.'],
        ['assets', 'narrow', 'blue', 'Asset Librarian', 'کتابدار دارایی‌ها', 'Keeps approved assets in one place on your servers.', 'دارایی‌های تأییدشده را در یک جا روی سرورهای شما نگه می‌دارد.'],
        ['launch', 'narrow', 'silver', 'Launch Steward', 'هماهنگ‌کننده انتشار', 'Prepares the checklist before anything is published.', 'فهرست بررسی را پیش از انتشار آماده می‌کند.'],
        ['lead', 'round', 'mint', 'Studio Lead', 'راهبر فضا', 'Coordinates the agent team; people approve what goes out.', 'تیم عامل‌ها را هماهنگ می‌کند؛ انسان‌ها انتشار را تأیید می‌کنند.']
      ],
      samples: [
        ['brief', 'Sample brief', 'بریف نمونه', 'Spring campaign outline', 'طرح کمپین بهاری', 'A first-pass outline from an invented brief. Not a client document.', 'طرح اولیه از یک بریف ساختگی. سند مشتری نیست.'],
        ['check', 'Sample check', 'بررسی نمونه', 'Brand-consistency notes', 'یادداشت هماهنگی برند', 'The Brand Guardian flags wording that would need a person to approve.', 'نگهبان برند واژگانی را که به تأیید انسان نیاز دارد مشخص می‌کند.'],
        ['list', 'Sample checklist', 'فهرست نمونه', 'Before anything goes out', 'پیش از انتشار', 'Assets approved, channel list confirmed, a person signs off.', 'دارایی‌ها تأیید شده، فهرست کانال تأیید شده، یک انسان امضا می‌کند.']
      ],
      plans: [
        ['one-space', 'One marketing space', 'یک فضای بازاریابی', 250, 'A configured marketing and branding space, if we build it. Draft price only.', 'یک فضای بازاریابی و برند پیکربندی‌شده، اگر بسازیم. فقط قیمت پیش‌نویس.'],
        ['talk', 'Tell us what you need', 'نیازتان را بگویید', null, 'Describe the work this space should do. We count genuine interest; nothing is charged.', 'کاری را که این فضا باید انجام دهد توصیف کنید. علاقهٔ واقعی شمرده می‌شود؛ پولی گرفته نمی‌شود.']
      ]
    },
    as: {
      id: 'as', trialId: 'as', code: 'DD-03', built: false,
      name: ['Artist Studio space', 'فضای استودیوی هنری'],
      headline: [
        'A studio assistant for artists and creative studios: admin, portfolio and commissions, handled by agents you set up.',
        'دستیار استودیو برای هنرمندان و استودیوهای خلاق: امور اداری، پورتفولیو و سفارش‌ها، با عامل‌هایی که شما راه می‌اندازید.'
      ],
      promise: [
        'Quotes, commission follow-ups, portfolio updates and archive tidying, with you approving anything sent in your name.',
        'پیش‌فاکتور، پیگیری سفارش، به‌روزرسانی پورتفولیو و نظم آرشیو؛ هر آنچه به نام شما فرستاده می‌شود با تأیید شماست.'
      ],
      promise2: [
        'Not built yet. Early-access sign-ups decide whether we build it. No payment is taken.',
        'هنوز ساخته نشده است. ثبت‌نام‌های دسترسی زودهنگام تصمیم می‌گیرند آن را بسازیم یا نه. پولی گرفته نمی‌شود.'
      ],
      cta: ['Ask for early access', 'درخواست دسترسی زودهنگام'],
      audience: [
        'For independent artists, illustrators and small creative studios who lose time to admin, quotes and commissions.',
        'برای هنرمندان مستقل، تصویرگران و استودیوهای کوچک که وقتشان در امور اداری، پیش‌فاکتور و سفارش‌ها تلف می‌شود.'
      ],
      status: ['Not built yet · promise page', 'هنوز ساخته نشده · صفحهٔ وعده'],
      agents: [
        ['quote', 'round', 'mint', 'Quote Writer', 'نویسندهٔ پیش‌فاکتور', 'Drafts a quote from the rates you set.', 'از نرخ‌هایی که می‌گذارید پیش‌فاکتور می‌نویسد.'],
        ['commission', 'wide', 'blue', 'Commission Tracker', 'پیگیر سفارش', 'Follows open commissions and due dates you record.', 'سفارش‌های باز و موعدهایی را که ثبت می‌کنید دنبال می‌کند.'],
        ['portfolio', 'wide', 'mint', 'Portfolio Keeper', 'نگهبان پورتفولیو', 'Prepares portfolio updates for you to approve.', 'به‌روزرسانی پورتفولیو را برای تأیید شما آماده می‌کند.'],
        ['archive', 'narrow', 'silver', 'Archive Steward', 'نگهبان آرشیو', 'Tidies the archive and finds earlier work you already stored.', 'آرشیو را مرتب می‌کند و کارهای قبلی ذخیره‌شده را پیدا می‌کند.'],
        ['liaison', 'round', 'silver', 'Client Liaison', 'رابط مشتری', 'Drafts client messages; you approve anything sent in your name.', 'پیام مشتری را پیش‌نویس می‌کند؛ هر ارسال به نام شما با تأیید شماست.'],
        ['lead', 'round', 'mint', 'Studio Lead', 'راهبر استودیو', 'Coordinates the agent team around the work on your desk.', 'تیم عامل‌ها را حول کار روی میز شما هماهنگ می‌کند.']
      ],
      samples: [
        ['quote', 'Sample quote', 'پیش‌فاکتور نمونه', 'Portrait commission', 'سفارش پرتره', 'A draft quote from invented rates. Not a real client.', 'پیش‌فاکتور از نرخ‌های ساختگی. مشتری واقعی نیست.'],
        ['follow', 'Sample follow-up', 'پیگیری نمونه', 'Due next week', 'موعد هفتهٔ آینده', 'A reminder the Commission Tracker would draft for you to send or edit.', 'یادآوری که پیگیر سفارش برای ارسال یا ویرایش شما پیش‌نویس می‌کند.'],
        ['port', 'Sample update', 'به‌روزرسانی نمونه', 'Portfolio addition', 'افزودن به پورتفولیو', 'A suggested caption and placement, waiting for your approval.', 'پیشنهاد عنوان و جایگاه، در انتظار تأیید شما.']
      ],
      plans: [
        ['one-space', 'One studio space', 'یک فضای استودیو', 120, 'A configured studio space, if we build it. Draft price only.', 'یک فضای استودیو پیکربندی‌شده، اگر بسازیم. فقط قیمت پیش‌نویس.'],
        ['talk', 'Tell us what you need', 'نیازتان را بگویید', null, 'Describe the studio work this should take on. Nothing is charged.', 'کار استودیو را که باید بر عهده بگیرد توصیف کنید. پولی گرفته نمی‌شود.']
      ]
    },
    cs: {
      id: 'cs', trialId: 'cs', code: 'DD-04', built: false,
      name: ['Customer Support desk space', 'فضای میز پشتیبانی مشتری'],
      headline: [
        'Support agents that answer alongside your team, using data that never leaves your servers.',
        'عامل‌های پشتیبانی که کنار تیمتان پاسخ می‌دهند، با داده‌ای که سرورهای شما را ترک نمی‌کند.'
      ],
      promise: [
        'Triage, draft replies and hand-offs to a person for anything unclear, working inside your own helpdesk data.',
        'غربال، پیش‌نویس پاسخ و تحویل به انسان برای موارد مبهم، روی دادهٔ میز پشتیبانی خودتان.'
      ],
      promise2: [
        'Not built yet. Early-access sign-ups decide whether we build it. No payment is taken.',
        'هنوز ساخته نشده است. ثبت‌نام‌های دسترسی زودهنگام تصمیم می‌گیرند آن را بسازیم یا نه. پولی گرفته نمی‌شود.'
      ],
      cta: ['Ask for early access', 'درخواست دسترسی زودهنگام'],
      audience: [
        'For support leads at small and mid-sized firms whose customer data is sensitive.',
        'برای مدیران پشتیبانی در شرکت‌های کوچک و متوسط که دادهٔ مشتری‌شان حساس است.'
      ],
      status: ['Not built yet · promise page', 'هنوز ساخته نشده · صفحهٔ وعده'],
      agents: [
        ['triage', 'round', 'mint', 'Triage Agent', 'عامل غربال', 'Sorts incoming requests by urgency and type.', 'درخواست‌های ورودی را بر اساس فوریت و نوع مرتب می‌کند.'],
        ['reply', 'wide', 'mint', 'Draft Replier', 'نویسندهٔ پاسخ', 'Drafts a reply from your own helpdesk data for a person to send.', 'از دادهٔ میز پشتیبانی شما پاسخی پیش‌نویس می‌کند تا انسان بفرستد.'],
        ['knowledge', 'wide', 'blue', 'Knowledge Finder', 'جویندهٔ دانش', 'Finds a matching article or an earlier ticket you already have.', 'مقاله یا تیکت قبلی موجود را پیدا می‌کند.'],
        ['escalation', 'narrow', 'silver', 'Escalation Steward', 'هماهنگ‌کننده ارجاع', 'Hands unclear cases to a person, with the context attached.', 'موارد مبهم را با زمینه به یک انسان می‌سپارد.'],
        ['watch', 'round', 'blue', 'Sentiment Watch', 'دیدهبان لحن', 'Flags conversations that look as if they need a human quickly.', 'گفت‌وگوهایی را که به انسان سریع نیاز دارند مشخص می‌کند.'],
        ['lead', 'round', 'mint', 'Desk Lead', 'راهبر میز', 'Coordinates the desk; people approve anything that goes out.', 'میز را هماهنگ می‌کند؛ انسان‌ها هر ارسال را تأیید می‌کنند.']
      ],
      samples: [
        ['ticket', 'Sample ticket', 'تیکت نمونه', 'A delivery question', 'پرسش دربارهٔ تحویل', 'An invented ticket used to show triage and a draft reply. Not a customer record.', 'تیکت ساختگی برای نشان دادن غربال و پیش‌نویس پاسخ. پروندهٔ مشتری نیست.'],
        ['draft', 'Sample draft', 'پیش‌نویس نمونه', 'Reply waiting for approval', 'پاسخ در انتظار تأیید', 'The Draft Replier prepares wording; a person decides whether to send it.', 'نویسندهٔ پاسخ متن را آماده می‌کند؛ انسان تصمیم می‌گیرد بفرستد یا نه.'],
        ['hand', 'Sample hand-off', 'ارجاع نمونه', 'Needs a person', 'نیاز به انسان', 'The Escalation Steward would pass this on with the thread attached.', 'هماهنگ‌کننده ارجاع این مورد را با رشتهٔ گفت‌وگو می‌سپارد.']
      ],
      plans: [
        ['one-space', 'One support desk space', 'یک فضای میز پشتیبانی', 350, 'A configured support desk space, if we build it. Draft price only.', 'یک فضای میز پشتیبانی پیکربندی‌شده، اگر بسازیم. فقط قیمت پیش‌نویس.'],
        ['talk', 'Tell us what you need', 'نیازتان را بگویید', null, 'Describe the desk this should sit beside. Nothing is charged.', 'میزی را که باید کنار آن بنشیند توصیف کنید. پولی گرفته نمی‌شود.']
      ]
    }
  };

  const ui = {
    brand: ['Agentic OS', 'سیستم‌عامل عاملی'],
    brandSub: ['Spaces for people and agents', 'فضاهایی برای آدم‌ها و عامل‌ها'],
    spaces: ['Spaces', 'فضاها'],
    early: ['Early access', 'دسترسی زودهنگام'],
    appearance: ['Appearance', 'ظاهر'],
    emerald: ['Emerald', 'زمردی'],
    paper: ['Paper', 'کاغذی'],
    language: ['Language', 'زبان'],
    filmTitle: ['SalesMate demo film', 'فیلم نمایشی سیلزمیت'],
    filmSub: ['About three minutes · storyboard draft', 'حدود سه دقیقه · استوری‌برد پیش‌نویس'],
    filmCaption: ['The film has not been recorded yet. It will show agents and a human team running a sales operation, using invented sample data. It is the shared proof on every space page.', 'فیلم هنوز ضبط نشده است. عامل‌ها و یک تیم انسانی را در حال اجرای عملیات فروش نشان خواهد داد، با دادهٔ ساختگی. این شاهد مشترک در صفحهٔ هر فضاست.'],
    filmRules: ['Sample data · preview build. On-premise is shown as in testing. No customer names or prices in the film.', 'دادهٔ نمونه · ساخت پیش‌نمایش. نسخهٔ درون‌سازمانی «در حال آزمون» نشان داده می‌شود. در فیلم نام مشتری یا قیمت نیست.'],
    openStory: ['Show the shot list', 'نمایش فهرست نماها'],
    hideStory: ['Hide the shot list', 'پنهان کردن فهرست نماها'],
    teamHeading: ['What your team of agents and people would do', 'تیم عامل‌ها و آدم‌های شما چه می‌کرد'],
    teamLeadBuilt: ['These are the roles in the SalesMate space. A person approves every step that goes out.', 'این‌ها نقش‌های فضای سیلزمیت‌اند. هر گامی که بیرون می‌رود را یک انسان تأیید می‌کند.'],
    teamLeadPromise: ['This is the team the space would have if we build it. Faces and roles are a proposal, not a live product.', 'اگر فضا را بسازیم، این تیم آن خواهد بود. چهره‌ها و نقش‌ها پیشنهادند، نه محصول زنده.'],
    tryHeading: ['Try the space', 'فضا را امتحان کنید'],
    tryLeadBuilt: ['An interactive preview of the SalesMate space. Sample records are invented. It is not connected to a live system.', 'پیش‌نمایش تعاملی فضای سیلزمیت. رکوردها ساختگی‌اند. به سامانهٔ زنده وصل نیست.'],
    tryLeadPromise: ['An interactive mockup of the proposed space. Mockup, not built yet. Sample records are invented.', 'پیش‌نمایش تعاملی فضای پیشنهادی. پیش‌نمایش است، هنوز ساخته نشده. رکوردها ساختگی‌اند.'],
    openFull: ['Open full screen', 'بازکردن تمام‌صفحه'],
    mockupBadge: ['Mockup, not built yet', 'پیش‌نمایش؛ هنوز ساخته نشده'],
    tryCaption: ['Invented sample records. Nothing here is a live customer record or a finished product.', 'رکوردها ساختگی‌اند. هیچ‌چیز اینجا رکورد زندهٔ مشتری یا محصول تمام‌شده نیست.'],
    previewHeading: ['A look inside the space', 'نگاهی به داخل فضا'],
    previewLeadBuilt: ['A compact preview in the SalesMate design language, using invented sample data. It is not connected to a live system.', 'پیش‌نمایش فشرده به زبان طراحی سیلزمیت، با دادهٔ ساختگی. به سامانهٔ زنده وصل نیست.'],
    previewLeadPromise: ['A compact preview of the proposed space, in the same design language. Sample only — the space is not built yet.', 'پیش‌نمایش فشرده از فضای پیشنهادی، در همان زبان طراحی. فقط نمونه — فضا هنوز ساخته نشده است.'],
    sample: ['Sample data', 'دادهٔ نمونه'],
    howHeading: ['How a space works', 'یک فضا چگونه کار می‌کند'],
    how: [
      ['A space is configured', 'یک فضا پیکربندی می‌شود', 'People and agents share a desk set up for one kind of work — sales, marketing, a studio, or a support desk.', 'آدم‌ها و عامل‌ها میزی دارند که برای یک کار چیده شده: فروش، بازاریابی، استودیو یا میز پشتیبانی.'],
      ['Agents draft, people approve', 'عامل‌ها می‌نویسند، آدم‌ها تأیید می‌کنند', 'Agents prepare the next step. Anything sent in your name waits for a person.', 'عامل‌ها گام بعد را آماده می‌کنند. هر ارسال به نام شما منتظر یک انسان می‌ماند.'],
      ['On your servers', 'روی سرورهای شما', 'The design is for data to stay on your own servers. An on-premise data-centre test is planned for early 2027 (date to be confirmed).', 'طراحی این است که داده روی سرورهای خودتان بماند. آزمون مرکز دادهٔ درون‌سازمانی برای اوایل ۲۰۲۷ برنامه‌ریزی شده (تاریخ در انتظار تأیید).']
    ],
    plansHeading: ['Plans and prices', 'طرح‌ها و قیمت‌ها'],
    plansLead: ['Pick the plan you would want. Each click is counted as interest. Nothing is charged, and no deposit is taken.', 'طرحی را که می‌خواهید انتخاب کنید. هر کلیک به‌عنوان علاقه شمرده می‌شود. پولی گرفته نمی‌شود و بیعانه‌ای نیست.'],
    draftPrice: ['Draft price, to be confirmed', 'قیمت پیش‌نویس، در انتظار تأیید'],
    perMonth: ['/ month', ' / ماه'],
    talkPrice: ['No price on this page', 'در این صفحه قیمتی نیست'],
    picked: ['You picked “{name}”. Nothing was charged. Tell us what you would use it for below.', '«{name}» را انتخاب کردید. پولی گرفته نشد. پایین بگویید برای چه استفاده می‌کردید.'],
    formHeading: ['Get early access', 'دسترسی زودهنگام بگیرید'],
    formLeadBuilt: ['Join the list for pilots and early access. We will write with honest news. No payment is taken on this page.', 'به فهرست پایلوت و دسترسی زودهنگام بپیوندید. با خبر صادقانه می‌نویسیم. در این صفحه پولی گرفته نمی‌شود.'],
    formLeadPromise: ['Not built yet. Early access means we will invite you first if we build it. Tell us what you would use it for — that need is part of what we count.', 'هنوز ساخته نشده. دسترسی زودهنگام یعنی اگر بسازیم نخست شما را دعوت می‌کنیم. بگویید برای چه استفاده می‌کردید — همان نیاز بخشی از شمارش ماست.'],
    name: ['Name', 'نام'],
    email: ['Email', 'ایمیل'],
    company: ['Company or studio (optional)', 'شرکت یا استودیو (اختیاری)'],
    role: ['Your role (optional)', 'نقش شما (اختیاری)'],
    need: ['What would you use it for?', 'برای چه استفاده می‌کردید؟'],
    needHint: ['A few lines about the work this space should do. This is how we learn the need behind a sign-up.', 'چند خط دربارهٔ کاری که این فضا باید انجام دهد. نیاز پشت ثبت‌نام را این‌گونه می‌فهمیم.'],
    submit: ['Request early access', 'درخواست دسترسی زودهنگام'],
    sending: ['Sending…', 'در حال ارسال…'],
    thanksTitle: ['Thank you. You are on the list.', 'سپاس. در فهرست هستید.'],
    thanksBody: ['We stored your request in this browser. When a capture endpoint is connected, requests also go to the Demo Door so we can write back with honest news. No payment was taken.', 'درخواست شما در این مرورگر ذخیره شد. وقتی نقطهٔ ثبت وصل شود، درخواست‌ها به درگاه نمایشی هم می‌رسند تا با خبر صادقانه پاسخ دهیم. پولی گرفته نشد.'],
    thanksEndpoint: ['Thank you. You are on the list. We will write with honest news. No payment was taken.', 'سپاس. در فهرست هستید. با خبر صادقانه می‌نویسیم. پولی گرفته نشد.'],
    errName: ['Please add your name.', 'نام خود را بنویسید.'],
    errEmail: ['Please add a valid email.', 'یک ایمیل معتبر بنویسید.'],
    errNeed: ['Please tell us what you would use it for.', 'بگویید برای چه استفاده می‌کردید.'],
    errNet: ['The capture service could not be reached. Your request was saved in this browser so it is not lost.', 'خدمت ثبت در دسترس نبود. درخواست در این مرورگر ذخیره شد تا از دست نرود.'],
    footerPolicy: ['No money is taken for anything that cannot be refunded within a day. This page takes no payment and no deposit.', 'برای چیزی که ظرف یک روز قابل بازپرداخت نباشد پولی گرفته نمی‌شود. این صفحه پرداخت و بیعانه‌ای نمی‌گیرد.'],
    footerNote: ['These are promise pages for configured spaces on the Agentic OS. SalesMate is one space on the shelf, available for pilots and early access. The other spaces will be built only if enough people ask.', 'این‌ها صفحه‌های وعده برای فضاهای پیکربندی‌شده روی سیستم‌عامل عاملی‌اند. سیلزمیت یکی از فضاهای قفسه است و برای پایلوت و دسترسی زودهنگام در دسترس است. فضاهای دیگر فقط اگر شمار کافی از آدم‌ها بخواهند ساخته می‌شوند.'],
    approve: ['Mark as reviewed (preview)', 'به‌عنوان بررسی‌شده علامت بزن (پیش‌نمایش)'],
    approved: ['Marked as reviewed in this preview only. Nothing was sent.', 'فقط در این پیش‌نمایش بررسی‌شده شد. چیزی ارسال نشد.'],
    hubKicker: ['Agentic OS', 'سیستم‌عامل عاملی'],
    hubTitle: ['People and agents, working together in configured spaces, on your own servers.', 'آدم‌ها و عامل‌ها، کنار هم در فضاهای پیکربندی‌شده، روی سرورهای خودتان.'],
    hubLead: ['Each space is a desk for one kind of work. Agents draft the next step; your people approve what goes out. SalesMate is on the shelf today for pilots and early access. The other spaces are promises — we will build a space only if enough people ask for it.', 'هر فضا میزی برای یک نوع کار است. عامل‌ها گام بعد را می‌نویسند؛ آدم‌های شما آنچه بیرون می‌رود را تأیید می‌کنند. سیلزمیت امروز برای پایلوت و دسترسی زودهنگام در قفسه است. فضاهای دیگر وعده‌اند — فقط اگر شمار کافی بخواهند ساخته می‌شوند.'],
    shelfHeading: ['Spaces on the shelf', 'فضاهای قفسه'],
    shelfLead: ['Open a space to see its team, a preview of the desk, and to ask for early access. No payment is taken.', 'یک فضا را باز کنید تا تیم، پیش‌نمایش میز و درخواست دسترسی زودهنگام را ببینید. پولی گرفته نمی‌شود.'],
    openSpace: ['Open this space', 'باز کردن این فضا']
  };

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];
  const pageId = document.documentElement.dataset.page || 'hub';
  const page = pages[pageId] || pages.hub;
  let lang = 'en';
  try {
    const prefs = JSON.parse(localStorage.getItem(PREF_KEY) || '{}');
    if (prefs.lang === 'fa' || prefs.lang === 'en') lang = prefs.lang;
    if (prefs.theme === 'paper' || prefs.theme === 'emerald') document.documentElement.dataset.theme = prefs.theme;
  } catch { /* storage may be blocked */ }
  const qTheme = new URLSearchParams(location.search).get('theme');
  if (qTheme === 'paper' || qTheme === 'emerald') document.documentElement.dataset.theme = qTheme;

  const t = (pair) => (Array.isArray(pair) ? pair[lang === 'fa' ? 1 : 0] : String(pair || ''));
  const savePrefs = () => {
    try { localStorage.setItem(PREF_KEY, JSON.stringify({ lang, theme: document.documentElement.dataset.theme || 'emerald' })); } catch { /* ignore */ }
  };
  const applyLang = () => {
    document.documentElement.lang = lang === 'fa' ? 'fa' : 'en';
    document.documentElement.dir = lang === 'fa' ? 'rtl' : 'ltr';
    $$('[data-i18n]').forEach((el) => {
      const key = el.dataset.i18n;
      const val = ui[key] || (page[key]);
      if (!val) return;
      if (el.dataset.i18nAttr) el.setAttribute(el.dataset.i18nAttr, t(val));
      else el.textContent = t(val);
    });
  };

  /* UTM / source capture for later genuine-count filtering */
  function readSource() {
    const p = new URLSearchParams(location.search);
    let saved = {};
    try { saved = JSON.parse(sessionStorage.getItem('demoDoor.public.source') || '{}'); } catch { saved = {}; }
    const src = {
      utm_source: p.get('utm_source') || saved.utm_source || '',
      utm_medium: p.get('utm_medium') || saved.utm_medium || '',
      utm_campaign: p.get('utm_campaign') || saved.utm_campaign || '',
      utm_content: p.get('utm_content') || saved.utm_content || '',
      utm_term: p.get('utm_term') || saved.utm_term || '',
      referrer: document.referrer || saved.referrer || '',
      landing: saved.landing || location.pathname
    };
    try { sessionStorage.setItem('demoDoor.public.source', JSON.stringify(src)); } catch { /* ignore */ }
    return src;
  }
  const source = readSource();

  function loadList(key) {
    try { return JSON.parse(localStorage.getItem(key) || '[]'); } catch { return []; }
  }
  function saveList(key, list) {
    try { localStorage.setItem(key, JSON.stringify(list.slice(-400))); } catch { /* ignore */ }
  }
  function logEvent(type, extra) {
    const ev = {
      type, trialId: page.trialId, at: new Date().toISOString(),
      path: location.pathname, ...source, ...extra
    };
    const list = loadList(EVENT_KEY);
    list.push(ev);
    saveList(EVENT_KEY, list);
    return ev;
  }

  function toast(text) {
    const n = $('#toast'); if (!n) return;
    n.textContent = text; n.hidden = false;
    clearTimeout(toast.t); toast.t = setTimeout(() => { n.hidden = true; }, 3200);
  }


  function renderAgents() {
    const grid = $('#agent-grid');
    if (!grid || !page.agents) return;
    grid.innerHTML = page.agents.map((a) =>
      '<div class="agent">' + bot(a[1], a[2]) + '<div><strong>' + t([a[3], a[4]]) + '</strong><small>' + t([a[5], a[6]]) + '</small></div></div>'
    ).join('');
  }

  /* Preview */
  function renderPreview() {
    const stage = $('#space-preview');
    if (!stage || !page.agents) return;
    const team = $('.preview-team', stage);
    const deck = $('.preview-deck', stage);
    const detail = $('.preview-detail', stage);
    if (!team || !deck || !detail) return;
    let agentIx = 0, cardIx = 0;
    const paint = () => {
      const ag = page.agents[agentIx];
      const card = page.samples[cardIx];
      team.innerHTML = page.agents.map((a, i) =>
        '<button type="button" data-ag="' + i + '" aria-pressed="' + (i === agentIx) + '">' + bot(a[1], a[2]) + '<span>' + t([a[3], a[4]]) + '</span></button>'
      ).join('');
      deck.innerHTML = page.samples.map((s, i) =>
        '<button type="button" class="preview-card" data-card="' + i + '" aria-pressed="' + (i === cardIx) + '"><span class="kicker">' + t([s[1], s[2]]) + '</span><h3>' + t([s[3], s[4]]) + '</h3><p>' + t([s[5], s[6]]) + '</p></button>'
      ).join('');
      detail.innerHTML =
        '<span class="eyebrow">' + t(ui.sample) + '</span>' +
        '<h3>' + t([card[3], card[4]]) + '</h3>' +
        '<p>' + t([card[5], card[6]]) + '</p>' +
        '<p class="muted">' + bot(ag[1], ag[2]) + ' ' + t([ag[3], ag[4]]) + ' — ' + t([ag[5], ag[6]]) + '</p>' +
        '<button type="button" class="btn preview-approve" data-approve="1">' + t(ui.approve) + '</button>';
    };
    stage.addEventListener('click', (e) => {
      const a = e.target.closest('[data-ag]');
      const c = e.target.closest('[data-card]');
      const ap = e.target.closest('[data-approve]');
      if (a) { agentIx = +a.dataset.ag; paint(); }
      if (c) { cardIx = +c.dataset.card; paint(); }
      if (ap) { ap.textContent = t(ui.approved); ap.disabled = true; }
    });
    paint();
  }

  /* Plans */
  let pickedPlan = null;
  function bindPlans() {
    $$('.plan').forEach((btn) => {
      btn.addEventListener('click', () => {
        $$('.plan').forEach((p) => p.setAttribute('aria-pressed', 'false'));
        btn.setAttribute('aria-pressed', 'true');
        pickedPlan = btn.dataset.plan;
        const name = btn.querySelector('h3')?.textContent || pickedPlan;
        const note = $('#plan-picked');
        if (note) { note.hidden = false; note.textContent = t(ui.picked).replace('{name}', name); }
        logEvent('plan_click', { plan: pickedPlan, planLabel: name });
        const form = $('#early-access');
        if (form) form.scrollIntoView({ behavior: 'smooth', block: 'start' });
      });
    });
  }

  /* Film */
  function bindFilm() {
    const poster = $('.film-poster');
    const shots = $('#shot-list');
    if (!poster || !shots) return;
    poster.addEventListener('click', () => {
      const open = shots.hidden;
      shots.hidden = !open;
      poster.setAttribute('aria-expanded', String(open));
      const lab = poster.querySelector('[data-story-toggle]');
      if (lab) lab.textContent = t(open ? ui.hideStory : ui.openStory);
    });
  }

  /* Form */
  function validEmail(v) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v); }
  function bindForm() {
    const form = $('#signup-form');
    if (!form) return;
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const err = $('#form-err');
      const fd = new FormData(form);
      if ((fd.get('website') || '').toString().trim()) { form.reset(); return; } /* honeypot */
      const record = {
        trialId: (fd.get('space') || page.trialId).toString(), code: page.code || '',
        name: (fd.get('name') || '').toString().trim(),
        email: (fd.get('email') || '').toString().trim(),
        company: (fd.get('company') || '').toString().trim(),
        role: (fd.get('role') || '').toString().trim(),
        need: (fd.get('need') || '').toString().trim(),
        plan: pickedPlan || '',
        at: new Date().toISOString(),
        ...source
      };
      if (err) err.textContent = '';
      if (!record.name) { if (err) err.textContent = t(ui.errName); form.elements.name?.focus(); return; }
      if (!validEmail(record.email)) { if (err) err.textContent = t(ui.errEmail); form.elements.email?.focus(); return; }
      if (!record.need) { if (err) err.textContent = t(ui.errNeed); form.elements.need?.focus(); return; }

      const submit = form.querySelector('[type=submit]');
      if (submit) { submit.disabled = true; submit.textContent = t(ui.sending); }

      const local = loadList(SIGNUP_KEY);
      local.push(record);
      saveList(SIGNUP_KEY, local);
      logEvent('sign_up', { plan: record.plan, hasNeed: true });

      let reached = false;
      if (SIGNUP_ENDPOINT) {
        try {
          const body = new FormData();
          Object.entries({
            name: record.name, email: record.email, company: record.company, role: record.role,
            need: record.need, plan: record.plan, trialId: record.trialId, code: record.code, space: record.trialId,
            page: location.href, utm_source: record.utm_source, utm_medium: record.utm_medium,
            utm_campaign: record.utm_campaign, utm_content: record.utm_content, utm_term: record.utm_term,
            referrer: record.referrer, _subject: 'Early access · ' + (page.code || page.trialId) + ' · ' + record.name
          }).forEach(([k, v]) => body.append(k, v || ''));
          const res = await fetch(SIGNUP_ENDPOINT, { method: 'POST', body, headers: { Accept: 'application/json' } });
          reached = res.ok;
          if (!res.ok) throw new Error('endpoint ' + res.status);
        } catch (errSend) {
          if (err) err.textContent = t(ui.errNet);
        }
      }

      form.hidden = true;
      const thanks = $('#thanks');
      if (thanks) {
        thanks.hidden = false;
        const title = thanks.querySelector('h3');
        const body = thanks.querySelector('p');
        if (title) title.textContent = t(ui.thanksTitle);
        if (body) body.textContent = t(reached || SIGNUP_ENDPOINT ? ui.thanksEndpoint : ui.thanksBody);
        thanks.focus();
      }
    });
  }

  function bindChrome() {
    $$('[data-theme-set]').forEach((b) => {
      const set = () => {
        const v = b.dataset.themeSet;
        document.documentElement.dataset.theme = v;
        $$('[data-theme-set]').forEach((x) => x.setAttribute('aria-pressed', String(x.dataset.themeSet === v)));
        savePrefs();
      };
      b.addEventListener('click', set);
      b.setAttribute('aria-pressed', String((document.documentElement.dataset.theme || 'emerald') === b.dataset.themeSet));
    });
    $$('[data-lang-set]').forEach((b) => {
      b.addEventListener('click', () => {
        lang = b.dataset.langSet;
        savePrefs();
        applyLang();
        $$('[data-lang-set]').forEach((x) => x.setAttribute('aria-pressed', String(x.dataset.langSet === lang)));
        /* re-render dynamic bits */
        renderPreview(); renderAgents();
        const lab = document.querySelector('[data-story-toggle]');
        const shots = $('#shot-list');
        if (lab) lab.textContent = t(shots && !shots.hidden ? ui.hideStory : ui.openStory);
      });
      b.setAttribute('aria-pressed', String(b.dataset.langSet === lang));
    });
    $$('[data-cta]').forEach((b) => {
      b.addEventListener('click', () => {
        logEvent('cta_click', { cta: b.dataset.cta });
        const target = $(b.dataset.cta === 'early' ? '#early-access' : b.dataset.cta);
        if (target) target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      });
    });
  }

  applyLang();
  bindChrome();
  renderAgents();
  renderPreview();
  bindPlans();
  bindFilm();
  bindForm();
  logEvent('page_view');

  window.DemoDoorPublic = { SIGNUP_ENDPOINT, logEvent, pages, page, EVENT_KEY, SIGNUP_KEY };
})();
