"""Parse landing-copy-v3.md into structured English copy. FA is added in fa_copy.py."""
from __future__ import annotations
import re
from pathlib import Path

COPY = Path('/workspace/by-hand/landing-copy-v3.md')

CIRCLE_META = {
    'First Harbour': dict(id='gm', file='first-harbour.html', mock='mockups/first-harbour.html',
                          name_fa='بندر نخست', purpose_fa='محصولتان را به بازار برسانید.'),
    'Brand World': dict(id='bw', file='brand-world.html', mock='mockups/brand-world.html',
                        name_fa='دنیای برند', purpose_fa='دنیایی از برند پیرامون آن بسازید، تا هر نقطهٔ تماس بیش از وعده‌اش تحویل دهد.'),
    'Kingdom': dict(id='cl', file='kingdom.html', mock='mockups/kingdom.html',
                    name_fa='قلمرو', purpose_fa='کل حوزهٔ گزارهٔ ارزش خود را در اختیار بگیرید، با جامعه‌ای که آن را رشد می‌دهد.'),
    'Civilization': dict(id='rv', file='civilization.html', mock='mockups/civilization.html',
                         name_fa='تمدن', purpose_fa='آن حوزه را به سرمایه‌گذاری‌های تازه‌ای تبدیل کنید که به آن خدمت می‌کنند، با تأمین از درون و بیرون.'),
}

PH_PATTERNS = [
    (r'\*\*\[Vahid fills: the fraction(?:, or the yearly fee\.)?\]\*\*', '{ph:yearly}'),
    (r'\[Vahid fills: the fraction(?:, or the yearly fee\.)?\]', '{ph:yearly}'),
    (r'\*\*\[Vahid fills: refund and exit terms\.\]\*\*', '{ph:refund}'),
    (r'\[Vahid fills: refund and exit terms\.\]', '{ph:refund}'),
    (r'\*\*\[Vahid fills: where files go today\]\*\*', '{ph:data}'),
    (r'\[Vahid fills: where files go today\]', '{ph:data}'),
    (r'\*\*\[Vahid fills: exact deliverables if these drafts change; refund and exit terms\.\]\*\*', '{ph:deliverables} {ph:refund}'),
    (r'\[Vahid fills: exact deliverables if these drafts change; refund and exit terms\.\]', '{ph:deliverables} {ph:refund}'),
    (r'\*\*\[Vahid fills: what is true today about where files go during a by-hand engagement\.\]\*\*', '{ph:data}'),
    (r'\[Vahid fills: what is true today about where files go during a by-hand engagement\.\]', '{ph:data}'),
    (r'\*\*\[Vahid fills: whether a client may start at Civilization without a prior circle\.\]\*\*', '{ph:start_l4}'),
    (r'\[Vahid fills: whether a client may start at Civilization without a prior circle\.\]', '{ph:start_l4}'),
]


def ph(text: str) -> str:
    text = text.strip()
    for pat, rep in PH_PATTERNS:
        text = re.sub(pat, rep, text)
    text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
    return text.strip()


def _section(text: str, heading: str) -> str:
    m = re.search(rf'^## {re.escape(heading)}\s*\n(.*?)(?=\n## |\Z)', text, re.S | re.M)
    return m.group(1).strip() if m else ''


def _bullets(block: str) -> list[str]:
    return [ph(re.sub(r'^- ', '', ln).strip()) for ln in block.splitlines() if ln.strip().startswith('- ')]


def _faqs(block: str) -> list[tuple[str, str]]:
    out = []
    for m in re.finditer(r'\*\*(.+?\?)\*\*\s*(.+?)(?=\n\*\*|\n### |\Z)', block, re.S):
        q, a = ph(m.group(1)), ph(m.group(2))
        out.append((q, a))
    return out


def _bq(block: str) -> str:
    lines = []
    for ln in block.splitlines():
        if ln.startswith('>'):
            lines.append(ln[1:].strip())
    return ph('\n\n'.join(p for p in re.split(r'\n\s*\n', '\n'.join(lines)) if p.strip()))


def parse(path: Path = COPY) -> dict:
    text = path.read_text(encoding='utf-8')
    shared = _section(text, 'Shared: two ways in, price, and how a call happens')
    circles = {}
    for name, meta in CIRCLE_META.items():
        raw = _section(text, name)
        purpose_line = ph(re.search(r'^\*\*(.+?)\*\*', raw, re.M).group(1))
        for_ = ph(re.search(r'\*\*For\.\*\*\s*(.+)', raw).group(1))
        # purpose paragraph may include a following parenthetical
        pm = re.search(r'\*\*Purpose\.\*\*\s*(.+?)(?=\n\*\*What you receive|\n\*\*Ways in)', raw, re.S)
        purpose = ph(pm.group(1))
        rec = re.search(r'\*\*What you receive.*?\*\*\s*\n(.*?)(?=\nAlia Flow|\n\*\*Ways in)', raw, re.S)
        deliver = _bullets(rec.group(1)) if rec else []
        faq_m = re.search(r'### .+?— questions people often ask\s*(.*?)(?=\n### |\Z)', raw, re.S)
        faqs = _faqs(faq_m.group(1)) if faq_m else []
        prep_m = re.search(r'### .+?— prepare for your 30-minute call\s*(.*?)(?=\n### |\Z)', raw, re.S)
        prep_intro = ''
        prep = []
        if prep_m:
            pb = prep_m.group(1).strip()
            lines = pb.splitlines()
            lead, rest = [], []
            seen = False
            for ln in lines:
                if ln.strip().startswith('- '):
                    seen = True
                    rest.append(ln)
                elif not seen:
                    lead.append(ln)
            prep_intro = ph('\n'.join(lead))
            prep = _bullets('\n'.join(rest) if rest else pb)
        th = re.search(r'### .+?— thank-you screens.*', raw, re.S)
        thanks_a, thanks_b = '', ''
        if th:
            parts = re.split(r'\*\*If they (?:applied to work with us|joined the waitlist).*?\*\*', th.group(0))
            # split keeps text after headings
            bits = re.split(r'\*\*If they [^*]+\*\*', th.group(0))
            if len(bits) >= 3:
                thanks_a, thanks_b = _bq(bits[1]), _bq(bits[2])
        circles[meta['id']] = dict(
            id=meta['id'], name=name, name_fa=meta['name_fa'], file=meta['file'], mock=meta['mock'],
            purpose_line=purpose_line, purpose_line_fa=meta['purpose_fa'],
            for_=for_, purpose=purpose, deliver=deliver, faqs=faqs,
            prep_intro=prep_intro, prep=prep, thanks_a=thanks_a, thanks_b=thanks_b,
        )
    return dict(shared=shared, circles=circles)


if __name__ == '__main__':
    import json
    d = parse()
    for i, c in d['circles'].items():
        print(i, c['name'], 'faqs', len(c['faqs']), 'prep', len(c['prep']), 'deliv', len(c['deliver']))
        print('  thanks_a', len(c['thanks_a']), 'thanks_b', len(c['thanks_b']), 'intro', bool(c['prep_intro']))
        print('  first faq', c['faqs'][0][0] if c['faqs'] else None)
        print('  purpose_line', c['purpose_line'])
