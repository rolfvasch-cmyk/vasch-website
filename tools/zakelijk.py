"""Afdeling Zakelijk (Rolf 15 dec): zelfde design, net andere kleuren (donkerblauw + Van Asch-geel).
- /zakelijk/ startpagina (hero, diensten met foto's, waarom Van Asch zakelijk, projecten, werkwijze, CTA zakelijk)
- body class 'zak' op de zakelijke pagina's -> alle groentinten in style.css automatisch omgezet naar blauw
  (gegenereerd blok /* zakpal */), plus label 'Zakelijk' naast het logo
- menu Zakelijk krijgt bovenaan 'Zakelijk: overzicht'
Idempotent."""
import json, os, re
from PIL import Image
B = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
C = os.path.join(B, 'content'); CSSP = os.path.join(B, 'assets', 'style.css'); IMG = os.path.join(B, 'assets', 'img')
U = '{{U}}'
ZAK = ['zakelijk', 'bedrijfsinstallaties', 'nieuwbouw-renovatie', 'beheer-onderhoud', 'nen-3140-inspectie', 'beveiliging', 'keukenzaken']
MAP = {'#0b2c22': '#0f2340', '#0b3d2c': '#13305a', '#0e2a21': '#0d2038', '#06140f': '#060d18', '#14513f': '#1b3f6e', '#0f3a2f': '#132d52',
       '#1d6b55': '#235c9e', '#2b8f70': '#2f6fb5', '#3da886': '#4a8fd6', '#3fdc9a': '#5aa9ff', '#7fd3b0': '#8cc4ff', '#7fd1a8': '#8cc4ff', '#9fe0c4': '#a9d2ff',
       '#edf7f3': '#edf3fa', '#e9f1ee': '#e9eff8', '#e8efe9': '#e8edf5', '#dff0e8': '#dde9f6', '#d3ece2': '#d3e3f4', '#cfe0d8': '#cfdcea', '#c9dcd3': '#c9d6e6',
       '#cfe6dc': '#cfdff0', '#b9d8cb': '#b9cde4', '#9fc3b4': '#9fb6d2', '#16241f': '#141d2b', '#33433d': '#333d4b', '#5a6a64': '#5a6575', '#4d5b55': '#4d5766',
       '#40504a': '#404a59', '#5d6b65': '#5d6776', '#66746e': '#666f7d', '#e3ebe7': '#e3e8ef', '#dbe4e0': '#dbe2ea', '#eef2f0': '#eef1f5', '#eef4f0': '#eef2f8',
       '#e9efec': '#e9edf3', '#f6f8f7': '#f6f8fa', '#24302c': '#1f2a3a', '#155343': '#183c66', '#082219': '#081628', '#0b2a20': '#0e2240', '#071c15': '#08152a'}
RGBA = {'11,44,34': '15,35,64', '7,28,21': '9,20,38', '7,29,22': '9,20,38', '22,36,31': '20,29,43', '127,209,168': '140,196,255', '5,20,15': '5,12,25',
        '20,81,63': '27,63,110', '29,107,85': '35,92,158', '63,220,154': '90,169,255', '11,61,44': '19,48,90', '14,42,33': '13,32,56'}
def ic(d): return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
ARR = ic('<path d="M5 12h14M13 6l6 6-6 6"/>')
CK = ic('<path d="M5 12.5l4.5 4.5L19 7"/>')

# ---------- palet genereren ----------
def zakpal(css):
    css = re.sub(r'\n/\* (?:zak[a-z]*|zk[a-z]*) \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', css, flags=re.S)
    pat_hex = re.compile('|'.join(re.escape(k) for k in MAP), re.I)
    pat_rgba = re.compile(r'rgba?\(\s*(' + '|'.join(re.escape(k).replace(',', r'\s*,\s*') for k in RGBA) + r')', re.I)
    def mapv(v):
        v = pat_hex.sub(lambda m: MAP[m.group(0).lower()], v)
        return pat_rgba.sub(lambda m: m.group(0).replace(m.group(1), RGBA[re.sub(r'\s', '', m.group(1))]), v)
    out = []
    def handle(block, wrap=None):
        for m in re.finditer(r'([^{}@]+)\{([^{}]*)\}', block):
            sel, decl = re.sub(r'/\*.*?\*/', '', m.group(1), flags=re.S).strip(), m.group(2)
            if not sel or sel.startswith(':root') or '%' in sel or sel in ('from', 'to'): continue
            ds = [d for d in decl.split(';') if (pat_hex.search(d) or pat_rgba.search(d)) and not d.strip().startswith('--')]
            if not ds: continue
            sels = []
            for s in sel.split(','):
                s = s.strip()
                if not s or 'body.zk' in s: continue
                if s.startswith('body'): s = 'body.zk' + s[4:]
                elif s.startswith('html'): continue
                else: s = 'body.zk ' + s
                sels.append(s)
            if not sels: continue
            r = ','.join(sels) + '{' + ';'.join(mapv(d) for d in ds) + '}'
            out.append(wrap + '{' + r + '}' if wrap else r)
    # top-level regels en @media-blokken (keyframes overslaan)
    i = 0; depth = 0; top = []
    while i < len(css):
        if css.startswith('@media', i) or css.startswith('@supports', i):
            j = css.find('{', i); head = css[i:j].strip(); k = j + 1; d = 1
            while d and k < len(css):
                d += {'{': 1, '}': -1}.get(css[k], 0); k += 1
            handle(css[j + 1:k - 1], head); i = k; continue
        if css.startswith('@keyframes', i) or css.startswith('@font-face', i) or css.startswith('@-webkit', i):
            j = css.find('{', i); k = j + 1; d = 1
            while d and k < len(css):
                d += {'{': 1, '}': -1}.get(css[k], 0); k += 1
            i = k; continue
        j = css.find('}', i)
        if j < 0: break
        top.append(css[i:j + 1]); i = j + 1
    handle(''.join(top))
    extra = ('body.zk{--mint:#edf3fa;--va:#0f2340;--leaf:#235c9e}'
             'body.zk .hd .logo{position:relative;display:inline-flex;align-items:center}'
             'body.zk .hd .logo::after{content:"Zakelijk";margin-left:10px;padding:4px 9px;border-radius:999px;background:#0f2340;color:#f2b200;font:700 11.5px/1 Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase}')
    return css.rstrip() + '\n/* zakpal */\n' + extra + '\n' + '\n'.join(out) + '\n'

# ---------- startpagina ----------
def img(f):
    w, h = Image.open(os.path.join(IMG, f)).size; return w, h
D = [('bedrijfsinstallaties', 'p/verdeelkast-bedrijf.webp', 'Bedrijfsinstallaties', 'Kantoor, winkel, praktijk of werkplaats.'),
     ('nieuwbouw-renovatie', 'p/nieuwbouw-leidingen.webp', 'Nieuwbouw en renovatie', 'Complete elektra voor aannemers en ontwikkelaars.'),
     ('beheer-onderhoud', 'p/meterruimte-vve.webp', 'Vastgoedbeheer en onderhoud', 'Technisch beheer voor eigenaren, beheerders en VvE\'s.'),
     ('nen-3140-inspectie', 'p/groepenkast-nieuw-3fase.webp', 'NEN 3140-inspectie', 'Keuring met rapport voor verzekeraar en Arbo.'),
     ('storingen', 'p/groepenkast-abb-detail.webp', 'Storingsdienst 24/7', 'Valt er iets stil, dan zijn wij er snel.'),
     ('https://laadpuntsnel.nl', 'p/tussenmeters-vve.webp', 'Laadpalen en onderhoud', 'Laadpleinen en wagenpark via ons zusterbedrijf Laadpuntsnel.'),
     ('beveiliging', 'p/verdeelkast-vve.webp', 'Alarm en camera', 'Beveiliging voor pand en terrein.'),
     ('keukenzaken', 'p/keuken-klaar-1.webp', 'Voor keukenzaken', 'Elektra en leidingwerk bij uw keukenmontage.')]
dg = ''
for n, (s, f, t, sub) in enumerate(D, 1):
    w, h = img(f)
    href = s if s.startswith('http') else f'{U}/{s}/'
    dg += (f'<a class="hc-dc" href="{href}"><img width="{w}" height="{h}" src="{{{{T}}}}/img/{f}" alt="{t}: zakelijk door Van Asch Elektrotechniek" loading="lazy">'
           f'<span class="hc-dc-n">{n:02d}</span><span class="hc-dc-t"><b>{t}</b><small>{sub}</small></span><span class="hc-dc-a">{ARR}</span></a>')
VW = [('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>', 'NEN 1010 en NEN 3140', 'Aanleg volgens NEN 1010, inspecties volgens NEN 3140, met rapport.'),
      ('<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0113 0"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14.5a5 5 0 015.5 5"/>', 'Eigen monteurs', 'Geen onderaannemers: onze eigen VCA-gecertificeerde mensen.'),
      ('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', '24/7 storingsdienst', 'Valt er iets stil, dan zijn wij dag en nacht bereikbaar.'),
      ('<path d="M14 3H7a2 2 0 00-2 2v14a2 2 0 002 2h10a2 2 0 002-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>', 'Vaste prijs per project', 'Heldere offerte vooraf, meerwerk alleen na overleg.')]
vw = '<ul class="zk-vw">' + ''.join(f'<li><span class="zk-vi">{ic(d)}</span><b>{t}</b><p>{p}</p></li>' for d, t, p in VW) + '</ul>'
P = [('p/verdeelkast-bedrijf.webp', 'Verdeelkast bedrijfspand', 'Opgebouwd volgens NEN 1010.'), ('p/tussenmeters-vve.webp', 'Tussenmeters VvE', 'Per woning of laadpunt apart gemeten.'),
     ('p/batterijopslag-bedrijf.webp', 'Batterijopslag bedrijf', 'Energieopslag voor een bedrijfspand.'), ('p/nieuwbouw-dozen.webp', 'Nieuwbouwproject', 'Leidingwerk en dozen voor de aannemer.')]
pf = ''
for f, t, c in P:
    w, h = img(f)
    pf += f'<figure><img width="{w}" height="{h}" src="{{{{T}}}}/img/{f}" alt="{t}" loading="lazy"><figcaption><b>{t}</b>{c}</figcaption></figure>'
hero_img = 'p/verdeelkast-bedrijf.webp'; hw, hh = img(hero_img)
PH = ('<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>')
H = f'''<section class="x-hero zk-hero"><div class="c x-hg">
<div><nav class="crumb" aria-label="Kruimelpad"><a href="{U}/">Home</a> / <span>Zakelijk</span></nav>
<p class="zk-k">Van Asch Zakelijk</p>
<h1>Zakelijk: elektrotechniek voor bedrijven, VvE's en aannemers</h1>
<p class="x-lead">Van een verdeelkast in een bedrijfspand tot de complete installatie van een nieuwbouwproject. Wij leggen aan, inspecteren volgens NEN 3140 en blijven uw vaste aanspreekpunt, ook als er iets stilvalt.</p>
<div class="x-act"><a class="btn btn-cta" href="{U}/offerte/?dienst=zakelijk">Zakelijke aanvraag</a><a class="btn btn-line" href="tel:+31332022455">{PH} 033 202 24 55</a></div>
<ul class="x-ticks"><li>Meestal binnen 1 werkdag reactie</li><li>Vaste prijs per project</li><li>NEN 1010 en NEN 3140</li></ul></div>
<div class="x-img"><img width="{hw}" height="{hh}" src="{{{{T}}}}/img/{hero_img}" alt="Van Asch Zakelijk: verdeelkast in een bedrijfspand" style="object-position:50% 40%" fetchpriority="high"></div>
</div></section>
<section class="hc-sec"><div class="c"><div class="hc-head"><div><p class="hc-k">Zakelijke diensten</p><h2>Wat wij voor bedrijven doen</h2></div></div><div class="hc-dg">{dg}</div></div></section>
<section class="hc-sec zk-vg"><div class="c zk-vg-g"><div><p class="hc-k">Vastgoed</p><h2>Technisch beheer voor vastgoed</h2>
<p class="zk-lead">Voor vastgoedeigenaren, beheerders en VvE's zijn wij het vaste aanspreekpunt voor de elektrotechnische installatie van uw panden. Wij kennen de installatie, plannen onderhoud vooruit en zijn er bij storingen, ook buiten kantooruren.</p>
<a class="hc-btn hc-btn--y" href="{U}/beheer-onderhoud/">Meer over beheer en onderhoud {ARR}</a></div>
<ul class="zk-vl"><li>{CK}<span><b>Periodieke inspectie</b>NEN 3140-inspecties met rapport per pand.</span></li><li>{CK}<span><b>Onderhoud en herstel</b>Herstelpunten oplossen en onderhoud vooruit plannen.</span></li><li>{CK}<span><b>Storingen 24/7</b>Eén nummer voor al uw panden, dag en nacht.</span></li><li>{CK}<span><b>Meterruimtes en tussenmeters</b>Verdeling en verbruik per unit of woning.</span></li><li>{CK}<span><b>Laadpalen en laadpleinen</b>Installatie en onderhoud via ons zusterbedrijf <a href="https://laadpuntsnel.nl">Laadpuntsnel</a>.</span></li><li>{CK}<span><b>Alles op papier</b>Tekeningen, groepenschema's en meetrapporten per pand.</span></li></ul></div></section>
<section class="hc-sec hc-sec--g"><div class="c"><div class="hc-head"><div><p class="hc-k">Waarom Van Asch</p><h2>Een vaste partner voor uw pand</h2></div></div><p class="zk-lead">Wij werken voor kantoren, winkels, praktijken, werkplaatsen, VvE's, aannemers en keukenzaken in Amersfoort en heel Midden-Nederland. U heeft één aanspreekpunt voor aanleg, uitbreiding, inspectie en onderhoud. Wij plannen het werk zo dat uw bedrijf zo min mogelijk stilligt, en na oplevering krijgt u alles op papier: tekeningen, groepenschema's en meetrapporten. Zo weet u altijd wat er in uw pand zit en kunt u aantonen dat de installatie veilig is.</p>{vw}</div></section>
<section class="x-sec pf"><div class="c"><div class="x-head"><h2>Uit ons zakelijke werk</h2><a class="x-headlink" href="{U}/projecten/">Alle projecten</a></div><div class="pf-g">{pf}</div></div></section>
<section class="hc-sec"><div class="c"><div class="hc-head"><div><p class="hc-k">Werkwijze</p><h2>Zo werken wij zakelijk</h2></div></div><ol class="hc-st"><li><span>01</span><b>Kennismaking</b><p>Wij bekijken het pand, de tekening of het bestek.</p></li><li><span>02</span><b>Offerte</b><p>Een vaste prijs per project, met planning.</p></li><li><span>03</span><b>Uitvoering</b><p>Eigen monteurs, in overleg met uw planning of de aannemer.</p></li><li><span>04</span><b>Oplevering en beheer</b><p>Doorgemeten, gedocumenteerd en daarna onderhoud als u wilt.</p></li></ol></div></section>
<section class="hc-cta"><div class="c"><div><p class="hc-k">Zakelijk project?</p><h2>Vraag een zakelijke offerte aan.</h2><p>Bedrijfspand, VvE of bouwproject: meestal binnen 1 werkdag reactie.</p></div><div class="hc-act"><a class="hc-btn hc-btn--y" href="{U}/offerte/?dienst=zakelijk">Zakelijke aanvraag {ARR}</a><a class="hc-btn hc-btn--w" href="tel:+31332022455">{PH} 033 202 24 55</a></div></div></section>
'''
_zp = os.path.join(C, 'zakelijk.html')
if not (os.path.exists(_zp) and 'hc-hero' in open(_zp, encoding='utf-8').read()):  # homepage-variant (zakelijk_home.py) niet overschrijven
    open(_zp, 'w', encoding='utf-8').write(H)
MP = os.path.join(C, 'manifest.json'); m = json.load(open(MP, encoding='utf-8'))
ld = {"@context": "https://schema.org", "@type": "Service", "name": "Zakelijke elektrotechniek", "serviceType": "Elektrotechnische installaties voor bedrijven",
      "provider": {"@type": "Electrician", "name": "Van Asch Elektrotechniek", "telephone": "+31332022455", "url": "{{U}}/"},
      "areaServed": ["Amersfoort", "Utrecht", "Midden-Nederland"], "url": "{{U}}/zakelijk/"}
if 'page-hc' not in m.get('zakelijk', {}).get('bodycls', ''): m['zakelijk'] = {'title': 'Zakelijk: elektrotechniek voor bedrijven | Van Asch', 'desc': "Zakelijk: elektrotechniek voor bedrijven, VvE's en aannemers in Amersfoort en Midden-Nederland. Aanleg, NEN 3140-inspecties, beheer en storingsdienst 24/7.",
                 'ld': json.dumps(ld, ensure_ascii=False), 'bodycls': 'zk', 'scripts': [], 'focus': 'zakelijk'}
for s in ZAK:
    if s in m:
        b = m[s].get('bodycls', '') or ''
        b = ' '.join(x for x in b.split() if x != 'zak')
        if 'zk' not in b.split(): b = (b + ' zk').strip()
        m[s]['bodycls'] = b
json.dump(m, open(MP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# menu: overzicht bovenaan Zakelijk
HP = os.path.join(C, '_header.html'); hh_ = open(HP, encoding='utf-8').read()
if f'href="{U}/zakelijk/"' not in hh_:
    hh_ = hh_.replace(f'<li><a href="{U}/bedrijfsinstallaties/">Elektrotechnische installaties</a></li>', f'<li><a href="{U}/zakelijk/"><b>Zakelijk: overzicht</b></a></li><li><a href="{U}/bedrijfsinstallaties/">Elektrotechnische installaties</a></li>', 1)
    hh_ = hh_.replace(f'<a href="{U}/bedrijfsinstallaties/">Elektrotechnische installaties</a><a href="{U}/nieuwbouw-renovatie/">', f'<a href="{U}/zakelijk/"><b>Zakelijk: overzicht</b></a><a href="{U}/bedrijfsinstallaties/">Elektrotechnische installaties</a><a href="{U}/nieuwbouw-renovatie/">', 1)
    open(HP, 'w', encoding='utf-8').write(hh_)

# ---------- zakelijke footer ----------
FP = os.path.join(C, '_footer.html'); f = open(FP, encoding='utf-8').read()
i = f.index('<div class="f4-g">'); j = f.index('<div><h3>Contact</h3>')
L = lambda items: '<ul>' + ''.join(f'<li><a href="{h if h.startswith("http") else U + "/" + h + "/"}">{t}</a></li>' for h, t in items) + '</ul>'
cols = ('<div class="f4-g">'
  '<div><details class="f4-d" open><summary><h3>Zakelijke diensten</h3></summary>' + L([('zakelijk', 'Zakelijk overzicht'), ('bedrijfsinstallaties', 'Bedrijfsinstallaties'), ('nieuwbouw-renovatie', 'Nieuwbouw en renovatie'), ('beheer-onderhoud', 'Vastgoedbeheer en onderhoud'), ('nen-3140-inspectie', 'NEN 3140-inspectie'), ('beveiliging', 'Alarm en camera'), ('https://laadpuntsnel.nl', 'Laadpalen via Laadpuntsnel')]) + '</details></div>'
  '<div><details class="f4-d" open><summary><h3>Voor wie</h3></summary>' + L([('bedrijfsinstallaties', 'Bedrijven en kantoren'), ('beheer-onderhoud', "Vastgoed en VvE's"), ('nieuwbouw-renovatie', 'Aannemers en ontwikkelaars'), ('keukenzaken', 'Keukenbedrijven'), ('elektricien-bedrijven-amersfoort', 'Bedrijven in Amersfoort')]) + '<p class="f4-land"><b>Landelijk actief</b> voor bedrijven, vastgoed en projecten.</p></details></div>'
  '<div><details class="f4-d" open><summary><h3>Zakelijk contact</h3></summary>' + L([('offerte/?dienst=zakelijk', 'Zakelijke aanvraag'), ('storingen', 'Storing melden 24/7'), ('projecten', 'Projecten'), ('over-ons', 'Over Van Asch'), ('contact', 'Contact')]) + '</details>'
  '<details class="f4-d" open><summary><h3>Particulier</h3></summary>' + L([('', 'Naar de woningdiensten')]).replace('{{U}}//', '{{U}}/') + '</details></div>\n')
open(os.path.join(C, '_footer_zk.html'), 'w', encoding='utf-8').write(f[:i] + cols + f[j:])

CSS = """
/* zakhub */
.zk-k{display:inline-block;margin:6px 0 10px;padding:6px 12px;border-radius:999px;background:#0f2340;color:#f2b200;font-weight:800;font-size:12px;letter-spacing:.12em;text-transform:uppercase}
.zk-lead{max-width:820px;font-size:17px;color:#333d4b;margin:-6px 0 28px}
.zk-vw{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.zk-vw li{background:#fff;border:1px solid #e3e8ef;border-radius:20px;padding:26px 22px;transition:transform .3s,box-shadow .3s}
.zk-vw li:hover{transform:translateY(-5px);box-shadow:0 20px 44px rgba(15,35,64,.12)}
.zk-vi{display:grid;place-items:center;width:56px;height:56px;border-radius:16px;background:linear-gradient(145deg,#1b3f6e,#0f2340);margin-bottom:18px;box-shadow:0 10px 24px rgba(15,35,64,.25)}
.zk-vi .ic{width:27px;height:27px;color:#f2b200;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.zk-vw b{display:block;font-size:18px;margin-bottom:6px}.zk-vw p{margin:0;color:#5a6575;font-size:15px}
body.zk .x-hero{background:radial-gradient(120% 140% at 85% 0%,#1d4479 0%,#0f2340 55%,#0a1a31 100%);border-bottom:0;color:#fff}
body.zk .x-hero h1{color:#fff}body.zk .x-hero .x-lead{color:rgba(255,255,255,.8)}body.zk .x-hero .crumb,body.zk .x-hero .crumb a,body.zk .x-hero .crumb span{color:rgba(255,255,255,.65)}
body.zk .x-hero .x-ticks li{color:#fff}body.zk .x-hero .btn-line{background:transparent;color:#fff;border-color:rgba(255,255,255,.4)}body.zk .x-hero .btn-line:hover{background:#fff;color:#0f2340}
body.zk .x-hero .btn-line .ic{color:currentColor}body.zk .x-hero .zk-k{background:rgba(242,178,0,.16);border:1px solid rgba(242,178,0,.35)}
body.zk .x-sec--stone,body.zk .hc-sec--g{background:#eef3fa}
body.zk .hc-q--s b{color:#fff!important}
body.zk .f4{background:#0f2340;color:rgba(255,255,255,.78);border-top:0}body.zk .f4 a{color:#fff}body.zk .f4 h3,body.zk .f4 b,body.zk .f4 summary{color:#fff}
body.zk .f4 .f4-top p,body.zk .f4 .f4-n,body.zk .f4 address,body.zk .f4 small,body.zk .f4 li{color:rgba(255,255,255,.75)}body.zk .f4 .f4-logo img{filter:brightness(0) invert(1)}
body.zk .f4 *{border-color:rgba(255,255,255,.14)!important}body.zk .f4 *:not(svg):not(path):not(circle){color:rgba(255,255,255,.75)!important}body.zk .f4 a,body.zk .f4 h3,body.zk .f4 b,body.zk .f4 strong{color:#fff!important}body.zk .f4 img{filter:brightness(0) invert(1);opacity:.9}
.zk-vg-g{display:grid;grid-template-columns:1fr 1.1fr;gap:56px;align-items:start}
.zk-vl{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:12px}
.zk-vl li{display:flex;gap:12px;padding:16px;border-radius:16px;background:#eef3fa;font-size:14.5px;color:#4d5766;line-height:1.45}
.zk-vl li b{display:block;color:#141d2b;font-size:15.5px;margin-bottom:2px}.zk-vl li .ic{flex:none;width:22px;height:22px;color:#235c9e;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;margin-top:1px}
.zk-vl a{color:#235c9e;font-weight:700}
@media(max-width:560px){.zk-vl{grid-template-columns:1fr}}
body.zk .x-hero .x-img img{box-shadow:0 24px 60px rgba(15,35,64,.18)}
@media(max-width:900px){.zk-vw{grid-template-columns:1fr 1fr}.zk-vg-g{grid-template-columns:1fr!important}}
@media(max-width:520px){.zk-vw{grid-template-columns:1fr}}
"""
c = open(CSSP, encoding='utf-8').read()
c = zakpal(c)
c = c.rstrip() + '\n' + CSS
open(CSSP, 'w', encoding='utf-8').write(c)
print('zakelijk ok, palet-regels:', c.count('body.zk '))
