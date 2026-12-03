"""Shared logic for the v2 mockups: pairs factory, honesty patch, SalesMate patch."""
import json, re
from pathlib import Path
import bm_base as b

SM = json.load(open(Path(__file__).with_name('sm-pairs.json'), encoding='utf-8'))


UNKNOWN = []


def mk(entries):
    """entries: list of (source_en, new_en, new_fa) -> swap_pairs tuples (oe, ofa, ne, nfa)."""
    out = []
    for oe, ne, nfa in entries:
        if oe not in SM:
            UNKNOWN.append(oe)
            continue
        out.append((oe, SM[oe], ne, nfa))
    return out


# Honesty (EC10) strings applied to ALL four mockups.
HONESTY = mk([
    ('Preparing sample report', 'Replaying a scripted sample', 'بازپخش نمونهٔ از پیش نوشته‌شده'),
    ('Preparing sample report…', 'Replaying a scripted sample. Nothing is computed from your data…', 'بازپخش نمونهٔ از پیش نوشته‌شده. چیزی از داده‌های شما محاسبه نمی‌شود…'),
    ('Sample assessment ready.', 'Scripted sample shown. Nothing was computed from your data.', 'نمونهٔ از پیش نوشته‌شده نمایش داده شد. چیزی از داده‌های شما محاسبه نشد.'),
    ('Replay sample analysis', 'Replay scripted sample', 'بازپخش نمونهٔ از پیش نوشته‌شده'),
    ('Preparing preview reply…', 'Scripted preview: showing a canned reply. No AI is answering.', 'پیش‌نمایش از پیش نوشته‌شده: پاسخ آماده نمایش داده می‌شود. هوش مصنوعی پاسخ نمی‌دهد.'),
    ('Preview assistant', 'Scripted preview · not an AI', 'پیش‌نمایش از پیش نوشته‌شده · نه هوش مصنوعی'),
    ('Message ', 'Scripted preview · message ', 'پیش‌نمایش نوشته‌شده · پیام به '),
    ('Scripted preview', 'Scripted preview (canned replies, no AI)', 'پیش‌نمایش از پیش نوشته‌شده (پاسخ آماده، بدون هوش مصنوعی)'),
])

CHAT_CSS = """
<style id="mock-honesty">
.chat-note{margin:0;padding:6px 14px;font:500 11px/1.4 var(--sans);color:var(--ink);background:color-mix(in srgb,var(--accent) 16%,transparent);border-block:1px solid var(--line)}
html[lang=fa] .chat-note .en{display:none}
html:not([lang=fa]) .chat-note .fa{display:none}
</style>
"""
CHAT_NOTE = ('<p class="chat-note" role="note"><span class="en"><b>Scripted preview, not an AI.</b> Whatever you type, this chat shows a canned sentence. '
             'Nothing here reads or computes anything from your data.</span>'
             '<span class="fa"><b>پیش‌نمایش از پیش نوشته‌شده، نه هوش مصنوعی.</b> هر چه بنویسید، این گفت‌وگو جمله‌ای آماده نشان می‌دهد. '
             'هیچ داده‌ای از شما خوانده یا محاسبه نمی‌شود.</span></p>')


def honesty_patch(html):
    """Swap honesty strings in all scripts; add chat note and scripted label on assistant bubbles."""
    def sub_script(m):
        body = b.swap_pairs(m.group(2), HONESTY)
        body = body.replace("entry.user?pick('You','شما'):agentName()",
                            "entry.user?pick('You','شما'):agentName()+pick(' · scripted preview',' · پیش‌نمایش نوشته‌شده')")
        return m.group(1) + body + m.group(3)
    html = re.sub(r'(<script>)(.*?)(</script>)', sub_script, html, flags=re.S)
    n = html.count('<div class="messages" id="messages"')
    if n != 1:
        raise SystemExit('messages div count %d' % n)
    html = html.replace('<div class="messages" id="messages"', CHAT_NOTE + '<div class="messages" id="messages"', 1)
    html = html.replace('</head>', CHAT_CSS + '</head>', 1)
    return html


def set_purpose(html, en, fa):
    old = "$('workspace-purpose').textContent=pick("
    i = html.find(old)
    if i < 0:
        raise SystemExit('purpose not found')
    j = html.find(');', i)
    return html[:i] + old + b.js_str(en) + ',' + b.js_str(fa) + html[j:]
