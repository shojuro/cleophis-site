import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen
from gen import neuron, Pen, cover, crown, shade, f, GROUND, INK, SEPIA, LAPIS, OX, GOLD, CREAM, CLOTH_BROWN, CLOTH_DARK, SERIF, SANS, CORM, ALG, HIS

DESK = '#D7BC88'
FOCUS = (1231, 330)      # plate neuron in stage coords
PLATE = (157, 200)       # plate neuron in page coords
PAGE_W, PAGE_H = 314, 440
SPREAD_X, SPREAD_Y = 760, 130   # left page origin; right page starts at 1074
PLATE_S, FOCUS_S = 1.15, 2.0
SEED = 23

# ------------------------------------------------------------------ art
def dendrite(x, y, a, L, w, d, R, pen, spines=True):
    pts = [(x, y)]
    for _ in range(4):
        a += R.uniform(-0.22, 0.22)
        x += math.cos(a) * L / 4
        y += math.sin(a) * L / 4
        pts.append((x, y))
    pen.add(w, pts)
    if spines and d <= 2:
        for (px, py) in pts[1:-1]:
            if R.random() < 0.6:
                sa = a + (math.pi / 2 if R.random() < 0.5 else -math.pi / 2)
                pen.add(0.5, [(px, py), (px + math.cos(sa) * 3, py + math.sin(sa) * 3)])
    if d > 0:
        for k in (-1, 1):
            dendrite(x, y, a + k * R.uniform(0.3, 0.6), L * R.uniform(0.6, 0.75), max(0.5, w * 0.7), d - 1, R, pen, spines)

def sprouts(y=640):
    out = []
    R = random.Random(7)
    xs = [int(30 + k * 58 + R.uniform(-18, 18)) for k in range(24)]
    for i, x in enumerate(xs):
        pen = Pen()
        up = R.random() < 0.7
        a = (-math.pi / 2 if up else math.pi / 2) + R.uniform(-0.7, 0.7)
        L = R.uniform(18, 34) if (i % 4) else R.uniform(36, 52)
        dendrite(x, y, a, L, 0.9, 2 if L < 34 else 3, R, pen)
        out.append('<g class="sprout" data-x="%d" style="transform-origin:%dpx %dpx">%s</g>' % (x, x, y, pen.svg(INK)))
    return ''.join(out)

def field(layer, n, seed, s_rng, color, op, exclude):
    R = random.Random(seed)
    placed, out, tries = [], [], 0
    while len(placed) < n and tries < 5000:
        tries += 1
        x, y = R.uniform(-40, 1480), R.uniform(140, 900)
        ex0, ey0, ex1, ey1 = exclude
        if ex0 - 40 <= x <= ex1 + 40 and ey0 - 140 <= y <= ey1 + 60:
            continue
        if math.hypot(x - FOCUS[0], y - FOCUS[1]) < 170:
            continue
        if any(math.hypot(x - a, y - b) < 150 for a, b in placed):
            continue
        placed.append((x, y))
    for k, (x, y) in enumerate(placed):
        s = R.uniform(*s_rng)
        out.append(neuron(x, y, s, seed * 100 + k, color, op, spines=(layer == 'near')))
    return '<g id="f-%s" class="field">%s</g>' % (layer, ''.join(out))

def axon_path():
    # from focus soma down to the top of the laptop screen, wavering like Cajal's ink
    x0, y0 = FOCUS[0], FOCUS[1] + 10
    return 'M%d %d C%d %d %d %d %d %d' % (x0, y0, x0 - 4, y0 + 90, 1170, 476, 1166, 546)

def terminal_arbor():
    R = random.Random(41)
    pen = Pen()
    dots = []
    ends = [(1124, 572), (1145, 569), (1166, 568), (1187, 569), (1208, 572)]
    for ex, ey in ends:
        mx, my = 1166 + (ex - 1166) * 0.45, 557 + R.uniform(-3, 3)
        pen.add(0.9, [(1166, 544), (mx, my), (ex, ey)])
        dots.append('<circle cx="%d" cy="%d" r="2.6"></circle>' % (ex, ey))
    return pen.svg(INK) + '<g style="fill:%s">%s</g>' % (INK, ''.join(dots))

# ------------------------------------------------------------------ html pieces
def outline_cover(title, w):
    h = round(w * 1.4)
    return ('<div class="cv" style="width:%dpx;height:%dpx;border:1px solid %s;border-radius:2px 4px 4px 2px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;text-align:center;padding:0 10px">'
            '<span style="font-family:%s;font-size:15px;line-height:1.2;color:%s">%s</span>'
            '<span style="width:22px;height:1px;background:%s"></span>'
            '<span style="font-family:%s;font-size:12px;color:%s">Coming soon</span></div>') % (w, h, SEPIA, SERIF, INK, title, SEPIA, SANS, INK)

def keyboard_svg():
    # keyboard deck seen slightly from above: trapezoid with key rows and a trackpad
    rows = []
    for r in range(4):
        t0, t1 = 0.12 + r * 0.17, 0.12 + r * 0.17 + 0.12
        y0, y1 = 6 + t0 * 52, 6 + t1 * 52
        wtop = 420 + 80 * t0
        x0 = 250 - wtop / 2 + 26
        usable = wtop - 52
        n = 14
        kw = usable / n
        for k in range(n):
            rows.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="1.5"></rect>' % (x0 + k * kw + 1.2, y0, kw - 2.4, y1 - y0))
    return ('<svg aria-hidden="true" width="460" height="60" viewBox="0 0 500 66" style="display:block">'
            '<path d="M40 0 L460 0 L500 58 Q500 66 492 66 L8 66 Q0 66 0 58 Z" style="fill:#3A2E24"></path>'
            '<g style="fill:#2A211A">' + ''.join(rows) + '</g>'
            '<rect x="200" y="48" width="100" height="14" rx="2" style="fill:#463829"></rect></svg>')

def laptop_html():
    W, H = 384, 240
    # only subjects people can use now get a bound book; the rest are outlines
    ghost = lambda t: '<div style="flex:none;box-sizing:border-box;width:78px;height:109px;margin-right:12px;border:1px solid #6E5A40;border-radius:2px 3px 3px 2px;display:flex;align-items:center;justify-content:center;text-align:center;font-family:%s;font-size:11px;line-height:1.3;color:#C9B48E">%s</div>' % (SERIF, t)
    covers = cover(*ALG, w=78, style='margin-right:12px') + ghost('Pre-Algebra') + ghost('US History')
    app = ('<div id="app" style="position:absolute;inset:0;opacity:0">'
           '<div style="height:30px;display:flex;align-items:center;justify-content:space-between;padding:0 16px;border-bottom:1px solid #2A3240">'
           '<span style="font-family:%s;font-weight:600;font-size:13px;color:%s">Cleophis</span>'
           '<span style="font-family:%s;font-size:11px;color:#C9D2DE;display:flex;align-items:center;gap:6px"><span style="width:6px;height:6px;border-radius:50%%;background:#6FBF8E"></span>Works offline</span></div>'
           '<div style="padding:18px 24px 0"><div style="font-family:%s;font-size:15px;color:%s;margin-bottom:12px">Your library</div>'
           '<div style="display:flex;align-items:flex-end;padding-bottom:5px;border-bottom:3px solid #3A3128">%s</div></div></div>') % (SERIF, CREAM, SANS, SERIF, CREAM, covers)
    return ('<div id="laptop" style="position:absolute;left:936px;top:568px;width:460px">'
            '<div style="position:relative;margin:0 auto;width:%dpx;height:%dpx;box-sizing:border-box;border:11px solid %s;border-bottom-width:14px;border-radius:14px 14px 4px 4px;background:#0F141B;overflow:hidden">%s</div>'
            '%s</div>') % (W, H, INK, app, keyboard_svg())

def book_html():
    steps = ''.join('<div style="font-family:%s;font-size:%spx;line-height:1.55;color:%s">%s</div>' % (SERIF, sz, INK, s) for s, sz in [
        ('2x + 5 = 17', '24'), ('2x + 5 &#8722; 5 = 17 &#8722; 5', '18'), ('2x = 12', '18'), ('x = 6', '24')])
    chat = ''.join('<div class="msg %s">%s</div>' % (who, t) for who, t in CHAT)
    left = ('<div style="position:absolute;inset:0;background:#F3E6C8;border-radius:3px 0 0 3px;'
            'background-image:linear-gradient(to left, rgba(90,60,20,0.18), rgba(90,60,20,0) 34px)">'
            '<div style="position:absolute;left:26px;top:16px;font-family:%s;font-size:14px;color:%s">Algebra I</div>%s</div>') % (SERIF, INK, hand_svg())
    plate = ('<div id="page-r" style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;background:#F6EBD2;border-radius:0 3px 3px 0;'
             'background-image:linear-gradient(to right, rgba(90,60,20,0.2), rgba(90,60,20,0) 34px);box-shadow:0 18px 30px rgba(28,24,20,0.22)">'
             '<svg aria-hidden="true" width="%d" height="%d" viewBox="0 0 %d %d" style="position:absolute;left:0;top:0">%s</svg>'
             '<div style="position:absolute;left:0;right:0;bottom:16px;text-align:center;font-family:%s;font-style:italic;font-size:14px;color:%s">Fig. 1. A question, traveling</div></div>') % (
        PAGE_W, 0, PAGE_W, PAGE_H, PAGE_W, PAGE_H, PAGE_W, PAGE_H, neuron(PLATE[0], PLATE[1], PLATE_S, SEED), SERIF, INK)
    front = '<div class="face front">' + cover(*ALG, w=PAGE_W, style='box-shadow:none') + '</div>'
    back = '<div class="face back">' + left + '</div>'
    return ('<div id="book" style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx">%s'
            '<div id="lid" style="position:absolute;left:%dpx;top:0;width:%dpx;height:%dpx">%s%s</div></div>') % (
        SPREAD_X, SPREAD_Y, PAGE_W * 2, PAGE_H, plate, PAGE_W, PAGE_W, PAGE_H, front, back)

from HersheyFonts import HersheyFonts
PENCIL = '#4A433B'
HAND = [  # (text, x, baseline y, size, font, who)
    ('2x + 5 = 17', 26, 72, 21, 'futural', 's'), ('help?', 204, 72, 15, 'futural', 's'),
    ('What would you undo first?', 30, 112, 15, 'scripts', 't'),
    ('2x + 5 - 5 = 17 - 5', 26, 156, 19, 'futural', 's'), ('2x = 12', 26, 192, 21, 'futural', 's'),
    ('Good. And next?', 150, 228, 15, 'scripts', 't'),
    ('x = 24', 26, 270, 21, 'futural', 's'), ('x = 12 / 2 = 6', 26, 310, 21, 'futural', 's'),
    ('Yes. You did that yourself.', 30, 358, 15, 'scripts', 't')]
def hand_svg():
    R = random.Random(11)
    defs, body = [], []
    for i, (text, x, y, size, font, who) in enumerate(HAND):
        f = HersheyFonts(); f.load_default_font(font); f.normalize_rendering(size)
        jit = 0.7 if who == 's' else 0.0
        slant = 0.0 if who == 's' else 0.12
        paths, xs, ys = [], [], []
        for stroke in f.strokes_for_text(text):
            pts = []
            for (sx, sy) in stroke:
                px = x + sx + slant * sy + R.uniform(-jit, jit)
                py = y - sy + R.uniform(-jit, jit) + (math.sin(sx / 9.0) * 0.8 if who == 's' else 0)
                pts.append('%.1f %.1f' % (px, py)); xs.append(px); ys.append(py)
            paths.append('M' + ' L'.join(pts))
        x0, x1, y0, y1 = min(xs) - 4, max(xs) + 6, min(ys) - 6, max(ys) + 6
        color, w = (PENCIL, 1.25) if who == 's' else (LAPIS, 1.15)
        defs.append('<clipPath id="hc%d"><rect class="hrect" data-w="%.1f" x="%.1f" y="%.1f" width="0" height="%.1f"></rect></clipPath>' % (i, x1 - x0, x0, y0, y1 - y0))
        extra = ''
        if text == 'x = 24':
            extra = '<path d="M%.1f %.1f L%.1f %.1f" style="stroke:%s;stroke-width:1.4;stroke-linecap:round"></path>' % (x0 + 1, (y0 + y1) / 2 + 3, x1 - 2, (y0 + y1) / 2 - 3, PENCIL)
        if text.startswith('Yes.'):
            extra = '<path d="M%.1f %.1f l8 10 l18 -24" style="fill:none;stroke:%s;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round"></path>' % (x1 + 14, y - 6, LAPIS)
        body.append('<g clip-path="url(#hc%d)"><path d="%s" style="fill:none;stroke:%s;stroke-width:%s;stroke-linecap:round;stroke-linejoin:round"></path>%s</g>' % (i, ' '.join(paths), color, w, extra))
        if extra:
            defs[-1] = defs[-1].replace('data-w="%.1f"' % (x1 - x0), 'data-w="%.1f"' % (x1 - x0 + 44))
    label = 'A student and tutor write in the book: 2x + 5 = 17. What would you undo first? 2x = 12. Good. And next? x = 24, crossed out. x = 12 / 2 = 6. Yes. You did that yourself.'
    return ('<svg role="img" aria-label="%s" width="314" height="440" viewBox="0 0 314 440" style="position:absolute;left:0;top:0;overflow:visible"><defs>%s</defs>%s</svg>' % (label, ''.join(defs), ''.join(body)))

CHAT = [('s', '2x + 5 = 17. Can you help me with this?'), ('t', 'Sure. What would you undo first?'), ('s', 'The + 5?'),
        ('t', 'Good. Take 5 from both sides. What&#8217;s left?'), ('s', '2x = 12'), ('t', 'And what would you do next?'),
        ('s', 'Divide both sides by 2. x = 6'), ('t', 'Yes. x = 6. You did that yourself.')]

SHELF = [('his', HIS), ('pre', 'Pre-Algebra'), ('alg', ALG), ('geo', 'Geometry'), ('sat', 'SAT Math')]

RING = [('alg', ALG), ('pre', ('Pre-Algebra', 'Mathematics', 'Coming soon', CLOTH_BROWN)), ('his', HIS),
        ('geo', ('Geometry', 'Mathematics', 'Coming soon', CLOTH_DARK)), ('sat', ('SAT Math', 'Test prep', 'Coming soon', LAPIS)),
        ('eng', ('English', 'Language arts', 'Coming soon', OX))]
RB_W = 146
THICK = {'alg': 44, 'pre': 38, 'his': 50, 'geo': 41, 'sat': 34, 'eng': 46}
def book3d(b, w, d):
    h = round(w * 1.4)
    title, cloth = b[0], b[3]
    fs = max(9, round(d * 0.4))
    title = title.split(':')[0]   # the long title does not fit a spine
    faces = [
        '<div class="f fr" style="transform:translateZ(%.1fpx)">%s</div>' % (d / 2, scaled_cover(b, w)),
        '<div class="f bk" style="background:linear-gradient(210deg, %s, %s 45%%, %s);transform:rotateY(180deg) translateZ(%.1fpx)"></div>' % (shade(cloth, .1), cloth, shade(cloth, -.25), d / 2),
        '<div class="f sp" style="width:%dpx;left:%.1fpx;background:linear-gradient(90deg, %s, %s 50%%, %s);transform:rotateY(-90deg) translateZ(%.1fpx)"><i></i><span style="font-size:%dpx">%s</span><i></i></div>' % (d, (w - d) / 2, shade(cloth, -.3), shade(cloth, -.08), shade(cloth, -.32), w / 2, fs, title),
        '<div class="f pg" style="width:%dpx;left:%.1fpx;background:linear-gradient(90deg, %s 0 3px, transparent 3px calc(100%% - 3px), %s 0), repeating-linear-gradient(90deg,#EDDDB9 0 2px,#D5C199 2px 3px);transform:rotateY(90deg) translateZ(%.1fpx)"></div>' % (d, (w - d) / 2, shade(cloth, -.15), shade(cloth, -.15), w / 2 - 2),
        '<div class="f tp" style="height:%dpx;top:%.1fpx;background:linear-gradient(0deg, %s 0 3px, transparent 3px calc(100%% - 3px), %s 0), repeating-linear-gradient(0deg,#F2E5C7 0 2px,#DECBA5 2px 3px);transform:rotateX(90deg) translateZ(%.1fpx)"></div>' % (d, (h - d) / 2, shade(cloth, .05), shade(cloth, .05), h / 2 - 2),
        '<div class="f bt" style="height:%dpx;top:%.1fpx;background:%s;transform:rotateX(-90deg) translateZ(%.1fpx)"></div>' % (d, (h - d) / 2, cloth, h / 2),
    ]
    return '<div class="b3" style="width:%dpx;height:%dpx">%s</div>' % (w, h, ''.join(faces))
def scaled_cover(b, w):
    return '<div style="width:%dpx;height:%dpx"><div style="width:314px;transform:scale(%.5f);transform-origin:0 0">%s</div></div>' % (w, round(w * 1.4), w / 314, cover(*b, w=314, style='box-shadow:none'))
def shelf_html():
    out = []
    n = len(RING)
    for i, (key, b) in enumerate(RING):
        a = i * 360 / n
        solid = book3d(b, RB_W, THICK[key])
        status = 'Coming soon' if b[2] == 'Coming soon' else 'On the shelf now'
        title = b[0] if isinstance(b, tuple) else b
        out.append('<div class="rb" id="r-%s" data-a="%.1f" data-t="%s" data-s="%s" style="transform:rotateY(%.1fdeg) translateZ(290px)"><div class="drop">%s</div></div>' % (key, a, title, status, a, solid))
    floor = '<div id="floor"></div>'
    ring = ('<div id="ringwrap"><div id="ring">%s%s</div></div>'
            '<div id="ringlabel"><span id="rl-t"></span><span id="rl-s"></span></div>'
            '<div id="proxy"><div id="p3">%s</div></div>') % (floor, ''.join(out), book3d(ALG, 314, 92))
    return ring

def text(id_, head, body, top, size=80, cta=False, extra=''):
    return ('<div class="txt" id="%s" style="top:%dpx"><h2 style="font-size:%dpx">%s</h2><p>%s</p>%s%s</div>') % (
        id_, top, size, head, body,
        '<div class="cta"><a class="btn" href="#get">Download for Windows</a><span>$5 a month for founding families. Works offline.</span></div>' if cta else '', extra)

EXCL3 = (0, 100, 880, 640)
BEND_SVG = ('<path id="bend" d="M1166 868 C1166 892 1162 916 1166 990" pathLength="1" style="fill:none;stroke:%s;stroke-width:1.6;stroke-linecap:round;stroke-dasharray:1 1;stroke-dashoffset:1"></path>' % INK)
LEATHER, LEATHER_D, GILT = '#6B4426', '#4A2E19', '#C9A45C'
def _jar():
    jx, jb = 640, 842          # centre x, base y
    body = ('M%d %d C%d %d %d %d %d %d L%d %d C%d %d %d %d %d %d C%d %d %d %d %d %d Z' % (
        jx - 22, jb - 92, jx - 44, jb - 70, jx - 52, jb - 22, jx - 30, jb,
        jx + 30, jb, jx + 52, jb - 22, jx + 44, jb - 70, jx + 22, jb - 92,
        jx + 10, jb - 98, jx - 10, jb - 98, jx - 22, jb - 92))
    scrolls = ''
    for k, (dx, top, ang) in enumerate([(-12, jb - 150, -8), (4, jb - 162, 3), (16, jb - 140, 12)]):
        scrolls += ('<g transform="rotate(%d %d %d)"><rect x="%d" y="%d" width="13" height="72" rx="3" style="fill:#E6D7B4;stroke:%s;stroke-width:0.7"></rect>'
                    '<ellipse cx="%d" cy="%d" rx="6.5" ry="2.6" style="fill:#B79D6E;stroke:%s;stroke-width:0.6"></ellipse>'
                    '<path d="M%d %d l13 0" style="stroke:%s;stroke-width:1.2"></path></g>') % (
            ang, jx + dx + 6, jb - 92, jx + dx, top, SEPIA, jx + dx + 6.5, top, SEPIA, jx + dx, top + 30, OX)
    return ('<g id="jar"><ellipse cx="%d" cy="%d" rx="58" ry="7" style="fill:rgba(28,24,20,0.18)"></ellipse>%s'
            '<path d="%s" style="fill:#A8703F"></path>'
            '<path d="M%d %d C%d %d %d %d %d %d C%d %d %d %d %d %d Z" style="fill:rgba(0,0,0,0.16)"></path>'
            '<path d="M%d %d L%d %d" style="stroke:#7E5230;stroke-width:1.2"></path>'
            '<rect x="%d" y="%d" width="52" height="8" rx="3" style="fill:#94603A"></rect></g>') % (
        jx, jb, scrolls, body,
        jx + 8, jb - 96, jx + 44, jb - 70, jx + 50, jb - 22, jx + 30, jb, jx + 46, jb - 20, jx + 38, jb - 70, jx + 8, jb - 96,
        jx - 46, jb - 56, jx + 46, jb - 56, jx - 26, jb - 104)
BOOK_X0, BOOK_X1 = 700, 924
def _book():
    x0, x1 = BOOK_X0, BOOK_X1
    title = '<text id="sp-t" x="%d" y="0" text-anchor="middle" style="font-family:%s;font-size:11px;letter-spacing:0.05em;fill:%s">CLEOPHIS, QUEEN OF MASSAGA</text>' % ((x0 + x1) / 2, "'Source Serif 4', Georgia, serif", GILT)
    lines = ''.join('<path class="ln" d="M0 0" style="stroke:rgba(74,46,25,0.35);stroke-width:1"></path>' for _ in range(7))
    tower = '<path id="twr" d="M0 0" style="fill:none;stroke:%s;stroke-width:1;opacity:0"></path>' % INK
    return ('<g id="book2"><path id="b-sh" d="M0 0" style="fill:rgba(28,24,20,0.2)"></path>'
            '<path id="b-board" d="M0 0" style="fill:%s"></path><path id="b-block" d="M0 0" style="fill:#EADBB8"></path>%s'
            '<path id="b-spine" d="M0 0" style="fill:%s"></path><g id="b-bands" style="fill:%s"></g>%s'
            '<path id="b-cover" d="M0 0" style="fill:%s"></path><path id="b-page" d="M0 0" style="fill:#EFE1C0;opacity:0"></path><path id="b-gut" d="M0 0" style="stroke:rgba(74,46,25,0.45);stroke-width:1.2;opacity:0"></path><path id="b-frame" d="M0 0" style="fill:none;stroke:%s;stroke-width:1"></path>%s'
            '</g>') % (
        LEATHER, lines, LEATHER_D, GILT, title, LEATHER, GILT, tower)
STILL_SVG = '<g id="still" style="opacity:0">' + _jar() + _book() + '</g>'
SHELF_SVG = ('<g id="board">'
  '<rect x="724" y="668" width="660" height="10" style="fill:rgba(28,24,20,0.10)"></rect>'
  '<path d="M724 640 L1384 640 L1376 650 L732 650 Z" style="fill:#C9A673"></path>'
  '<rect x="732" y="650" width="644" height="18" style="fill:%s"></rect>'
  '<path d="M760 668 L760 700 L790 668 Z M1340 668 L1340 700 L1310 668 Z" style="fill:#6E4C2A"></path></g>') % SEPIA
def _grain():
    R = random.Random(5); out = []
    for k, y in enumerate([824, 832, 842, 854, 868, 884]):
        pts = ' '.join('%d %.1f' % (x, y + math.sin(x / (90 + k * 30) + k) * (1 + k * 0.4) + R.uniform(-0.4, 0.4)) for x in range(-1200, 2641, 60))
        out.append('<path d="M' + pts + '" style="fill:none;stroke:%s;stroke-width:0.8;opacity:%.2f"></path>' % (SEPIA, 0.28 + k * 0.05))
    return ''.join(out)
DESK_SVG = ('<g id="desk" style="opacity:0">'
  '<rect x="-1200" y="812" width="3840" height="120" style="fill:%s"></rect>%s'
  '<ellipse cx="1166" cy="870" rx="250" ry="9" style="fill:rgba(28,24,20,0.22)"></ellipse></g>') % (DESK, _grain())
STAGE = ''.join([
    '<svg id="art" aria-hidden="true" width="1440" height="900" viewBox="0 0 1440 900">',
    field('far', 16, 31, (0.7, 1.0), SEPIA, 0.55, EXCL3),
    field('mid', 9, 47, (1.0, 1.3), SEPIA, 0.9, EXCL3),
    DESK_SVG,
    STILL_SVG,
    '<ellipse id="ringshadow" cx="1060" cy="660" rx="320" ry="22" style="fill:rgba(28,24,20,0.10)"></ellipse>',
        '<g id="thread"><path id="tline" d="M-1200 640 L2640 640" style="fill:none;stroke:%s;stroke-width:1.5;transform-origin:1060px 640px"></path>%s'
    '<g id="signals" style="fill:%s;opacity:0"><circle r="4" cx="0" cy="640"></circle><circle r="4" cx="0" cy="640"></circle><circle r="4" cx="0" cy="640"></circle></g></g>' % (SEPIA, sprouts(), LAPIS),
    field('near', 6, 59, (1.3, 1.6), INK, 1, EXCL3),
    '<g id="focus" style="opacity:0;transform-origin:%dpx %dpx">%s</g>' % (FOCUS[0], FOCUS[1], neuron(FOCUS[0], FOCUS[1], FOCUS_S, SEED, axon=False)),
    '<path id="axon" d="%s" style="fill:none;stroke:%s;stroke-width:1.3;stroke-linecap:round;opacity:0" pathLength="1"></path>' % (axon_path(), INK),
    '</svg>',
    shelf_html(),
    book_html(),
    laptop_html(),
    '<svg id="arbor-svg" aria-hidden="true" width="1440" height="900" viewBox="0 0 1440 900" style="position:absolute;left:0;top:0;pointer-events:none;overflow:visible"><g id="arbor" style="opacity:0">%s</g>%s</svg>' % (terminal_arbor(), BEND_SVG),
    text('t1', 'A tutor that lives on your family&#8217;s shelf.', 'Cleophis is a library of subject tutors that runs on your own computer. Algebra I is on the shelf today, with more subjects on the way.', 212, cta=True),
    text('t2', 'It explains.<br>It waits.<br>It asks.', 'Cleophis works through each problem step by step, as many times as it takes, until your student reaches the answer on their own.', 170),
    text('t3', 'A whole tutor, small enough to keep.', 'The AI is downloaded, not streamed. It runs on the computer in front of your student, even with the Wi-Fi off.', 160, size=68),
    text('t4', 'Nothing leaves the house.', 'Questions, homework and conversations stay on your own device. No tracking, no usage reports.', 180, cta=True,
         extra='<p class="why" id="why">The name comes from Cleophis, the queen who defended Massaga and kept her throne.</p>'),
])

PRICE_ITEMS = ['Unlimited questions, day or night', 'Works fully offline', 'Nothing leaves your device', 'One price for the whole family']

CSS = '''
/* VOICE  quiet, learned, warm: a family library, not a tech launch
   IDEA   an anatomy plate inside a library book: Cajal's ink neurons on Golgi-stained parchment
   PICTURE one pinned stage: shelf, the book opens, its neuron becomes a field, the axon reaches the laptop
   COLOUR  amber parchment ground, stain-black ink, lapis signal, oxblood and gold only on the books
   TYPE    Cormorant Garamond display, Source Sans 3 text, Source Serif 4 on covers and the name
   LAYOUT  text left, picture right, one horizontal thread through every beat */
:root{--g:var(--c-ground);--ink:var(--c-ink);--sep:var(--c-sepia);--lap:var(--c-lapis);--cream:var(--c-cream)}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:auto}
body{margin:0;background:var(--g);color:var(--ink);font:17px/1.55 %(sans)s;overflow-x:clip}
a{color:var(--lap);text-underline-offset:3px;text-decoration-color:rgba(18,60,105,.45)}
a:hover{text-decoration-color:currentColor}
a:focus-visible,summary:focus-visible{outline:3px solid var(--lap);outline-offset:3px;border-radius:var(--r-control)}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);font:600 22px %(serif)s;min-height:44px}
.btn{color:var(--cream)}
.story{position:relative;height:585vh}
/* clip, not hidden: a hidden box can still be scrolled inside by a link or the Tab key, which shifts everything in it */
.pin{position:sticky;top:0;height:100vh;overflow:hidden;overflow:clip}
/* reduced motion: the four scenes stand still, one under the other (stills() in the script) */
.story.still{height:auto}.still .pin{position:relative}.still *{will-change:auto!important}
/* the same fit as fit() in the script, so the first scene is already in place before the script arrives */
#stage{--s:min(tan(atan2(100vw,1440px)),tan(atan2(100vh,900px)));position:absolute;left:50%%;top:50%%;width:1440px;height:900px;transform-origin:0 0;transform:translate(calc(-720px * var(--s)),calc(-450px * var(--s))) scale(var(--s))}
#stage svg#art{position:absolute;left:0;top:0;overflow:visible}
.txt{position:absolute;left:96px;width:640px;opacity:0;will-change:opacity,transform}
.txt{pointer-events:none}
#t1{opacity:1;pointer-events:auto}
#ring,#tline{opacity:0}
.txt h2{margin:0;font:500 80px/1.0 %(corm)s;letter-spacing:-0.005em;color:var(--ink);text-wrap:balance}
.txt p{margin:28px 0 0;max-width:520px;font-size:20px;line-height:1.55}
.cta{display:flex;align-items:center;flex-wrap:wrap;gap:14px 22px;margin-top:34px;font-size:17px}
.slot{will-change:transform,opacity,filter}
.drop{will-change:transform}
#book{perspective:2200px;opacity:0}
#lid{transform-origin:0 50%%;transform-style:preserve-3d}
.face{position:absolute;inset:0;backface-visibility:hidden}
.face.back{transform:rotateY(180deg)}
#ringwrap{position:absolute;left:760px;top:186px;width:600px;height:440px;perspective:1500px;perspective-origin:50%% 0%%}
#ring{position:absolute;left:300px;top:150px;width:0;height:0;transform-style:preserve-3d;will-change:transform}
.rb{position:absolute;left:-73px;top:0;width:146px;height:204px;transform-style:preserve-3d}
.rb .drop{position:absolute;inset:0;transform-style:preserve-3d}
.b3{position:relative;transform-style:preserve-3d}
.f{position:absolute;left:0;top:0;width:100%%;height:100%%;backface-visibility:hidden;opacity:var(--o,1)}
.bk{border-radius:4px 2px 2px 4px;box-shadow:inset -9px 0 0 rgba(0,0,0,0.2)}
.sp{display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:12%% 0;box-sizing:border-box;overflow:hidden}
.sp i{display:block;width:100%%;height:5px;border-top:1px solid rgba(232,201,138,0.55);border-bottom:1px solid rgba(232,201,138,0.55)}
.sp span{writing-mode:vertical-rl;font-family:%(serif)s;color:%(gold)s;white-space:nowrap;letter-spacing:0.02em}

.bt{box-shadow:inset 0 0 0 999px rgba(0,0,0,0.3)}
#p3{transform-style:preserve-3d;transform-origin:157px 220px}
#floor{position:absolute;left:-322px;top:-322px;width:644px;height:644px;border:1.5px solid %(sep)s;border-radius:50%%;transform:translateY(204px) rotateX(90deg)}
#ringlabel{position:absolute;left:760px;width:600px;top:722px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:2px}
#rl-t{font:500 34px/1.1 %(corm)s;color:%(ink)s}
#rl-s{font-size:16px;color:%(ink)s}
.why{margin:26px 0 0;max-width:520px;font:italic 500 20px/1.4 %(corm)s;opacity:0}
#proxy{position:absolute;left:0;top:0;transform-origin:0 0;opacity:0;will-change:transform}
#page-r{opacity:0}
.field,#focus,#thread,.sprout{will-change:transform,opacity}
.sprout{opacity:0}
#laptop{opacity:0;will-change:transform,opacity}
.band{padding:clamp(56px,8vw,120px) max(6vw,20px)}
.price{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(32px,6vw,96px);max-width:1240px;margin:0 auto;align-items:start}
.price h2{margin:0;font:500 clamp(40px,5vw,64px)/1.02 %(corm)s;text-wrap:balance}
.found{margin:32px 0 0;padding:24px 28px;border-radius:var(--r-card);background:var(--c-card);box-shadow:var(--shadow-card)}
.found-k{font:600 20px/1.2 %(serif)s;color:var(--lap)}
.found p{margin:6px 0 0;font-size:17px}
.big{display:flex;align-items:baseline;flex-wrap:wrap;gap:6px 14px;margin:10px 0 4px}
.big b{font:600 80px/1 %(serif)s;color:var(--lap)}
.big span{font-size:17px}
.price .cta{margin-top:24px}
.price .cta span{font-size:16px;line-height:1.45;max-width:360px}
.price ul{list-style:none;margin:0;padding:0;border-top:1px solid var(--sep)}
.price li{padding:14px 0;border-bottom:1px solid var(--sep);font-size:18px}
.note{margin-top:22px;font-size:16px;max-width:460px}
footer{padding:40px max(6vw,20px) 56px;border-top:1px solid var(--sep);display:flex;flex-wrap:wrap;gap:20px 48px;justify-content:space-between;align-items:flex-start}
footer nav{display:flex;flex-wrap:wrap;gap:12px 28px}
footer nav a{color:var(--ink);font-size:16px}
.small{font-size:14px;margin-top:8px}
@media(prefers-reduced-motion:reduce){.drop{animation:none!important}}
''' % dict(g=GROUND, ink=INK, sep=SEPIA, lap=LAPIS, cream=CREAM, sans=SANS, serif=SERIF, corm=CORM, gold=GOLD)

JS = r'''
{
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const stage = $('#stage'), story = $('.story');
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const seg = (p, a, b) => clamp((p - a) / (b - a));
const eIn = t => t * t * t * t, eOut = t => 1 - (1 - t) ** 4;
const eIO = t => t < .5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2;
const lerp = (a, b, t) => a + (b - a) * t;

function fit() {
  const s = Math.min(innerWidth / 1440, innerHeight / 900);
  story.querySelectorAll('.stage').forEach(el => { el.style.transform = `translate(${-720 * s}px, ${-450 * s}px) scale(${s})`; });
}

// --- intro: Shopify Editions rhythm. Appear lifted at 400 + 75n ms, drop at 400 + 150n ms (400 ms, ease-in), settle 800 ms.
function intro() {
  ringEl.style.opacity = 1;
  $$('.rb .drop').forEach((el, n) => {
    if (RM) return;
    el.animate([{ opacity: 0 }, { opacity: 0 }], { duration: 400 + 75 * n });
    const hang = 75 * n;
    el.animate([
      { transform: 'translateY(-46px) rotate(-3deg)', offset: 0 },
      { transform: 'translateY(-46px) rotate(-3deg)', offset: hang / (hang + 400) || 0, easing: 'cubic-bezier(.5,0,.75,0)' },
      { transform: 'translateY(0) rotate(0deg)', offset: 1 }
    ], { duration: hang + 400, delay: 400 + 75 * n, fill: 'backwards' });
    el.animate([
      { transform: 'rotate(0.8deg)' }, { transform: 'rotate(-0.4deg)' }, { transform: 'rotate(0deg)' }
    ], { duration: 800, delay: 400 + 150 * n + 400, easing: 'cubic-bezier(.25,1,.5,1)' });
  });
}

const sprouts = $$('.sprout'), sigs = $$('#signals circle'), hr = $$('.hrect');
const T = ['#t1', '#t2', '#t3', '#t4'].map(s => $(s));
// Pacing. PACE maps how far you have scrolled (in hundredths of a screen) to a point in the story (0 to 1), so a
// beat can be given more or less scrolling without touching its drawing. WIN is when each text comes and goes.
const PACE = [[0, 0], [62, .135], [84, .20], [232, .51], [258, .615], [336, .765], [362, .845], [400, .93], [440, 1]];
const win = [[-1, 0, 54, 64], [66, 78, 226, 236], [250, 262, 330, 340], [346, 358, 1e4, 2e4]];
function pace(s) {
  const i = PACE.findIndex(k => k[0] > s);
  return i < 0 ? 1 : lerp(PACE[i - 1][1], PACE[i][1], seg(s, PACE[i - 1][0], PACE[i][0]));
}
const fields = { far: $('#f-far'), mid: $('#f-mid'), near: $('#f-near') };
const rbs = $$('.rb'), ringEl = $('#ring'), ralg = $('#r-alg'), proxy = $('#proxy');
const RN = rbs.length, ANG = rbs.map(b => +b.dataset.a);
let drift = 0, front = -1, startRect = null;
// the ring at rest: Algebra I faces you and holds, then every subject takes one turn in front, then it stops on Algebra I
const HOLD = 4200, TURN = 1100, REST = 1500, SPIN = HOLD + RN * (TURN + REST);
let clock = 0, last = 0, over = false, raf = 0;
function ringAt(t) {
  if (t <= HOLD) return 0;
  const k = (t - HOLD) / (TURN + REST), n = Math.floor(k);
  return n >= RN ? 0 : -360 / RN * (n + eIO(Math.min(1, (k - n) * (TURN + REST) / TURN)));
}
const wrap360 = a => ((a % 360) + 540) % 360 - 180;
const FOC = [1231, 330];

function frame() { if (!RM) draw(Math.max(0, -story.getBoundingClientRect().top / innerHeight * 100)); }
function draw(sv0) {
  const p = pace(sv0);
  // text crossfades
  T.forEach((el, i) => {
    const [a, b, c, d] = win[i];
    const o = Math.min(seg(sv0, a, b), 1 - seg(sv0, c, d));
    el.style.opacity = o;
    const on = o > .5;
    if (el.on !== on) { el.on = on; el.style.pointerEvents = on ? 'auto' : 'none'; el.querySelectorAll('a').forEach(k => { k.tabIndex = on ? 0 : -1; }); }
    el.style.transform = `translateY(${(1 - eOut(seg(sv0, a, b))) * 14}px)`;
  });
  // beat 1: scrolling turns the ring until Algebra I faces you
  const target = drift + wrap360(-ANG[0] - drift);
  const rot = lerp(drift, target, eIO(seg(p, .01, .07)));
  const back = eIO(seg(p, .075, .19));
  ringEl.style.transform = `translateY(${-60 * back}px) translateZ(${-900 * back}px) rotateX(-9deg) rotateY(${rot}deg)`;
  let best = 0, bd = 999;
  ANG.forEach((a, i) => { const d = Math.abs(wrap360(a + rot)); if (d < bd) { bd = d; best = i; } });
  if (best !== front) { front = best; $('#rl-t').textContent = rbs[best].dataset.t; $('#rl-s').textContent = rbs[best].dataset.s; }
  $('#ringlabel').style.opacity = 1 - seg(p, .06, .1);
  // Algebra I leaves the ring: measure where it is, hand it to a flat copy, carry that to the book
  const st = stage.getBoundingClientRect(), sc0 = st.width / 1440;
  if (p < .075 || !startRect) {
    const rr = ralg.querySelector('.fr').getBoundingClientRect();
    startRect = { x: (rr.left - st.left) / sc0, y: (rr.top - st.top) / sc0, w: rr.width / sc0 };
  }
  const lifting = p >= .075;
  ralg.style.setProperty('--o', lifting ? 0 : 1);
  const lift = eIO(seg(p, .075, .16));
  const ps = lerp(startRect.w / 314, 1, lift);
  const px = lerp(startRect.x, 1074, lift), py = lerp(startRect.y, 130, lift) - Math.sin(lift * Math.PI) * 30;
  proxy.style.opacity = lifting && p < .165 ? 1 : 0;
  proxy.style.transform = `translate(${px}px, ${py}px) scale(${ps})`;
  $('#p3').style.transform = `perspective(1600px) rotateY(${-18 * Math.sin(lift * Math.PI)}deg) translateZ(-46px)`;
  rbs.forEach(b => {
    if (b === ralg) return;
    const k = seg(p, .07, .14), out = seg(p, .14, .2);
    b.style.setProperty('--o', (1 - seg(p, .16, .2)).toFixed(3));
  });
  $('#floor').style.opacity = 1 - seg(p, .12, .19);
  $('#ringshadow').style.opacity = 1 - seg(p, .1, .17);
  // the circle opens into the thread, outward from where Algebra I stood
  const grow = eIO(seg(p, .12, .22));
  $('#tline').style.transform = `scaleX(${grow})`;
  $('#tline').style.opacity = seg(p, .11, .13);
  // the book opens, and the two hands write in it as you scroll
  const book = $('#book');
  book.style.opacity = p < .165 ? 0 : 1 - seg(p, .54, .58);   // gone before the next words arrive
  const open = eIO(seg(p, .17, .26));
  $('#lid').style.transform = `rotateY(${-180 * open}deg)`;
  $('#page-r').style.opacity = seg(p, .165, .2);
  hr.forEach((rc, i) => {
    const t = seg(p, .26 + i * .025, .285 + i * .025);
    rc.setAttribute('width', (t * +rc.dataset.w).toFixed(1));
  });
  const push = eIO(seg(p, .51, .58));
  const k = lerp(1, 2.0 / 1.15, push);
  book.style.transformOrigin = `${FOC[0] - 760}px ${FOC[1] - 130}px`;
  book.style.transform = `scale(${k})`;
  const fo = seg(p, .57, .61);
  const focus = $('#focus');
  focus.style.opacity = fo;
  // the thread sprouts dendrites through the conversation, left to right
  sprouts.forEach(g => {
    const x = +g.dataset.x / 1440;
    const t = eOut(seg(p, .24 + x * .24, .28 + x * .24));
    g.style.opacity = t * (1 - seg(p, .77, .86));
    g.style.transform = `scale(${lerp(.15, 1, t)})`;
  });
  // beat 3: the field, in depth
  const em = seg(p, .59, .70), leave = seg(p, .765, .84), u = seg(p, .56, .78);
  const lay = { far: [.55, 30], mid: [.9, 70], near: [1, 130] };
  for (const key in fields) {
    const [op, depth] = lay[key];
    const g = fields[key];
    const fade = key === 'near' ? 1 - leave : key === 'mid' ? 1 - .9 * leave : 1 - .78 * leave;
    g.style.opacity = eOut(em) * fade * (key === 'near' ? 1 : 1);
    g.style.transformOrigin = `${FOC[0]}px ${FOC[1]}px`;
    g.style.transform = `translateY(${-depth * u - depth * 1.4 * leave}px) scale(${lerp(.82, 1, eOut(em))})`;
  }
  // signals travel the thread while the field is alive
  const sv = seg(p, .60, .64) * (1 - seg(p, .76, .80));
  $('#signals').style.opacity = sv;
  sigs.forEach((c, i) => { c.setAttribute('cx', (((u * 2.2 + i / 3) % 1) * 1500 - 30).toFixed(1)); });
  // beat 4: the thread drops to become the desk edge, the laptop rises, the axon reaches it
  const d = eIO(seg(p, .78, .89));
  $('#thread').style.transform = `translateY(${172 * d}px)`;
  $('#desk').style.opacity = d;
  const lp = eOut(seg(p, .80, .91));
  const lap = $('#laptop');
  lap.style.opacity = lp;
  lap.style.transform = `translateY(${(1 - lp) * 120}px)`;
  const ax = $('#axon');
  const reach = seg(p, .60, .67) * .55 + seg(p, .86, .91) * .45;
  ax.style.opacity = fo;
  ax.style.strokeDasharray = '1 1';
  ax.style.strokeDashoffset = (1 - reach).toFixed(3);
  const arb = seg(p, .91, .93);
  $('#arbor').style.opacity = arb;
  $('#app').style.opacity = seg(p, .925, .95);
  $('#still').style.opacity = d;
  drawBook(0);
  $('#why').style.opacity = seg(p, .93, .96);
  $('#bend').style.strokeDashoffset = (1 - seg(p, .955, .99)).toFixed(3);
}

const X0 = 700, X1 = 924, L = 118, PHI = 0.27, TH = 26;
const bands = $('#b-bands'), lns = $$('#book2 .ln');
bands.innerHTML = [X0 + 7, X0 + 13, X1 - 15, X1 - 9].map(x => `<rect x="${x}" y="0" width="2.5" height="0"></rect>`).join('');
const P = (x, y) => `${x.toFixed(1)} ${y.toFixed(1)}`;
function quad(a, b, c, d) { return `M${P(...a)} L${P(...b)} L${P(...c)} L${P(...d)} Z`; }
function drawBook(o) {
  const yb = 862;                          // book's base on the desk (front)
  const th = lerp(TH, 5, o);               // the spine flattens as the book opens
  const yh = yb - th;                      // hinge line (top of spine)
  const depth = L * Math.sin(PHI);         // how deep the pages look from here
  const inset = 5;
  $('#b-sh').setAttribute('d', quad([X0 - 6, yb + 3], [X1 + 8, yb + 3], [X1 - 2, yb - depth - 2], [X0 + 6, yb - depth - 2]));
  $('#b-board').setAttribute('d', quad([X0 - 2, yh + 2], [X1 + 2, yh + 2], [X1 + 2 - inset, yh - depth - 3], [X0 - 2 + inset, yh - depth - 3]));
  $('#b-board').style.opacity = seg(o, .3, .6);
  $('#b-block').setAttribute('d', quad([X0 + 3, yh], [X1 - 3, yh], [X1 - 3 - inset, yh - depth], [X0 + 3 + inset, yh - depth]));
  $('#b-spine').setAttribute('d', quad([X0, yb], [X1, yb], [X1, yh], [X0, yh]));
  [...bands.children].forEach(rc => { rc.setAttribute('y', yh + 2); rc.setAttribute('height', Math.max(0, th - 4)); });
  const t = $('#sp-t'); t.setAttribute('y', (yh + th / 2 + 4).toFixed(1)); t.style.opacity = 1 - seg(o, 0, .35);
  // cover: rotates about the hinge from lying back (0) to lying in front (PI)
  const th2 = o * Math.PI;
  const fy = yh - L * Math.cos(th2) * Math.sin(PHI) - L * Math.sin(th2) * Math.cos(PHI);
  const outside = th2 < Math.PI / 2 - PHI;
  const cov = $('#b-cover');
  cov.setAttribute('d', quad([X0, yh], [X1, yh], [X1 - inset * Math.cos(th2), fy], [X0 + inset * Math.cos(th2), fy]));
  cov.style.fill = '#6B4426';
  const pg = $('#b-page');
  pg.style.opacity = outside ? 0 : 1;
  const c = Math.cos(th2), fy2 = yh + (fy - yh) * 0.92;
  pg.setAttribute('d', quad([X0 + 4, yh], [X1 - 4, yh], [X1 - 4 - inset * c, fy2], [X0 + 4 + inset * c, fy2]));
  const gut = $('#b-gut');
  gut.setAttribute('d', `M${P(X0 + 4, yh)} L${P(X1 - 4, yh)}`);
  gut.style.opacity = seg(o, .6, 1);
  const fr = $('#b-frame');
  fr.style.opacity = outside ? 1 - seg(o, 0, .25) : 0;
  const k = 0.14;
  fr.setAttribute('d', quad([X0 + 14, yh - (yh - fy) * k], [X1 - 14, yh - (yh - fy) * k], [X1 - 18, fy + (yh - fy) * k], [X0 + 18, fy + (yh - fy) * k]));
  // printed lines on the revealed pages (back page, then the page lying in front)
  const show = seg(o, .55, 1);
  lns.forEach((ln, i) => {
    const back = i < 4, j = back ? i : i - 4;
    const y = back ? yh - depth * (0.25 + j * 0.18) : yh + (fy - yh) * (0.3 + j * 0.22);
    const xa = back ? X0 + 22 : X0 + 24, xb = back ? (j === 3 ? X0 + 150 : X1 - 24) : (j === 2 ? X0 + 120 : X0 + 190);
    ln.setAttribute('d', `M${P(xa, y)} L${P(xb, y)}`);
    ln.style.opacity = show;
  });
  const tw = $('#twr');
  const ty = yh + (fy - yh) * 0.55;
  const bx = X1 - 74, by = ty + 7;
  tw.setAttribute('d', `M${P(bx, by)} L${P(bx + 2, by - 13)} L${P(bx + 22, by - 13)} L${P(bx + 24, by)} M${P(bx + 1, by - 13)} l0 -3 l4 0 l0 2 l4 0 l0 -2 l4 0 l0 2 l4 0 l0 -2 l4 0 l0 3 M${P(bx + 10, by)} l0 -5 q2 -3 4 0 l0 5 M${P(bx + 30, by)} L${P(bx + 30, by - 7)} L${P(bx + 44, by - 7)} L${P(bx + 44, by)}`);
  tw.style.opacity = show;
}
// Reduced motion: no pinned scene that changes as you scroll. Each scene is drawn once and copied above the last,
// so the page reads as four still pictures with their words. SCENES are points along the scroll.
const SCENES = [0, 224, 320, 480];
function stills() {
  const pin = $('.pin');
  SCENES.forEach((at, i) => {
    draw(at);
    const end = i === SCENES.length - 1, box = end ? pin : pin.cloneNode(true);
    if (end) { T.forEach((el, j) => { el.style.display = j === i ? '' : 'none'; }); return; }
    box.classList.add('pane');
    box.querySelectorAll('.txt').forEach((el, j) => { if (j !== i) el.remove(); });
    box.querySelectorAll('[style*="opacity"]').forEach(el => { if (el.style.opacity === '0') el.remove(); });
    // the copy's drawings must point at its own clip paths and masks; its styles match on data-id
    const own = new Set([...box.querySelectorAll('[id]')].map(el => el.id));
    box.innerHTML = box.innerHTML.replace(/ id="([^"]+)"/g, ` data-id="$1" id="$1-still${i}"`)
      .replace(/(url\((?:&quot;|')?#|href="#)([\w-]+)/g, (m, a, id) => own.has(id) ? `${a}${id}-still${i}` : m);
    story.insertBefore(box, pin);
  });
}
function clearStills() { story.classList.remove('still'); story.querySelectorAll('.pane').forEach(el => el.remove()); T.forEach(el => { el.style.display = ''; }); }
let ticking = false;
const live = () => typeof alive === 'undefined' || alive;
const spinning = () => !RM && live() && clock < SPIN && scrollY < innerHeight * .06;
function tick(now) {
  raf = 0;
  if (!over && last) clock += Math.min(64, now - last);
  last = now; drift = ringAt(clock); frame();
  if (spinning()) raf = requestAnimationFrame(tick);
}
function spin() { if (!raf && spinning()) { last = 0; raf = requestAnimationFrame(tick); } }
addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(() => { frame(); spin(); ticking = false; }); } }, { passive: true });
addEventListener('resize', () => { fit(); frame(); });
// pointing at the ring holds it still
addEventListener('pointermove', e => { const r = ringEl.parentElement.getBoundingClientRect(); over = e.clientX > r.left && e.clientX < r.right && e.clientY > r.top && e.clientY < r.bottom; }, { passive: true });
clearStills();
if (RM) { ringEl.style.opacity = 1; story.classList.add('still'); stills(); fit(); } else { fit(); frame(); intro(); spin(); }
}
'''

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Source+Sans+3:wght@400;600'
         '&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&family=Inter:wght@600&display=swap">')

price = ''.join('<li>%s</li>' % x for x in PRICE_ITEMS)

def hand_price():
    out, defs = [], []
    items = [('$10', 4, 50, 30, 'futural', PENCIL, 1.4, 0.8), ('$5', 92, 66, 62, 'scripts', LAPIS, 2.0, 0)]
    R = random.Random(21)
    for i, (t, x, y, size, font, col, w, jit) in enumerate(items):
        f = HersheyFonts(); f.load_default_font(font); f.normalize_rendering(size)
        paths, xs, ys = [], [], []
        for stroke in f.strokes_for_text(t):
            pts = []
            for sx, sy in stroke:
                px = x + sx + (0.12 * sy if font == 'scripts' else 0) + R.uniform(-jit, jit)
                py = y - sy + R.uniform(-jit, jit)
                pts.append('%.1f %.1f' % (px, py)); xs.append(px); ys.append(py)
            paths.append('M' + ' L'.join(pts))
        x0, x1, y0, y1 = min(xs) - 4, max(xs) + 6, min(ys) - 6, max(ys) + 6
        defs.append('<clipPath id="pc%d"><rect class="prect" data-w="%.1f" x="%.1f" y="%.1f" width="%.1f" height="%.1f"></rect></clipPath>' % (i, x1 - x0, x0, y0, x1 - x0, y1 - y0))
        out.append('<g clip-path="url(#pc%d)"><path d="%s" style="fill:none;stroke:%s;stroke-width:%s;stroke-linecap:round;stroke-linejoin:round"></path></g>' % (i, ' '.join(paths), col, w))
        if t == '$10':
            out.append('<path id="pstrike" d="M%.1f %.1f L%.1f %.1f" pathLength="1" style="stroke:%s;stroke-width:1.6;stroke-linecap:round;stroke-dasharray:1 1;stroke-dashoffset:0"></path>' % (x0 + 1, (y0 + y1) / 2 + 4, x1 - 2, (y0 + y1) / 2 - 4, PENCIL))
    return ('<svg class="hp" role="img" aria-label="Was $10 a month, now $5 a month" width="200" height="84" viewBox="0 0 200 84"><defs>%s</defs>%s</svg>' % (''.join(defs), ''.join(out)))

def bg_neuron(seed, s, color, op):
    return ('<svg aria-hidden="true" width="300" height="320" viewBox="0 0 300 320">%s</svg>' % neuron(150, 190, s, seed, color, op, spines=False))
# kept to the margins and the open space right of the price, clear of anything people read
BACK = [(38, 3, .8), (84, 8, .8), (-11, 26, .85), (88, 30, .95), (-12, 44, .7), (91, 54, .85), (-10, 58, .8), (90, 78, .75), (-8, 84, .7)]
FRONT = [(-14, 8, 1.1), (92, 42, 1.2), (-13, 72, 1.1)]
back_html = ''.join('<div class="bn" style="left:%d%%;top:%d%%;transform:scale(%.2f)">%s</div>' % (x, y, sc, bg_neuron(300 + i, 0.9, SEPIA, 0.5)) for i, (x, y, sc) in enumerate(BACK))
front_html = ''.join('<div class="bn" style="left:%d%%;top:%d%%;transform:scale(%.2f)">%s</div>' % (x, y, sc, bg_neuron(400 + i, 1.0, SEPIA, 0.55)) for i, (x, y, sc) in enumerate(FRONT))
def _tail_grain():
    R = random.Random(9); out = []
    for k, y in enumerate([10, 22, 38, 58, 84, 116]):
        pts = ' '.join('%d %.1f' % (x, y + math.sin(x / (110 + k * 25) + k) * 1.4 + R.uniform(-0.4, 0.4)) for x in range(0, 2561, 80))
        out.append('<path d="M%s" style="fill:none;stroke:%s;stroke-width:0.8;opacity:%.2f"></path>' % (pts, SEPIA, max(0.04, 0.5 - k * 0.09)))
    return ''.join(out)
TAIL = ('<div id="tail" class="tail">'
  '<div class="layer back" aria-hidden="true">' + back_html + '</div>'
  '<div class="dissolve" aria-hidden="true"><svg width="2560" height="160" viewBox="0 0 2560 160" preserveAspectRatio="xMinYMin slice">' + _tail_grain() + '</svg></div>'
  '<svg id="vine" aria-hidden="true"><path id="v-axon" d="M0 0"></path><g id="v-br"></g><g id="v-arbor"></g><circle id="v-sig" r="4.5" cx="-20" cy="-20"></circle></svg>'
  '<section class="band" id="get"><div class="price">'
  '<div class="pl">'
  '<h2 class="g" data-a="h">Tutoring, without the tutoring bill.</h2>'
  '<div class="found g" id="offer" data-a="offer"><svg class="frame" aria-hidden="true"><rect x="1" y="1" width="99%" height="98%" rx="6" pathLength="1"></rect></svg>'
  '<div class="found-k">Founding families</div>'
  '<div class="big"><span class="was" aria-label="was $10">$10</span><b>$5</b><span>a month, for as long as you stay subscribed</span></div>'
  '<p>For the first 100 families to subscribe. Applied automatically in the app, nothing to enter.</p></div>'
  '<div class="cta g" data-a="cta"><a class="btn" href="https://cleophis.com/download">Download for Windows</a><span>Free to install. You pay in the app when you pick your first subject.</span></div>'
  '<p class="note g" data-a="note">After the first 100 families, Cleophis is $10 a month, everything included. A human tutor runs about $60 an hour.</p>'
  '</div>'
  '<ul class="pr">' + ''.join('<li class="g" data-a="li">%s</li>' % x for x in PRICE_ITEMS) + '</ul>'
  '</div></section>'
  '<footer class="foot">'
  '<nav aria-label="Footer" class="fl"><a class="g" data-a="fl" href="https://cleophis.com/download">Download</a><a class="g" data-a="fl" href="https://cleophis.com/feedback">Feedback</a><a class="g" data-a="fl" href="https://cleophis.com/privacy">Privacy</a><a class="g" data-a="fl" href="https://cleophis.com/co-ops">For co-ops</a><a class="g" data-a="fl" href="https://cleophis.com/investors">For investors</a><a class="g" data-a="fl" href="https://cleophis.com/download#code">Have a code?</a><a class="g" data-a="fl" href="mailto:hello@cleophis.com">Contact: hello@cleophis.com</a></nav>'
  '<div class="fb g" data-a="fb"><a class="brand" href="#top">' + crown() + '<span>Cleophis</span></a><div class="small">Downloaded, not streamed.</div><div class="small">&#169; 2026 Cleophis</div></div>'
  '</footer>'
  '<div class="layer front" aria-hidden="true">' + front_html + '</div>'
  '</div></main>')

CSS2 = """
.tail{position:relative;overflow:hidden;overflow:clip;background:%(g)s}
.dissolve{position:relative;height:160px;background:linear-gradient(%(desk)s, %(g)s);overflow:hidden}
.layer{position:absolute;left:0;right:0;top:0;bottom:0;pointer-events:none;will-change:transform}
.layer.back{z-index:0;opacity:.6}.layer.front{z-index:0;opacity:.4}
.bn{position:absolute;width:300px;height:320px;transform-origin:0 0}
#vine{position:absolute;left:0;top:0;z-index:1;overflow:visible;pointer-events:none}
#v-axon{fill:none;stroke:%(ink)s;stroke-width:1.6;stroke-linecap:round}
#v-br path{fill:none;stroke:%(ink)s;stroke-width:.95;stroke-linecap:round}
#v-br path.lap{stroke:%(lap)s;stroke-width:1.6}
#v-arbor path{fill:none;stroke:%(ink)s;stroke-width:1;stroke-linecap:round}
#vine circle.bt{fill:%(ink)s}
#vine .far{opacity:.42}
#v-sig{fill:%(lap)s}
.tail .band{position:relative;z-index:2;padding-top:24px;padding-bottom:20px;padding-left:0;padding-right:var(--pl,96px)}
.tail .price{display:grid;grid-template-columns:var(--ca,440px) 60px minmax(0,1fr);max-width:none;margin:0;padding-left:var(--pl,96px);gap:0;align-items:start}
.tail .pr{grid-column:3;margin-top:var(--prm,160px)}
@media(max-width:1200px){.tail .pr li{font-size:17px!important}}
.tail .pr li:nth-child(odd){width:calc(50%% - 54px);text-align:right}
.tail .pr li:nth-child(even){margin-left:calc(50%% + 54px);text-align:left}
.tail .big{align-items:baseline;gap:4px 16px;margin:10px 0 6px}
.tail .big b{font:600 80px/1 %(serif)s;color:%(lap)s}
.tail .big span:last-child{flex-basis:100%%;font-size:17px;font-weight:600;color:var(--c-ink2)}
.tail .big .was{position:relative;flex-basis:auto;font:400 34px/1 %(serif)s;color:var(--c-ink2)}
.was::after{content:"";position:absolute;left:-4px;right:-4px;top:52%%;height:2.5px;background:var(--c-oxblood);transform:rotate(-8deg) scaleX(var(--st,1));transform-origin:left center}
.tail .pr{border-top:0}
.tail .pr li{position:relative;padding:10px 16px;border-bottom:0;font-size:20px;margin-bottom:24px}
.found{position:relative}
.lower{display:grid;grid-template-columns:var(--ca,440px) minmax(0,1fr);gap:0 120px;align-items:start;margin-top:112px;padding-left:var(--pl,96px)}
.lower>*{margin-top:0!important;max-width:none!important}
.found .frame{position:absolute;inset:0;width:100%%;height:100%%;overflow:visible;pointer-events:none}
.found .frame rect{width:calc(100%% - 2px);height:calc(100%% - 2px);fill:none;stroke:%(lap)s;stroke-width:1.6;stroke-dasharray:1 1;stroke-dashoffset:0}
.hp{display:block;flex:none}
.foot{position:relative;z-index:2;padding:150px max(6vw,20px) 64px;display:flex;flex-direction:column;align-items:center;gap:40px;border:0}
.fl{display:flex;flex-wrap:wrap;justify-content:center;gap:4px 32px}
.fl a{display:inline-flex;align-items:center;min-height:44px;color:%(ink)s;font-size:16px;text-decoration-color:rgba(28,24,20,.35)}
.fl a:hover{color:%(lap)s;text-decoration-color:currentColor}
.fb{display:flex;flex-direction:column;align-items:center;gap:2px;text-align:center}
.g{transition:none}
.grow .g{opacity:0;transform:translateY(8px)}
.grow .g:focus-within,.grow .g:focus{opacity:1!important;transform:none!important}
@media(max-width:760px){.tail .price{grid-template-columns:minmax(0,1fr);padding-left:52px;padding-right:20px}.tail .pr{grid-column:1;margin-top:var(--prm,36px)}.tail .pr li,.tail .pr li:nth-child(odd),.tail .pr li:nth-child(even){width:auto;margin-left:0;text-align:left;padding:8px 0 8px 22px;margin-bottom:12px}.layer.front{display:none}}
""" % dict(g=GROUND, ink=INK, lap=LAPIS, desk=DESK, serif=SERIF)

TAIL_JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tail.js")).read()

HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cleophis, round 2</title>
%(fonts)s
<style>%(css)s</style>
</head>
<body>
<header class="nav">
<a class="brand" href="#top">%(crown)s<span>Cleophis</span></a>
<nav class="links" aria-label="Main"><a href="#top">Why Cleophis</a><a href="#top">Privacy</a><a href="#top">Subjects</a><a href="#get">Pricing</a><a class="btn" href="#get">Download</a></nav>
</header>
<main id="top">
<section class="story" aria-label="What Cleophis is">
<div class="pin"><div id="stage" class="stage">%(stage)s</div></div>
</section>
%(tail)s
<script>%(js)s</script>
<script>%(tailjs)s</script>
</body>
</html>
''' % dict(fonts=FONTS, css=CSS + CSS2, crown=crown(), stage=STAGE, price=price, js=JS, tail=TAIL, tailjs=TAIL_JS)

open(os.path.join(__import__('tempfile').gettempdir(), 'cleophis-desktop-preview.html'), 'w').write(HTML)
print(len(HTML))
