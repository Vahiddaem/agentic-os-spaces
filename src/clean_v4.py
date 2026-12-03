"""Turn the v3 copy (written for the founder) into visitor-facing wording. EN and FA are cleaned in parallel."""
import re

EN = [
    (r' \(Door [AB]\)', ''),
    (r'Door B, the on-premises OS, is from', 'The on-premises OS (waitlist) is from'),
    (r'Door B is from', 'The on-premises OS (waitlist) is from'),
    (r'Door B is a waitlist', 'The waitlist is'),
    (r'Door A is a by-hand engagement', 'Working with us is a by-hand engagement'),
    (r'Door A is \$', 'Working with us is $'),
    (r', plus a yearly update fee \{ph:yearly\}', ', plus a yearly update fee, quoted on request'),
    (r'We would say so on the call, before any agreement\. \{ph:refund\}', 'We would say so on the call, before any agreement. Our refund and exit terms are available on request.'),
    (r'For Door A, only what is true of a by-hand engagement: \{ph:data\}\. The claim', 'While we work with you by hand, we tell you on the call where your files are kept. The claim'),
    (r'For Door A: \{ph:data\}\. ', 'While we work with you by hand, we tell you on the call where your files are kept. '),
    (r' \{ph:start_l4\}', ' You can say where you would like to start in your application.'),
    (r'Vahid, with Alia Flow, reads every application and chooses', 'We read every application and choose'),
    (r'Vahid, with Alia Flow, reads it and chooses', 'We read it and choose'),
    (r'; Vahid, with Alia Flow, chooses whom to call', '; we choose whom to call'),
    (r'Door B', 'The waitlist'),
    (r'Door A', 'Working with us'),
    (r'a person in the role', 'a person on your team'),
    (r'A person in the role', 'A person on your team'),
    (r'The role ', 'A person on your team '),
    (r'the role ', 'a person on your team '),
    (r'L3 community', 'Kingdom community'),
    (r'using the methods above', 'using the steps on this page'),
    (r'stay under the human gates above', 'stay with a person, as described above'),
]
FA = [
    (r' \(درِ [الفب]+\)', ''),
    (r'درِ ب، سامانهٔ عامل نصب‌شده در محل، از', 'سامانهٔ عامل نصب‌شده در محل (فهرست انتظار) از'),
    (r'درِ ب از', 'سامانهٔ عامل نصب‌شده در محل (فهرست انتظار) از'),
    (r'درِ ب فهرست انتظار', 'فهرست انتظار'),
    (r'درِ الف یک مشارکت دستی', 'کار با ما یک مشارکت دستی'),
    (r'درِ الف ', 'کار با ما '),
    (r' \{ph:yearly\}', '، که در صورت درخواست اعلام می‌شود'),
    (r'در تماس، پیش از هر توافق، این را می‌گوییم\. \{ph:refund\}', 'در تماس، پیش از هر توافق، این را می‌گوییم. شرایط بازپرداخت و خروج ما در صورت درخواست در دسترس است.'),
    (r'برای درِ الف، فقط آنچه دربارهٔ یک مشارکت دستی درست است: \{ph:data\}\.', 'تا زمانی که دستی با شما کار می‌کنیم، در تماس می‌گوییم فایل‌های شما کجا نگهداری می‌شود.'),
    (r'برای درِ الف: \{ph:data\}\.', 'تا زمانی که دستی با شما کار می‌کنیم، در تماس می‌گوییم فایل‌های شما کجا نگهداری می‌شود.'),
    (r' \{ph:start_l4\}', ' می‌توانید در درخواست بنویسید از کجا می‌خواهید شروع کنید.'),
    (r'وحید، همراه با Alia Flow، هر درخواست را می‌خواند و انتخاب می‌کند با چه کسی', 'ما هر درخواست را می‌خوانیم و انتخاب می‌کنیم با چه کسی'),
    (r'وحید، همراه با Alia Flow، آن را می‌خواند و انتخاب می‌کند با چه کسی تماس بگیرد', 'ما آن را می‌خوانیم و انتخاب می‌کنیم با چه کسی تماس بگیریم'),
    (r'؛ وحید، همراه با Alia Flow، انتخاب می‌کند با چه کسی تماس بگیرد', '؛ ما انتخاب می‌کنیم با چه کسی تماس بگیریم'),
    (r'درِ ب', 'فهرست انتظار'),
    (r'درِ الف', 'کار با ما'),
    (r'انسانِ نقش', 'یکی از اعضای تیم شما'),
    (r'با روش‌های بالا', 'با گام‌های این صفحه'),
    (r'زیر دروازه‌های انسانی بالا می‌ماند', 'با یک انسان می‌ماند، همان‌طور که در بالا آمد'),
]

def _apply(rules, s):
    for pat, rep in rules:
        s = re.sub(pat, rep, s)
    return s

def en(s): return _apply(EN, s)
def fa_(s): return _apply(FA, s)

BAD_EN = re.compile(r'Door [AB]|Vahid[^.]|\{ph|\[Vahid|EC10|FT3|library|card\b|\bthe role\b|L3|MECE|MVP|district|draft', re.I)
BAD_FA = re.compile(r'درِ|وحید|\{ph|EC10|FT3|کتابخانه|کارت|نقش(?!ه)|L3')
