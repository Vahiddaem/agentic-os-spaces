/* Landing v2. Browser script for the preview pages. Nothing is sent anywhere unless a visitor submits the form. */
(() => {
  'use strict';

  /* ---- Config. Both values are kept from the original storefront; the booking link is a placeholder. ---- */
  const SIGNUP_ENDPOINT = window.SIGNUP_ENDPOINT || 'https://formsubmit.co/ajax/45x7jjvm@mail.grokbot.com';
  const BOOKING_URL = window.BOOKING_URL || ''; /* [Vahid fills: booking link] */
  const REPLY_DAYS = window.REPLY_DAYS || ''; /* [Vahid fills: N working days] */
  const CONTACT = window.CONTACT || ''; /* [Vahid fills: contact for failed sends] */

  const EVENT_KEY = 'demoDoor.public.events.v1';
  const SIGNUP_KEY = 'demoDoor.public.signups.v1';
  const PREF_KEY = 'demoDoor.public.prefs.v1';
  const root = document.documentElement;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const pageId = root.dataset.page || 'hub';
  const VERTICAL = { gm: 'Go-to-Market OS', bw: 'Brand World OS', cl: 'Community, Loyalty & Belonging', rv: 'Revenue Model OS', sm: 'SalesMate-style example OS', hub: 'Not sure', 'not-sure': 'Not sure' };
  const WAY_LABEL = { 'with-us': 'Application', 'run-yourself': 'Waitlist' };

  /* ---- preferences: language, theme (also via ?lang=fa&theme=paper) ---- */
  let prefs = {};
  try { prefs = JSON.parse(localStorage.getItem(PREF_KEY) || '{}'); } catch { prefs = {}; }
  const q = new URLSearchParams(location.search);
  let lang = q.get('lang') || prefs.lang || 'en';
  let theme = q.get('theme') || prefs.theme || 'emerald';
  const savePrefs = () => { try { localStorage.setItem(PREF_KEY, JSON.stringify({ lang, theme })); } catch { /* ignore */ } };
  const T = (en, fa) => (lang === 'fa' ? fa : en);

  function applyLang() {
    root.lang = lang; root.dir = lang === 'fa' ? 'rtl' : 'ltr';
    $$('option[data-en]').forEach((o) => { o.textContent = lang === 'fa' ? o.dataset.fa : o.dataset.en; });
    syncSubmitLabel();
    $$('[data-lang-set]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.langSet === lang)));
  }
  function applyTheme() {
    root.dataset.theme = theme;
    $$('[data-theme-set]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.themeSet === theme)));
  }

  /* ---- source capture (UTM, referrer) and events (kept in the visitor's own browser only) ---- */
  function readSource() {
    const p = new URLSearchParams(location.search);
    let saved = {};
    try { saved = JSON.parse(sessionStorage.getItem('demoDoor.public.source') || '{}'); } catch { saved = {}; }
    const s = {
      utm_source: p.get('utm_source') || saved.utm_source || '', utm_medium: p.get('utm_medium') || saved.utm_medium || '',
      utm_campaign: p.get('utm_campaign') || saved.utm_campaign || '', utm_content: p.get('utm_content') || saved.utm_content || '',
      utm_term: p.get('utm_term') || saved.utm_term || '', referrer: document.referrer || saved.referrer || '', landing: saved.landing || location.pathname
    };
    try { sessionStorage.setItem('demoDoor.public.source', JSON.stringify(s)); } catch { /* ignore */ }
    return s;
  }
  const source = readSource();
  const load = (k) => { try { return JSON.parse(localStorage.getItem(k) || '[]'); } catch { return []; } };
  const save = (k, l) => { try { localStorage.setItem(k, JSON.stringify(l.slice(-400))); } catch { /* ignore */ } };
  function logEvent(type, extra) {
    const ev = { type, trialId: pageId, at: new Date().toISOString(), path: location.pathname, ...source, ...extra };
    const l = load(EVENT_KEY); l.push(ev); save(EVENT_KEY, l); return ev;
  }
  function toast(text) {
    const n = $('#toast'); if (!n) return;
    n.textContent = text; n.hidden = false; clearTimeout(toast.t); toast.t = setTimeout(() => { n.hidden = true; }, 4200);
  }

  /* ---- CTAs: apply_click, call_click, waitlist_click, cta_click ---- */
  function presetForm(a, way) {
    const form = $('#signup-form'); if (!form) return;
    if (way && form.elements.way) form.elements.way.value = way;
    const v = a.dataset.vertical; if (v && form.elements.vertical) form.elements.vertical.value = v;
    syncSubmitLabel();
  }
  function bindCtas() {
    $$('[data-apply]').forEach((a) => a.addEventListener('click', () => {
      logEvent('apply_click', { cta: a.dataset.apply, way: 'with-us', vertical: a.dataset.vertical || pageId });
      presetForm(a, 'with-us');
    }));
    $$('[data-waitlist]').forEach((a) => a.addEventListener('click', () => {
      logEvent('waitlist_click', { cta: a.dataset.waitlist, way: 'run-yourself', vertical: a.dataset.vertical || pageId });
      presetForm(a, 'run-yourself');
    }));
    $$('[data-call]').forEach((a) => a.addEventListener('click', (e) => {
      logEvent('call_click', { cta: a.dataset.call, booking_link_set: Boolean(BOOKING_URL), vertical: pageId });
      if (BOOKING_URL) { e.preventDefault(); window.open(BOOKING_URL, '_blank', 'noopener'); return; }
      toast(T('The booking link is not set yet [Vahid fills]. Use the form below and Vahid will reply.', 'پیوند رزرو هنوز تنظیم نشده است [وحید پر می‌کند]. از فرم زیر استفاده کنید و وحید پاسخ می‌دهد.'));
    }));
    $$('[data-cta]').forEach((a) => a.addEventListener('click', () => logEvent('cta_click', { cta: a.dataset.cta })));
    const w = $('#signup-form') && $('#signup-form').elements.way;
    if (w) w.addEventListener('change', syncSubmitLabel);
  }
  function syncSubmitLabel() {
    const form = $('#signup-form'); const btn = $('#submit-btn'); if (!form || !btn || !form.elements.way) return;
    const way = form.elements.way.value;
    btn.textContent = way === 'run-yourself' ? T('Join the waitlist', 'پیوستن به فهرست انتظار') : way === 'with-us' ? T('Send application', 'ارسال درخواست') : T('Send', 'ارسال');
  }

  /* ---- form ---- */
  const validEmail = (v) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v);
  function showStatus(kind, titleEn, titleFa, bodyEn, bodyFa) {
    const s = $('#form-status'); if (!s) return;
    s.hidden = false; s.className = 'form-status ' + (kind === 'error' ? 'is-error' : 'is-info');
    s.innerHTML = '';
    const b = document.createElement('b'); b.textContent = T(titleEn, titleFa); s.append(b);
    const p = document.createElement('span'); p.textContent = T(bodyEn, bodyFa); s.append(p);
    s.dataset.kind = kind; s.dataset.titleEn = titleEn; s.dataset.titleFa = titleFa; s.dataset.bodyEn = bodyEn; s.dataset.bodyFa = bodyFa;
  }
  function hideStatus() { const s = $('#form-status'); if (s) { s.hidden = true; s.textContent = ''; } }

  function bindForm() {
    const form = $('#signup-form'); if (!form) return;
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const fd = new FormData(form);
      if ((fd.get('website') || '').toString().trim()) { form.reset(); return; } /* honeypot, kept as before */
      const rec = {
        name: (fd.get('name') || '').toString().trim(), email: (fd.get('email') || '').toString().trim(),
        company: (fd.get('company') || '').toString().trim(), role: (fd.get('role') || '').toString().trim(),
        way: (fd.get('way') || '').toString(), vertical: (fd.get('vertical') || pageId).toString(),
        need: (fd.get('need') || '').toString().trim(), when: (fd.get('when') || '').toString().trim(),
        at: new Date().toISOString(), ...source
      };
      hideStatus();
      if (!rec.name) { showStatus('error', 'Name is missing', 'نام وارد نشده', 'Please add your name.', 'لطفاً نام خود را بنویسید.'); form.elements.name.focus(); return; }
      if (!validEmail(rec.email)) { showStatus('error', 'Email looks wrong', 'ایمیل درست نیست', 'Please check the email address.', 'لطفاً نشانی ایمیل را بررسی کنید.'); form.elements.email.focus(); return; }
      if (!rec.way) { showStatus('error', 'Please choose a way in', 'لطفاً یک راه ورود برگزینید', 'Choose \u201cWe do it with you\u201d or \u201cRun it yourself (waitlist)\u201d.', '«با شما انجامش می‌دهیم» یا «خودتان اجرا کنید (فهرست انتظار)» را برگزینید.'); form.elements.way.focus(); return; }
      if (rec.way === 'with-us' && !rec.need) { showStatus('error', 'The outcome is missing', 'نتیجهٔ موردنظر وارد نشده', 'Please say what outcome you need, and by when.', 'لطفاً بنویسید چه نتیجه‌ای لازم دارید و تا چه زمانی.'); form.elements.need.focus(); return; }

      const btn = $('#submit-btn'); if (btn) btn.disabled = true;
      showStatus('info', 'Sending…', 'در حال ارسال…', 'Waiting for the form service to confirm receipt.', 'در انتظار تأیید دریافت از سرویس فرم.');
      const local = load(SIGNUP_KEY); local.push({ ...rec, sent: false }); save(SIGNUP_KEY, local); /* browser copy; marked unsent until confirmed */

      let ok = false; let reason = '';
      try {
        const body = new FormData();
        const vlabel = VERTICAL[rec.vertical] || rec.vertical;
        Object.entries({
          name: rec.name, email: rec.email, company: rec.company, role: rec.role, way: rec.way, vertical: rec.vertical, when: rec.when,
          need: rec.need, trialId: rec.vertical, space: rec.vertical, page: location.href,
          utm_source: rec.utm_source, utm_medium: rec.utm_medium, utm_campaign: rec.utm_campaign, utm_content: rec.utm_content, utm_term: rec.utm_term,
          referrer: rec.referrer, _subject: (WAY_LABEL[rec.way] || 'Application') + ' · ' + vlabel + ' · ' + rec.name
        }).forEach(([k, v]) => body.append(k, v || ''));
        const res = await fetch(SIGNUP_ENDPOINT, { method: 'POST', body, headers: { Accept: 'application/json' } });
        let data = null; try { data = await res.json(); } catch { data = null; }
        const flag = data && (data.success === true || data.success === 'true');
        if (res.ok && flag) ok = true;
        else reason = (data && data.message) ? String(data.message) : ('The form service answered with status ' + res.status + ' and no confirmation.');
      } catch (err) { reason = 'The form service could not be reached (' + (err && err.message ? err.message : 'network error') + ').'; }

      if (btn) btn.disabled = false;
      if (ok) {
        const l2 = load(SIGNUP_KEY); if (l2.length) { l2[l2.length - 1].sent = true; save(SIGNUP_KEY, l2); }
        const wl = rec.way === 'run-yourself';
        logEvent(wl ? 'waitlist_sign_up' : 'sign_up', { way: rec.way, vertical: rec.vertical, hasNeed: Boolean(rec.need) });
        hideStatus(); form.hidden = true;
        const th = $('#thanks'); if (th) {
          th.hidden = false;
          const days = REPLY_DAYS ? REPLY_DAYS : '[N] [Vahid fills]';
          $('#thanks-title').textContent = wl ? T('You are on the waitlist.', 'شما در فهرست انتظار هستید.') : T('Thanks, your application was received.', 'سپاس، درخواست شما دریافت شد.');
          $('#thanks-body').textContent = wl
            ? T('You are on the waitlist for that district\u2019s operating system. We will write when it is ready to hand over to a team\u2019s own people. That is not a promise of a date, and there is no self-serve access today.',
                'شما در فهرست انتظار سامانهٔ عامل آن بخش هستید. وقتی آمادهٔ تحویل به افراد خود یک تیم باشد برایتان می‌نویسیم. این وعدهٔ تاریخ نیست و امروز دسترسی خودخدمت وجود ندارد.')
            : T('Thanks. Vahid reads every application himself and will reply within ' + days + ' working days. Nothing has been charged.',
                'سپاس. وحید هر درخواست را خودش می‌خواند و ظرف ' + days + ' روز کاری پاسخ می‌دهد. چیزی دریافت نشده است.');
          th.focus();
        }
      } else {
        logEvent(rec.way === 'run-yourself' ? 'waitlist_sign_up_failed' : 'sign_up_failed', { way: rec.way, vertical: rec.vertical, reason: reason.slice(0, 160) });
        const contact = CONTACT || '[Vahid fills: contact for failed sends]';
        showStatus('error', rec.way === 'run-yourself' ? 'You were NOT added to the waitlist' : 'Your application was NOT sent', rec.way === 'run-yourself' ? 'شما به فهرست انتظار افزوده نشدید' : 'درخواست شما ارسال نشد',
          reason + ' Your text is still in the form and saved in this browser. Please try again, or write to ' + contact + '.',
          reason + ' متن شما هنوز در فرم است و در این مرورگر ذخیره شده. لطفاً دوباره تلاش کنید یا به ' + contact + ' بنویسید.');
        const s = $('#form-status'); if (s) s.scrollIntoView({ block: 'center', behavior: 'smooth' });
      }
    });
  }

  function bindChrome() {
    $$('[data-theme-set]').forEach((b) => b.addEventListener('click', () => { theme = b.dataset.themeSet; applyTheme(); savePrefs(); }));
    $$('[data-lang-set]').forEach((b) => b.addEventListener('click', () => {
      lang = b.dataset.langSet; applyLang(); savePrefs();
      const s = $('#form-status');
      if (s && !s.hidden && s.dataset.titleEn) { s.firstChild.textContent = T(s.dataset.titleEn, s.dataset.titleFa); s.lastChild.textContent = T(s.dataset.bodyEn, s.dataset.bodyFa); }
    }));
  }

  applyLang(); applyTheme(); bindChrome(); bindCtas(); bindForm();
  logEvent('page_view');
  window.DemoDoorPublic = { SIGNUP_ENDPOINT, logEvent, EVENT_KEY, SIGNUP_KEY };
})();
