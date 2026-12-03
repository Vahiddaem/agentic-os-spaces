/* Alia Flow landing v4: cut outlines.
   Geometry idea taken from the AliaSaaS reference page: chamfered corners, rounded vertices, and a notch on one edge,
   drawn as an SVG outline sized to each element. Only the geometry is used; every colour comes from the Paper tokens.
   Without script the elements keep a plain rounded panel. Mirrored for Persian (RTL). */
(() => {
  const CUTS = {
    btn: { k: 'crcr', c: 9, R: 8, s: 4 },
    card: { k: 'cccc', c: 22, s: 9, n: { t: .7 }, d: 10, a: 54 },
    cardc: { k: 'cccc', c: 22, s: 9, n: { t: .5 }, d: 10, a: 54 },
    cover: { k: 'crcr', c: 18, R: 20, s: 8, n: { b: .5 }, d: 9, a: 40 },
    stat: { k: 'rcrr', c: 22, R: 22, s: 9, n: { b: .5 }, d: 11, a: 62 },
    take: { k: 'cccc', c: 24, s: 10, n: { t: .5 }, d: 11, a: 60 },
    panel: { k: 'cccc', c: 34, s: 14, n: { t: .5, b: .5 }, d: 15, a: 96 },
    wide: { k: 'crcr', c: 20, R: 22, s: 8, n: { t: .5, b: .5 }, d: 10, a: 60 },
    tall: { k: 'rrcr', c: 20, R: 22, s: 8, n: { r: .5 }, d: 10, a: 46 },
    warm: { k: 'crcr', c: 20, R: 22, s: 8, n: { t: .32 }, d: 10, a: 44 },
    cell: { k: 'rrcr', c: 20, R: 22, s: 8 }
  };
  function outline(w, h, o, mirror) {
    const c = o.c, R = o.R || 0, s = o.s || 5, d = o.d || 10, k = o.k, P = [], x0 = .5, y0 = .5, x1 = w - .5, y1 = h - .5;
    const notch = (side) => {
      const f = o.n ? o.n[side] : null; if (f == null) return;
      const len = side === 't' || side === 'b' ? w : h, a = Math.min(o.a || 60, len * .2), m = len * f;
      if (side === 't') P.push([m - a, y0, s], [m - a + d, y0 + d, s], [m + a - d, y0 + d, s], [m + a, y0, s]);
      if (side === 'r') P.push([x1, m - a, s], [x1 - d, m - a + d, s], [x1 - d, m + a - d, s], [x1, m + a, s]);
      if (side === 'b') P.push([m + a, y1, s], [m + a - d, y1 - d, s], [m - a + d, y1 - d, s], [m - a, y1, s]);
      if (side === 'l') P.push([x0, m + a, s], [x0 + d, m + a - d, s], [x0 + d, m - a + d, s], [x0, m - a, s]);
    };
    if (k[0] === 'c') P.push([x0, y0 + c, s], [x0 + c, y0, s]); else P.push([x0, y0, R]); notch('t');
    if (k[1] === 'c') P.push([x1 - c, y0, s], [x1, y0 + c, s]); else P.push([x1, y0, R]); notch('r');
    if (k[2] === 'c') P.push([x1, y1 - c, s], [x1 - c, y1, s]); else P.push([x1, y1, R]); notch('b');
    if (k[3] === 'c') P.push([x0 + c, y1, s], [x0, y1 - c, s]); else P.push([x0, y1, R]); notch('l');
    if (mirror) P.forEach((p) => { p[0] = w - p[0]; });
    let out = '';
    P.forEach((p, i) => {
      const a = P[(i + P.length - 1) % P.length], b = P[(i + 1) % P.length];
      const l1 = Math.hypot(a[0] - p[0], a[1] - p[1]) || 1, l2 = Math.hypot(b[0] - p[0], b[1] - p[1]) || 1, t = Math.min(p[2], l1 / 2, l2 / 2);
      const ax = p[0] + (a[0] - p[0]) / l1 * t, ay = p[1] + (a[1] - p[1]) / l1 * t, bx = p[0] + (b[0] - p[0]) / l2 * t, by = p[1] + (b[1] - p[1]) / l2 * t;
      out += (i ? 'L' : 'M') + ax.toFixed(1) + ' ' + ay.toFixed(1) + 'Q' + p[0].toFixed(1) + ' ' + p[1].toFixed(1) + ' ' + bx.toFixed(1) + ' ' + by.toFixed(1);
    });
    return out + 'Z';
  }
  const NS = 'http://www.w3.org/2000/svg';
  function paint(el) {
    const w = el.offsetWidth, h = el.offsetHeight; if (!w || !h) return;
    const cfg = CUTS[el.dataset.cut] || CUTS.cell;
    const mirror = document.documentElement.dir === 'rtl';
    let svg = el.querySelector(':scope > .shape');
    if (!svg) {
      svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'shape'); svg.setAttribute('aria-hidden', 'true');
      ['sf', 'sw'].forEach((c) => { const p = document.createElementNS(NS, 'path'); p.setAttribute('class', c); svg.appendChild(p); });
      el.prepend(svg);
    }
    const d = outline(w, h, cfg, mirror);
    svg.setAttribute('viewBox', '0 0 ' + w + ' ' + h);
    svg.querySelectorAll('path').forEach((p) => p.setAttribute('d', d));
  }
  let ro;
  function paintAll() { document.querySelectorAll('.cut').forEach(paint); }
  function init() {
    if ('ResizeObserver' in window) {
      ro = new ResizeObserver((es) => es.forEach((e) => paint(e.target)));
      document.querySelectorAll('.cut').forEach((el) => { paint(el); ro.observe(el); });
      document.documentElement.classList.add('shaped');
      new MutationObserver(paintAll).observe(document.documentElement, { attributes: true, attributeFilter: ['dir'] });
    }
  }
  window.AliaShapes = { init, paint, outline, paintAll };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
