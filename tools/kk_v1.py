"""22 dec 14:29 (Rolf): keukens net als de thuisbatterij. Idempotent; draai na tb_v11.py.
Keuzes Rolf (AskUserQuestion): 5 pagina's; werk = slopen en afvoeren, elektra/water/afvoer, stucwerk/tegelwerk/schilderen
(geen keukenmontage); geen bedragen in de planner.
Blijven: keuken-voorbereiden (hub), keuken-check, kookeiland-aansluiten, inductiekookplaat-aansluiten, keuken-voorbereiden-amersfoort.
Samengevoegd + 301: keuken-elektra-aanleggen -> hub#elektra, leidingwerk-keuken-verleggen -> hub#water-en-afvoer,
kookgroep-aanleggen -> inductiekookplaat-aansluiten#kookgroep, inductiekookplaat-aansluiten-amersfoort -> keuken-voorbereiden-amersfoort#inductie.
keukenzaken blijft bestaan (via /zakelijk/). Backups: tools/backup/<slug>_voor_kk.html"""
import os, re, json, glob, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
C = os.path.join(R, 'vasch-site', 'content'); A = os.path.join(R, 'vasch-site', 'assets'); B = os.path.join(R, 'tools', 'backup')
HUB, KC, KE, IN, AM = 'keuken-voorbereiden', 'keuken-check', 'kookeiland-aansluiten', 'inductiekookplaat-aansluiten', 'keuken-voorbereiden-amersfoort'
EL, LW, KG, IA = 'keuken-elektra-aanleggen', 'leidingwerk-keuken-verleggen', 'kookgroep-aanleggen', 'inductiekookplaat-aansluiten-amersfoort'
GO = {EL: (HUB, 'elektra'), LW: (HUB, 'water-en-afvoer'), KG: (IN, 'kookgroep'), IA: (AM, 'inductie')}
REV = '<li class="tb11-g"><span aria-hidden="true">★★★★★</span> 5,0 uit 12 Google-reviews</li>'
def p(n): return os.path.join(C, n + '.html')
def rd(n):
    f = p(n) if os.path.exists(p(n)) else os.path.join(B, n + '_voor_kk.html')
    return open(f, encoding='utf-8').read()
def wr(n, s): open(p(n), 'w', encoding='utf-8').write(s)
def bk(n):
    d = os.path.join(B, n + '_voor_kk.html')
    if os.path.exists(p(n)) and not os.path.exists(d): shutil.copy(p(n), d)

def item_span(s, start, tag='div'):
    d = 0
    for m in re.finditer(r'<%s\b|</%s>' % (tag, tag), s[start:]):
        d += 1 if not m.group(0).startswith('</') else -1
        if d == 0: return start + m.end()
    raise ValueError('niet gesloten')

# ---------- samenvoegen ----------
SKIP_CLS = ('x-hero', ' pf', 'mcta', 'awk', 'rv-mini', 'dp-fc', 'kcl', 'x-cta', 'tbn')
SKIP_H = ('Zo werken wij', 'Ook interessant', 'Meer over dit onderwerp', 'Kookeiland in Amersfoort', 'In vier stappen')
def body_of(n, pre):
    """Inhoud van een samen te voegen pagina: alle tekstsecties, koppen een niveau lager, zonder foto's, knoppen en inhoudsopgave."""
    s = rd(n); out = []
    for m in re.finditer(r'<section([^>]*)>(.*?)</section>', s, re.S):
        cls = ' ' + ((re.search(r'class="([^"]*)"', m.group(1)) or [0, ''])[1])
        if any(k in cls for k in SKIP_CLS): continue
        h = re.search(r'<h2[^>]*>(.*?)</h2>', m.group(2), re.S)
        if h and any(k in re.sub('<[^>]+>', '', h.group(1)) for k in SKIP_H): continue
        t = m.group(2)
        t = re.sub(r'<aside class="lf-toc">.*?</aside>', '', t, flags=re.S)
        t = re.sub(r'<script.*?</script>', '', t, flags=re.S)
        t = re.sub(r'<figure\b.*?</figure>', '', t, flags=re.S)
        t = re.sub(r'<img\b[^>]*>', '', t)
        t = re.sub(r'<a class="btn[^"]*"[^>]*>.*?</a>', '', t, flags=re.S)
        t = re.sub(r'<div class="lfv-call">.*?</a></div>', '', t, flags=re.S)
        t = re.sub(r'<span class="lfv-k[^"]*">[^<]*</span>', '', t)
        t = re.sub(r'<p class="eyebrow">[^<]*</p>', '', t)
        t = re.sub(r'<h3\b', '<h4', t).replace('</h3>', '</h4>')
        t = re.sub(r'<h2\b', '<h3', t).replace('</h2>', '</h3>')
        t = re.sub(r'\bid="([^"]+)"', lambda x: f'id="{pre}-{x.group(1)}"', t)
        t = re.sub(r'href="#([^"]+)"', lambda x: f'href="#{pre}-{x.group(1)}"', t)
        t = re.sub(r'<div class="c[^"]*">', '<div>', t)
        out.append(t.strip())
    return '\n'.join(out)

def mg(id_, eyebrow, h2, lead, summ, body):
    return (f'<section class="x-sec kk-mg" id="{id_}"><div class="c"><div class="x-head" data-kk-rv><div><p class="eyebrow">{eyebrow}</p><h2>{h2}</h2></div></div>'
            f'<p class="x-lead kk-mg-l" data-kk-rv>{lead}</p><details class="tb5-more"><summary>{summ}</summary><div class="tb5-mb">{body}</div></details></div></section>\n')

MERGE = {
 EL: ('elektra', 'Elektra', 'Elektra in de keuken aanleggen: groepen en perilex',
      'Een moderne keuken heeft meestal vier tot zes eigen groepen: een kookgroep voor de kookplaat, en eigen groepen voor oven, vaatwasser en kokendwaterkraan. Wij leggen ze aan volgens het leidingschema en nemen de meterkast mee als die te klein is.',
      'Alles over elektra in de keuken: groepen, perilex, stopcontacten en meterkast'),
 LW: ('water-en-afvoer', 'Water en afvoer', 'Leidingwerk in de keuken verleggen',
      'Komt de spoelbak, vaatwasser of kokendwaterkraan op een andere plek? Wij verleggen koud en warm water en de afvoer naar de plekken uit het leidingschema, met hoekstopkranen onder het aanrecht.',
      'Alles over leidingwerk verleggen voor een nieuwe keuken'),
 KG: ('kookgroep', 'Kookgroep', 'Kookgroep aanleggen of perilex aansluiten',
      'Een inductiekookplaat heeft een eigen kookgroep nodig, op 2 of 3 fasen, met een perilex-aansluiting of een vaste aansluiting. Welke u nodig heeft, staat in het voorschrift van de kookplaat en hangt af van uw meterkast.',
      'Alles over de kookgroep: 1-fase, 2-fase of 3-fase'),
 IA: ('inductie', 'Inductie in Amersfoort', 'Inductiekookplaat aansluiten in Amersfoort',
      'Van gas naar inductie koken in Amersfoort? Wij leggen de kookgroep aan, kijken of uw meterkast het aankan en sluiten de kookplaat veilig aan. Ook als u alleen de kookplaat vervangt en de rest van de keuken blijft staan.',
      'Alles over een inductiekookplaat aansluiten in Amersfoort'),
}

def insert_before(s, marker_regex, block):
    m = re.search(marker_regex, s)
    assert m, marker_regex
    j = s.rfind('<section', 0, m.start())
    return s[:j] + block + s[j:]

def merge_all():
    for n in [HUB, IN, AM, KE, KC]: bk(n)
    s = rd(HUB)
    if 'class="x-sec kk-mg" id="elektra"' not in s:
        el = mg(*MERGE[EL][:4], MERGE[EL][4], body_of(EL, 'el'))
        lw = mg(*MERGE[LW][:4], MERGE[LW][4], body_of(LW, 'lw'))
        k = item_span(s, s.index('<section class="sec kv-ex" id="aanleg">'), 'section')
        s = s[:k] + '\n' + el + lw + s[k:]
        wr(HUB, s)
    s = rd(IN)
    if 'id="kookgroep"' not in s:
        s = insert_before(s, r'<h2>Veelgestelde vragen over inductiekookplaat', mg(*MERGE[KG][:4], MERGE[KG][4], body_of(KG, 'kg')))
        wr(IN, s)
    s = rd(AM)
    if 'class="x-sec kk-mg" id="inductie"' not in s:
        s = insert_before(s, r'<h2>Keuken voorbereiden in Amersfoort: veelgestel', mg(*MERGE[IA][:4], MERGE[IA][4], body_of(IA, 'ia')))
        wr(AM, s)

def remove_and_redirect():
    M = os.path.join(C, 'manifest.json'); Rf = os.path.join(C, 'redirects.json')
    m = json.load(open(M, encoding='utf-8')); r = json.load(open(Rf, encoding='utf-8'))
    for k, (t, a) in GO.items():
        if os.path.exists(p(k)):
            bk(k); os.remove(p(k))
        m.pop(k, None); r[k] = t
    for k, v in list(r.items()):
        if v in GO: r[k] = GO[v][0]
    for k in [k for k in r if k in m]: r.pop(k)
    alt = '|'.join(map(re.escape, GO))
    for k, e in m.items():
        for f in ('ld', 'desc'):
            if isinstance(e.get(f), str):
                e[f] = re.sub(r'\{\{U\}\}/(' + alt + r')/', lambda x: '{{U}}/' + GO[x[1]][0] + '/', e[f])
    for n in (HUB, KE, AM, IN):
        sc = m[n].setdefault('scripts', [])
        if 'kk.js' not in sc: sc.append('kk.js')
    m[HUB]['desc'] = 'Keuken voorbereiden? Wij doen sloop, elektra, water en afvoer, stucwerk, tegelwerk en schilderwerk. Stel uw keukenklus samen en vraag een vaste prijs aan.'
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

# ---------- menu, subnav, linkblok ----------
MENU = '''<div class="dd2 dd2--tb dd2--tb4 dd2--kk4"><ul><li><a href="{{U}}/keuken-voorbereiden/">Complete keukeninstallatie</a></li><li><a href="{{U}}/keuken-voorbereiden/#samenstellen">Keukenklus samenstellen</a></li><li><a href="{{U}}/keuken-voorbereiden/#planning">Planning vanaf leverdatum</a></li><li><a href="{{U}}/kookeiland-aansluiten/">Kookeiland aansluiten</a></li><li><a href="{{U}}/inductiekookplaat-aansluiten/">Inductiekookplaat aansluiten</a></li><li><a href="{{U}}/keuken-voorbereiden-amersfoort/">Keuken voorbereiden Amersfoort</a></li><li><a href="{{U}}/offerte/?dienst=keuken">Offerte aanvragen</a></li></ul><a class="dd2-ft" href="{{U}}/keuken-check/"><span class="dd2-ft-i"></span><span><b>Keuken-check <em>1 minuut</em></b><small>Hoeveel groepen heeft uw nieuwe keuken nodig?</small></span></a></div>'''
MOB = '''<a href="{{U}}/keuken-check/"><b>Keuken-check</b></a><a href="{{U}}/keuken-voorbereiden/">Complete keukeninstallatie</a><a href="{{U}}/keuken-voorbereiden/#samenstellen">Keukenklus samenstellen</a><a href="{{U}}/keuken-voorbereiden/#planning">Planning vanaf leverdatum</a><a href="{{U}}/kookeiland-aansluiten/">Kookeiland aansluiten</a><a href="{{U}}/inductiekookplaat-aansluiten/">Inductiekookplaat aansluiten</a><a href="{{U}}/keuken-voorbereiden-amersfoort/">Keuken voorbereiden Amersfoort</a><a href="{{U}}/offerte/?dienst=keuken">Offerte aanvragen</a>'''
KKN_L = [('/keuken-voorbereiden/', 'Overzicht'), ('/keuken-voorbereiden/#samenstellen', 'Samenstellen'), ('/keuken-check/', 'Keuken-check'),
         ('/keuken-voorbereiden/#planning', 'Planning'), ('/kookeiland-aansluiten/', 'Kookeiland'), ('/inductiekookplaat-aansluiten/', 'Inductie'),
         ('/keuken-voorbereiden-amersfoort/', 'Amersfoort')]
ICO = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="10" width="18" height="11" rx="1.5"/><path d="M3 14h18M8 10V6a4 4 0 0 1 8 0v4"/></svg>'
def kkn(me):
    links = ''.join('<a href="{{U}}' + u + '"' + (' aria-current="page"' if u == me else '') + '>' + t + '</a>' for u, t in KKN_L)
    return '<nav class="tbn kkn" aria-label="Keukens"><div class="c"><a class="tbn-h" href="{{U}}/keuken-voorbereiden/">' + ICO + '<span>Keukens</span></a><div class="tbn-l">' + links + '</div></div></nav>\n'
DIENST = [('/keuken-voorbereiden/', 'Complete keukeninstallatie'), ('/keuken-voorbereiden/#samenstellen', 'Keukenklus samenstellen'),
          ('/kookeiland-aansluiten/', 'Kookeiland aansluiten'), ('/inductiekookplaat-aansluiten/', 'Inductiekookplaat aansluiten'),
          ('/inductiekookplaat-aansluiten/#kookgroep', 'Kookgroep en perilex'), ('/keuken-voorbereiden/#elektra', 'Elektra in de keuken'),
          ('/keuken-voorbereiden/#water-en-afvoer', 'Water en afvoer verleggen'), ('/keuken-voorbereiden-amersfoort/', 'Keuken voorbereiden Amersfoort'),
          ('/keukenzaken/', 'Voor keukenzaken')]

def menus():
    h = os.path.join(C, '_header.html'); s = open(h, encoding='utf-8').read()
    if 'dd2--kk4' not in s:
        a = s.index('<div class="h2-it"><button type="button" class="h2-a" aria-expanded="false">Keukens'); e = item_span(s, a)
        b = s.index('</button>', a) + len('</button>')
        s = s[:b] + MENU + '</div>' + s[e:]
    mm = re.search(r'(<details class="h2-md-[a-z0-9]*"><summary>Keukens(?:(?!</summary>).)*</summary><div>)(.*?)(</div></details>)', s, re.S)
    if mm: s = s.replace(mm.group(0), mm.group(1) + MOB + mm.group(3), 1)
    assert s.count('<div') == s.count('</div>'), (s.count('<div'), s.count('</div>'))
    open(h, 'w', encoding='utf-8').write(s)
    n = 0
    for f in glob.glob(os.path.join(C, '*.html')):
        if os.path.basename(f).startswith('_'): continue
        slug = os.path.basename(f)[:-5]; me = '/' + slug + '/'
        s = open(f, encoding='utf-8').read(); t = s
        if slug in (HUB, KC, KE, IN, AM):
            t = re.sub(r'<nav class="tbn kkn".*?</nav>\n?', '', t, flags=re.S)
            t = kkn(me) + t
        mk = re.search(r'<div><h3>Diensten</h3><ul>(?:(?!</ul>).)*keuken(?:(?!</ul>).)*</ul></div>', t, re.S)
        if mk and 'Alles over uw keukeninstallatie' in t:
            lis = ''.join(('<li><b>' + tt + '</b></li>') if u == me else ('<li><a href="{{U}}' + u + '">' + tt + '</a></li>') for u, tt in DIENST)
            t = t.replace(mk.group(0), '<div><h3>Diensten</h3><ul>' + lis + '</ul></div>', 1)
        if t != s: open(f, 'w', encoding='utf-8').write(t); n += 1
    return n

# ---------- offerte: tegelwerk ----------
def offerte():
    s = rd('offerte')
    if 'name="kk_werk" value="tegelwerk"' in s: return 'al'
    a = '<label class="oq-o"><input type="checkbox" name="kk_werk" value="stucwerk"><span>Stucwerk</span></label>'
    assert a in s
    wr('offerte', s.replace(a, a + '<label class="oq-o"><input type="checkbox" name="kk_werk" value="tegelwerk"><span>Tegelwerk</span></label>', 1)); return 'ok'

# ---------- de klikbare keuken ----------
K = [  # key, naam, uitleg, hoort bij, kk_werk, hotspot x,y
 ('slopen', 'Oude keuken slopen', 'Wij demonteren de oude keuken, doppen de leidingen veilig af, beschermen vloer en wanden en voeren alles af.', 'Sloop en afvoer', 'slopen', 126, 318),
 ('meterkast', 'Groepenkast uitbreiden', 'Inductie, oven, vaatwasser en kokendwaterkraan vragen vaak meer groepen dan uw meterkast heeft. Wij breiden hem uit of vervangen hem in dezelfde klus.', 'Elektra', 'elektra', 52, 192),
 ('inductie', 'Kookgroep voor inductie', 'Een eigen groep met perilex-aansluiting op 2 of 3 fasen, op de plek en hoogte uit het leidingschema.', 'Elektra', 'elektra', 498, 254),
 ('oven', 'Oven en combimagnetron', 'Ieder apparaat een eigen groep, met de aansluiting in de kast achter het apparaat.', 'Elektra', 'elektra', 716, 238),
 ('wcd', 'Stopcontacten werkblad', 'Op de hoogtes uit het schema en verdeeld over één of twee groepen, zodat waterkoker en airfryer tegelijk kunnen.', 'Elektra', 'elektra', 610, 236),
 ('kap', 'Afzuigkap', 'Voeding op de juiste hoogte boven de kookplaat, voor recirculatie of afvoer naar buiten.', 'Elektra', 'elektra', 498, 146),
 ('licht', 'Verlichting', 'Spots in het plafond en verlichting onder de kastjes, met een eigen schakelaar.', 'Elektra', 'elektra', 250, 180),
 ('water', 'Water en afvoer spoelbak', 'Koud en warm water en afvoer naar de spoelbak, met hoekstopkranen onder het aanrecht.', 'Water en afvoer', 'water', 286, 330),
 ('vaat', 'Vaatwasser', 'Een eigen groep, plus water en afvoer onder het aanrecht met een hoekstopkraan.', 'Elektra, water en afvoer', 'elektra,water', 376, 336),
 ('quooker', 'Kokendwaterkraan', 'Een stopcontact in het onderkastje op een eigen groep, en koud water naar het reservoir.', 'Elektra en water', 'elektra,water', 300, 232),
 ('eiland', 'Kookeiland', 'Stroom, water en afvoer midden in de ruimte, via vloer, kruipruimte of plafond, vóórdat de nieuwe vloer erin gaat.', 'Elektra, water en afvoer', 'elektra,water', 420, 442),
 ('stuc', 'Stucwerk', 'Sleuven dicht en wanden en plafond strak gestuct, zodat de keuken tegen een vlakke wand komt.', 'Stucwerk', 'stucwerk', 126, 84),
 ('tegel', 'Tegelwerk', 'Tegels op de achterwand of de vloer, ná het stucwerk en vóór de montage van de keuken.', 'Tegelwerk', 'tegelwerk', 420, 206),
 ('verf', 'Schilderwerk', 'Wanden en plafond geschilderd en het schakelmateriaal afgemonteerd, klaar voor de keukenmonteur.', 'Schilderwerk', 'schilderwerk', 736, 30),
]
CAB = {  # elektra-kabels vanaf de meterkast (geel)
 'meterkast': 'M80 192 H118', 'inductie': 'M80 186 H150 V44 H498 V262', 'oven': 'M80 186 H150 V44 H716 V236',
 'wcd': 'M80 186 H150 V44 H380 V240 M380 44 H610 V240', 'kap': 'M80 186 H150 V44 H498 V118', 'licht': 'M80 186 H150 V12 H640 M150 12 V12 M226 12 V172',
 'vaat': 'M80 210 H170 V352 H376', 'quooker': 'M80 214 H164 V318 H300', 'eiland': 'M80 226 H158 V404 H420 V424'}
PIPE = {  # water en afvoer (blauw)
 'water': 'M192 476 V406 H280 V296', 'vaat': 'M192 476 V410 H370 V352', 'quooker': 'M196 476 V408 H298 V300', 'eiland': 'M188 476 H420 V446'}

def svg():
    o = ['<svg class="kp-svg" viewBox="0 0 800 480" role="img" aria-label="Keuken met aanklikbare onderdelen: sloop, elektra, water en afvoer, stucwerk, tegelwerk en schilderwerk">',
         '<defs><pattern id="kpt" width="22" height="22" patternUnits="userSpaceOnUse"><rect width="22" height="22" fill="#e7eef0"/><path d="M0 0H22V22" fill="none" stroke="#b8c9cf" stroke-width="1.5"/></pattern>'
         '<linearGradient id="kps" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>',
         '<rect class="kp-wall" width="800" height="400"/>',
         '<g class="kp-stuc" data-kp-t="stuc"><rect width="800" height="400" class="kp-stuc-b"/><rect class="kp-sheen" x="-200" width="180" height="400" fill="url(#kps)"/></g>',
         '<rect class="kp-verf" data-kp-t="verf" width="800" height="400"/>',
         '<rect class="kp-floor" y="400" width="800" height="80"/><rect class="kp-floor-t" data-kp-t="tegel" y="400" width="800" height="80" fill="url(#kpt)"/>',
         # meterkast
         '<g class="kp-ap kp-mk" data-kp-t="meterkast"><rect x="24" y="150" width="56" height="84" rx="4"/><path d="M32 166h40M32 180h40M32 194h40M32 208h40M32 222h40"/></g>',
         # container
         '<g class="kp-bin" data-kp-t="slopen"><path d="M30 334 H150 L140 392 H40 Z"/><path class="kp-deb" d="M44 334 l10 -22 l12 10 l14 -18 l10 16 l16 -12 l10 26"/><text x="90" y="372" text-anchor="middle">oude keuken</text></g>',
         # achterwand tegels
         '<rect class="kp-bs" x="200" y="170" width="440" height="98"/><rect class="kp-bs-t" data-kp-t="tegel" x="200" y="170" width="440" height="98" fill="url(#kpt)"/>',
         # bovenkasten
         '<g class="kp-cab"><rect x="200" y="78" width="76" height="92"/><rect x="278" y="78" width="76" height="92"/><rect x="356" y="78" width="76" height="92"/><rect x="560" y="78" width="80" height="92"/></g>',
         # kap
         '<g class="kp-ap" data-kp-t="kap"><rect x="486" y="0" width="24" height="122"/><path d="M458 172 H538 L520 120 H476 Z"/></g>',
         # verlichting
         '<g class="kp-ap kp-li" data-kp-t="licht"><rect x="204" y="170" width="226" height="4" rx="2"/><circle cx="226" cy="10" r="5"/><circle cx="380" cy="10" r="5"/><circle cx="560" cy="10" r="5"/><path class="kp-beam" d="M204 174 L196 230 H438 L430 174 Z"/></g>',
         # werkblad + onderkasten
         '<rect class="kp-top" x="192" y="268" width="456" height="14" rx="2"/>',
         '<g class="kp-cab"><rect x="200" y="284" width="68" height="106"/><rect x="270" y="284" width="68" height="106"/><rect x="412" y="284" width="76" height="106"/><rect x="490" y="284" width="74" height="106"/><rect x="566" y="284" width="74" height="106"/></g>',
         '<g class="kp-ap" data-kp-t="vaat"><rect x="340" y="284" width="70" height="106"/><path d="M350 298 H400"/></g>',
         '<g class="kp-ap" data-kp-t="water"><rect x="240" y="262" width="92" height="8" rx="2"/></g>',
         '<g class="kp-ap" data-kp-t="quooker"><path d="M300 262 V232 H318" fill="none"/></g>',
         '<g class="kp-ap" data-kp-t="inductie"><rect x="450" y="263" width="96" height="6" rx="2"/></g>',
         '<g class="kp-ap" data-kp-t="wcd"><rect x="372" y="234" width="18" height="13" rx="2"/><rect x="602" y="234" width="18" height="13" rx="2"/></g>',
         # kolom met oven
         '<g class="kp-cab"><rect x="660" y="60" width="112" height="332"/></g>',
         '<g class="kp-ap" data-kp-t="oven"><rect x="672" y="140" width="88" height="50" rx="3"/><rect x="672" y="204" width="88" height="66" rx="3"/><path d="M684 218 H748"/></g>',
         # eiland
         '<g class="kp-ap kp-is" data-kp-t="eiland"><rect x="300" y="424" width="240" height="12" rx="2"/><rect x="306" y="436" width="228" height="38"/></g>']
    for k, d in CAB.items(): o.append(f'<path class="kp-cbl" data-kp-t="{k}" d="{d}"/>')
    for k, d in PIPE.items(): o.append(f'<path class="kp-pp" data-kp-t="{k}" d="{d}"/>')
    for k, nm, *_r, x, y in K:
        o.append(f'<g class="kp-h" data-k="{k}" tabindex="0" role="button" aria-label="{nm}" transform="translate({x} {y})"><circle class="kp-h-r" r="15"/><circle class="kp-h-c" r="11"/><path class="kp-h-p" d="M-5 0H5M0 -5V5"/><path class="kp-h-v" d="M-5 0 l3.5 3.5 l6.5 -7"/></g>')
    o.append('</svg>')
    return ''.join(o)

def planner():
    li = ''.join(f'<li><button type="button" data-k="{k}" data-d="{d}" data-w="Hoort bij: {w}" data-kk="{kk}" aria-pressed="false"><span class="kp-cb"></span><b>{nm}</b></button></li>'
                 for k, nm, d, w, kk, x, y in K)
    return ('<section class="x-sec kp" id="samenstellen"><div class="c"><div class="x-head" data-kk-rv><div><p class="eyebrow">Keuken voorbereiden: stel uw klus samen</p>'
            '<h2>Klik op wat er moet gebeuren</h2></div><p class="x-lead">Klik in de keuken of in de lijst op wat er bij uw nieuwe keuken moet gebeuren. U ziet direct waar de leidingen lopen en wat wij doen. Daarna vraagt u met één klik een vaste prijs aan.</p></div>'
            '<div class="kp-g" data-kp><div class="kp-v">' + svg() +
            '<div class="kp-i" aria-live="polite"><b></b><p></p><small></small></div></div>'
            '<div class="kp-r"><div class="kp-q"><button type="button" class="kp-qb" data-kp-all>Alles: complete voorbereiding</button><button type="button" class="kp-qb kp-qb--l" data-kp-none>Wissen</button></div>'
            '<ul class="kp-l">' + li + '</ul>'
            '<div class="kp-sum"><p><b data-kp-n>0</b> onderdelen gekozen</p><small data-kp-sum></small>'
            '<a class="btn btn-cta" data-kp-go href="{{U}}/offerte/?dienst=keuken&amp;bron=keuken-samenstellen">Vraag een vaste prijs aan</a>'
            '<span class="kp-note">Geen bedragen vooraf: u krijgt een vaste prijs inclusief btw, met het aantal werkdagen.</span></div></div></div></div></section>\n')

PATHS = ('<section class="x-sec kk-2p"><div class="c"><div class="x-head" data-kk-rv><div><p class="eyebrow">Klein of compleet</p><h2>Eén aansluiting of de hele keuken voorbereiden?</h2></div></div>'
 '<div class="kk-2p-g">'
 '<article class="kk-pc" data-kk-rv><span class="kk-pc-i">1</span><h3>Kleine keukenklus</h3><p>Alleen de kookplaat naar inductie, een extra stopcontact, of de vaatwasser op een andere plek. Ook daarvoor komen wij langs.</p>'
 '<ul><li>Geen keukenplan nodig</li><li>Stuur een foto van de huidige aansluiting</li><li>Vaak in één dag klaar</li></ul>'
 '<a class="btn btn-line" href="{{U}}/offerte/?dienst=keuken&amp;bron=kleine-keukenklus">Kleine klus aanvragen</a></article>'
 '<article class="kk-pc kk-pc--d" data-kk-rv><span class="kk-pc-i">2</span><h3>Complete voorbereiding</h3><p>Oude keuken eruit, elektra, water en afvoer volgens het leidingschema, en stucwerk, tegelwerk en schilderwerk. Klaar voor de keukenmonteur.</p>'
 '<ul><li>Eén team in de juiste volgorde</li><li>Planning vanaf uw leverdatum</li><li>Eén vaste prijs inclusief btw</li></ul>'
 '<a class="btn btn-cta" href="#samenstellen" data-kp-pick="alles">Stel uw keukenklus samen</a></article></div></div></section>\n')

NA = ('<section class="x-sec kk-na"><div class="c"><div class="x-head" data-kk-rv><div><p class="eyebrow">Prijs en aanvraag</p><h2>Wat bepaalt de prijs, en wat gebeurt er na uw aanvraag?</h2></div></div>'
 '<div class="kk-na-g"><div class="kk-na-p" data-kk-rv><h3>Dit bepaalt de prijs</h3><ul class="kk-chips">'
 '<li>Hoeveel aansluitingen verplaatsen</li><li>Afstand tot de nieuwe plek</li><li>Extra groepen of een nieuwe meterkast</li><li>Wandherstel, stucwerk en tegelwerk</li><li>Een kookeiland midden in de ruimte</li><li>Uw leverdatum</li></ul>'
 '<h3>Handig bij uw aanvraag</h3><ul class="kk-ck"><li>Het leidingschema of de installatietekening van uw keukenzaak</li><li>Foto\'s van de huidige keuken en de meterkast</li><li>De leverdatum, als die al bekend is</li></ul></div>'
 '<ol class="kk-st" data-kk-rv><li><b>U stuurt uw aanvraag</b><span>Met het leidingschema of een paar foto\'s. Geen schema? Dan kijken wij mee wat er nodig is.</span></li>'
 '<li><b>Wij nemen contact op</b><span>Meestal binnen 1 werkdag. Als het nodig is, komen wij kijken.</span></li>'
 '<li><b>U krijgt een vaste prijs</b><span>Inclusief btw en met het aantal werkdagen. Meerwerk bespreken wij altijd vooraf.</span></li>'
 '<li><b>Wij plannen terug vanaf de leverdatum</b><span>Zodat de ruimte klaar is als de keukenmonteur komt.</span></li></ol></div></div></section>\n')

def hub():
    s = rd(HUB)
    if 'id="samenstellen"' in s: return 'al'
    # hero
    s = s.replace('Sloop, elektra, water en afvoer, stucwerk en schilderwerk: alles wat vóór de montage moet gebeuren',
                  'Sloop, elektra, water en afvoer, stucwerk, tegelwerk en schilderwerk: alles wat vóór de montage moet gebeuren', 1)
    s = s.replace('<div class="st-b"><a class="btn btn-cta" href="#prijs">Prijs aanvragen</a><a class="btn btn-ghost" href="{{U}}/keuken-check/">Doe de keuken-check</a></div>',
                  '<div class="st-b"><a class="btn btn-cta" href="#samenstellen">Stel uw keukenklus samen</a><a class="btn btn-ghost" href="#prijs">Prijs aanvragen</a></div>', 1)
    s = s.replace('<ul class="hx2-meta"><li>Vaste prijs inclusief btw</li>', '<ul class="hx2-meta">' + REV + '<li>Vaste prijs inclusief btw</li>', 1)
    # zes vakmensen
    s = s.replace('<h2>Vijf vakmensen, één afspraak</h2>', '<h2>Zes vakmensen, één afspraak</h2>', 1)
    s = s.replace('een sloper, elektricien, loodgieter, stukadoor en schilder nodig', 'een sloper, elektricien, loodgieter, stukadoor, tegelzetter en schilder nodig', 1)
    s = s.replace('<li style="--i:4"><b>Schilder</b><span>eigen afspraak</span></li>', '<li style="--i:4"><b>Tegelzetter</b><span>eigen afspraak</span></li><li style="--i:5"><b>Schilder</b><span>eigen afspraak</span></li>', 1)
    s = s.replace('<li>Eén aanspreekpunt van sloop tot schilderwerk</li>', '<li>Eén aanspreekpunt van sloop tot tegel- en schilderwerk</li>', 1)
    # planner direct na de hero
    k = item_span(s, s.index('<section class="kb kv-hero">'), 'section')
    s = s[:k] + '\n' + planner() + s[k:]
    # werkwijze stap 6
    s = s.replace('<b>Stucwerk en schilderwerk</b><p>Sleuven dicht, wanden strak gestuct en geschilderd, en het schakelmateriaal afgemonteerd.</p>',
                  '<b>Stucwerk, tegelwerk en schilderwerk</b><p>Sleuven dicht, wanden strak gestuct, tegels gezet en geschilderd, en het schakelmateriaal afgemonteerd.</p>', 1)
    # planning: drie weken, met tegelwerk
    s = s.replace('<ol class="kv-tl" id="kvtl"><li><b>2 weken vóór levering</b><span>Start: sloop, uitzetten, elektra en water</span></li><li><b>3 dagen later</b><span>Stucwerk</span></li><li><b>Daarna</b><span>Droogtijd stucwerk</span></li><li><b>Paar dagen vóór levering</b><span>Schilderwerk en afmonteren</span></li><li><b>Leverdatum</b><span>Uw keuken wordt geleverd</span></li></ol>',
                  '<ol class="kv-tl" id="kvtl"><li><b>Ongeveer 3 weken vóór levering</b><span>Sloop en afvoer</span></li><li><b>Daarna</b><span>Uitzetten, elektra, water en afvoer</span></li><li><b>Week 2</b><span>Stucwerk, daarna droogtijd</span></li><li><b>Week vóór levering</b><span>Tegelwerk, schilderwerk en afmonteren</span></li><li><b>Leverdatum</b><span>Uw keuken wordt geleverd</span></li></ol>', 1)
    # twee routes + prijs/aanvraag vóór het formulier
    j = s.index('<section class="sec" id="prijs">')
    s = s[:j] + NA + s[j:]
    j = s.index('<section class="sec" id="werkwijze">')
    s = s[:j] + PATHS + s[j:]
    wr(HUB, s); return 'ok'

def js_planning():
    p_ = os.path.join(A, 'keuken-check.js'); s = open(p_, encoding='utf-8').read()
    old = "var L=new Date(inp.value+'T12:00:00'), s=add(L,-14); s=add(s,-((s.getDay()+6)%7));\n    var rows=[[s,'Start: sloop, uitzetten, elektra en water'],[add(s,3),'Stucwerk'],[add(s,4),'Droogtijd stucwerk'],[wd(add(L,-4)),'Schilderwerk en afmonteren'],[L,'Uw keuken wordt geleverd']];"
    new = "var L=new Date(inp.value+'T12:00:00'), s=add(L,-21); s=add(s,-((s.getDay()+6)%7));\n    var rows=[[s,'Sloop en afvoer'],[add(s,1),'Uitzetten, elektra, water en afvoer'],[add(s,7),'Stucwerk, daarna droogtijd'],[wd(add(L,-7)),'Tegelwerk'],[wd(add(L,-3)),'Schilderwerk en afmonteren'],[L,'Uw keuken wordt geleverd']];"
    if new in s: return 'al'
    assert old in s
    open(p_, 'w', encoding='utf-8').write(s.replace(old, new, 1)); return 'ok'

# ---------- kookeiland ----------
KE_SVG = ('<svg class="ke-svg" viewBox="0 0 640 300" role="img" aria-label="Doorsnede van een keuken met kookeiland: zo lopen stroom, water en afvoer naar het eiland">'
 '<rect width="640" height="300" fill="#f3efe8"/><rect class="ke-plaf" y="0" width="640" height="26"/>'
 '<rect class="ke-wall" x="0" y="26" width="40" height="190"/><rect class="ke-mk" x="8" y="90" width="26" height="40" rx="3"/>'
 '<g class="ke-is"><rect x="300" y="146" width="200" height="12" rx="2"/><rect x="306" y="158" width="188" height="58"/></g>'
 '<g class="ke-ap ke-a-kook"><rect x="410" y="141" width="70" height="5" rx="2"/></g><g class="ke-ap ke-a-wcd"><rect x="488" y="170" width="10" height="14" rx="2"/></g>'
 '<g class="ke-ap ke-a-water"><path d="M330 146 V124 H344" fill="none"/><rect x="316" y="142" width="40" height="5" rx="2"/></g>'
 '<g class="ke-ap ke-a-afz"><rect class="ke-hood" x="420" y="26" width="50" height="34" rx="4"/><rect class="ke-dd" x="436" y="136" width="18" height="6" rx="2"/></g>'
 '<g class="ke-fl"><rect class="ke-dek" x="0" y="216" width="640" height="18"/><rect class="ke-bet" x="0" y="234" width="640" height="30"/>'
 '<g class="ke-balk"><rect x="40" y="234" width="16" height="30"/><rect x="140" y="234" width="16" height="30"/><rect x="240" y="234" width="16" height="30"/><rect x="340" y="234" width="16" height="30"/><rect x="440" y="234" width="16" height="30"/><rect x="540" y="234" width="16" height="30"/></g>'
 '<rect class="ke-kr" x="0" y="264" width="640" height="36"/><text class="ke-krt" x="560" y="288">kruipruimte</text></g>'
 # routes per vloertype
 '<g class="ke-r ke-r-kr"><path class="ke-e" d="M34 110 H50 V282 H392 V216 V170"/><path class="ke-w" d="M40 292 H330 V146"/></g>'
 '<g class="ke-r ke-r-bt"><path class="ke-e" d="M34 110 H50 V226 H392 V170"/><path class="ke-w" d="M40 230 H330 V146"/></g>'
 '<g class="ke-r ke-r-ht"><path class="ke-e" d="M34 110 H50 V250 H392 V170"/><path class="ke-w" d="M40 256 H330 V146"/></g>'
 '<g class="ke-r ke-r-pl"><path class="ke-e" d="M34 100 H50 V14 H392 V146"/><path class="ke-w ke-w-pl" d="M40 20 H330 V124"/></g>'
 '<path class="ke-e ke-e-afz" d="M50 14 H445 V26"/>'
 '</svg>')
def kookeiland():
    s = rd(KE)
    if 'data-ke' in s: return 'al'
    sec = ('<section class="x-sec ke" id="route"><div class="c"><div class="x-head" data-kk-rv><div><p class="eyebrow">Kookeiland aansluiten</p><h2>Hoe komen stroom, water en afvoer bij uw kookeiland?</h2></div>'
     '<p class="x-lead">Kies uw vloer en wat er in het eiland komt. U ziet direct welke route de leidingen nemen.</p></div>'
     '<div class="ke-g" data-ke><div class="ke-v">' + KE_SVG + '</div><div class="ke-r-c">'
     '<p class="ke-h">1. Wat voor vloer heeft u?</p><div class="ke-b">'
     '<button type="button" data-ke-v="kr" aria-pressed="true" data-d="Met een kruipruimte leggen wij de leidingen er meestal onderdoor en komen ze precies onder het eiland omhoog.">Kruipruimte</button>'
     '<button type="button" data-ke-v="bt" aria-pressed="false" data-d="Bij een betonvloer zonder kruipruimte frezen wij een sleuf of gebruiken wij de dekvloer, vóórdat de nieuwe vloer erin gaat.">Betonvloer</button>'
     '<button type="button" data-ke-v="ht" aria-pressed="false" data-d="Bij een houten vloer werken wij tussen de balken.">Houten vloer</button>'
     '<button type="button" data-ke-v="pl" aria-pressed="false" data-d="Is de vloer al klaar? Dan zoeken wij een route via het plafond of de zijkant van de ruimte.">Vloer is al klaar</button></div>'
     '<p class="ke-txt" data-ke-txt aria-live="polite"></p>'
     '<p class="ke-h">2. Wat komt er in het eiland?</p><div class="ke-b ke-b--i">'
     '<button type="button" data-ke-i="kook" aria-pressed="true">Kookplaat</button><button type="button" data-ke-i="wcd" aria-pressed="false">Stopcontacten</button>'
     '<button type="button" data-ke-i="water" aria-pressed="false">Spoelbak of Quooker</button><button type="button" data-ke-i="afz" aria-pressed="false">Afzuiging</button></div>'
     '<ul class="ke-lg"><li><i class="ke-lg-e"></i>Stroom</li><li><i class="ke-lg-w"></i>Water en afvoer</li></ul>'
     '<a class="btn btn-cta" data-ke-go href="{{U}}/offerte/?dienst=keuken&amp;kk_werk=elektra&amp;bron=kookeiland-route">Vraag een vaste prijs aan</a></div></div></div></section>\n')
    k = item_span(s, s.index('<section class="x-hero">'), 'section')
    s = s[:k] + '\n' + sec + s[k:]
    s = s.replace('<ul class="x-ticks"><li>Volgens leidingschema</li>', '<ul class="x-ticks">' + REV + '<li>Volgens leidingschema</li>', 1)
    wr(KE, s); return 'ok'

def amersfoort():
    s = rd(AM)
    if 'tb11-g' in s: return 'al'
    s = s.replace('<ul class="x-ticks"><li>Gevestigd in Amersfoort</li>', '<ul class="x-ticks">' + REV + '<li>Gevestigd in Amersfoort</li>', 1)
    s = s.replace('Wij maken de ruimte klaar voor de montage: sloop, elektra, water en afvoer, stucwerk en schilderwerk.',
                  'Wij maken de ruimte klaar voor de montage: sloop, elektra, water en afvoer, stucwerk, tegelwerk en schilderwerk.', 1)
    s = s.replace('<div class="x-act"><a class="btn btn-cta" href="{{U}}/offerte/?dienst=keuken">Offerte aanvragen</a>',
                  '<div class="x-act"><a class="btn btn-cta" href="{{U}}/keuken-voorbereiden/#samenstellen">Stel uw keukenklus samen</a><a class="btn btn-line" href="{{U}}/offerte/?dienst=keuken&amp;bron=keuken-amersfoort">Offerte aanvragen</a>', 1)
    s = s.replace('<li>Stucwerk en schilderwerk</li>', '<li>Stucwerk, tegelwerk en schilderwerk</li>', 1)
    wr(AM, s); return 'ok'

CSS = r'''
/* kk1 */
.x-ticks .tb11-g{color:inherit}
html.kk-js [data-kk-rv]{opacity:0;transform:translateY(18px);transition:opacity .6s ease,transform .6s ease}
html.kk-js [data-kk-rv].in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){[data-kk-rv]{opacity:1;transform:none;transition:none}}
.dd2--kk4{min-width:340px}.dd2--kk4 ul{list-style:none;margin:0 0 10px;padding:6px 4px}.dd2--kk4 li a{display:block;padding:9px 10px;border-radius:8px}
.kkn{background:#14110c}.kkn .tbn-h .ic{color:#ffb800;fill:none;stroke:currentColor;stroke-width:2}
.kkn .tbn-l a[aria-current]{color:#14110c;background:#ffb800}
/* planner */
.kp{background:linear-gradient(180deg,#fbf8f3 0,#fff 60%)}
.kp-g{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(0,.9fr);gap:28px;align-items:start}
.kp-v{position:sticky;top:90px}
.kp-svg{width:100%;height:auto;display:block;border-radius:18px;box-shadow:0 24px 60px rgba(20,17,12,.14);background:#f3efe8}
.kp-wall{fill:#f3efe8}.kp-floor{fill:#ddd2c1}.kp-bs{fill:#ece6dc}
.kp-cab rect{fill:#fff;stroke:#3b352c;stroke-width:2}
.kp-top{fill:#3b352c}
.kp-ap rect,.kp-ap path,.kp-ap circle{fill:#fff;stroke:#3b352c;stroke-width:2;transition:fill .35s,stroke .35s}
.kp-ap.on rect,.kp-ap.on circle{fill:#ffe08a;stroke:#b07d00}
.kp-ap.on path{stroke:#b07d00}
.kp-mk path{stroke-width:2}
.kp-li .kp-beam{fill:#ffd54d;stroke:none;opacity:0;transition:opacity .5s}
.kp-li.on .kp-beam{opacity:.35}
.kp-li circle{fill:#fff}
.kp-is rect{fill:#e6ddd0}
.kp-bin{transform-box:fill-box;transform-origin:center bottom}.kp-bin path{fill:#cfc6b8;stroke:#3b352c;stroke-width:2}
.kp-bin .kp-deb{fill:none;stroke:#8a7f70}
.kp-bin text{font:600 11px/1 var(--f-body,system-ui);fill:#5c554b}
.kp-bin.on path{fill:#ffe08a;stroke:#b07d00}
.kp-bin.on{animation:kpshake .6s ease}
@keyframes kpshake{25%{transform:translateY(-6px)}50%{transform:translateY(0)}75%{transform:translateY(-3px)}}
.kp-stuc,.kp-verf,.kp-bs-t,.kp-floor-t{opacity:0;transition:opacity .6s}
.kp-stuc.on{opacity:1}.kp-stuc-b{fill:#e9e1d3}
.kp-stuc.on .kp-sheen{animation:kpsheen 2.2s ease-in-out infinite}
@keyframes kpsheen{from{transform:translateX(0)}to{transform:translateX(1200px)}}
.kp-verf{fill:#dff0e8}.kp-verf.on{opacity:.9}
.kp-bs-t.on,.kp-floor-t.on{opacity:1}
.kp-cbl,.kp-pp{fill:none;stroke-linecap:round;stroke-linejoin:round;stroke-width:4;opacity:0;stroke-dasharray:7 9;transition:opacity .4s}
.kp-cbl{stroke:#f2b200}.kp-pp{stroke:#2b8cd8}
.kp-cbl.on,.kp-pp.on{opacity:1;animation:kpflow .9s linear infinite}
@keyframes kpflow{to{stroke-dashoffset:-32}}
.kp-h{cursor:pointer;outline:none}
.kp-h-r{fill:#ffb800;opacity:.35;transform-box:fill-box;transform-origin:center;animation:kppulse 2s ease-out infinite}
.kp-h-c{fill:#14110c;stroke:#ffb800;stroke-width:2.5;transition:fill .25s,transform .25s;transform-box:fill-box;transform-origin:center}
.kp-h-p,.kp-h-v{fill:none;stroke:#fff;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.kp-h-v{display:none}
.kp-h.on .kp-h-c{fill:#2fa36f;stroke:#fff}.kp-h.on .kp-h-p{display:none}.kp-h.on .kp-h-v{display:block}.kp-h.on .kp-h-r{fill:#2fa36f}
.kp-h:hover .kp-h-c,.kp-h:focus-visible .kp-h-c,.kp-h.cur .kp-h-c{transform:scale(1.18)}
.kp-h:focus-visible .kp-h-r{opacity:.8}
@keyframes kppulse{0%{transform:scale(.8);opacity:.55}100%{transform:scale(1.9);opacity:0}}
.kp-svg:not(.in) .kp-cab rect,.kp-svg:not(.in) .kp-ap rect{stroke-dasharray:600;stroke-dashoffset:600}
.kp-svg.in .kp-cab rect,.kp-svg.in .kp-ap rect{animation:kpdraw 1.4s ease forwards}
@keyframes kpdraw{from{stroke-dasharray:600;stroke-dashoffset:600}to{stroke-dasharray:600;stroke-dashoffset:0}}
.kp-i{margin-top:14px;padding:16px 18px;border-radius:14px;background:#14110c;color:#e9e3d8;min-height:96px}
.kp-i b{display:block;color:#ffb800;font:700 17px/1.3 var(--f-head)}.kp-i p{margin:6px 0 4px;font-size:15px;line-height:1.5}.kp-i small{color:#a89f90}
.kp-i.pop{animation:tb3pop .4s both}
.kp-q{display:flex;gap:8px;margin-bottom:10px}
.kp-qb{flex:1;padding:10px 12px;border-radius:10px;border:1.5px solid #14110c;background:#14110c;color:#fff;font-weight:700;cursor:pointer}
.kp-qb--l{flex:0 0 auto;background:#fff;color:#14110c}
.kp-l{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:6px}
.kp-l button{width:100%;display:flex;align-items:center;gap:9px;text-align:left;padding:10px 10px;border-radius:10px;border:1.5px solid #e4ddd1;background:#fff;cursor:pointer;font:600 14px/1.25 var(--f-body,inherit);color:#14110c;transition:border-color .2s,background .2s,transform .2s}
.kp-l button:hover{transform:translateY(-1px);border-color:#c9bfae}
.kp-l button.on{border-color:#2fa36f;background:#eef8f3}
.kp-cb{flex:none;width:18px;height:18px;border-radius:5px;border:1.5px solid #b6ab99;position:relative;transition:background .2s,border-color .2s}
.kp-l button.on .kp-cb{background:#2fa36f;border-color:#2fa36f}
.kp-l button.on .kp-cb:after{content:"";position:absolute;left:5px;top:1px;width:5px;height:10px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg)}
.kp-sum{margin-top:14px;padding:16px;border-radius:14px;background:#fff;border:1px solid #e4ddd1}
.kp-sum p{margin:0;font-weight:600}.kp-sum p b{font:800 26px/1 var(--f-head);color:#14110c;display:inline-block}
.kp-sum p b.pop{animation:tb9pop .45s ease}
.kp-sum small{display:block;margin:6px 0 12px;color:#5c554b;line-height:1.45}
.kp-sum .btn{width:100%;justify-content:center}.kp-sum .btn.dis{opacity:.55;pointer-events:none}
.kp-note{display:block;margin-top:10px;font-size:13px;color:#6b6356}
@media (max-width:980px){.kp-g{grid-template-columns:1fr}.kp-v{position:static}}
@media (max-width:520px){.kp-l{grid-template-columns:1fr 1fr}.kp-l button{font-size:13px;padding:9px 8px}.kp-h-c{transform:scale(1.25)}}
/* twee routes */
.kk-2p-g{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.kk-pc{position:relative;padding:26px 24px;border-radius:18px;border:1.5px solid #e4ddd1;background:#fff;transition:transform .3s,box-shadow .3s}
.kk-pc:hover{transform:translateY(-4px);box-shadow:0 18px 40px rgba(20,17,12,.12)}
.kk-pc--d{background:#14110c;color:#e9e3d8;border-color:#14110c}.kk-pc--d h3{color:#fff}
.kk-pc-i{display:inline-grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#ffb800;color:#14110c;font-weight:800;margin-bottom:10px}
.kk-pc ul{list-style:none;padding:0;margin:12px 0 18px}.kk-pc li{padding:4px 0 4px 24px;position:relative}
.kk-pc li:before{content:"";position:absolute;left:4px;top:9px;width:6px;height:11px;border:solid #2fa36f;border-width:0 2px 2px 0;transform:rotate(45deg)}
.kk-pc--d li:before{border-color:#ffb800}
.kk-2p-g .kk-pc:nth-child(2){transition-delay:.12s}
/* prijs en aanvraag */
.kk-na-g{display:grid;grid-template-columns:1fr 1fr;gap:28px 48px}
.kk-chips{list-style:none;padding:0;margin:10px 0 22px;display:flex;flex-wrap:wrap;gap:8px}
.kk-chips li{padding:8px 12px;border-radius:999px;background:#f4efe6;font-weight:600;font-size:14px}
.kk-ck{list-style:none;padding:0;margin:10px 0}.kk-ck li{padding:6px 0 6px 28px;position:relative}
.kk-ck li:before{content:"";position:absolute;left:2px;top:9px;width:16px;height:16px;border-radius:4px;background:#ffb800}
.kk-st{list-style:none;counter-reset:k;padding:0;margin:0;position:relative}
.kk-st:before{content:"";position:absolute;left:17px;top:18px;bottom:18px;width:2px;background:#e4ddd1}
.kk-st li{counter-increment:k;position:relative;padding:4px 0 18px 54px}
.kk-st li:before{content:counter(k);position:absolute;left:0;top:0;width:36px;height:36px;border-radius:50%;background:#14110c;color:#ffb800;display:grid;place-items:center;font-weight:800}
.kk-st b{display:block;font-size:17px}.kk-st span{color:#5c554b}
.kk-st.in li{animation:tb3pop .5s both}.kk-st.in li:nth-child(2){animation-delay:.12s}.kk-st.in li:nth-child(3){animation-delay:.24s}.kk-st.in li:nth-child(4){animation-delay:.36s}
@media (max-width:860px){.kk-2p-g,.kk-na-g{grid-template-columns:1fr}}
.kk-mg-l{max-width:52em}
/* kookeiland */
.ke-g{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:28px;align-items:center}
.ke-svg{width:100%;height:auto;border-radius:18px;box-shadow:0 24px 60px rgba(20,17,12,.14)}
.ke-plaf{fill:#e7e0d4}.ke-wall{fill:#e7e0d4}.ke-mk{fill:#fff;stroke:#3b352c;stroke-width:2}
.ke-is rect{fill:#fff;stroke:#3b352c;stroke-width:2}
.ke-ap rect,.ke-ap path{fill:#fff;stroke:#3b352c;stroke-width:2;opacity:.25;transition:opacity .4s,fill .4s}
.ke-dek{fill:#cdbfa9}.ke-bet{fill:#b9b2a6}.ke-kr{fill:#8d8577}.ke-krt{font:600 12px/1 system-ui;fill:#f3efe8}
.ke-balk rect{fill:#a07a4e;opacity:0;transition:opacity .4s}
.ke-r path,.ke-e-afz{fill:none;stroke-width:4;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:7 9;opacity:0;transition:opacity .4s}
.ke-e{stroke:#f2b200}.ke-w{stroke:#2b8cd8}
.ke-svg[data-vloer="kr"] .ke-r-kr .ke-e,.ke-svg[data-vloer="bt"] .ke-r-bt .ke-e,.ke-svg[data-vloer="ht"] .ke-r-ht .ke-e,.ke-svg[data-vloer="pl"] .ke-r-pl .ke-e{opacity:1;animation:kpflow .9s linear infinite}
.ke-svg.k-water[data-vloer="kr"] .ke-r-kr .ke-w,.ke-svg.k-water[data-vloer="bt"] .ke-r-bt .ke-w,.ke-svg.k-water[data-vloer="ht"] .ke-r-ht .ke-w,.ke-svg.k-water[data-vloer="pl"] .ke-r-pl .ke-w{opacity:1;animation:kpflow .9s linear infinite}
.ke-svg[data-vloer="ht"] .ke-balk rect{opacity:1}.ke-svg[data-vloer="ht"] .ke-bet{fill:#d8c7ad}
.ke-svg[data-vloer="kr"] .ke-kr{fill:#6f685c}.ke-svg:not([data-vloer="kr"]) .ke-krt{display:none}.ke-svg:not([data-vloer="kr"]) .ke-kr{fill:#b9b2a6}
.ke-svg.k-kook .ke-a-kook rect,.ke-svg.k-wcd .ke-a-wcd rect,.ke-svg.k-water .ke-a-water rect,.ke-svg.k-water .ke-a-water path,.ke-svg.k-afz .ke-a-afz rect{opacity:1;fill:#ffe08a;stroke:#b07d00}
.ke-svg.k-afz .ke-e-afz{opacity:1;animation:kpflow .9s linear infinite}
.ke-h{font-weight:800;margin:0 0 8px}
.ke-b{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}
.ke-b button{padding:10px 14px;border-radius:999px;border:1.5px solid #d9d0c2;background:#fff;font-weight:700;cursor:pointer;transition:background .2s,border-color .2s,color .2s}
.ke-b button[aria-pressed="true"]{background:#14110c;border-color:#14110c;color:#ffb800}
.ke-b--i button[aria-pressed="true"]{background:#2fa36f;border-color:#2fa36f;color:#fff}
.ke-txt{min-height:48px;margin:0 0 16px;color:#4d463c;line-height:1.5}
.ke-lg{list-style:none;display:flex;gap:16px;padding:0;margin:0 0 16px;font-size:14px;color:#5c554b}
.ke-lg i{display:inline-block;width:22px;height:0;border-top:4px dashed;vertical-align:middle;margin-right:6px}
.ke-lg-e{color:#f2b200}.ke-lg-w{color:#2b8cd8}
@media (max-width:900px){.ke-g{grid-template-columns:1fr}}
'''

if __name__ == '__main__':
    print('offerte', offerte())
    merge_all(); print('samengevoegd')
    remove_and_redirect(); print('redirects ok')
    print('links', fix_links())
    print('hub', hub())
    print('planning-js', js_planning())
    print('kookeiland', kookeiland())
    print('amersfoort', amersfoort())
    print('menus', menus())
    cp = os.path.join(A, 'style.css'); st = open(cp, encoding='utf-8').read()
    if '/* kk1 */' in st: st = st[:st.index('\n/* kk1 */')]
    open(cp, 'w', encoding='utf-8').write(st + CSS)
    m = json.load(open(os.path.join(C, 'manifest.json'), encoding='utf-8'))
    print('keukenpagina\'s:', sorted(k for k in m if re.search('keuken|kook|inductie', k) and not k.startswith('kennisbank')))
