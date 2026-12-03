"""Community, Loyalty & Belonging tone (indigo ground, rose accent), derived from the plum/coral block by colour substitution."""
MAP = [
 ('#f7f1f4', '#eef0fb'), ('#d0b8c4', '#b9bfe0'), ('#ff9b7c', '#ff9fc0'), ('#3a1540', '#1b1a45'),
 ('rgba(200,60,140,.42)', 'rgba(110,90,230,.42)'), ('rgba(80,20,90,.58)', 'rgba(40,40,140,.58)'),
 ('#5c1d58', '#2c2a74'), ('#1c0a22', '#0d0c26'),
 ('rgba(244,228,236,', 'rgba(232,234,252,'),
 ('rgba(90,40,100,.94)', 'rgba(50,50,130,.94)'), ('rgba(40,12,50,.91)', 'rgba(18,18,60,.91)'),
 ('rgba(90,40,100,.96)', 'rgba(50,50,130,.96)'), ('rgba(40,12,50,.95)', 'rgba(18,18,60,.95)'),
 ('rgba(70,28,80,.88)', 'rgba(40,40,110,.88)'), ('rgba(58,21,64,.96)', 'rgba(27,26,69,.96)'),
 ('#d4b0c4', '#b4b8e2'), ('#fdf6f8', '#f6f7ff'), ('#e4c9d2', '#cdd2f0'), ('#f3e4ea', '#e6e9fa'),
 ('#2a1028', '#14143a'), ('#2a1228', '#14143a'), ('#5c4454', '#444876'), ('#8b2458', '#a3235f'),
 ('#f8efe8', '#f4f2fb'), ('rgba(248,239,232,', 'rgba(244,242,251,'), ('rgba(239,220,214,', 'rgba(226,222,244,'),
 ('#f0b8a8', '#bfc4f0'), ('#e8c0c8', '#dcc8ec'), ('#d5b8d0', '#e9c6dc'), ('rgba(42,18,40,', 'rgba(20,20,58,'),
 ('#7a1e4e', '#3a3a8e'), ('#5a1840', '#262670'), ('#9a2e4a', '#a3235f'), ('#f3dce8', '#dfe2fa'), ('#5a2a58', '#34347c'),
 ('#f0e2dc', '#e6e4f4'), ('#faf3ee', '#f7f6fd'), ('#f6eaf0', '#eceefb'),
 ('#d08ab8', '#9aa0f0'), ('#7a2d6a', '#3a3a9e'),
]


def cl_from_bw(css):
    for a, b in MAP:
        css = css.replace(a, b)
    return css.replace('data-page=bw', 'data-page=cl')
