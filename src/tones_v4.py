"""Paper-theme tonalities for the four Alia Flow circles (teal, plum, indigo, terracotta) plus the hub (the original SalesMate Paper).
Token names are the design system's own. Each block is emitted for the page (`:root[data-page=X][data-theme=paper]`) and as a `.tone-X` class for cards."""

def _rgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def _rgba(h, a):
    r, g, b = _rgb(h); return 'rgba(%d,%d,%d,%s)' % (r, g, b, a)

TONES = {
    # id: ink, muted, accent, accent-dark, solid, deep (panel-2 base), ground
    'hub': dict(ink='#12170f', muted='#4d5648', accent='#2c4729', accent2='#40613a', accent_dark='#2c4729', solid='#f6f0e4', deep='#efe4d5',
                ground='linear-gradient(100deg,#e8a888 0%,#dcb497 26%,#bcc8b0 60%,#a6cfd2 100%)', positive='#226854', head=('#3a5a48', '#2c4729')),
    'gm': dict(ink='#0e2321', muted='#3d5754', accent='#12706b', accent2='#1d857e', accent_dark='#0f5752', solid='#f1f7f3', deep='#dcebe6',
               ground='linear-gradient(100deg,#e8b090 0%,#cfcaa8 27%,#a3d0c4 62%,#7fc3c0 100%)', positive='#12706b', head=('#1d857e', '#0f5752')),
    'bw': dict(ink='#261024', muted='#594555', accent='#6e2a5e', accent2='#84407a', accent_dark='#4f1a45', solid='#faf1f0', deep='#eddbe0',
               ground='linear-gradient(100deg,#eeab8e 0%,#dba8a8 28%,#c49fbd 62%,#ac93bf 100%)', positive='#7a2e68', head=('#84407a', '#4f1a45')),
    'cl': dict(ink='#14163a', muted='#464a78', accent='#353b94', accent2='#4b52b0', accent_dark='#252a74', solid='#f4f4fb', deep='#e1e2f3',
               ground='linear-gradient(100deg,#e6b19b 0%,#cdb4b8 28%,#a9b1d8 62%,#8b9ad2 100%)', positive='#353b94', head=('#4b52b0', '#252a74')),
    'rv': dict(ink='#2b170d', muted='#5e4a3a', accent='#a2451f', accent2='#b8582e', accent_dark='#7a3212', solid='#f9f0e4', deep='#f0dcc6',
               ground='linear-gradient(100deg,#f1c892 0%,#e6ac82 30%,#d79373 62%,#c77c5d 100%)', positive='#a2451f', head=('#b8582e', '#7a3212')),
}


def block(k):
    t = TONES[k]
    s = t['solid']; d = t['deep']; i = t['ink']
    return f"""{{
  --ink:{i}; --muted:{t['muted']}; --accent:{t['accent']}; --solid:{s};
  --ground:{t['ground']};
  --panel:{_rgba(s,.88)}; --panel-2:{_rgba(d,.68)}; --pan:var(--panel); --pan-2:var(--panel-2);
  --surface:linear-gradient(145deg,{_rgba(s,.92)},{_rgba(s,.78)});
  --surface-raised:var(--panel); --chat-surface:var(--solid);
  --sheet:linear-gradient(145deg,{s},{d});
  --chip-surface:{_rgba(t['accent'],.13)};
  --line:{_rgba(i,.28)}; --soft:{_rgba(i,.12)};
  --silver:linear-gradient(180deg,{t['accent2']},{t['accent_dark']}); --on-silver:{s};
  --positive:{t['positive']}; --warning:#815b1a; --negative:#a03b28;
  --try-stage:var(--solid);
  color-scheme:light;
}}
"""


def css():
    out = ['/* ===== v4 Paper tonalities: hub = original SalesMate Paper; circles = teal, plum, indigo, terracotta ===== */']
    for k in TONES:
        sel = ':root[data-page=%s][data-theme=paper], .tone-%s' % (k, k)
        out.append(sel + ' ' + block(k))
        h = TONES[k]['head']
        out.append(':root[data-page=%s][data-theme=paper] .bot-blue, .tone-%s .bot-blue{--head:linear-gradient(180deg,%s,%s);--eyes:%s}' % (k, k, h[0], h[1], TONES[k]['solid']))
    return '\n'.join(out) + '\n'


def mock_block(k):
    return ':root[data-page=%s][data-theme=paper] ' % k + block(k)


if __name__ == '__main__':
    print(css()[:1500])
