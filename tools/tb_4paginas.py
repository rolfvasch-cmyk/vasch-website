"""22 dec (Rolf): thuisbatterij van 10 naar 4 pagina's. Draai NA tb_v5.py. Idempotent.
Blijven: /thuisbatterij/ (alles), /thuisbatterij-keuzehulp/, /thuisbatterij-terugverdientijd-berekenen/ (de rekentool,
nu met salderen en dynamisch contract erin), /thuisbatterij-amersfoort/.
Samengevoegd + 301: salderen-stopt-berekenen, thuisbatterij-dynamisch-contract-berekenen -> rekentool;
kennisbank-thuisbatterij-subsidie, kennisbank-salderen-stopt-thuisbatterij, kennisbank-thuisbatterij-hoeveel-kwh,
kennisbank-sigenergy-thuisbatterij -> /thuisbatterij/. Oude bestanden: tools/backup/<slug>_voor_4p.html"""
import os, re, json, glob, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
C = os.path.join(R, 'vasch-site', 'content')
B = os.path.join(R, 'tools', 'backup')
TB, TV, AM, KH = 'thuisbatterij', 'thuisbatterij-terugverdientijd-berekenen', 'thuisbatterij-amersfoort', 'thuisbatterij-keuzehulp'
SA, DY = 'salderen-stopt-berekenen', 'thuisbatterij-dynamisch-contract-berekenen'
SU, SK, KW, SG = 'kennisbank-thuisbatterij-subsidie', 'kennisbank-salderen-stopt-thuisbatterij', 'kennisbank-thuisbatterij-hoeveel-kwh', 'kennisbank-sigenergy-thuisbatterij'
GO = {SA: (TV, 'salderen'), DY: (TV, 'dynamisch'), SU: (TB, 'subsidie-en-aanmelden'), SK: (TB, 'wat-levert-een-thuisbatterij-op'),
      KW: (TB, 'welke-thuisbatterij-past-bij-u'), SG: (TB, 'sigenergy')}

def p(n): return os.path.join(C, n + '.html')
def rd(n):
    f = p(n) if os.path.exists(p(n)) else os.path.join(B, n + '_voor_4p.html')
    return open(f, encoding='utf-8').read()
def wr(n, s): open(p(n), 'w', encoding='utf-8').write(s)
def norm(q): return re.sub(r'[^a-z0-9]+', ' ', q.lower()).strip()

def article(n, pre):
    """Artikeltekst van een kennisbankpagina, zonder labels, foto's, belblokken, 'meer lezen' en FAQ; koppen een niveau lager."""
    s = rd(n)
    a = re.search(r'<article class="lf-a[^"]*">(.*?)</article>', s, re.S).group(1)
    faq = ''
    k = a.find('Veelgestelde vragen')
    if k > 0:
        h = a.rfind('<span class="lfv-k', 0, k); h2 = a.rfind('<h2', 0, k)
        cut = h if h > a.rfind('</p>', 0, h2) and h > 0 else h2
        faq = a[k:]; a = a[:cut]
    a = re.sub(r'<span class="lfv-k[^"]*">[^<]*</span>', '', a)
    a = re.sub(r'<figure class="seo-fig">.*?</figure>', '', a, flags=re.S)
    a = re.sub(r'<div class="lfv-pics">.*?</div>(?=\s*<(?:h2|p|ul|div|span|ol|table))', '', a, flags=re.S)
    a = re.sub(r'<div class="lfv-pics">(?:(?!<div class="lfv-pics">).)*?</figure></div>', '', a, flags=re.S)
    a = re.sub(r'<div class="lfv-call">.*?</a></div>', '', a, flags=re.S)
    a = re.sub(r'<div class="x-rows">.*?</div>', '', a, flags=re.S)
    a = re.sub(r'<h3\b', '<h4', a).replace('</h3>', '</h4>')
    a = re.sub(r'<h2\b', '<h3', a).replace('</h2>', '</h3>')
    a = re.sub(r'\bid="([^"]+)"', lambda m: f'id="{pre}-{m.group(1)}"', a)
    a = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{pre}-{m.group(1)}"', a)
    qs = re.findall(r'<details><summary>(.*?)</summary>(.*?)</details>', faq, re.S)
    return a.strip(), qs

def more(title, body, id_):
    return f'<details class="tb5-more" id="{id_}"><summary>{title}</summary><div class="tb5-mb">{body}</div></details>'

def hub():
    s = rd(TB)
    if 'tb5-more' in s: return 'al'
    shutil.copy(p(TB), os.path.join(B, TB + '_voor_4p.html'))
    allq = []
    # welke past: hoeveel kWh
    kw = rd(KW)
    tbkw = re.search(r'<section class="x-sec tbkw">.*?</section>', kw, re.S).group(0)
    tab = re.search(r'<div class="c">(.*)</div></section>', tbkw, re.S).group(1)
    tab = re.sub(r'<h2\b[^>]*>.*?</h2>', '', tab, flags=re.S)
    tab = re.sub(r'<p class="eyebrow">[^<]*</p>', '', tab)
    art, q = article(KW, 'kwh'); allq += q
    k = s.find('<h3 id="stekkerbatterij-of-vaste-batterij">'); assert k > 0
    s = s[:k] + more('Hoeveel kWh heeft u nodig? 5, 10, 20 of 40 kWh uitgelegd', tab + art, 'hoeveel-kwh') + s[k:]
    # opbrengst: salderen stopt
    art, q = article(SK, 'sal'); allq += q
    k = s.find('<h3 id="slim-laden-en-ontladen">'); assert k > 0
    s = s[:k] + more('Salderen stopt in 2027: wat verandert er en wat kunt u doen?', art, 'salderen-stopt') + s[k:]
    # subsidie
    art, q = article(SU, 'sub'); allq += q
    m = re.search(r'(<section class="x-sec tb4-sec" id="subsidie-en-aanmelden">.*?<div class="tb4-b">.*?)(</div></div></section>)', s, re.S); assert m
    s = s.replace(m.group(0), m.group(1) + more('Alles over subsidie, btw en energiebelasting', art, 'subsidie-btw') + m.group(2), 1)
    # Sigenergy: bewegende batterij + uitleg, na de merken
    sg = rd(SG)
    sgx = re.search(r'<section class="x-sec sgx" data-sgx-wrap>.*?</section>', sg, re.S).group(0)
    sgx = sgx.replace('<section class="x-sec sgx" data-sgx-wrap>', '<section class="x-sec sgx" id="sigenergy" data-sgx-wrap>', 1)
    sgx = re.sub(r' Meer weten\? Lees alles over <a href="\{\{U\}\}/thuisbatterij/" data-sa>thuisbatterij laten installeren</a>\.', '', sgx)
    art, q = article(SG, 'sig'); allq += q
    sgx = sgx[:sgx.rfind('</div></section>')] + '<div class="tb5-sgm">' + more('Meer over de Sigenergy SigenStor: modules, techniek en installatie', art, 'sigenstor') + '</div></div></section>'
    k = s.find('<section class="x-sec mrk"'); k = s.find('</section>', k) + len('</section>')
    s = s[:k] + '\n' + sgx + s[k:]
    # FAQ aanvullen met unieke vragen
    fq = re.search(r'(<section class="x-sec tb4-sec tb4-faq".*?<div class="x-faq">)(.*?)(</div>)', s, re.S)
    have = {norm(x) for x in re.findall(r'<summary>(.*?)</summary>', fq.group(2))}
    add = ''
    for qq, aa in allq:
        if norm(qq) in have: continue
        have.add(norm(qq)); add += f'<details><summary>{qq}</summary>{aa}</details>'
    s = s.replace(fq.group(0), fq.group(1) + fq.group(2) + add + fq.group(3), 1)
    wr(TB, s)
    return f'ok, {len(allq)} vragen bekeken, toegevoegd: {add.count("<details>")}'

def tool():
    s = rd(TV)
    if 'id="salderen"' in s: return 'al'
    if not os.path.exists(os.path.join(B, TV + '_voor_4p.html')): shutil.copy(p(TV), os.path.join(B, TV + '_voor_4p.html'))
    sa, dy = rd(SA), rd(DY)
    def secs(x): return re.findall(r'<section class="(x-sec[^"]*)"[^>]*>(.*?)</section>', x, re.S)
    def inner(cls_body): return cls_body[1]
    # salderen: beeld uit de kop + 'zo rekenen wij' + 'wat kunt u doen'
    sv = re.search(r'<div class="tbv tbv-cd".*?</div></div></div>(?=</div></section>)', sa, re.S).group(0)
    sab = [b for c, b in secs(sa) if c in ('x-sec', 'x-sec x-sec--stone') and ('Zo rekenen wij' in b or 'Wat kunt u doen' in b)]
    assert len(sab) == 2, len(sab)
    def strip_c(b):
        b = b.strip()
        if b.startswith('<div class="c x-split">'): return b.replace('<div class="c x-split">', '<div class="x-split">', 1)
        assert b.startswith('<div class="c">'), b[:40]
        return b[len('<div class="c">'):b.rfind('</div>')]
    def down(b): return re.sub(r'<h2\b', '<h3', b).replace('</h2>', '</h3>')
    sal = ('<section class="x-sec tb5-sec" id="salderen"><div class="c"><div class="tb5-g"><div><p class="eyebrow">Salderen 2027</p>'
           '<h2>Salderen stopt 2027: wat kost het u?</h2><p class="x-lead">Per 1 januari 2027 stopt salderen. Vul hierboven uw panelen en verbruik in: '
           'de rekentool laat zien wat u zonder batterij meer betaalt en wat een thuisbatterij daarvan terugwint.</p></div>' + sv + '</div>'
           + ''.join('<div class="tb5-b">' + down(strip_c(b)) + '</div>' for b in sab) + '</div></section>')
    dv = re.search(r'<div class="tbv tbv-dy".*?</div></div>(?=</div></section>)', dy, re.S).group(0)
    zz = [b for c, b in secs(dy) if 'tbzz' in c][:1]  # tweede tbzz-blok was een herhaling; dagprijsgrafiek staat al in het beeld hierboven
    dyb = zz + [b for c, b in secs(dy) if 'Zo rekenen wij' in b and c == 'x-sec']
    dyb_html = ''.join('<div class="tb5-b">' + down(strip_c(b)) + '</div>' for b in dyb)
    dyb_html = dyb_html.replace('id="zonder-zonnepanelen"', '', 1).replace('id="zonder-zonnepanelen"', 'id="zonder-zonnepanelen"')
    dyn = ('<section class="x-sec x-sec--stone tb5-sec" id="dynamisch"><div class="c"><div class="tb5-g"><div><p class="eyebrow">Dynamisch contract</p>'
           '<h2>Dynamisch contract: wat levert de batterij extra op?</h2><p class="x-lead">Laad de batterij als stroom goedkoop is en gebruik hem als stroom duur is. '
           'Kies in de rekentool hierboven "dynamisch" bij uw contract om dat mee te rekenen, ook zonder zonnepanelen.</p></div>' + dv + '</div>' + dyb_html + '</div></section>')
    # 'meer rekentools' weg (er is nu één rekentool), salderen + dynamisch erin na 'wat maakt de terugverdientijd'
    s = re.sub(r'<section class="x-sec tbt-sec"[^>]*>.*?</section>\s*', '', s, flags=re.S)
    k = s.find('Wat maakt de terugverdientijd korter of langer?'); k = s.find('</section>', k) + len('</section>')
    s = s[:k] + '\n' + sal + '\n' + dyn + s[k:]
    # FAQ aanvullen
    allq = []
    for x in (sa, dy):
        allq += re.findall(r'<details><summary>(.*?)</summary>(.*?)</details>', x, re.S)
    fq = re.search(r'(Veelgestelde vragen.*?<div class="x-faq">)(.*?)(</div>)', s, re.S)
    have = {norm(x) for x in re.findall(r'<summary>(.*?)</summary>', fq.group(2))}
    add = ''
    for qq, aa in allq:
        if norm(qq) in have: continue
        have.add(norm(qq)); add += f'<details><summary>{qq}</summary>{aa}</details>'
    s = s.replace(fq.group(0), fq.group(1) + fq.group(2) + add + fq.group(3), 1)
    wr(TV, s)
    return 'ok, faq +' + str(add.count('<details>'))

def remove_and_redirect():
    M = os.path.join(C, 'manifest.json'); Rf = os.path.join(C, 'redirects.json')
    m = json.load(open(M, encoding='utf-8')); r = json.load(open(Rf, encoding='utf-8'))
    for k, (t, a) in GO.items():
        if os.path.exists(p(k)):
            shutil.copy(p(k), os.path.join(B, k + '_voor_4p.html')); os.remove(p(k))
        m.pop(k, None); r[k] = t
    for k, v in list(r.items()):
        if v in GO: r[k] = GO[v][0]
    for k in [k for k in r if k in m]: r.pop(k)
    # rekentool: titel/h1 blijven; ld en desc mogen niet naar weggehaalde pagina's wijzen
    alt = '|'.join(map(re.escape, GO))
    for k, e in m.items():
        for f in ('ld', 'desc'):
            if isinstance(e.get(f), str):
                e[f] = re.sub(r'\{\{U\}\}/(' + alt + r')/', lambda x: '{{U}}/' + GO[x[1]][0] + '/', e[f])
    if 'sgx.js' not in m[TB].get('scripts', []): m[TB].setdefault('scripts', []).append('sgx.js')
    json.dump(m, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(r, open(Rf, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

def fix_links():
    alt = '|'.join(sorted(map(re.escape, GO), key=len, reverse=True))
    H = re.compile(r'href="\{\{U\}\}/(' + alt + r')/(#[^"]*)?"')
    n = 0
    for f in glob.glob(os.path.join(C, '*.html')):
        me = os.path.basename(f)[:-5]
        s = open(f, encoding='utf-8').read()
        def rep(x):
            t, a = GO[x[1]]
            return f'href="#{a}"' if t == me else f'href="{{{{U}}}}/{t}/#{a}"'
        t = H.sub(rep, s)
        if t != s: open(f, 'w', encoding='utf-8').write(t); n += 1
    return n

MENU = '''<div class="dd2 dd2--tb dd2--tb4"><ul><li><a href="{{U}}/thuisbatterij/">Alles over de thuisbatterij</a></li><li><a href="{{U}}/thuisbatterij/#wat-kost-een-thuisbatterij">Wat kost een thuisbatterij?</a></li><li><a href="{{U}}/thuisbatterij/#samenstellen">Configurator: zelf samenstellen</a></li><li><a href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">Rekentool: wat levert het op?</a></li><li><a href="{{U}}/thuisbatterij-amersfoort/">Thuisbatterij Amersfoort</a></li><li><a href="{{U}}/offerte/?dienst=duurzaam">Offerte aanvragen</a></li></ul><a class="dd2-ft" href="{{U}}/thuisbatterij-keuzehulp/"><span class="dd2-ft-i"></span><span><b>Keuzehulp thuisbatterij <em>1 minuut</em></b><small>6 korte vragen, direct advies over grootte en prijs.</small></span></a></div>'''
MOB = '''<a href="{{U}}/thuisbatterij-keuzehulp/"><b>Keuzehulp thuisbatterij</b></a><a href="{{U}}/thuisbatterij/">Alles over de thuisbatterij</a><a href="{{U}}/thuisbatterij/#wat-kost-een-thuisbatterij">Wat kost een thuisbatterij?</a><a href="{{U}}/thuisbatterij/#samenstellen">Configurator: zelf samenstellen</a><a href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">Rekentool: wat levert het op?</a><a href="{{U}}/thuisbatterij-amersfoort/">Thuisbatterij Amersfoort</a><a href="{{U}}/offerte/?dienst=duurzaam">Offerte aanvragen</a>'''
TBN = '''<div class="tbn-l"><a href="{{U}}/thuisbatterij/">Overzicht</a><a href="{{U}}/thuisbatterij-keuzehulp/">Keuzehulp</a><a href="{{U}}/thuisbatterij/#samenstellen">Configurator</a><a href="{{U}}/thuisbatterij/#wat-kost-een-thuisbatterij">Kosten</a><a href="{{U}}/thuisbatterij/#subsidie-en-aanmelden">Subsidie</a><a href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">Rekentool</a><a href="{{U}}/thuisbatterij-amersfoort/">Amersfoort</a></div>'''
KCL = [('Kiezen', [('/thuisbatterij-keuzehulp/', 'Keuzehulp in 6 vragen'), ('/thuisbatterij/#samenstellen', 'Configurator'),
        ('/thuisbatterij/#welke-thuisbatterij-past-bij-u', 'Hoeveel kWh heeft u nodig?'), ('/thuisbatterij/#sigenergy', 'Sigenergy thuisbatterij')]),
       ('Kosten en opbrengst', [('/thuisbatterij/#wat-kost-een-thuisbatterij', 'Wat kost een thuisbatterij?'), ('/thuisbatterij-terugverdientijd-berekenen/', 'Rekentool terugverdientijd'),
        ('/thuisbatterij-terugverdientijd-berekenen/#salderen', 'Salderen stopt 2027'), ('/thuisbatterij-terugverdientijd-berekenen/#dynamisch', 'Dynamisch contract'), ('/thuisbatterij/#subsidie-en-aanmelden', 'Subsidie en btw')]),
       ('Laten installeren', [('/thuisbatterij/', 'Alles over de thuisbatterij'), ('/thuisbatterij/#zo-gaat-de-installatie', 'Zo gaat de installatie'),
        ('/thuisbatterij/#noodstroom', 'Meterkast en noodstroom'), ('/thuisbatterij-amersfoort/', 'Thuisbatterij in Amersfoort'), ('/offerte/?dienst=duurzaam', 'Offerte aanvragen')])]

def item_span(s, start):
    """Positie direct na de </div> die de <div> op start sluit."""
    i, d = start, 0
    for m in re.finditer(r'<div\b|</div>', s[start:]):
        d += 1 if m.group(0) == '<div' else -1
        if d == 0: return start + m.end()
    raise ValueError('niet gesloten')

def menus():
    h = os.path.join(C, '_header.html'); s = open(h, encoding='utf-8').read()
    if 'dd2--tb4' not in s:
        a = s.index('<div class="h2-it h2-it--tb">'); e = item_span(s, a)
        b = s.index('</button>', a) + len('</button>')
        s = s[:b] + MENU + '</div>' + s[e:]
    mm = re.search(r'(<details class="h2-md-tb"><summary>Thuisbatterij(?:(?!</summary>).)*</summary><div>)(.*?)(</div></details>)', s, re.S)
    if mm: s = s.replace(mm.group(0), mm.group(1) + MOB + mm.group(3), 1)
    assert s.count('<div') == s.count('</div>'), (s.count('<div'), s.count('</div>'))
    open(h, 'w', encoding='utf-8').write(s)
    n = 0
    for f in glob.glob(os.path.join(C, '*.html')):
        if os.path.basename(f).startswith('_'): continue
        me = '/' + os.path.basename(f)[:-5] + '/'
        s = open(f, encoding='utf-8').read(); t = s
        mt = re.search(r'<div class="tbn-l">.*?</div>', t, re.S)
        if mt:
            new = TBN.replace('href="{{U}}' + me + '">', 'href="{{U}}' + me + '" aria-current="page">', 1)
            t = t.replace(mt.group(0), new, 1)
        mk = re.search(r'(<section class="x-sec x-sec--stone kcl tbcl"><div class="c"><div class="x-head"><h2>Alles over uw thuisbatterij</h2></div>)<div class="kc-g">.*?</div></div></section>', t, re.S)
        if mk:
            cols = ''.join('<div><h3>' + hh + '</h3><ul>' + ''.join(('<li><b>' + tt + '</b></li>') if u == me else ('<li><a href="{{U}}' + u + '">' + tt + '</a></li>') for u, tt in L) + '</ul></div>' for hh, L in KCL)
            t = t.replace(mk.group(0), mk.group(1) + '<div class="kc-g">' + cols + '</div></div></section>', 1)
        if t != s: open(f, 'w', encoding='utf-8').write(t); n += 1
    return n

CSS = r'''
/* tb4p */
.dd2--tb4{min-width:340px}
.dd2--tb4 ul{list-style:none;margin:0 0 10px;padding:6px 4px}
.dd2--tb4 li a{display:block;padding:9px 10px;border-radius:8px}
.tbcl .kc-g{grid-template-columns:repeat(3,minmax(0,1fr))}
.tb5-more{margin:22px 0;border:1px solid #dfe8e4;border-radius:14px;background:#fff;overflow:hidden}
.tb5-more>summary{cursor:pointer;list-style:none;padding:16px 50px 16px 18px;position:relative;font:700 16px/1.35 var(--f-head);color:#0b3d2c}
.tb5-more>summary::-webkit-details-marker{display:none}
.tb5-more>summary:after{content:"+";position:absolute;right:18px;top:50%;width:26px;height:26px;margin-top:-13px;border-radius:50%;background:#ffb800;color:#0b3d2c;font-size:20px;line-height:26px;text-align:center;transition:transform .3s}
.tb5-more[open]>summary:after{transform:rotate(45deg)}
.tb5-more>summary:hover{background:#f4f8f6}
.tb5-mb{padding:4px 18px 18px;animation:tb3pop .45s both}
.tb5-mb h3{font-size:19px;margin:22px 0 8px}.tb5-mb h4{font-size:16px;margin:18px 0 6px}
.tb5-mb .lfv-gr{padding-left:0}
.tb5-sgm{margin-top:28px}
.tb5-g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px 56px;align-items:center;margin-bottom:26px}
.tb5-b{max-width:52em;margin-top:18px}
.tb5-g .tbv{background:radial-gradient(70% 60% at 60% 30%,rgba(47,163,111,.35) 0,rgba(6,20,15,0) 70%),#06140f;color:#e9f1ee;border-radius:20px;padding:26px 24px}
.tb5-b .c{padding:0}
@media (max-width:980px){.tb5-g,.tbcl .kc-g{grid-template-columns:1fr}}
'''

def plaats_links():
    n = 0
    for f in glob.glob(os.path.join(C, 'elektricien-*.html')):
        s = open(f, encoding='utf-8').read()
        old = 'ook als salderen op 1 januari 2027 stopt.</p>'
        if old in s and TV not in s:
            s = s.replace(old, 'ook als salderen op 1 januari 2027 stopt. <a href="{{U}}/' + TV + '/">Reken uit wat het u oplevert</a>.</p>', 1)
            open(f, 'w', encoding='utf-8').write(s); n += 1
    return n

if __name__ == '__main__':
    print('plaatslinks', plaats_links())
    print('hub', hub())
    print('tool', tool())
    remove_and_redirect(); print('redirects ok')
    print('links', fix_links())
    print('menus', menus())
    cp = os.path.join(R, 'vasch-site', 'assets', 'style.css'); st = open(cp, encoding='utf-8').read()
    if '/* tb4p */' not in st: open(cp, 'a', encoding='utf-8').write(CSS)
    m = json.load(open(os.path.join(C, 'manifest.json'), encoding='utf-8'))
    print('thuisbatterijpagina\'s:', sorted(k for k in m if 'thuisbatterij' in k or 'salderen' in k))
