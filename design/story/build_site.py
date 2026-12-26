# Turns the round-4 desktop story and the round-5 phone story into files for the Next.js site.
# Run from anywhere: python design/story/build_site.py  (writes into this repository).
# Needs: pip install Hershey-Fonts playwright, plus Google Chrome (or set CHROME=/path/to/chrome).
# Fonts are copied from npm @fontsource packages if FONTSOURCE points to a node_modules/@fontsource folder;
# otherwise the files already in public/fonts are kept.
import builtins, json, os, re, shutil, sys, gzip
def open(path, mode='r'):   # same bytes on every system
    return builtins.open(path, mode) if 'b' in mode else builtins.open(path, mode, encoding='utf-8', newline='\n' if 'w' in mode else None)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')

SITE = os.path.normpath(os.path.join(HERE, '..', '..'))
OUT_PUB = SITE + '/public/home'
os.makedirs(OUT_PUB, exist_ok=True)
os.makedirs(SITE + '/components/home', exist_ok=True)
os.makedirs(SITE + '/public/fonts', exist_ok=True)

# ------------------------------------------------------------------ load both prototypes
D = {'__file__': os.path.join(HERE, 'build_desktop.py')}
exec(compile(open(os.path.join(HERE, 'build_desktop.py')).read().split('\nHTML = ')[0], 'build.py', 'exec'), D)
import importlib.util
spec = importlib.util.spec_from_file_location('bp', os.path.join(HERE, 'build_phone.py'))
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)   # also rewrites phone/index.html (harmless)
from gen import crown, neuron, SEPIA

# ------------------------------------------------------------------ shared content
CTA_NOTE = 'For Windows 10 or newer with 4 GB of memory. $5 a month for founding families.'
PRICE_CTA_NOTE = 'Free to install on Windows 10 or newer. You pay in the app when you pick your first subject.'
FAQ = [
    ('What does it run on?', 'Any PC with Windows 10 or newer and at least 4 GB of memory. Mac, Linux and Android are on the way.'),
    ('Is it really private?', 'Yes, in the way that matters. The tutoring happens entirely on your device, and what your child says to the tutor is never sent anywhere. Your account only handles sign-in, family profiles and billing. It can&#8217;t see the conversations.'),
    ('Why is there an account?', 'Two reasons: it handles your subscription, and it gives everyone in the house their own space. Mom, dad and each kid can have their own tutor, their own subjects and their own conversations, separate and private.'),
    ('Does it just hand over answers?', 'It&#8217;s built to teach: walking through problems step by step and checking understanding along the way, the way a good tutor would.'),
    ('When does it need the internet?', 'To download the app, to sign in, and to add new subject tutors. The tutoring itself runs fully offline. And if you&#8217;ve signed in on a device before, it remembers you, so you can get back in even without a connection.'),
    ('What does it cost?', '$10 a month for the whole family. Installing is free; you pay inside the app when you pick your first subject. The first 100 families to subscribe pay $5 a month for as long as they stay subscribed, and you can cancel anytime.'),
]
def faq_html(cls=''):
    items = ''.join('<details class="q"><summary>%s</summary><p>%s</p></details>' % qa for qa in FAQ)
    return '<section class="faq %s" aria-labelledby="faq-h"><h2 id="faq-h">Questions parents ask.</h2>%s</section>' % (cls, items)
MORE = '<p class="more g"><a href="/how-it-works">See everything inside Cleophis</a></p>'

# the founder, in his own words, signed in the tutor's blue hand
def signature(text='Patrick Jackson', size=30):
    from HersheyFonts import HersheyFonts
    f = HersheyFonts(); f.load_default_font('scripts'); f.normalize_rendering(size)
    paths, xs, ys = [], [], []
    for stroke in f.strokes_for_text(text):
        pts = []
        for sx, sy in stroke:
            px, py = 4 + sx + 0.14 * sy, size + 4 - sy
            pts.append('%.1f %.1f' % (px, py)); xs.append(px); ys.append(py)
        paths.append('M' + ' L'.join(pts))
    w, h = max(xs) + 6, max(ys) + 10
    flourish = 'M%.1f %.1f q %.1f 7 %.1f 1' % (8, h - 5, w * .45, w * .8)
    return ('<svg class="sig" role="img" aria-label="Signed, Patrick Jackson" width="%d" height="%d" viewBox="0 0 %.1f %.1f">'
            '<path d="%s %s" style="fill:none;stroke:#123C69;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round"></path></svg>') % (round(w), round(h), w, h, ' '.join(paths), flourish)
FOUNDER = ('<section class="founder g" aria-labelledby="founder-h"><h2 id="founder-h">Built by a teacher.</h2>'
           '<blockquote><p>I have taught and tutored students from kindergarten to age 77, and I have seen what extra one-on-one help does for a student. '
           'I have also watched children&#8217;s privacy get traded away to provide it. Cleophis is that extra help without the trade.</p></blockquote>'
           + signature() +
           '<p class="who">Patrick Jackson, founder. Ten years in the classroom, five years of private tutoring, and a former U.S. military IT lead. '
           'He built the offline tutor himself.</p>'
           '<p class="more"><a href="/how-it-works#h-who">More about who built it</a></p></section>')
LINKS = [('Download', '/download'), ('How it works', '/how-it-works'), ('Feedback', '/feedback'), ('Privacy', '/privacy'),
         ('Subjects', '/how-it-works#h-subjects'), ('For co-ops', '/co-ops'), ('For investors', '/investors'), ('Have a code?', '/download#code'), ('Contact: hello@cleophis.com', 'mailto:hello@cleophis.com')]

# ------------------------------------------------------------------ desktop: externalize the neuron fields
stage = D['STAGE']
def cut_group(html, gid):
    m = re.search(r'<g id="%s"[^>]*>' % gid, html)
    i = m.end(); depth = 1; pat = re.compile(r'<(/?)g\b[^>]*?(/?)>')
    for t in pat.finditer(html, i):
        if t.group(1) == '' and t.group(2) != '/': depth += 1
        elif t.group(1) == '/': depth -= 1
        if depth == 0: return m.start(), i, t.start(), t.end()
    raise ValueError(gid)
BOX = (-400, -400, 2240, 1700)   # field drawings spill past the 1440x900 stage
for gid in ['f-far', 'f-mid', 'f-near']:
    s0, i0, i1, s1 = cut_group(stage, gid)
    inner = stage[i0:i1]
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="%d %d %d %d" width="%d" height="%d">%s</svg>' % (BOX + (BOX[2], BOX[3]) + (inner,))
    open('%s/%s.svg' % (OUT_PUB, gid), 'w').write(svg)
    img = '<image data-href="/home/%s.svg" x="%d" y="%d" width="%d" height="%d" preserveAspectRatio="none"></image>' % ((gid,) + BOX)
    stage = stage[:i0] + img + stage[i1:]

# headline is the page's h1; CTAs go to the real download page
stage = stage.replace('<h2 style="font-size:80px">A tutor that lives on your family&#8217;s shelf.</h2>',
                      '<h1 style="font-size:80px">A tutor that lives on your family&#8217;s shelf.</h1>')
assert '<h1 ' in stage
stage = stage.replace('<a class="btn" href="#get">Download for Windows</a><span>$5 a month for founding families. Works offline.</span>',
                      '<a class="btn" href="/download">Download for Windows</a><span>%s</span>' % CTA_NOTE)
assert CTA_NOTE in stage

# tail: background neurons load later as images; FAQ + "see everything" join the left column; footer links are relative
tail = D['TAIL']
bn_i = [0]
def ext_bn(m):
    k = bn_i[0]; bn_i[0] += 1
    open('%s/bn-%d.svg' % (OUT_PUB, k), 'w').write(m.group(2).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1))
    return '%s<img data-src="/home/bn-%d.svg" alt="" width="300" height="320"></div>' % (m.group(1), k)
tail = re.sub(r'(<div class="bn" style="[^"]*">)(<svg aria-hidden="true" width="300" height="320".*?</svg>)</div>', ext_bn, tail, flags=re.S)
assert bn_i[0] == 12, bn_i
tail = tail.replace('<a class="btn" href="https://cleophis.com/download">Download for Windows</a><span>Free to install. You pay in the app when you pick your first subject.</span>',
                    '<a class="btn" href="/download">Download for Windows</a><span>%s</span>' % PRICE_CTA_NOTE)
note = '<p class="note g" data-a="note">After the first 100 families, Cleophis is $10 a month, everything included. A human tutor runs about $60 an hour.</p>'
assert note in tail
tail = tail.replace(note, note + MORE.replace('class="more g"', 'class="more g" data-a="note"'))
# the founder's story and the questions sit side by side under the price, with the ink line running between them
price_end = '</ul></div></section><footer'
assert price_end in tail
tail = tail.replace(price_end, '</ul></div><div class="lower">' + FOUNDER + faq_html('g') + '</div></section><footer')
tail = re.sub(r'<nav aria-label="Footer" class="fl">.*?</nav>',
              '<nav aria-label="Footer" class="fl">%s</nav>' % ''.join('<a class="g" data-a="fl" href="%s">%s</a>' % (h, t) for t, h in LINKS), tail, flags=re.S)
tail = tail.replace('</div></main>', '</div>')   # the page supplies <main>

# the header is components/SiteHeader.jsx, shared with every other page
DESK_HTML = '<div id="top" class="story-root"><section class="story" aria-label="What Cleophis is"><div class="pin"><div id="stage" class="stage">%s</div></div></section>%s' % (stage, tail)

# ------------------------------------------------------------------ phone: content edits, then prefix every id with m-
body = P.BODY % dict(crown=crown(), ring=P.ring_html(), book=P.book_html(), neuron=P.neuron_html(), desk=P.desk_html(),
                     bg1=P.bg(901, .9), bg2=P.bg(902, 1.0),
                     items=''.join('<li>%s</li>' % x for x in P.PRICE_ITEMS),
                     links=''.join('<a class="g" href="%s">%s</a>' % (h, t) for t, h in LINKS))
body = body.replace('<span>$5 a month for founding families. Works offline.</span>', '<span>%s</span>' % CTA_NOTE)
body = body.replace('href="https://cleophis.com/download">Download for Windows</a><span>Free to install. You pay in the app when you pick your first subject.</span>',
                    'href="/download">Download for Windows</a><span>%s</span>' % PRICE_CTA_NOTE)
body = body.replace('https://cleophis.com/download', '/download')
pnote = '<p class="note g">After the first 100 families, Cleophis is $10 a month, everything included. A human tutor runs about $60 an hour.</p>'
assert pnote in body
body = body.replace(pnote, pnote + MORE + FOUNDER.replace('class="founder g"', 'class="founder g blk-in"') + faq_html('g blk-in'))
body = body.replace('<main id="top">', '<div id="top" class="story-root">').replace('</main>', '</div>')
assert CTA_NOTE in body and PRICE_CTA_NOTE in body and 'cleophis.com/' not in body.replace('hello@cleophis.com', '')

ids = sorted(set(re.findall(r'\sid="([^"]+)"', body)), key=len, reverse=True)
hexlike = [i for i in ids if re.fullmatch(r'[0-9a-fA-F]{3,8}', i)]
assert not hexlike, hexlike
def pre_html(h):
    for i in ids:
        h = h.replace('id="%s"' % i, 'id="m-%s"' % i).replace('url(#%s)' % i, 'url(#m-%s)' % i).replace('href="#%s"' % i, 'href="#m-%s"' % i)
        for attr in ('aria-labelledby', 'aria-describedby', 'aria-controls', 'for'):
            h = h.replace('%s="%s"' % (attr, i), '%s="m-%s"' % (attr, i))
    return h
def pre_code(c):
    for i in ids:
        c = re.sub(r'#%s(?![\w-])' % re.escape(i), '#m-' + i, c)
        c = c.replace("getElementById('%s')" % i, "getElementById('m-%s')" % i)
    return c
MOB_HTML = pre_html(body)
assert 'id="faq-h"' not in MOB_HTML and 'id="m-faq-h"' in MOB_HTML
assert not re.search(r'(aria-labelledby|aria-describedby|aria-controls|for)="(?!m-)', MOB_HTML), 'unprefixed reference in phone markup'
MOB_CSS = pre_code(P.CSS)
MOB_JS = pre_code(P.JS)

# ------------------------------------------------------------------ CSS scoping
def scope_css(css, scope):
    out, i, n = [], 0, len(css)
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    def block_end(s, j):
        d = 0
        for k in range(j, len(s)):
            if s[k] == '{': d += 1
            elif s[k] == '}':
                d -= 1
                if d == 0: return k
        raise ValueError('unbalanced')
    def pre_sel(sel):
        sel = sel.strip()
        if not sel: return sel
        if re.match(r'^(html|body|:root)\b', sel):
            rest = re.sub(r'^(html|body|:root)', '', sel).strip()
            return (scope + ' ' + rest) if rest else scope
        return scope + ' ' + sel
    def walk(s):
        res, j = [], 0
        while j < len(s):
            b = s.find('{', j)
            if b < 0: break
            head = s[j:b].strip(); e = block_end(s, b); inner = s[b + 1:e]
            if head.startswith('@media') or head.startswith('@supports'):
                res.append('%s{%s}' % (head, walk(inner)))
            elif head.startswith('@'):
                res.append('%s{%s}' % (head, inner))
            else:
                parts, d, cur = [], 0, ''
                for ch in head:
                    if ch == '(': d += 1
                    if ch == ')': d -= 1
                    if ch == ',' and d == 0: parts.append(cur); cur = ''
                    else: cur += ch
                parts.append(cur)
                res.append('%s{%s}' % (','.join(pre_sel(p) for p in parts), inner))
            j = e + 1
        return ''.join(res)
    return walk(css)

DESK_CSS_RAW = (D['CSS'] + D['CSS2']).replace('.txt h2', '.txt h1,.txt h2')
FAQ_CSS = '''
.founder{margin-top:72px;position:relative;z-index:2}
.founder h2,.faq h2{margin:0 0 16px;font:500 34px/1.1 var(--f-display);letter-spacing:-.005em}
.founder blockquote{margin:0;padding:0 0 0 16px;border-left:2px solid var(--c-sepia)}
.founder blockquote p{margin:0;font:italic 500 20px/1.45 var(--f-display);color:var(--c-ink)}
.founder .sig{display:block;margin:16px 0 0 12px;max-width:100%;height:auto}
.founder .who{margin:12px 0 0;font-size:16px;line-height:1.5;color:var(--c-ink2)}
.founder .more{margin-top:8px}
.faq{margin-top:72px;position:relative;z-index:2}
.faq .q{border-top:1px solid var(--c-rule)}
.faq .q:last-child{border-bottom:1px solid var(--c-rule)}
.faq summary{position:relative;isolation:isolate;list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:16px;min-height:56px;padding:8px 0;font:600 17px/1.3 var(--f-sans);-webkit-tap-highlight-color:transparent}
.faq summary::before{content:"";position:absolute;inset:0 -12px;z-index:-1;border-radius:var(--r-control);background:var(--c-card);opacity:0;transition:opacity var(--d-press) var(--ease)}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";font:400 26px/1 var(--f-serif);color:var(--c-lapis);flex:none;transition:transform var(--d-lift) var(--ease)}
.faq details[open] summary::after{transform:rotate(45deg)}
.faq summary:active::before{opacity:1}
.faq .q p{margin:0 0 20px;max-width:var(--measure);font-size:17px;line-height:var(--lh-text);color:var(--c-ink2)}
.more{margin:12px 0 0}
.more a{display:inline-flex;align-items:center;min-height:44px;font-weight:600;color:var(--c-lapis)}
@media (hover:hover){.faq summary:hover{color:var(--c-lapis)}.faq summary:hover::before{opacity:1}}
@media (prefers-reduced-motion:no-preference){.faq details[open] p{animation:story-answer 300ms var(--ease)}}
@media (prefers-reduced-motion:reduce){.faq summary::before,.faq summary::after{transition:none}}
'''
# Which story shows. The phone story is laid out as an ordinary page, so it is also what people get
# when scripts are off (scripting:none) or never arrive (html.no-story, set in app/page.jsx).
WIDE = '(min-width:1000px) and (min-aspect-ratio:5/4)'
FALLBACK = '%(on)s.home-d,%(on)s.lnk.only-d{display:none!important}%(on)s.home-m{display:block!important;max-width:760px;margin:0 auto!important}%(on)s.lnk.only-m{display:inline-flex!important}%(on)s#m-nmc{r:330px}%(on)s#m-fmc{r:380px}%(on)s#m-app{opacity:1!important}%(on)s.home-m .foot{padding-left:var(--pl)!important}'
SWITCH = '''
html:has(.home){background:var(--c-ground);scroll-padding-top:calc(var(--header) + 16px)}
html:has(.home) body{margin:0;background:var(--c-ground)}
body:has(.home) .sh{margin-bottom:calc(-1 * var(--header))}
.home-d,.only-d{display:none!important}
@media WIDE{.home-d{display:block!important}.lnk.only-d{display:inline-flex!important}.home-m,.only-m{display:none!important}
body:has(.home){--sh-gutter:max(20px,calc(50vw - 624 * min(100vw / 1440, 100vh / 900)))}}
@media (scripting:none){FALLBACK_A}
FALLBACK_B
@media (prefers-reduced-motion:no-preference){html:has(.home){scroll-behavior:smooth}}
@keyframes story-answer{from{opacity:0;transform:translateY(-4px)}}
'''.replace('WIDE', WIDE).replace('FALLBACK_A', FALLBACK % dict(on='')).replace('FALLBACK_B', FALLBACK % dict(on='html.no-story '))
F = os.environ.get('FONTSOURCE', '').rstrip('/') + '/'
FONTS = [('Cormorant Garamond', 500, 'normal', 'cormorant-garamond', 'latin-500-normal'), ('Cormorant Garamond', 600, 'normal', 'cormorant-garamond', 'latin-600-normal'),
         ('Cormorant Garamond', 500, 'italic', 'cormorant-garamond', 'latin-500-italic'), ('Source Sans 3', 400, 'normal', 'source-sans-3', 'latin-400-normal'),
         ('Source Sans 3', 600, 'normal', 'source-sans-3', 'latin-600-normal'), ('Source Serif 4', 400, 'normal', 'source-serif-4', 'latin-400-normal'),
         ('Source Serif 4', 600, 'normal', 'source-serif-4', 'latin-600-normal'), ('Source Serif 4', 400, 'italic', 'source-serif-4', 'latin-400-italic'),
         ('Inter', 600, 'normal', 'inter', 'latin-600-normal')]
ff = []
for fam, w, st, pkg, f in FONTS:
    name = '%s-%s.woff2' % (pkg, f)
    if os.path.exists(F + '%s/files/%s' % (pkg, name)): shutil.copy(F + '%s/files/%s' % (pkg, name), SITE + '/public/fonts/' + name)
    assert os.path.exists(SITE + '/public/fonts/' + name), name
    ff.append("@font-face{font-family:'%s';font-style:%s;font-weight:%d;font-display:swap;src:url(/fonts/%s) format('woff2')}" % (fam, st, w, name))
open(SITE + '/app/fonts.css', 'w').write('/* Self-hosted fonts for the new design (homepage and /how-it-works). Generated by build_site.py. */\n' + '\n'.join(ff) + '\n')
# the still scenes (reduced motion) are copies whose ids differ; let every #id rule match them by data-id too
_ids = 'stage ring tline book lid ringwrap floor ringlabel rl-t rl-s p3 proxy page-r focus thread laptop art t1'.split()
DESK_CSS_RAW = re.sub(r'#(%s)(?![\w-])(?=[^{}]*\{)' % '|'.join(_ids), r':is(#\1,[data-id="\1"])', DESK_CSS_RAW)
HOME_CSS = ('/* Homepage: the scroll story. Generated by build_site.py from the design prototypes; edit there, not here. */\n'
            + SWITCH
            + scope_css(DESK_CSS_RAW + FAQ_CSS + '.tail .more{position:relative;z-index:2}', '.home-d')
            + scope_css(MOB_CSS + FAQ_CSS + '.faq.blk-in{padding:0}.faq h2{font-size:34px}#m-nbox{max-width:560px;margin-left:auto;margin-right:auto}', '.home-m'))
# shared values from app/tokens.css in place of the prototypes' literals
for lit, tok in [("'Cormorant Garamond', Georgia, serif", 'var(--f-display)'), ("'Source Serif 4', Georgia, serif", 'var(--f-serif)'), ("'Source Sans 3', system-ui, sans-serif", 'var(--f-sans)'),
                 ('#E8D3A8', 'var(--c-ground)'), ('#D7BC88', 'var(--c-desk)'), ('#1C1814', 'var(--c-ink)'), ('#3B332B', 'var(--c-ink2)'), ('#123C69', 'var(--c-lapis)'), ('#8A6136', 'var(--c-sepia)')]:
    HOME_CSS = HOME_CSS.replace(lit, tok)
open(SITE + '/app/home.css', 'w').write(HOME_CSS)

# ------------------------------------------------------------------ JS modules
def module(code, name, extra_cleanup=''):
    code = code.replace('document.querySelector(', 'root.querySelector(').replace('document.querySelectorAll(', 'root.querySelectorAll(')
    code = code.replace('requestAnimationFrame(loop); })();', 'if (alive) requestAnimationFrame(loop); })();')
    return ('// Generated by build_site.py from the design prototype; edit there, not here.\n'
            'export function init(root) {\n'
            '  const ac = new AbortController();\n'
            '  let alive = true;\n'
            '  const addEventListener = (type, fn, opts) => window.addEventListener(type, fn, { ...(typeof opts === "object" ? opts : {}), signal: ac.signal });\n'
            '%s\n'
            '  return () => { alive = false; ac.abort();%s };\n'
            '}\n') % (code, extra_cleanup)

desk_js = D['JS'] + '\n' + D['TAIL_JS']
desk_js = desk_js.replace("document.getElementById('offer')", "root.querySelector('#offer')")
# load the externalized art only when the desktop story actually runs
desk_js = ('root.querySelectorAll("image[data-href]").forEach(im => im.setAttribute("href", im.dataset.href));\n'
           'root.querySelectorAll("img[data-src]").forEach(im => { im.src = im.dataset.src; });\n') + desk_js
_k = desk_js.rstrip().rfind('}')
desk_js = desk_js[:_k] + '\nroot.querySelectorAll("details").forEach(d => d.addEventListener("toggle", () => layout(), { signal: ac.signal }));\n' + desk_js[_k:]
assert 'function layout' in desk_js
open(SITE + '/components/home/desktopStory.js', 'w').write(module(desk_js, 'desktop'))

mob_js = MOB_JS.replace("const main = $('main')", "const main = root.querySelector('.story-root')")
assert 'root = document.documentElement' in mob_js
mob_js = mob_js.replace('root = document.documentElement', 'docEl = document.documentElement').replace('root.scrollHeight', 'docEl.scrollHeight')
assert "root.querySelector('.story-root')" in mob_js, 'main selector'
mob_js = mob_js.replace('$$ = s => [...document.querySelectorAll(s)]', '$$ = s => [...root.querySelectorAll(s)]')
n_rel = len(re.findall(r'function rel\(el\)', mob_js))
mob_js = re.sub(r'function rel\(el\) \{ const t = tail\.getBoundingClientRect\(\)[^\n]*\n', '', mob_js, count=1)
assert n_rel == 2 and len(re.findall(r'function rel\(el\)', mob_js)) == 1
_k = mob_js.rstrip().rfind('}')
mob_js = mob_js[:_k] + '\nroot.querySelectorAll("details").forEach(d => d.addEventListener("toggle", () => build(), { signal: ac.signal }));\n' + mob_js[_k:]
open(SITE + '/components/home/mobileStory.js', 'w').write(module(mob_js, 'mobile'))

# ------------------------------------------------------------------ markup modules (server-only strings)
# Store the markup exactly as a browser re-serializes it, so React's hydration check sees no difference.
import asyncio
from playwright.async_api import async_playwright
async def _norm(strings):
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path=CHROME); pg = await b.new_page(); await pg.goto('about:blank')
        out = []
        for st in strings:
            n1 = await pg.evaluate('(s)=>{const d=document.createElement("div");d.innerHTML=s;return d.innerHTML}', st)
            n2 = await pg.evaluate('(s)=>{const d=document.createElement("div");d.innerHTML=s;return d.innerHTML}', n1)
            assert n1 == n2, 'serialization not stable'
            out.append(n1)
        await b.close(); return out
DESK_HTML, MOB_HTML = asyncio.run(_norm([DESK_HTML, MOB_HTML]))
open(SITE + '/components/home/storyMarkup.js', 'w').write(
    '// Generated by build_site.py from the design prototypes; edit there, not here.\n'
    'export const DESKTOP_HTML = %s;\nexport const MOBILE_HTML = %s;\n' % (json.dumps(DESK_HTML), json.dumps(MOB_HTML)))

for k, v in [('desktop html', DESK_HTML), ('mobile html', MOB_HTML), ('css', HOME_CSS)]:
    print('%-12s %6d KB  gz %4d KB' % (k, len(v) // 1024, len(gzip.compress(v.encode())) // 1024))
ext = sum(os.path.getsize(os.path.join(OUT_PUB, f)) for f in os.listdir(OUT_PUB))
print('external art %d KB (desktop only)' % (ext // 1024))

# a faint plate neuron for /how-it-works
open(OUT_PUB + '/plate.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 460" width="420" height="460">%s</svg>' % neuron(210, 250, 1.35, 77, SEPIA, .9, spines=True, axon=True))
print('plate', os.path.getsize(OUT_PUB + '/plate.svg') // 1024, 'KB')
