# Phone-first version of the Cleophis story: one scrolling column, one ink line down the
# left margin connecting every scene. Reuses the round-4 art (gen.py + build.py helpers).
import json, math, os, random, re, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ns = {'__file__': os.path.join(HERE, 'build_desktop.py')}
src = open(os.path.join(HERE, 'build_desktop.py')).read().split('\nHTML = ')[0]
exec(compile(src, 'build.py', 'exec'), ns)
G = type('G', (), ns)
from gen import neuron, cover, crown, GROUND, INK, SEPIA, LAPIS, OX, CREAM, SERIF, SANS, CORM, ALG, GOLD

pieces = json.load(open(os.path.join(HERE, 'pieces.json')))

# ---------------------------------------------------------------- ring of solid books
RB_W, RADIUS = 96, 172
def ring_html():
    out = []
    n = len(G.RING)
    for i, (key, b) in enumerate(G.RING):
        a = i * 360 / n
        solid = G.book3d(b, RB_W, round(G.THICK[key] * 0.66))
        status = 'Coming soon' if b[2] == 'Coming soon' else 'On the shelf now'
        out.append('<div class="rb" data-t="%s" data-s="%s" style="transform:rotateY(%.1fdeg) translateZ(%dpx)">%s</div>' % (b[0], status, a, RADIUS, solid))
    return ('<div id="ringwrap" aria-hidden="true"><div id="ring"><div id="floor"></div>%s</div></div>'
            '<p id="ringlabel" aria-live="off"><span id="rl-t">Algebra I</span><span id="rl-s">On the shelf now</span></p>') % ''.join(out)

# ---------------------------------------------------------------- the open book
def book_html():
    page = ('<div id="page"><div class="pg-h">Algebra I</div>%s</div>') % G.hand_svg()
    lid = ('<div id="lid"><div class="face front">%s</div><div class="face back"></div></div>') % cover(*ALG, w=314, style='box-shadow:none')
    return '<div id="bookbox"><div id="book">%s%s</div></div>' % (page, lid)

# ---------------------------------------------------------------- the neuron plate
NW, NH, NX, NY = 390, 430, 226, 196
def neuron_html():
    R = random.Random(5)
    field = ''.join(neuron(x, y, s, 700 + k, SEPIA, .55, spines=False) for k, (x, y, s) in enumerate(
        [(40, 70, .55), (360, 40, .5), (26, 360, .6), (370, 330, .55), (120, 420, .45)]))
    return ('<div id="nbox" aria-hidden="true"><svg id="nsvg" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid meet">'
            '<defs><mask id="nm" maskUnits="userSpaceOnUse" x="-200" y="-200" width="800" height="900"><circle id="nmc" cx="%d" cy="%d" r="0" fill="#fff"></circle></mask>'
            '<mask id="fm" maskUnits="userSpaceOnUse" x="-200" y="-200" width="800" height="900"><circle id="fmc" cx="%d" cy="%d" r="0" fill="#fff"></circle></mask></defs>'
            '<g mask="url(#fm)" opacity=".8">%s</g><g mask="url(#nm)">%s</g></svg></div>') % (
        NW, NH, NX, NY, NX, NY, field, neuron(NX, NY, 1.45, G.SEED, INK, 1, spines=True, axon=False))

# ---------------------------------------------------------------- the desk
DX0, DY0, DW, DH = 600, 520, 800, 380
def desk_html():
    lap = G.laptop_html().replace('left:936px;top:568px', 'left:%dpx;top:%dpx' % (936 - DX0, 568 - DY0))
    svg = ('<svg aria-hidden="true" width="%d" height="%d" viewBox="%d %d %d %d" style="position:absolute;left:0;top:0;overflow:visible">%s%s</svg>') % (
        DW, DH, DX0, DY0, DW, DH, G.DESK_SVG.replace('style="opacity:0"', ''), pieces['still'])
    return ('<div id="deskbox" role="img" aria-label="A laptop running Cleophis on a wooden desk, beside a leather book titled Cleophis, Queen of Massaga, and a clay jar of scrolls.">'
            '<div id="deskscene">%s%s</div></div><div class="dissolve" aria-hidden="true"></div>') % (svg, lap)

def bg(seed, s, op=.5):
    return '<svg aria-hidden="true" viewBox="0 0 300 320">%s</svg>' % neuron(150, 190, s, seed, SEPIA, op, spines=False)

PRICE_ITEMS = ['Unlimited questions, day or night', 'Works fully offline', 'Nothing leaves your device', 'One price for the whole family']
LINKS = [('Download', 'https://cleophis.com/download'), ('Feedback', 'https://cleophis.com/feedback'), ('Privacy', 'https://cleophis.com/privacy'),
         ('For co-ops', 'https://cleophis.com/co-ops'), ('For investors', 'https://cleophis.com/investors'), ('Have a code?', 'https://cleophis.com/download#code'),
         ('hello@cleophis.com', 'mailto:hello@cleophis.com')]

BODY = '''
<header class="nav" id="nav"><a class="brand" href="#top">%(crown)s<span>Cleophis</span></a><a class="btn sm" href="#get">$5 founding</a></header>
<main id="top">
<svg id="line" aria-hidden="true"></svg>
<section class="blk hero g" id="b1">
  <h1>A tutor that lives on your family&#8217;s shelf.</h1>
  <p>Cleophis is a library of subject tutors that runs on your own computer. Algebra I is on the shelf today, with more subjects on the way.</p>
  <div class="cta"><a class="btn" href="https://cleophis.com/download">Download for Windows</a><span>$5 a month for founding families. Works offline.</span></div>
</section>
<section id="shelf" aria-label="Subjects">%(ring)s</section>
<section class="blk g" id="b2"><h2>It explains.<br>It waits.<br>It asks.</h2>
  <p>Cleophis works through each problem step by step, as many times as it takes, until your student reaches the answer on their own.</p></section>
%(book)s
<section class="blk g" id="b3"><h2>A whole tutor, small enough to keep.</h2>
  <p>The AI is downloaded, not streamed. It runs on the computer in front of your student, even with the Wi-Fi off.</p></section>
%(neuron)s
%(desk)s
<section class="blk g" id="b4"><h2>Nothing leaves the house.</h2>
  <p>Questions, homework and conversations stay on your own device. No tracking, no usage reports.</p>
  <p class="why">The name comes from Cleophis, the queen who defended Massaga and kept her throne.</p></section>
<section class="blk price" id="get">
  <div class="bgn" aria-hidden="true" style="right:-120px;top:-40px">%(bg1)s</div>
  <h2 class="g">Tutoring, without the tutoring bill.</h2>
  <div class="found g" id="offer"><svg class="frame" aria-hidden="true"><rect x="1" y="1" width="99%%" height="98%%" rx="6" pathLength="1"></rect></svg>
    <div class="found-k">Founding families</div>
    <div class="big"><span class="was"><span class="sr">Regular price </span>$10</span><b><span class="sr">Founding price </span>$5</b><span class="per">a month, for as long as you stay subscribed</span></div>
    <p>For the first 100 families to subscribe. Applied automatically in the app, nothing to enter.</p></div>
  <div class="cta g"><a class="btn" href="https://cleophis.com/download">Download for Windows</a><span>Free to install. You pay in the app when you pick your first subject.</span></div>
  <ul class="pr">%(items)s</ul>
  <p class="note g">After the first 100 families, Cleophis is $10 a month, everything included. A human tutor runs about $60 an hour.</p>
</section>
<footer class="foot">
  <div class="bgn" aria-hidden="true" style="left:-150px;top:-60px">%(bg2)s</div>
  <nav aria-label="Footer" class="fl">%(links)s</nav>
  <div class="fb g"><a class="brand" href="#top">%(crown)s<span>Cleophis</span></a><div class="small">Downloaded, not streamed.</div><div class="small">&#169; 2026 Cleophis</div></div>
</footer>
</main>
'''

CSS = '''
:root{--g:%(g)s;--ink:%(ink)s;--ink2:#3B332B;--sep:%(sep)s;--lap:%(lap)s;--cream:%(cream)s;--desk:#D7BB87;--gut:22px;--pl:48px}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:64px;-webkit-text-size-adjust:100%%}
body{margin:0;background:var(--g);color:var(--ink);font:17px/1.55 %(sans)s;overflow-x:clip;-webkit-font-smoothing:antialiased}
a{color:var(--ink);text-underline-offset:3px;text-decoration-color:rgba(28,24,20,.35)}
a:focus-visible,button:focus-visible{outline:3px solid var(--lap);outline-offset:2px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.nav{position:fixed;top:0;left:0;right:0;z-index:20;height:56px;padding:0 16px;display:flex;align-items:center;justify-content:space-between;background:var(--g);border-bottom:1px solid transparent;transition:border-color .3s}
.nav.sc{border-bottom-color:rgba(138,97,54,.35)}
.brand{display:inline-flex;align-items:center;gap:9px;text-decoration:none;color:var(--ink);font:600 21px %(serif)s}
.brand svg{width:28px;height:28px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 22px;border-radius:4px;background:var(--lap);color:var(--cream)!important;font-weight:600;text-decoration:none;white-space:nowrap}
.btn.sm{min-height:38px;padding:0 14px;font-size:15px}
main{position:relative;padding-top:56px;overflow:hidden}
#line{position:absolute;left:0;top:0;z-index:1;overflow:visible;pointer-events:none}
.blk{position:relative;z-index:2;padding:0 20px 0 var(--pl)}
h1,.blk h2{margin:0;font-family:%(corm)s;font-weight:500;letter-spacing:-.005em;text-wrap:balance}
h1{font-size:clamp(42px,12vw,54px);line-height:1.0}
.blk h2{font-size:clamp(36px,10.4vw,46px);line-height:1.02}
.blk p{margin:16px 0 0;font-size:18px;color:var(--ink2);text-wrap:pretty}
.hero{padding-top:26px}
.cta{display:flex;flex-direction:column;align-items:flex-start;gap:10px;margin-top:24px}
.cta span{font-size:15px;color:var(--ink2)}
.why{font:italic 500 21px/1.35 %(corm)s!important;color:var(--ink2)}
/* ring */
#shelf{position:relative;z-index:2;margin-top:28px;height:calc(250px * var(--rs,1) + 80px)}
#ringwrap{position:relative;height:calc(250px * var(--rs,1));perspective:900px;perspective-origin:50%% -30%%}
#ring{position:absolute;left:50%%;top:22px;width:0;height:0;transform-style:preserve-3d;will-change:transform}
.rb{position:absolute;left:-48px;top:0;width:96px;height:134px;transform-style:preserve-3d}
.b3{position:relative;transform-style:preserve-3d}
.f{position:absolute;left:0;top:0;width:100%%;height:100%%;backface-visibility:hidden;-webkit-backface-visibility:hidden;opacity:var(--o,1)}
.bk{border-radius:4px 2px 2px 4px;box-shadow:inset -9px 0 0 rgba(0,0,0,.2)}
.sp{display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:12%% 0;overflow:hidden}
.sp i{display:block;width:100%%;height:4px;border-top:1px solid rgba(232,201,138,.55);border-bottom:1px solid rgba(232,201,138,.55)}
.sp span{writing-mode:vertical-rl;font-family:%(serif)s;color:%(gold)s;white-space:nowrap;letter-spacing:.02em}
.bt{box-shadow:inset 0 0 0 999px rgba(0,0,0,.3)}
#floor{position:absolute;left:-%(fr)dpx;top:-%(fr)dpx;width:%(fd)dpx;height:%(fd)dpx;border:1.5px solid var(--sep);border-radius:50%%;transform:translateY(134px) rotateX(90deg)}
#ringlabel{margin:6px 0 0;display:flex;flex-direction:column;align-items:center;gap:0;text-align:center}
#rl-t{font:500 26px/1.15 %(corm)s}
#rl-s{font-size:14px;color:var(--ink2)}
/* book */
#bookbox{position:relative;z-index:2;margin:30px 0 0 var(--pl);width:calc(314px * var(--bk,1));height:calc(440px * var(--bk,1))}
#book{position:absolute;left:0;top:0;width:314px;height:440px;transform-origin:0 0;transform:scale(var(--bk,1));perspective:1600px}
#page{position:absolute;inset:0;background:#F3E6C8;border-radius:0 3px 3px 0;box-shadow:1px 1px 0 #E6D3AC,3px 3px 0 #DCC79C,5px 5px 0 #CFB98C,6px 7px 0 #BFA77A,0 22px 34px -10px rgba(28,24,20,.35);background-image:linear-gradient(to right, rgba(90,60,20,.2), rgba(90,60,20,0) 30px)}
.pg-h{position:absolute;left:26px;top:16px;font:14px %(serif)s}
#lid{position:absolute;inset:0;transform-origin:0 50%%;transform-style:preserve-3d;will-change:transform}
.face{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden}
.face.back{transform:rotateY(180deg);background:#E7D3A6;border-radius:3px 0 0 3px;box-shadow:inset 0 0 0 10px #E0C99A}
/* neuron + desk */
#nbox{position:relative;z-index:0;margin-top:6px}
#nsvg{display:block;width:100%%;height:auto}
#deskbox{position:relative;z-index:2;height:calc(%(dh)dpx * var(--dk,1));overflow:visible}
#deskscene{position:absolute;left:0;top:0;width:%(dw)dpx;height:%(dh)dpx;transform-origin:0 0;transform:scale(var(--dk,1))}
#deskscene::before{content:"";position:absolute;left:-2000px;right:-2000px;top:%(desktop)dpx;bottom:0;background:var(--desk)}
.dissolve{height:70px;background:linear-gradient(var(--desk),var(--g))}
#b4{margin-top:18px}
/* price */
.price{margin-top:70px}
.bgn{position:absolute;width:300px;height:320px;opacity:.6;z-index:-1;pointer-events:none}
.bgn svg{width:100%%;height:100%%}
.found{position:relative;margin:24px 0 0;padding:22px 20px 18px;background:#EFDDB6;border-radius:6px}
.found .frame{position:absolute;inset:0;width:100%%;height:100%%;overflow:visible;pointer-events:none}
.found .frame rect{fill:none;stroke:var(--lap);stroke-width:1.6;stroke-dasharray:1 1;stroke-dashoffset:0}
.found-k{font:600 20px/1.2 %(serif)s;color:var(--lap)}
.found p{margin:8px 0 0;font-size:16px}
.big{display:flex;align-items:baseline;flex-wrap:wrap;gap:2px 14px;margin:8px 0 2px;font-family:%(serif)s}
.big b{font-weight:600;font-size:76px;line-height:1;color:var(--lap);letter-spacing:-.02em}
.was{position:relative;font-size:36px;line-height:1}
.was::after{content:"";position:absolute;left:-4px;right:-4px;top:54%%;height:2.5px;background:%(ox)s;transform:rotate(-8deg) scaleX(var(--st,1));transform-origin:left center}
.per{flex-basis:100%%;font:600 16px %(sans)s;color:var(--ink2)}
.price .cta{margin-top:22px}
.pr{list-style:none;margin:34px 0 0;padding:0}
.pr li{position:relative;padding:8px 0 8px 8px;margin-bottom:22px;font-size:18px}
.note{font-size:16px!important}
.foot{position:relative;z-index:2;padding:120px 20px 56px var(--pl);display:flex;flex-direction:column;gap:36px}
.fl{display:flex;flex-direction:column;gap:14px}
.fl a{font-size:16px;align-self:flex-start;padding:2px 0}
.fb{display:flex;flex-direction:column;gap:2px}
.small{font-size:14px;color:var(--ink2)}
/* motion */
.grow .g{opacity:0;transform:translateY(10px)}
@media (min-width:600px){:root{--pl:64px}.blk{padding-right:48px;max-width:640px}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
''' % dict(g=GROUND, ink=INK, sep=SEPIA, lap=LAPIS, cream=CREAM, sans=SANS, serif=SERIF, corm=CORM, gold=GOLD, ox=OX,
           fr=RADIUS + 52, fd=2 * (RADIUS + 52), dw=DW, dh=DH, desktop=812 - DY0)

JS = r'''
{
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const main = $('main'), svg = $('#line'), root = document.documentElement;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const seg = (v, a, b) => clamp((v - a) / (b - a));
const lerp = (a, b, t) => a + (b - a) * t;
const eIO = t => t < .5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2;
const NS = 'http://www.w3.org/2000/svg', INK = '#1C1814', LAP = '#123C69', SEP = '#8A6136';
if (!RM) main.classList.add('grow');
__TREE__
function rel(el) { const m = main.getBoundingClientRect(), r = el.getBoundingClientRect(); return { x: r.left - m.left, y: r.top - m.top, w: r.width, h: r.height }; }
// progress as an element's top travels from a*vh to b*vh
function vp(el, a, b) { const t = el.getBoundingClientRect().top, H = innerHeight; return clamp((H * a - t) / (H * (a - b))); }

const books = $$('.rb'), ring = $('#ring'), lid = $('#lid'), front = $('#lid .front'), back = $('#lid .back');
const hrects = $$('#page .hrect'), app = $('#app'), nmc = $('#nmc'), fmc = $('#fmc');
const frame = $('#offer .frame rect'), offerEl = $('#offer');
let trees = [], reveals = [], A = {}, ready = false, lastW = 0, SIG = null;

function sizes() {
  const W = innerWidth;
  root.style.setProperty('--rs', Math.min(1, (W - 8) / 470).toFixed(3));
  ring.style.scale = Math.min(1, (W - 8) / 470).toFixed(3);
  const pl = parseFloat(getComputedStyle(root).getPropertyValue('--pl')) || 48;
  root.style.setProperty('--bk', Math.min(1.15, (W - pl - 26) / 314).toFixed(3));
  root.style.setProperty('--dk', (W / 800).toFixed(4));
}
function build() {
  sizes();
  const W = main.offsetWidth, H = main.offsetHeight;
  svg.setAttribute('width', W); svg.setAttribute('height', H); svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
  svg.innerHTML = ''; trees = []; reveals = [];
  const R = rng(11), GX = 22;
  const grp = () => { const g = document.createElementNS(NS, 'g'); svg.appendChild(g); return g; };
  const add = (g, pts, w0, w1, depth, a, b, spines = false, maxF = .6, color = INK) => trees.push({ t: tree(g, pts, w0, w1, depth, R, color, spines, maxF), a, b });

  const shelf = rel($('#ringwrap')), label = rel($('#ringlabel')), book = rel($('#bookbox')), nb = rel($('#nsvg'));
  const desk = rel($('#deskscene')), dk = desk.w / 800, b4 = rel($('#b4'));
  const k = nb.w / 390, SX = nb.x + 226 * k, SY = nb.y + 196 * k;
  const lap = rel($('#laptop')), LX = lap.x + lap.w / 2, LT = lap.y + 2, LB = lap.y + lap.h - 2;
  A = { SY, LT, nbTop: nb.y };

  // 0. the shelf thread under the ring
  const fy = shelf.y + shelf.h - 6;
  const g0 = grp();
  add(g0, wline(-10, fy, W + 10, fy, 2, R, 30), 1.3, 1.3, 0, fy - 420, fy - 160, false, .6, SEP);
  // 1. down the margin from the shelf into the book's spine
  const g1 = grp();
  const s1 = wline(GX, fy, GX, book.y + 14, 4, R, 26).concat([[book.x - 3, book.y + 26]]);
  add(g1, s1, 1.6, 1.8, 1, fy - 160, book.y + 30, true, .5);
  // 2. out of the book's foot, down the margin, swinging in as the apical dendrite of the neuron
  const g2 = grp();
  const top2 = book.y + book.h - 20;
  const s2 = [[book.x - 3, top2]].concat(wline(GX, top2 + 40, GX + 6, SY - 150, 5, R, 28));
  add(g2, s2, 1.8, 2.0, 1, top2 - 40, SY - 150, true, .45);
  const ap = wline(GX + 6, SY - 150, SX - 2, SY - 10, 10, R, 18);
  add(g2, ap, 2.0, 3.6, 2, SY - 170, SY - 20, true, .7);
  // 3. the axon: from the cell body straight down onto the laptop
  const g3 = grp();
  const ax = wline(SX, SY + 12, LX, LT - 2, 6, R, 22);
  add(g3, ax, 1.7, 1.3, 0, SY, LT);
  for (const dx of [-42, -21, 0, 21, 42].map(v => v * .49)) {
    const end = [LX + dx * dk / .49, LT + 11 * dk / .49];
    add(g3, wline(LX, LT - 2, end[0], end[1], 1.5, R, 6), 1.0, .8, 0, LT - 10, LT + 30);
    reveals.push({ el: bouton(g3, end[0], end[1], 2.4, INK), y: LT + 30 });
  }
  // 4. from the laptop base, along the desk and down the margin past the last words
  const g4 = grp();
  const offer = rel($('#offer'));
  const QY = offer.y + offer.h * .42;
  const s4 = wline(LX, LB, GX + 40, LB + 70, 6, R, 20).concat(wline(GX + 40, LB + 70, GX, b4.y + 30, 3, R, 20).slice(1), wline(GX, b4.y + 30, GX, QY - 120, 4, R, 26).slice(1));
  add(g4, s4, 2.6, 2.2, 0, LB - 20, QY - 120);
  // 5. the second neuron beside the offer
  const g5 = grp();
  const ap2 = wline(GX, QY - 6, GX + 3, QY - 122, 3, R, 14);
  add(g5, ap2.slice().reverse(), 1.4, 3.2, 2, QY - 150, QY - 70, true);
  const soma = document.createElementNS(NS, 'path'); soma.setAttribute('d', somaPath(GX, QY, 9, R)); soma.style.fill = INK; soma.style.opacity = 0; g5.appendChild(soma);
  reveals.push({ el: soma, y: QY - 60 });
  const tx = offer.x - 1;
  const od = wline(GX, QY, tx, QY, 3, R, 8);
  add(g5, od, 3.2, 1.8, 0, QY - 60, QY - 10);
  for (const dy of [-20, -7, 7, 20]) {
    const end = [tx, QY + dy];
    add(g5, wline(od[od.length - 2][0], od[od.length - 2][1], end[0], end[1], 1, R, 6), 1.1, .8, 0, QY - 10, QY + 30);
    reveals.push({ el: bouton(g5, end[0] + 1, end[1], 2.4, LAP), y: QY + 30 });
  }
  SIG = { path: wline(GX, QY - 120, GX, QY, 1, R, 6).concat(od.slice(1)), a: QY - 160, b: QY + 30 };
  // 6. the trunk down the margin with a branch to each benefit, then roots into the footer links
  const links = $$('.fl a').map(rel), lis = $$('.pr li');
  const TE = links[0].y - 70;
  const g6 = grp();
  add(g6, wline(GX, QY + 10, GX, TE, 4, R, 30), 2.6, 2.0, 0, QY, TE);
  lis.forEach((li, i) => {
    const r = rel(li), ey = r.y + r.h / 2, ry = ey - 30;
    add(g6, wline(GX, ry, r.x - 6, ey, 4, R, 10), 2.0, 1.0, 1, ry - 30, ey, true, .5);
    reveals.push({ el: bouton(g6, r.x - 6, ey, 2.8, INK), y: ey });
    reveals.push({ el: li, y: ry - 10, text: true });
  });
  links.forEach((l, j) => {
    const ey = l.y + l.h / 2;
    add(g6, wline(GX, TE, l.x - 8, ey, 5, R, 12), 1.8, .9, j < 2 ? 1 : 0, TE - 10 + j * 8, ey + 20, true, .5);
    reveals.push({ el: bouton(g6, l.x - 8, ey, 2.4, INK), y: ey + 20 });
  });
  const sig = document.createElementNS(NS, 'circle'); sig.setAttribute('r', 4.5); sig.style.fill = LAP; sig.style.opacity = 0; svg.appendChild(sig); SIG.el = sig;
  for (const el of $$('.g')) if (!el.matches('.pr li')) reveals.push({ el, y: rel(el).y + 10, text: true });
  ready = true; update();
}
function tipNow() {
  if (RM) return 1e9;
  const top = -main.getBoundingClientRect().top, max = root.scrollHeight - innerHeight;
  let tip = top + innerHeight * .78;
  const end = main.offsetHeight;
  return tip + Math.max(0, end - tip) * seg(scrollY, max - 260, max - 4);
}
function update() {
  if (!ready) return;
  const tip = tipNow();
  for (const t of trees) setTree(t.t, seg(tip, t.a, t.b));
  for (const r of reveals) {
    const v = r.text ? seg(tip, r.y, r.y + 70) : (tip >= r.y ? 1 : 0);
    r.el.style.opacity = RM ? 1 : v;
    if (r.text) r.el.style.transform = RM ? '' : `translateY(${((1 - v) * 10).toFixed(1)}px)`;
  }
  // the ring turns until Algebra I faces you
  const rp = RM ? 1 : vp($('#shelf'), .9, .12);
  const rot = (1 - eIO(rp)) * -300;
  ring.style.transform = `rotateX(-8deg) rotateY(${rot.toFixed(2)}deg)`;
  const n = books.length, fi = ((Math.round(-rot / 60) % n) + n) % n;
  if (fi !== update.fi) { update.fi = fi; $('#rl-t').textContent = books[fi].dataset.t; $('#rl-s').textContent = books[fi].dataset.s; }
  // the book opens, then the pencil and the tutor's pen write in it
  const op = RM ? 1 : vp($('#bookbox'), .55, .22);
  const ang = -172 * eIO(op);
  lid.style.transform = `rotateY(${ang.toFixed(2)}deg)`;
  const fade = 1 - seg(-ang, 110, 165);
  front.style.opacity = fade; back.style.opacity = fade;
  lid.style.visibility = fade <= 0.001 ? 'hidden' : 'visible';
  const hp = (RM ? 1 : vp($('#bookbox'), .24, -.28)) * hrects.length;
  hrects.forEach((r, i) => r.setAttribute('width', (r.dataset.w * clamp(hp - i)).toFixed(1)));
  // the neuron stains in from its cell body as the line reaches it
  const nk = $('#nsvg').getBoundingClientRect().width / 390;
  nmc.setAttribute('r', (330 * seg(tip, A.SY - 190, A.SY + 150 * nk)).toFixed(1));
  fmc.setAttribute('r', (380 * seg(tip, A.nbTop - 80, A.SY + 260 * nk)).toFixed(1));
  app.style.opacity = seg(tip, A.LT + 20, A.LT + 110);
  // the lapis signal runs down into the offer, which draws its frame and strikes the old price
  const sg = seg(tip, SIG.a, SIG.b), P = SIG.path, ix = Math.min(P.length - 1, Math.floor(sg * (P.length - 1)));
  SIG.el.setAttribute('cx', P[ix][0].toFixed(1)); SIG.el.setAttribute('cy', P[ix][1].toFixed(1));
  SIG.el.style.opacity = sg > 0 && sg < 1 ? 1 : 0;
  const o = RM ? 1 : seg(tip, SIG.b - 20, SIG.b + 140);
  frame.style.strokeDashoffset = (1 - seg(o, 0, .5)).toFixed(3);
  offerEl.style.setProperty('--st', seg(o, .45, .85).toFixed(3));
  $('#nav').classList.toggle('sc', scrollY > 8);
}
let tk = false;
addEventListener('scroll', () => { if (!tk) { tk = true; requestAnimationFrame(() => { update(); tk = false; }); } }, { passive: true });
// rebuild only when the width changes (phone toolbars change the height while scrolling)
addEventListener('resize', () => { if (innerWidth !== lastW) { lastW = innerWidth; build(); } else update(); });
(document.fonts ? document.fonts.ready : Promise.resolve()).then(build);
addEventListener('load', build);
lastW = innerWidth; sizes(); build();
}
'''
tail_js = open(os.path.join(HERE, 'tail.js')).read()
helpers = tail_js[tail_js.index('function rng'):tail_js.index('let AX')]
helpers = helpers.replace("else s.p.style.strokeDashoffset = (s.L * (1 - f)).toFixed(1);", "else { s.p.style.strokeDashoffset = (s.L * (1 - f)).toFixed(1); s.p.style.visibility = f > 0 ? 'visible' : 'hidden'; }")
assert 'visibility' in helpers
JS = JS.replace('__TREE__', helpers)

FONTS = G.FONTS
HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="%(g)s">
<title>Cleophis, phone</title>
%(fonts)s
<style>%(css)s</style>
</head>
<body>%(body)s
<script>%(js)s</script>
</body>
</html>''' % dict(g=GROUND, fonts=FONTS, css=CSS, js=JS, body=BODY % dict(
    crown=crown(), ring=ring_html(), book=book_html(), neuron=neuron_html(), desk=desk_html(),
    bg1=bg(901, .9), bg2=bg(902, 1.0),
    items=''.join('<li>%s</li>' % x for x in PRICE_ITEMS),
    links=''.join('<a class="g" href="%s">%s</a>' % (h, t) for t, h in LINKS)))

open(os.path.join(tempfile.gettempdir(), 'cleophis-phone-preview.html'), 'w').write(HTML)
# local test copy with fonts from disk
F = os.environ.get('FONTSOURCE', '').rstrip('/') + '/'
ff = ''.join("@font-face{font-family:'%s';font-weight:%s;font-style:%s;src:url(file://%s)}" % x for x in [
    ('Cormorant Garamond', 500, 'normal', F + 'cormorant-garamond/files/cormorant-garamond-latin-500-normal.woff2'),
    ('Cormorant Garamond', 500, 'italic', F + 'cormorant-garamond/files/cormorant-garamond-latin-500-italic.woff2'),
    ('Source Sans 3', 400, 'normal', F + 'source-sans-3/files/source-sans-3-latin-400-normal.woff2'),
    ('Source Sans 3', 600, 'normal', F + 'source-sans-3/files/source-sans-3-latin-600-normal.woff2'),
    ('Source Serif 4', 400, 'normal', F + 'source-serif-4/files/source-serif-4-latin-400-normal.woff2'),
    ('Source Serif 4', 600, 'normal', F + 'source-serif-4/files/source-serif-4-latin-600-normal.woff2'),
    ('Inter', 600, 'normal', F + 'inter/files/inter-latin-600-normal.woff2')])
open(os.path.join(tempfile.gettempdir(), 'cleophis-phone-test.html'), 'w').write(HTML.replace(FONTS, '<style>%s</style>' % ff))
print(len(HTML))
