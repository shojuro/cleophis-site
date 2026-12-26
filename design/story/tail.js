{
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
const tail = document.getElementById('tail'), vine = document.getElementById('vine');
const stage = document.getElementById('stage');
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const seg = (v, a, b) => clamp((v - a) / (b - a));
const lerp = (a, b, t) => a + (b - a) * t;
const NS = 'http://www.w3.org/2000/svg';
const INK = '#1C1814', LAP = '#123C69', SEP = '#8A6136';
const els = [...tail.querySelectorAll('.g')];
if (!RM) tail.classList.add('grow');
let trees = [], reveals = [], ready = false, SIG = null, SOMA = null;

function rng(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function rel(el) { const t = tail.getBoundingClientRect(), r = el.getBoundingClientRect(); return { x: r.left - t.left, y: r.top - t.top, w: r.width, h: r.height }; }

// a wavering line from a to b, ending exactly at b
function wline(x0, y0, x1, y1, amp, R, step = 22) {
  const L = Math.hypot(x1 - x0, y1 - y0), n = Math.max(3, Math.round(L / step));
  const nx = -(y1 - y0) / L, ny = (x1 - x0) / L, ph = R() * 6, ph2 = R() * 6, pts = [];
  for (let i = 0; i <= n; i++) {
    const t = i / n, env = Math.sin(Math.PI * t);
    const o = (Math.sin(t * 5 + ph) * .6 + Math.sin(t * 11 + ph2) * .4) * amp * env;
    pts.push([lerp(x0, x1, t) + nx * o, lerp(y0, y1, t) + ny * o]);
  }
  return pts;
}
// a tapering, branching dendrite that grows in order; returns the tree record
function tree(g, pts, w0, w1, depth, R, color, spines = true, maxF = .83) {
  const segs = [];
  let total = 0; const lens = [];
  for (let i = 1; i < pts.length; i++) { const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); lens.push(l); total += l; }
  let acc = 0;
  for (let i = 1; i < pts.length; i++) {
    const p = document.createElementNS(NS, 'path');
    const t0 = acc / total, t1 = (acc + lens[i - 1]) / total;
    p.setAttribute('d', `M${pts[i - 1][0].toFixed(1)} ${pts[i - 1][1].toFixed(1)} L${pts[i][0].toFixed(1)} ${pts[i][1].toFixed(1)}`);
    p.style.stroke = color; p.style.strokeWidth = lerp(w0, w1, t1).toFixed(2); p.style.fill = 'none'; p.style.strokeLinecap = 'round';
    p.style.strokeDasharray = lens[i - 1] + ' ' + lens[i - 1]; p.style.strokeDashoffset = lens[i - 1];
    g.appendChild(p); segs.push({ p, L: lens[i - 1], s: t0, e: t1 });
    acc += lens[i - 1];
  }
  const kids = [];
  if (depth > 0) {
    const n = depth >= 2 ? 3 : 2;
    for (let k = 0; k < n; k++) {
      const f = Math.min(maxF, .24 + k * ((maxF - .24) / n) + R() * .06), i = Math.min(pts.length - 2, Math.max(1, Math.round(f * (pts.length - 1))));
      const [x, y] = pts[i], [xa, ya] = pts[i - 1];
      const ang = Math.atan2(y - ya, x - xa) + (R() < .5 ? -1 : 1) * (.55 + R() * .5);
      const l = (depth >= 2 ? 34 : 18) + R() * (depth >= 2 ? 26 : 12);
      const sub = wline(x, y, x + Math.cos(ang) * l, y + Math.sin(ang) * l, 3, R, 9);
      const ww = lerp(w0, w1, f) * .62;
      const kt = tree(g, sub, Math.max(.8, ww), .5, depth - 1, R, color, spines, .83);
      kids.push({ at: f, t: kt });
    }
  } else if (spines) {
    for (let k = 1; k < pts.length - 1; k += 1) {
      if (R() < .55) continue;
      const [x, y] = pts[k], [xa, ya] = pts[k - 1], a = Math.atan2(y - ya, x - xa) + (R() < .5 ? 1.4 : -1.4);
      const p = document.createElementNS(NS, 'path');
      p.setAttribute('d', `M${x.toFixed(1)} ${y.toFixed(1)} l${(Math.cos(a) * 3.5).toFixed(1)} ${(Math.sin(a) * 3.5).toFixed(1)}`);
      p.style.stroke = color; p.style.strokeWidth = .6; p.style.opacity = 0; g.appendChild(p);
      segs.push({ p, spine: true, s: (k / (pts.length - 1)), e: (k / (pts.length - 1)) + .05 });
    }
  }
  return { segs, kids };
}
function setTree(t, g) {
  if (t.g === g) return; t.g = g;   // finished or not yet started: nothing to redraw
  for (const s of t.segs) {
    const f = seg(g, s.s, s.e);
    if (s.spine) s.p.style.opacity = f; else { s.p.style.strokeDashoffset = (s.L * (1 - f)).toFixed(1); s.p.style.visibility = f > 0 ? 'visible' : 'hidden'; }   // hidden, or its round cap shows as a dot
  }
  for (const k of t.kids) setTree(k.t, seg(g, k.at, 1));
}
function bouton(g, x, y, r, color) {
  const c = document.createElementNS(NS, 'circle'); c.setAttribute('cx', x.toFixed(1)); c.setAttribute('cy', y.toFixed(1)); c.setAttribute('r', r);
  c.style.fill = color; c.style.opacity = 0; g.appendChild(c); return c;
}
function somaPath(x, y, r, R) {
  let d = '';
  for (let k = 0; k < 10; k++) {
    const a = k / 10 * Math.PI * 2, rr = r * (1 + .32 * -Math.sin(a)) * (0.9 + R() * .18);
    d += (k ? ' L' : 'M') + (x + Math.cos(a) * rr * .9).toFixed(1) + ' ' + (y + Math.sin(a) * rr).toFixed(1);
  }
  return d + ' Z';
}

// --- the roots at the foot of the page: thick, tapering limbs that sway, fork, and sit in front of paler ones
// a smooth curve through the given points, sampled every few pixels
function spline(c, step = 6) {
  const out = [c[0]];
  for (let i = 0; i < c.length - 1; i++) {
    const p0 = c[i - 1] || c[i], p1 = c[i], p2 = c[i + 1], p3 = c[i + 2] || p2, n = Math.max(2, Math.round(Math.hypot(p2[0] - p1[0], p2[1] - p1[1]) / step));
    for (let j = 1; j <= n; j++) {
      const t = j / n, f = k => .5 * (2 * p1[k] + (p2[k] - p0[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t * t + (3 * p1[k] - p0[k] - 3 * p2[k] + p3[k]) * t ** 3);
      out.push([f(0), f(1)]);
    }
  }
  return out;
}
// one limb along pts, w0 thick where it starts and w1 at its tip; `upto` is the share of the growth it takes (its forks take the rest)
function limb(g, pts, w0, w1, color, upto = 1, round = false) {
  const lights = [], segs = [], lens = pts.slice(1).map((p, i) => Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1])), total = lens.reduce((a, b) => a + b, 0);
  let acc = 0;
  lens.forEach((L, i) => {
    const p = document.createElementNS(NS, 'path'), t = (acc + L / 2) / total, w = w1 + (w0 - w1) * (1 - t) ** 1.5;
    p.setAttribute('d', `M${pts[i].map(v => v.toFixed(1)).join(' ')} L${pts[i + 1].map(v => v.toFixed(1)).join(' ')}`);
    p.style.cssText = `stroke:${color};stroke-width:${w.toFixed(2)};fill:none;stroke-linecap:round;stroke-dasharray:${L} ${L};stroke-dashoffset:${L}`;
    g.appendChild(p); segs.push({ p, L, s: acc / total * upto, e: (acc + L) / total * upto }); acc += L;
    if (round && w > 2) {   // light along one side, so a thick limb reads as round
      const [x0, y0] = pts[i], [x1, y1] = pts[i + 1], o = w * .2, nx = (y1 - y0) / L * o, ny = -(x1 - x0) / L * o, h = document.createElementNS(NS, 'path');
      h.setAttribute('d', `M${(x0 + nx).toFixed(1)} ${(y0 + ny).toFixed(1)} L${(x1 + nx).toFixed(1)} ${(y1 + ny).toFixed(1)}`);
      h.style.cssText = `stroke:#A98556;stroke-width:${(w * .26 * clamp((acc + 8) / 70)).toFixed(2)};fill:none;opacity:0`; lights.push({ p: h, spine: true, s: acc / total * upto, e: acc / total * upto + .03 });
    }
  });
  for (const h of lights) { g.appendChild(h.p); segs.push(h); }
  return { segs, kids: [] };
}
// a stem that sways gently from side to side on its way down, ending upright at (x, y1)
function swayTo(x, y0, y1, amp, R) {
  const n = Math.max(2, Math.round((y1 - y0) / 150)), c = [[x, y0]];
  for (let i = 1; i < n; i++) c.push([x + (i % 2 ? 1 : -1) * amp * (.55 + R() * .45), y0 + (y1 - y0) * (i + (R() - .5) * .3) / n]);
  return spline(c.concat([[x, y1]]), 10);
}
// a free twig: wanders, then forks in two, d times over
function twig(g, x, y, a, len, w, d, R, color) {
  const pts = [[x, y]], n = 5, bend = (R() - .5) * .28;
  for (let i = 0; i < n; i++) { a += bend + (R() - .5) * .3; x += Math.cos(a) * len / n; y += Math.sin(a) * len / n; pts.push([x, y]); }
  const t = limb(g, spline(pts, 4), w, w * .62, color, d ? .5 : 1);
  if (d) for (const side of [-1, 1]) t.kids.push({ at: .5, t: twig(g, x, y, a + side * (.32 + R() * .3), len * (.62 + R() * .2), Math.max(.55, w * .62), d - 1, R, color) });
  return t;
}
// hang a twig on a limb, f of the way along, turning off by `turn` radians
function sprout(g, t, pts, f, turn, len, w, d, R, color) {
  const i = Math.max(1, Math.round(f * (pts.length - 1))), [x, y] = pts[i], [xa, ya] = pts[i - 1];
  t.kids.push({ at: f, t: twig(g, x, y, Math.atan2(y - ya, x - xa) + turn, len, w, d, R, color) });
}
// the little spines along a dendrite
function spines(g, t, pts, R, color, every = 3) {
  for (let i = 2; i < pts.length - 2; i += every) {
    if (R() < .35) continue;
    const [x, y] = pts[i], a = Math.atan2(y - pts[i - 1][1], x - pts[i - 1][0]) + (R() < .5 ? 1.35 : -1.35), l = 3 + R() * 2.5, p = document.createElementNS(NS, 'path');
    p.setAttribute('d', `M${x.toFixed(1)} ${y.toFixed(1)} l${(Math.cos(a) * l).toFixed(1)} ${(Math.sin(a) * l).toFixed(1)}`);
    p.style.cssText = `stroke:${color};stroke-width:.7;opacity:0`; g.appendChild(p); t.segs.push({ p, spine: true, s: i / pts.length, e: i / pts.length + .05 });
  }
}

let AX = 400;
function layout() {
  const narrow = innerWidth < 760;
  const st = stage.getBoundingClientRect();
  AX = narrow ? 26 : Math.round(st.left + 1166 * (st.width / 1440));
  const pl = narrow ? 24 : Math.max(24, Math.round(st.left + 96 * (st.width / 1440)));   // same left edge as the story text
  tail.style.setProperty('--pl', pl + 'px');
  tail.style.setProperty('--ca', Math.round(Math.min(460, Math.max(340, innerWidth * .32))) + 'px');
  tail.style.setProperty('--prm', '0px');
  requestAnimationFrame(() => {
    const o = rel(document.getElementById('offer')), l = rel(tail.querySelector('.pr'));
    const sy = o.y + o.h * .42;
    tail.style.setProperty('--prm', Math.max(0, Math.round(sy + (narrow ? 40 : 64) - l.y)) + 'px');
    requestAnimationFrame(build);
  });
}
function build() {
  const narrow = innerWidth < 760;
  const W = tail.offsetWidth, H = tail.offsetHeight;
  vine.setAttribute('width', W); vine.setAttribute('height', H); vine.setAttribute('viewBox', `0 0 ${W} ${H}`);
  vine.innerHTML = '';
  trees = []; reveals = [];
  const R = rng(7);
  const offerR = rel(document.getElementById('offer')), ul = rel(tail.querySelector('.pr'));
  const SX = narrow ? 26 : Math.round(ul.x + ul.w / 2), SY = offerR.y + offerR.h * .42;
  const links = [...tail.querySelectorAll('.fl a')].map(rel);
  const TRUNK_END = Math.min(...links.map(l => l.y)) - (narrow ? 110 : 138);
  const G = (cls) => { const g = document.createElementNS(NS, 'g'); if (cls) g.setAttribute('class', cls); vine.appendChild(g); return g; };
  // 1. the axon from the laptop comes down and ends on the second neuron's apical tuft
  const gA = G();
  const ax = narrow ? wline(26, 0, 26, SY - 120, 5, R) : wline(AX, 0, SX + 6, SY - 128, 16, R, 26);
  trees.push({ t: tree(gA, ax, 3.2, 2.2, 1, R, INK, false), a: 0, b: SY - 128 });
  // 2. the second cell body with its apical dendrite reaching up to meet it
  const gS = G();
  const ap = wline(SX, SY - 8, SX + 6, SY - 128, 5, R, 14);
  const apT = tree(gS, ap.slice().reverse(), 1.4, 3.4, 2, R, INK);
  trees.push({ t: apT, a: SY - 150, b: SY - 70 });
  const soma = document.createElementNS(NS, 'path'); soma.setAttribute('d', somaPath(SX, SY, 10, R)); soma.style.fill = INK; soma.style.opacity = 0; gS.appendChild(soma);
  SOMA = { el: soma, y: SY };
  for (let k = 0; k < 4; k++) reveals.push({ el: bouton(gS, SX + 6 + (k - 1.5) * 7, SY - 130 - (k % 2) * 3, 2.4, INK), y: SY - 132 });
  // 3. a thick dendrite from the cell body to the offer, ending in a fan of terminals on its edge
  const gO = G();
  const tx = narrow ? offerR.x : offerR.x + offerR.w, ty = SY;
  const od = wline(SX - (narrow ? 0 : 9), SY, tx + (narrow ? -2 : 4), ty, narrow ? 4 : 10, R, 24);
  trees.push({ t: tree(gO, od, 3.4, 1.4, 2, R, INK), a: SY - 90, b: SY + 30 });
  for (const dy of [-22, -8, 8, 22]) {
    const end = [tx + (narrow ? -1 : 1), ty + dy];
    const fan = wline(od[od.length - 2][0], od[od.length - 2][1], end[0], end[1], 2, R, 8);
    trees.push({ t: tree(gO, fan, 1.2, .8, 0, R, INK, false), a: SY + 10, b: SY + 50 });
    reveals.push({ el: bouton(gO, end[0], end[1], 2.6, LAP), y: SY + 50 });
  }
  SIG = { path: od, a: SY - 20, b: SY + 50 };
  // 4. the second neuron's axon runs down, with dendritic branches out to each benefit, alternating sides
  const gT = G();
  // below the last benefit it swings into the gap between the founder's story and the questions, and runs down there
  const items = [...tail.querySelectorAll('.pr li')].map(rel), lastLi = items[items.length - 1];
  const fo = tail.querySelector('.founder'), qu = tail.querySelector('.faq');
  let RX = SX;
  if (narrow || !fo || !qu) trees.push({ t: tree(gT, wline(SX, SY + 10, SX, TRUNK_END, 4, R, 30), 2.8, 2.0, 0, R, INK, false), a: SY, b: TRUNK_END });
  else {
    const f = rel(fo), q = rel(qu), yA = lastLi.y + lastLi.h, yB = Math.max(yA + 90, f.y - 16);
    RX = Math.round((f.x + f.w + q.x) / 2);
    trees.push({ t: tree(gT, wline(SX, SY + 10, SX, yA, 9, R, 30), 2.8, 2.6, 0, R, INK, false), a: SY, b: yA });
    const bow = [], h = (yB - yA) * .8;   // an S-curve that leaves and arrives vertically
    for (let i = 0; i <= 28; i++) { const t = i / 28, u = 1 - t; bow.push([SX * (u ** 3 + 3 * u * u * t) + RX * (3 * u * t * t + t ** 3) + Math.sin(t * 17) * 2.5 * Math.sin(Math.PI * t), yA * u ** 3 + 3 * (yA + h) * u * u * t + 3 * (yB - h) * u * t * t + yB * t ** 3]); }
    trees.push({ t: tree(gT, bow, 2.6, 2.3, 1, R, INK, true, .7), a: yA, b: yB });
    trees.push({ t: tree(gT, swayTo(RX, yB, TRUNK_END, 9, R), 2.3, 4.2, 0, R, INK, false), a: yB, b: TRUNK_END });
  }
  [...tail.querySelectorAll('.pr li')].forEach((li, i) => {
    const r = rel(li), right = !narrow && (i % 2 === 1);
    const ex = narrow ? r.x + 6 : (right ? r.x + 6 : r.x + r.w - 6), ey = r.y + r.h / 2;
    const ry = ey - 34 - (i * 13) % 20;
    const pts = wline(SX, ry, ex, ey, 7, R, 18);
    trees.push({ t: tree(gT, pts, 2.3, 1.0, 2, R, INK, true, .55), a: ry - 70, b: ry + 10 });
    reveals.push({ el: bouton(gT, ex, ey, 3, INK), y: ry + 10 });
    reveals.push({ el: li, y: ry - 10, text: true });
  });
  // 5. the roots: the axon spreads into the footer links
  const gF = G();
  // two great limbs, one to each side; every other link is reached by a branch off the limb on its side
  const TY = TRUNK_END, row = links.filter(l => l.y < links[0].y + 20), ends = links.map(l => {
    const e = { x: l.x + l.w / 2, y: l.y + 2 };
    if (!row.includes(l)) e.via = row.slice(1).map((r, i) => (row[i].x + row[i].w + r.x) / 2).reduce((b, g) => Math.abs(g - e.x) < Math.abs(b - e.x) ? g : b, 1e6);   // wrapped to a second row: pass between two links above
    return e;
  }), F0 = TY - 20, F1 = TY + 130;
  gF.style.opacity = 1; const gB = G('far'); vine.insertBefore(gB, gF);
  for (const [dx, lift] of [[-330, 64], [390, 70], [-120, 88], [150, 84]]) {   // the paler roots behind, kept above the links
    const pts = spline([[RX, TY - 4], [RX + dx * .06, TY + lift * .34], [RX + dx * .36, TY + lift * .72], [RX + dx * .7, TY + lift * .8], [RX + dx, TY + lift]]), t = limb(gB, pts, 3.2, .9, SEP);
    [.3, .5, .68, .84].forEach((f, i) => sprout(gB, t, pts, f, (i % 2 ? 1 : -1) * (.45 + R() * .35), 21, 1.3, 2, R, SEP));
    trees.push({ t, a: F0, b: F1 });
  }
  for (const side of [-1, 1]) {
    const mine = ends.filter(e => side * ((e.via || e.x) - RX) > 0).sort((a, b) => side * (b.x - a.x)); if (!mine.length) continue;
    const far = mine[0], D = far.x - RX, H = far.y - TY;
    const main = spline([[RX, TY - 6], [RX + side * 7, TY + 12], [RX + D * .11, TY + H * .23], [RX + D * .34, TY + H * .3], [RX + D * .6, TY + H * .46], [RX + D * .84, TY + H * .62], [far.x, far.y]]);
    const m = limb(gF, main, 4.4, 1.1, INK, 1, true); spines(gF, m, main.slice(0, Math.round(main.length * .92)), R, INK, 4);
    [.22, .45, .66, .8].forEach((f, i) => sprout(gF, m, main, f, -side * (.55 + R() * .35), 30 - i * 4, 1.5 - i * .15, 2, R, INK));
    trees.push({ t: m, a: F0, b: F1 }); reveals.push({ el: bouton(gF, far.x, far.y, 3, INK), y: F1 });
    mine.slice(1).forEach(e => {
      const tx = e.via || e.x, sx = RX + (tx - RX) * .56, i = main.reduce((b, p, j) => Math.abs(p[0] - sx) < Math.abs(main[b][0] - sx) ? j : b, 0), [x0, y0] = main[i], f = i / (main.length - 1), h = (e.via ? row[0].y : e.y) - y0;
      const pts = spline([[x0, y0], [x0 + (tx - x0) * .42, y0 + h * .2], [x0 + (tx - x0) * .86, y0 + h * .58]].concat(e.via ? [[tx, y0 + h * .9], [tx, row[0].y + row[0].h * .9]] : [], [[e.x, e.y]]));
      const t = limb(gF, pts, 4.4 - 2.4 * f, 1, INK); spines(gF, t, pts, R, INK, 4);
      sprout(gF, t, pts, .4 + R() * .12, (R() < .5 ? 1 : -1) * (.7 + R() * .3), 17, 1, 1, R, INK);
      m.kids.push({ at: f * .9, t }); reveals.push({ el: bouton(gF, e.x, e.y, 3, INK), y: F1 });
    });
  }
  const sig = document.createElementNS(NS, 'circle'); sig.setAttribute('r', 5); sig.style.fill = LAP; sig.style.opacity = 0; vine.appendChild(sig); SIG.el = sig;
  // the other blocks: reached when the line reaches their height
  for (const el of els) { const k = el.dataset.a; if (k !== 'li') reveals.push({ el, y: rel(el).y - 40, text: true, block: true }); }
  ready = true; update();
}
function tipNow() {
  const t = tail.getBoundingClientRect(), top = -t.top;
  const maxScroll = document.documentElement.scrollHeight - innerHeight;
  let tip = top + innerHeight * .98;
  const links = tail.querySelectorAll('.fl a'), need = rel(links[links.length - 1]).y + 60;
  tip += Math.max(0, need - tip) * seg(scrollY, maxScroll - 320, maxScroll - 4);
  return RM ? 1e9 : tip;
}
function update() {
  if (!ready) return;
  const tip = tipNow(), top = -tail.getBoundingClientRect().top;
  for (const t of trees) setTree(t.t, seg(tip, t.a, t.b));
  for (const r of reveals) {
    const v = r.text ? seg(tip, r.y, r.y + 60) : (tip >= r.y ? 1 : 0);
    r.el.style.opacity = RM ? 1 : v;
    if (r.text) r.el.style.transform = RM ? '' : `translateY(${(1 - v) * 8}px)`;
  }
  SOMA.el.style.opacity = tip >= SOMA.y - 150 ? 1 : 0;
  // the lapis signal runs along the dendrite into the offer
  const sg = seg(tip, SIG.a, SIG.b), P = SIG.path, idx = Math.min(P.length - 1, Math.floor(sg * (P.length - 1)));
  SIG.el.setAttribute('cx', P[idx][0].toFixed(1)); SIG.el.setAttribute('cy', P[idx][1].toFixed(1));
  SIG.el.style.opacity = sg > 0 && sg < 1 ? 1 : 0;
  offer(seg(tip, SIG.b - 30, SIG.b + 120));
  if (!RM) {
    tail.querySelector('.layer.back').style.transform = `translateY(${(top * .18).toFixed(1)}px)`;
    tail.querySelector('.layer.front').style.transform = `translateY(${(-top * .22).toFixed(1)}px)`;
  }
}
const frame = document.querySelector('#offer .frame rect'), offerEl = document.getElementById('offer');
function offer(o) {
  if (RM) o = 1;
  frame.style.strokeDashoffset = (1 - seg(o, 0, .5)).toFixed(3);
  offerEl.style.setProperty('--st', seg(o, .45, .8).toFixed(3));
}
let tk = false;
addEventListener('scroll', () => { if (!tk) { tk = true; requestAnimationFrame(() => { update(); tk = false; }); } }, { passive: true });
addEventListener('resize', layout);
(document.fonts ? document.fonts.ready : Promise.resolve()).then(layout);
addEventListener('load', layout);
setTimeout(layout, 900);
layout();
}
