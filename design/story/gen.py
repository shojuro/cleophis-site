import math, random, json, sys, os

OUT = os.path.join(__import__('tempfile').gettempdir(), 'cleophis-round1') + os.sep
GROUND, INK, SEPIA, LAPIS, OX = '#E8D3A8', '#1C1814', '#8A6136', '#123C69', '#7E2A2E'
GOLD, CREAM, CLOTH_BROWN, CLOTH_DARK = '#E8C98A', '#F3E6C8', '#5E4026', '#2E2620'

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600'
         '&amp;family=Source+Sans+3:wght@400;600&amp;family=Inter:wght@600&amp;family=Cormorant+Garamond:wght@500;600'
         '&amp;family=Inter+Tight:wght@500;600&amp;display=swap">')

SERIF = "'Source Serif 4', Georgia, serif"
SANS = "'Source Sans 3', system-ui, sans-serif"
CORM = "'Cormorant Garamond', Georgia, serif"
TIGHT = "'Inter Tight', system-ui, sans-serif"

# ---------------------------------------------------------------- drawing
def f(v):
    return str(int(round(v)))

class Pen:
    def __init__(self):
        self.by_w = {}
    def add(self, w, pts):
        k = max(0.5, round(w * 2) / 2)
        self.by_w.setdefault(k, []).append('M' + ' L'.join(f(x) + ' ' + f(y) for x, y in pts))
    def svg(self, color, opacity=1):
        out = []
        for w in sorted(self.by_w):
            out.append('<path d="' + ' '.join(self.by_w[w]) + '" style="stroke-width:' + str(w) + '"></path>')
        op = '' if opacity == 1 else ';opacity:' + str(opacity)
        return ('<g style="fill:none;stroke:' + color + ';stroke-linecap:round;stroke-linejoin:round' + op + '">'
                + ''.join(out) + '</g>')

def neuron(cx, cy, s, seed, color=INK, opacity=1, spines=True, axon=True):
    R = random.Random(seed)
    pen = Pen()
    def branch(x, y, a, L, w, d):
        pts = [(x, y)]
        steps = 4
        for _ in range(steps):
            a += R.uniform(-0.22, 0.22)
            x += math.cos(a) * L / steps
            y += math.sin(a) * L / steps
            pts.append((x, y))
        pen.add(w, pts)
        if spines and d <= 2:
            for (px, py) in pts[1:-1]:
                if R.random() < 0.7:
                    sa = a + (math.pi / 2 if R.random() < 0.5 else -math.pi / 2) + R.uniform(-0.4, 0.4)
                    sl = R.uniform(2.0, 3.6) * s
                    pen.add(0.5, [(px, py), (px + math.cos(sa) * sl, py + math.sin(sa) * sl)])
        if d > 0:
            n = 2 if R.random() < 0.85 else 3
            spread = R.uniform(0.32, 0.62)
            for k in range(n):
                off = (k - (n - 1) / 2) * spread * 2 / max(1, n - 1) if n > 1 else 0
                branch(x, y, a + off + R.uniform(-0.12, 0.12), L * R.uniform(0.6, 0.78), max(w * 0.7, 0.5), d - 1)
    # apical dendrite up
    branch(cx, cy - 6 * s, -math.pi / 2 + R.uniform(-0.15, 0.15), 62 * s, 2.4 * s, 5)
    # basal dendrites
    for base in (0.08, 0.3, 0.7, 0.92):
        ang = math.pi * base + R.uniform(-0.12, 0.12)
        branch(cx, cy + 2 * s, ang, 30 * s, 1.7 * s, 3)
    if axon:
        # axon
        x, y, a = cx, cy + 5 * s, math.pi / 2
        pts = [(x, y)]
        for i in range(10):
            a += R.uniform(-0.12, 0.12)
            x += math.cos(a) * 13 * s
            y += math.sin(a) * 13 * s
            pts.append((x, y))
            if i in (4, 7):
                branch(x, y, a + (0.9 if i == 4 else -0.9), 16 * s, 0.6, 1)
        pen.add(max(0.6, 0.6 * s), pts)
    # soma: pyramidal
    soma = []
    for k in range(9):
        t = k / 9 * 2 * math.pi
        rr = 6.5 * s * (1.0 + 0.35 * math.sin(t) * -1) * R.uniform(0.9, 1.08)
        soma.append((cx + math.cos(t) * rr * 0.9, cy + math.sin(t) * rr))
    sp = 'M' + ' L'.join(f(x) + ' ' + f(y) for x, y in soma) + ' Z'
    op = '' if opacity == 1 else ';opacity:' + str(opacity)
    return pen.svg(color, opacity) + '<path d="' + sp + '" style="fill:' + color + ';stroke:none' + op + '"></path>'

def morph_lattice(x0, y0, w, h, cols, rows, seed, exclude=None, signal_row=None, color=INK):
    R = random.Random(seed)
    pts = {}
    for i in range(cols):
        t = i / (cols - 1)
        org = (1 - t) ** 1.6
        for j in range(rows):
            bx = x0 + w * i / (cols - 1)
            by = y0 + h * j / (rows - 1)
            jx, jy = R.uniform(-1, 1) * 26 * org, R.uniform(-1, 1) * 26 * org
            pts[(i, j)] = (bx + jx, by + jy, t)
    def ok(p):
        if not exclude:
            return True
        ex0, ey0, ex1, ey1 = exclude
        return not (ex0 <= p[0] <= ex1 and ey0 <= p[1] <= ey1)
    edges, sig = [], []
    sig_set = set()
    if signal_row is not None:
        j = signal_row
        path = []
        for i in range(cols):
            path.append((i, j))
            if R.random() < 0.3 and 0 < j < rows - 1:
                j += R.choice((-1, 1))
                path.append((i, j))
        for a, b in zip(path, path[1:]):
            sig_set.add((a, b)); sig_set.add((b, a))
    def edge_d(a, b):
        p, q = pts[a], pts[b]
        t = (p[2] + q[2]) / 2
        org = (1 - t) ** 1.4
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        dx, dy = q[0] - p[0], q[1] - p[1]
        L = math.hypot(dx, dy) or 1
        k = R.uniform(-1, 1) * 0.45 * L * org
        cx, cy = mx - dy / L * k, my + dx / L * k
        return 'M' + f(p[0]) + ' ' + f(p[1]) + ' Q' + f(cx) + ' ' + f(cy) + ' ' + f(q[0]) + ' ' + f(q[1])
    for i in range(cols):
        for j in range(rows):
            for (di, dj, prob) in ((1, 0, 0.9), (0, 1, 0.75), (1, 1, 0.22), (1, -1, 0.18)):
                a, b = (i, j), (i + di, j + dj)
                if b not in pts or R.random() > prob:
                    if (a, b) not in sig_set:
                        continue
                if b not in pts:
                    continue
                if not (ok(pts[a]) and ok(pts[b])):
                    continue
                (sig if (a, b) in sig_set else edges).append(edge_d(a, b))
    nodes, sig_nodes = [], []
    sig_pts = {a for e in sig_set for a in e}
    for key, p in pts.items():
        if not ok(p):
            continue
        r = 2.2 + 1.2 * (1 - p[2])
        if key in sig_pts:
            sig_nodes.append('<circle cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="3.6"></circle>')
        else:
            nodes.append('<circle cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="' + str(round(r, 1)) + '"></circle>')
    out = ('<path d="' + ' '.join(edges) + '" style="fill:none;stroke:' + color + ';stroke-width:0.9;stroke-linecap:round"></path>'
           + '<g style="fill:' + color + '">' + ''.join(nodes) + '</g>')
    if sig:
        out += ('<path d="' + ' '.join(sig) + '" style="fill:none;stroke:' + LAPIS + ';stroke-width:2;stroke-linecap:round"></path>'
                + '<g style="fill:' + LAPIS + '">' + ''.join(sig_nodes) + '</g>')
    return out

def tissue(x0, y0, x1, y1, n, seed, exclude, focus=None):
    R = random.Random(seed)
    out, placed, tries = [], [], 0
    while len(placed) < n and tries < 4000:
        tries += 1
        x, y = R.uniform(x0, x1), R.uniform(y0 + 120, y1 - 60)
        if exclude[0] - 60 <= x <= exclude[2] and exclude[1] - 160 <= y <= exclude[3]:
            continue
        if any(math.hypot(x - a, y - b) < 120 for a, b in placed):
            continue
        placed.append((x, y))
    for k, (x, y) in enumerate(placed):
        far = R.random() < 0.55
        s = R.uniform(0.7, 1.1) if far else R.uniform(1.1, 1.6)
        out.append(neuron(x, y, s, seed * 100 + k, SEPIA if far else INK, 0.75 if far else 1, spines=not far))
    if focus:
        out.append(neuron(focus[0], focus[1], focus[2], seed * 7 + 3, INK))
    return ''.join(out)

# ---------------------------------------------------------------- html bits
def crown(size=30):
    return ('<svg aria-hidden="true" width="' + str(size) + '" height="' + str(size) + '" viewBox="0 0 30 30">'
            '<g style="fill:' + LAPIS + '"><rect x="3" y="11" width="4" height="13"></rect><rect x="8" y="8" width="4" height="16"></rect>'
            '<rect x="13" y="6" width="4" height="18"></rect><rect x="18" y="8" width="4" height="16"></rect><rect x="23" y="11" width="4" height="13"></rect></g>'
            '<rect x="2" y="24" width="26" height="3" style="fill:' + SEPIA + '"></rect>'
            '<g style="fill:' + GOLD + ';stroke:' + SEPIA + ';stroke-width:0.8"><circle cx="10" cy="4" r="1.8"></circle><circle cx="15" cy="2.6" r="1.8"></circle><circle cx="20" cy="4" r="1.8"></circle></g></svg>')

def nav():
    link = 'color:' + INK + ';text-decoration:none'
    return ('<div style="position:absolute;left:0;right:0;top:0;height:88px;padding:0 96px;box-sizing:border-box;display:flex;align-items:center;justify-content:space-between;z-index:5;background:'+GROUND+'">'
            '<a href="#" style="display:flex;align-items:center;gap:10px;text-decoration:none;color:' + INK + '">' + crown() +
            '<span style="font-family:' + SERIF + ';font-weight:600;font-size:24px">Cleophis</span></a>'
            '<div style="display:flex;align-items:center;gap:32px;font-family:' + SANS + ';font-size:16px">'
            '<a href="#" style="' + link + '">Why Cleophis</a><a href="#" style="' + link + '">Privacy</a>'
            '<a href="#" style="' + link + '">Subjects</a><a href="#" style="' + link + '">Pricing</a>'
            '<a href="#" style="display:inline-flex;align-items:center;height:44px;padding:0 20px;border-radius:4px;background:' + LAPIS + ';color:' + CREAM + ';text-decoration:none;font-weight:600">Download</a>'
            '</div></div>')

def cta(font=SANS):
    return ('<div style="display:flex;align-items:center;gap:24px;margin-top:36px">'
            '<a href="#" style="display:inline-flex;align-items:center;height:52px;padding:0 26px;border-radius:4px;background:' + LAPIS + ';color:' + CREAM + ';font-family:' + SANS + ';font-weight:600;font-size:17px;text-decoration:none">Download for Windows</a>'
            '<span style="font-family:' + SANS + ';font-size:17px;color:' + INK + '">$10 a month. Works offline.</span></div>')

def shade(hx, f):
    h = hx.lstrip('#'); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    t = 255 if f > 0 else 0; f = abs(f)
    return '#%02x%02x%02x' % tuple(round(c + (t - c) * f) for c in (r, g, b))

def cover(title, subj, num, bg, w, faded=False, style=''):
    h = round(w * 1.4)
    spine, edge, ins = round(w * 0.085), max(3, round(w * 0.03)), max(5, round(w * 0.06))
    big = w >= 110
    tsize = round(w * (0.105 if len(title) > 12 else 0.13))
    op = ';opacity:0.5' if faded else ''
    rad = max(3, round(w * 0.022))
    sheen = 'linear-gradient(150deg, %s 0%%, %s 42%%, %s 100%%)' % (shade(bg, .14), bg, shade(bg, -.22))
    inner = ''
    if title:
        inner = (('<span style="font-family:Inter, sans-serif;font-weight:600;font-size:' + str(max(6, round(w * 0.042))) + 'px;letter-spacing:0.18em;color:' + GOLD + '">THE CLEOPHIS LIBRARY</span>' if big else '<span></span>')
                 + '<span style="display:flex;flex-direction:column;align-items:center;gap:' + str(round(w * 0.04)) + 'px">'
                 + '<span style="font-family:' + SERIF + ';font-size:' + str(tsize) + 'px;line-height:1.12;color:' + GOLD + ';text-shadow:0 1px 0 rgba(0,0,0,0.25)">' + title + '</span>'
                 + '<span style="width:' + str(round(w * 0.22)) + 'px;height:1px;background:' + GOLD + '"></span>'
                 + ('<span style="font-family:' + SERIF + ';font-size:' + str(max(7, round(w * 0.07))) + 'px;color:' + GOLD + '">' + subj + '</span>' if subj else '')
                 + '</span>'
                 + ('<span style="font-family:' + SERIF + ';font-size:' + str(max(7, round(w * 0.065))) + 'px;letter-spacing:0.06em;color:' + GOLD + '">' + num + '</span>' if (num and big) else '<span></span>'))
    return ('<div style="position:relative;flex:none;width:' + str(w) + 'px;height:' + str(h) + 'px;background:' + sheen + ';border-radius:2px ' + str(rad) + 'px ' + str(rad) + 'px 2px;'
            'box-shadow:0 6px 12px rgba(28,24,20,0.22), inset 0 0 0 1px rgba(255,255,255,0.06), inset -6px 0 12px rgba(0,0,0,0.12)' + op + ';' + style + '">'
            '<div style="position:absolute;left:0;top:0;bottom:0;width:' + str(spine) + 'px;border-radius:2px 0 0 2px;background:linear-gradient(90deg, rgba(0,0,0,0.34), rgba(0,0,0,0.12) 60%, rgba(255,255,255,0.10))"></div>'
            '<div style="position:absolute;left:' + str(spine) + 'px;top:0;bottom:0;width:1px;background:rgba(0,0,0,0.35)"></div>'
            '<div style="position:absolute;left:' + str(spine + 1) + 'px;top:0;bottom:0;width:1px;background:rgba(255,255,255,0.12)"></div>'
            '<div style="position:absolute;right:0;top:' + str(round(w * 0.03)) + 'px;bottom:' + str(round(w * 0.03)) + 'px;width:' + str(edge) + 'px;border-radius:0 2px 2px 0;background:repeating-linear-gradient(0deg,#EEE0BE 0 2px,#D9C7A0 2px 3px);box-shadow:inset 1px 0 2px rgba(0,0,0,0.25)"></div>'
            '<div style="position:absolute;left:' + str(spine + ins) + 'px;right:' + str(edge + ins) + 'px;top:' + str(ins) + 'px;bottom:' + str(ins) + 'px;border:1px solid rgba(232,201,138,0.7);box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:' + str(round(w * 0.07)) + 'px ' + str(round(w * 0.04)) + 'px;text-align:center">'
            + inner + '</div></div>')

ALG = ('Algebra I', 'Mathematics', 'No. 01', OX)
HIS = ('US History: The Civil War', 'History', 'Coming soon', LAPIS)
SOON = [('Pre-Algebra', 'Coming soon', '', CLOTH_BROWN), ('Geometry', 'Coming soon', '', CLOTH_DARK),
        ('SAT Math', 'Coming soon', '', LAPIS), ('English', 'Coming soon', '', OX)]

def laptop(W, x, y):
    H = round(W * 0.625)
    b = round(W * 0.03)
    cw = round(W * 0.2)
    shelf = ''.join(cover(t, s, n, c, cw, faded=(n == ''), style='margin-right:' + str(round(W * 0.03)) + 'px') for t, s, n, c in [ALG, HIS, SOON[0]])
    app = ('<div style="height:' + str(round(W * 0.06)) + 'px;display:flex;align-items:center;justify-content:space-between;padding:0 ' + str(round(W * 0.04)) + 'px;border-bottom:1px solid #2A3240">'
           '<span style="font-family:' + SERIF + ';font-weight:600;font-size:' + str(round(W * 0.03)) + 'px;color:' + CREAM + '">Cleophis</span>'
           '<span style="font-family:' + SANS + ';font-size:' + str(round(W * 0.022)) + 'px;color:#C9D2DE;display:flex;align-items:center;gap:6px"><span style="width:7px;height:7px;border-radius:50%;background:#6FBF8E"></span>Works offline</span></div>'
           '<div style="padding:' + str(round(W * 0.05)) + 'px ' + str(round(W * 0.06)) + 'px 0"><div style="font-family:' + SERIF + ';font-size:' + str(round(W * 0.032)) + 'px;color:' + CREAM + ';margin-bottom:' + str(round(W * 0.03)) + 'px">Your library</div>'
           '<div style="display:flex;align-items:flex-end;padding-bottom:6px;border-bottom:3px solid #3A3128">' + shelf + '</div></div>')
    return ('<div style="position:absolute;left:' + str(x) + 'px;top:' + str(y) + 'px;display:flex;flex-direction:column;align-items:center">'
            '<div style="width:' + str(W) + 'px;height:' + str(H) + 'px;box-sizing:border-box;border:' + str(b) + 'px solid ' + INK + ';border-radius:' + str(b + 4) + 'px ' + str(b + 4) + 'px 3px 3px;background:#141A22;overflow:hidden">' + app + '</div>'
            '<div style="width:' + str(round(W * 1.16)) + 'px;height:' + str(round(b * 0.9)) + 'px;background:#3A2E24;border-radius:0 0 12px 12px"></div></div>')

def text_block(head, body, font, size, lh, tracking='0', weight=400, with_cta=False, top=190, width=640, body_font=SANS):
    return ('<div style="position:absolute;left:96px;top:' + str(top) + 'px;width:' + str(width) + 'px">'
            '<h1 style="margin:0;font-family:' + font + ';font-weight:' + str(weight) + ';font-size:' + str(size) + 'px;line-height:' + str(lh) + ';letter-spacing:' + tracking + ';color:' + INK + '">' + head + '</h1>'
            '<p style="margin:28px 0 0;max-width:520px;font-family:' + body_font + ';font-size:20px;line-height:1.55;color:' + INK + '">' + body + '</p>'
            + (cta() if with_cta else '') + '</div>')

def page(title, inner, scene=''):
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>' + title + '</title>\n<script src="./support.js"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n'
            + FONTS + '\n<style>\nbody{margin:0}\na{color:' + LAPIS + '}a:hover{color:' + INK + '}\n</style>\n</helmet>\n'
            '<div style="position:relative;width:1440px;height:900px;overflow:hidden;background:' + GROUND + '">\n'
            + ('<svg aria-hidden="true" width="1440" height="900" viewBox="0 0 1440 900" style="position:absolute;left:0;top:0">' + scene + '</svg>\n' if scene else '')
            + nav() + '\n' + inner + '\n</div>\n</x-dc>\n'
            '<script type="text/x-dc" data-dc-script data-props=\'{"$preview":{"width":1440,"height":900}}\'>\n'
            'class Component extends DCLogic {\n  renderVals() {\n    return {};\n  }\n}\n</script>\n</body>\n</html>\n')

COPY = {
    1: ('A tutor that lives on your family&#8217;s shelf.',
        'Cleophis is a library of subject tutors that runs on your own computer. Algebra I is on the shelf today, with more subjects on the way.'),
    2: ('It explains. It waits. It asks.',
        'Cleophis works through each problem step by step, as many times as it takes, until your student reaches the answer on their own.'),
    3: ('A whole tutor, small enough to keep.',
        'The AI is downloaded, not streamed. It runs on the computer in front of your student, even with the Wi-Fi off.'),
    4: ('Nothing leaves the house.',
        'Questions, homework and conversations stay on your own device. No tracking, no usage reports.'),
}

def shelf_line(x0, x1, y, w=1.5, color=SEPIA):
    return '<path d="M' + f(x0) + ' ' + f(y) + ' L' + f(x1) + ' ' + f(y) + '" style="fill:none;stroke:' + color + ';stroke-width:' + str(w) + '"></path>'

# ---------------------------------------------------------------- direction A: only the line survives
def A(n):
    head, body = COPY[n]
    tb = text_block(head, body, SERIF, 68, 1.06, '-0.01em', 400, with_cta=n in (1, 4), top=190, width=620)
    LINE_Y = 640
    if n == 1:
        scene = shelf_line(0, 1440, LINE_Y)
        books = [ALG, HIS] + SOON[:3]
        row = ''
        x = 752
        for i, (t, s, num, c) in enumerate(books):
            lift = 'transform:translateY(-34px)' if i == 0 else ''
            row += '<div style="position:absolute;left:' + str(x) + 'px;top:' + str(LINE_Y - 168 - 1) + 'px">' + cover(t, s, num, c, 120, faded=(num == ''), style=lift) + '</div>'
            x += 132
        inner = tb + row
    elif n == 2:
        scene = shelf_line(0, 1040, LINE_Y) + neuron(1040, 490, 1.8, 11)
        inner = tb
    elif n == 3:
        scene = shelf_line(0, 780, LINE_Y) + morph_lattice(780, 200, 560, 440, 9, 7, 5, signal_row=4)
        inner = tb
    else:
        scene = (shelf_line(0, 1440, LINE_Y)
                 + '<path d="M840 628 L860 290 Q862 278 874 278 L1266 278 Q1278 278 1280 290 L1300 628" style="fill:none;stroke:' + INK + ';stroke-width:1.5;stroke-linejoin:round"></path>'
                 + '<path d="M800 628 L1340 628 Q1336 640 1324 640 L816 640 Q804 640 800 628 Z" style="fill:none;stroke:' + INK + ';stroke-width:1.5;stroke-linejoin:round"></path>'
                 + shelf_line(918, 1222, 520, 1.2, INK))
        mini = ''
        x = 930
        for (t, s, num, c) in [ALG, HIS, SOON[0]]:
            mini += '<div style="position:absolute;left:' + str(x) + 'px;top:' + str(520 - 112 - 1) + 'px">' + cover(t, s, num, c, 80, faded=(num == '')) + '</div>'
            x += 92
        inner = tb + mini
    return page('A' + str(n) + ' ' + ['The library', 'The mind', 'The model', 'Home'][n - 1], inner, scene)

# ---------------------------------------------------------------- direction B: the traveling book
def open_book(x, y, pw, ph, left_html, right_svg):
    return ('<div style="position:absolute;left:' + str(x) + 'px;top:' + str(y) + 'px;display:flex;box-shadow:0 18px 30px rgba(28,24,20,0.25)">'
            '<div style="width:' + str(pw) + 'px;height:' + str(ph) + 'px;box-sizing:border-box;padding:' + str(round(pw * 0.12)) + 'px;background:#F3E6C8;border-right:1px solid #D9C69E;border-radius:3px 0 0 3px">' + left_html + '</div>'
            '<div style="position:relative;width:' + str(pw) + 'px;height:' + str(ph) + 'px;box-sizing:border-box;background:#F6EBD2;border-radius:0 3px 3px 0">' + right_svg + '</div></div>')

def B(n):
    head, body = COPY[n]
    tb = text_block(head, body, CORM, 80, 1.0, '-0.005em', 500, with_cta=n in (1, 4), top=180, width=600)
    if n == 1:
        scene = shelf_line(660, 1440, 600)
        row, x = '', 740
        for i, (t, s, num, c) in enumerate([HIS] + SOON):
            row += '<div style="position:absolute;left:' + str(x) + 'px;top:' + str(600 - 151 - 1) + 'px">' + cover(t, s, num, c, 108, faded=(num == '')) + '</div>'
            x += 118 if i != 1 else 118 + 118
        hero = '<div style="position:absolute;left:942px;top:300px">' + cover(*ALG, w=210, style='box-shadow:0 26px 40px rgba(28,24,20,0.35)') + '</div>'
        inner = tb + row + hero
    elif n == 2:
        steps = ''.join('<div style="font-family:' + SERIF + ';font-size:' + sz + 'px;line-height:1.5;color:' + INK + '">' + s + '</div>' for s, sz in [
            ('2x + 5 = 17', '26'), ('2x + 5 &#8722; 5 = 17 &#8722; 5', '20'), ('2x = 12', '20'), ('x = 6', '26')])
        left = ('<div style="font-family:' + SERIF + ';font-size:15px;letter-spacing:0.04em;color:' + SEPIA + ';margin-bottom:22px">Algebra I</div>' + steps
                + '<div style="margin-top:26px;font-family:' + SERIF + ';font-style:italic;font-size:17px;line-height:1.5;color:' + INK + '">What would you undo first?</div>')
        right = ('<svg aria-hidden="true" width="330" height="440" viewBox="0 0 330 440" style="position:absolute;left:0;top:0">' + neuron(165, 240, 1.15, 23) + '</svg>'
                 '<div style="position:absolute;left:0;right:0;bottom:14px;text-align:center;font-family:' + SERIF + ';font-style:italic;font-size:14px;color:' + INK + '">Fig. 1. A question, travelling</div>')
        inner = tb + open_book(744, 230, 330, 440, left, right)
        scene = ''
    elif n == 3:
        left = ('<div style="font-family:' + SERIF + ';font-size:16px;line-height:1.6;color:' + INK + '">2x + 5 = 17<br>2x = 12<br>x = 6</div>')
        right = '<svg aria-hidden="true" width="170" height="230" viewBox="0 0 170 230" style="position:absolute;left:0;top:0">' + neuron(85, 150, 0.65, 23) + '</svg>'
        inner = tb + open_book(730, 440, 170, 230, left, right)
        scene = morph_lattice(1000, 150, 390, 470, 7, 8, 9, exclude=(715, 425, 1085, 690), signal_row=2)
    else:
        scene = shelf_line(700, 1440, 698, 2)
        inner = tb + laptop(560, 790, 330)
    return page('B' + str(n) + ' ' + ['The library', 'The mind', 'The model', 'Home'][n - 1], inner, scene)

# ---------------------------------------------------------------- direction C: the camera move
C_SUB = {1: 'Every subject is its own book, written to teach one thing well. Algebra I is on the shelf today, with more on the way.',
         2: 'It explains each step, waits while your student thinks, and asks the next question instead of handing over the answer.',
         3: 'The whole tutor is downloaded to your computer. It keeps working with the Wi-Fi off.',
         4: 'Questions, homework and conversations stay on your own device. No tracking, no usage reports.'}

def C(n):
    pinned = ('<div style="position:absolute;left:96px;top:600px;width:1180px">'
              '<h1 style="margin:0;font-family:' + TIGHT + ';font-weight:600;font-size:84px;line-height:1;letter-spacing:-0.035em;color:' + INK + '">Wisdom, kept at home.</h1>'
              '<p style="margin:24px 0 0;max-width:660px;font-family:' + SERIF + ';font-size:21px;line-height:1.5;color:' + INK + '">' + C_SUB[n] + '</p></div>')
    ctab = ''
    if n in (1, 4):
        ctab = ('<div style="position:absolute;left:96px;top:812px;display:flex;align-items:center;gap:24px">'
                '<a href="#" style="display:inline-flex;align-items:center;height:52px;padding:0 26px;border-radius:4px;background:' + LAPIS + ';color:' + CREAM + ';font-family:' + SANS + ';font-weight:600;font-size:17px;text-decoration:none">Download for Windows</a>'
                '<span style="font-family:' + SANS + ';font-size:17px;color:' + INK + '">$10 a month. Works offline.</span></div>')
    EX = (0, 560, 1100, 900)
    if n == 1:
        scene = shelf_line(0, 1440, 300, 2) + shelf_line(0, 1440, 520, 2)
        row1 = [SOON[1], None, ALG, None, None, HIS, None, SOON[0], None, None, SOON[2]]
        row2 = [None, SOON[3], None, None, None, None, None, None, None, None, None]
        pal = [OX, LAPIS, CLOTH_BROWN, CLOTH_DARK]
        books = ''
        for r, (row, yb) in enumerate([(row1, 300), (row2, 520)]):
            x = 24
            for i, b in enumerate(row):
                if b is None:
                    books += '<div style="position:absolute;left:' + str(x) + 'px;top:' + str(yb - 146 - 1) + 'px">' + cover('', '', '', pal[(i * 3 + r) % 4], 104, faded=True) + '</div>'
                else:
                    books += '<div style="position:absolute;left:' + str(x) + 'px;top:' + str(yb - 146 - 1) + 'px">' + cover(*b, w=104) + '</div>'
                x += 128
        inner = books + pinned + ctab
    elif n == 2:
        scene = tissue(0, 88, 1440, 900, 16, 31, EX, focus=(1150, 460, 2.0))
        inner = pinned
    elif n == 3:
        scene = morph_lattice(40, 140, 1360, 400, 16, 6, 13, signal_row=3) + morph_lattice(1130, 640, 270, 220, 5, 4, 14)
        inner = pinned
    else:
        scene = shelf_line(820, 1440, 200, 2) + shelf_line(760, 1440, 712, 2)
        mini, x = '', 900
        for (t, s, num, c) in [ALG, HIS] + SOON[:3]:
            mini += '<div style="position:absolute;left:' + str(x) + 'px;top:' + str(200 - 98 - 1) + 'px">' + cover(t, s, num, c, 70, faded=(num == '')) + '</div>'
            x += 84
        inner = mini + laptop(400, 1000, 448) + pinned + ctab
    return page('C' + str(n) + ' ' + ['The library', 'The mind', 'The model', 'Home'][n - 1], inner, scene)

if __name__ == '__main__':
    which = sys.argv[1:]
    for key in which:
        d, n = key[0], int(key[1])
        html = {'A': A, 'B': B, 'C': C}[d](n)
        open(OUT + key + '.dc.html', 'w').write(html)
        print(key, len(html))
