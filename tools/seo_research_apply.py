"""SEO-masteronderzoek (13 dec) toepassen op vasch.nl, met Rolf's keuzes:
- thuisbatterij blijft 9 (+keuzehulp) pagina's, wordt wel een eigen onderdeel met subnavigatie;
- zoekwoorden uit het onderzoek op bestaande pagina's (installateur/kosten, 10/20 kWh, zonnepanelen, noodstroom, meterkast, zonder zonnepanelen, na 2027);
- menu rustiger (Gratis checks op één regel);
- Hoevelaken-pagina, thuisbatterijblok op plaatspagina's, werkgebied = elektricien Midden-Nederland.
NIET: aparte pagina elektricien Amersfoort, laadpaalpagina's, Scope 10/12.
Idempotent. Draai na tb_pages_style.py."""
import json, re, os
R = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
C = os.path.join(R, 'content')
CS = os.path.join(R, 'assets', 'style.css')
def rd(s): return open(os.path.join(C, s + '.html'), encoding='utf-8').read()
def wr(s, h): open(os.path.join(C, s + '.html'), 'w', encoding='utf-8').write(h)
m = json.load(open(os.path.join(C, 'manifest.json'), encoding='utf-8'))
U = '{{U}}'
ARW = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

# ---------- 1. Thuisbatterij als eigen onderdeel: subnavigatie ----------
TB = [('thuisbatterij', 'Overzicht'), ('thuisbatterij-keuzehulp', 'Keuzehulp'), ('kennisbank-thuisbatterij-hoeveel-kwh', 'Hoeveel kWh'),
      ('kennisbank-sigenergy-thuisbatterij', 'Sigenergy'), ('thuisbatterij-terugverdientijd-berekenen', 'Terugverdientijd'),
      ('salderen-stopt-berekenen', 'Salderen 2027'), ('thuisbatterij-dynamisch-contract-berekenen', 'Dynamisch contract'),
      ('kennisbank-salderen-stopt-thuisbatterij', 'Na 2027'), ('kennisbank-thuisbatterij-subsidie', 'Subsidie'), ('thuisbatterij-amersfoort', 'Amersfoort')]
BAT = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="3" width="12" height="18" rx="2"/><path d="M10 1h4M13 8l-3 5h4l-3 5"/></svg>'
for slug, _ in TB:
    h = rd(slug)
    h = re.sub(r'<nav class="tbn"[^>]*>.*?</nav>\s*', '', h, flags=re.S)
    links = ''.join(f'<a href="{U}/{s}/"' + (' aria-current="page"' if s == slug else '') + f'>{t}</a>' for s, t in TB)
    nav = f'<nav class="tbn" aria-label="Thuisbatterij"><div class="c"><a class="tbn-h" href="{U}/thuisbatterij/">{BAT}<span>Thuisbatterij</span></a><div class="tbn-l">{links}</div></div></nav>\n'
    wr(slug, nav + h.lstrip())

# ---------- hub: titel + 3 blokken (zonnepanelen, noodstroom, meterkast) ----------
m['thuisbatterij']['title'] = 'Thuisbatterij installeren: kosten en installateur | Van Asch'
h = rd('thuisbatterij')
h = re.sub(r'<section class="x-sec tbx3"[^>]*>.*?</section>\s*', '', h, flags=re.S)
TBX3 = ('<section class="x-sec tbx3"><div class="c"><div class="x-head"><p class="eyebrow">Goed om te weten</p><h2>Zonnepanelen, noodstroom en uw meterkast</h2></div><div class="tbx3-g">'
 '<article id="zonnepanelen"><h3>Batterij voor zonnepanelen</h3><p>Met zonnepanelen slaat de batterij overdag uw overschot op. Die stroom gebruikt u \'s avonds en \'s nachts zelf, in plaats van hem goedkoop terug te leveren. Dat telt vanaf 1 januari 2027 extra, als salderen stopt.</p>'
 '<p>Heeft u al een omvormer, dan zetten wij de batterij er los naast (AC-gekoppeld). Bij een nieuwe installatie kan één hybride omvormer zowel de panelen als de batterij doen (DC-gekoppeld). Wij kijken wat bij uw panelen past.</p>'
 f'<a href="{U}/thuisbatterij-terugverdientijd-berekenen/">Bereken wat het u oplevert {ARW}</a></article>'
 '<article id="noodstroom"><h3>Noodstroom bij een storing</h3><p>Valt de stroom in de wijk uit, dan kan een batterij met back-upfunctie uw huis (deels) aan houden: koelkast, verlichting, internet. Welke groepen meedoen, spreken wij vooraf met u af.</p>'
 '<p>Niet elke batterij doet dit vanzelf. Bij de Sigenergy SigenStor gaat het via de Sigen Gateway; de SigenStor Neo heeft de back-up al ingebouwd. Bij andere merken hangt het af van de omvormer.</p>'
 f'<a href="{U}/thuisbatterij-keuzehulp/">Kies een batterij met noodstroom {ARW}</a></article>'
 '<article id="meterkast"><h3>Aansluiten op uw meterkast</h3><p>Een thuisbatterij krijgt een eigen groep met de juiste beveiliging in uw groepenkast. Met een 1-fase aansluiting (230V) kiezen wij een batterij die daarbij past; met 3-fase kan het vermogen hoger.</p>'
 f'<p>Is de groepenkast vol of verouderd, dan <a href="{U}/groepenkast-uitbreiden/">breiden wij hem uit</a> of vervangen wij hem in dezelfde klus. Wij werken volgens NEN 1010 en helpen met de aanmelding bij uw netbeheerder.</p>'
 f'<a href="{U}/3-fase-aansluiting/">Meer over 1-fase en 3-fase {ARW}</a></article>'
 '</div></div></section>\n')
k = h.find('<section class="x-sec tbww"')
if k < 0:
    k = h.find('<section', h.find('<section class="x-sec mrk') + 10)
h = h[:k] + TBX3 + h[k:]
wr('thuisbatterij', h)

# ---------- hoeveel kWh: 5, 10, 20, 30-40 kWh ----------
s = 'kennisbank-thuisbatterij-hoeveel-kwh'
m[s]['title'] = 'Thuisbatterij 5, 10, 20 of 40 kWh: welke heeft u nodig? | Van Asch'
h = rd(s)
h = re.sub(r'<h1>[^<]*</h1>', '<h1>Thuisbatterij 5, 10, 20 of 40 kWh: welke heeft u nodig?</h1>', h, count=1)
h = re.sub(r'<section class="x-sec tbkw"[^>]*>.*?</section>\s*', '', h, flags=re.S)
SZ = [('5 kWh', '1 tot 2 personen', 'Een klein huishouden of een appartement. Dekt in de zomer een groot deel van de avond.', 'Indicatie € 4.500'),
      ('10 kWh', 'Gemiddeld gezin', 'Het meest gekozen formaat. Genoeg voor de avond en een deel van de nacht, vooral met zonnepanelen.', 'Indicatie € 6.500'),
      ('20 kWh', 'Groot gezin, auto of warmtepomp', 'Bij een elektrische auto, warmtepomp of een dynamisch contract. Ook in de winter merkbaar.', 'Indicatie € 9.500'),
      ('30 tot 40 kWh', 'All-electric of bedrijf', 'Voor een grote woning die helemaal elektrisch is, of een bedrijfspand. Meestal in twee torens.', 'Prijs op offerte')]
cards = ''.join(f'<div class="tbkw-c"><b>{a}</b><span>{b}</span><p>{c}</p><small>{d}</small></div>' for a, b, c, d in SZ)
TBKW = (f'<section class="x-sec tbkw"><div class="c"><div class="x-head"><p class="eyebrow">Formaten op een rij</p><h2>Thuisbatterij 5, 10, 20 of 40 kWh</h2>'
        '<p class="x-lead">Prijzen zijn een indicatie inclusief installatie; de exacte prijs staat in onze vrijblijvende offerte.</p></div>'
        f'<div class="tbkw-g">{cards}</div><p class="tbkw-a"><a class="btn btn-cta" href="{U}/thuisbatterij-keuzehulp/">Weet het zeker in 1 minuut: doe de keuzehulp</a></p></div></section>\n')
k = h.find('</section>') + len('</section>')
h = h[:k] + '\n' + TBKW + h[k:]
wr(s, h)

# ---------- dynamisch contract: ook zonder zonnepanelen ----------
s = 'thuisbatterij-dynamisch-contract-berekenen'
m[s]['title'] = 'Thuisbatterij met dynamisch contract, ook zonder zonnepanelen | Van Asch'
h = rd(s)
h = re.sub(r'<section class="x-sec tbzz"[^>]*>.*?</section>\s*', '', h, flags=re.S)
TBZZ = ('<section class="x-sec x-sec--stone tbzz" id="zonder-zonnepanelen"><div class="c x-split"><div><h2>Thuisbatterij zonder zonnepanelen</h2></div>'
        '<div><p class="x-lead">Ook zonder zonnepanelen kan een batterij iets opleveren. Met een dynamisch contract laadt hij op als stroom goedkoop is, vaak \'s nachts of midden op de dag, en gebruikt u die stroom in de dure uren.</p>'
        '<p>Hoeveel dat scheelt, hangt af van het prijsverschil per dag, uw verbruik, de batterij en de slimme aansturing. Reken het hierboven uit met <b>Zonnepanelen: 0</b>, of doe de <a href="' + U + '/thuisbatterij-keuzehulp/">keuzehulp</a>.</p></div></div></section>\n')
k = h.find('</section>') + len('</section>')
h = h[:k] + '\n' + TBZZ + h[k:]
wr(s, h)

# ---------- salderen: twee rollen ----------
m['salderen-stopt-berekenen']['title'] = 'Salderen stopt 2027: bereken wat het u kost | Van Asch'
s = 'kennisbank-salderen-stopt-thuisbatterij'
m[s]['title'] = 'Thuisbatterij na 2027: slim nu salderen stopt? | Van Asch'
h = rd(s)
h = re.sub(r'<h1>[^<]*</h1>', '<h1>Thuisbatterij na 2027: slim nu salderen stopt?</h1>', h, count=1)
wr(s, h)

# ---------- Sigenergy + Amersfoort ----------
s = 'kennisbank-sigenergy-thuisbatterij'
m[s]['title'] = 'Sigenergy thuisbatterij: installateur en prijs | Van Asch'
h = rd(s)
h = re.sub(r'<section class="x-sec tbsp"[^>]*>.*?</section>\s*', '', h, flags=re.S)
TBSP = ('<section class="x-sec tbsp"><div class="c"><div class="tbsp-b"><div><h2>Sigenergy laten installeren</h2>'
        '<p>Wij installeren de SigenStor en de SigenStor Neo, sluiten hem aan op uw groepenkast en zetten de app voor u klaar. Als indicatie, inclusief installatie: 10 kWh rond € 6.500, 20 kWh rond € 9.500. De exacte prijs staat in onze vrijblijvende offerte, en u betaalt pas na de installatie.</p></div>'
        f'<a class="btn btn-cta" href="{U}/thuisbatterij-keuzehulp/?merk=neo#samenstellen">Stel uw Sigenergy samen</a></div></div></section>\n')
k = h.find('</section>') + len('</section>')
h = h[:k] + '\n' + TBSP + h[k:]
wr(s, h)
m['thuisbatterij-amersfoort']['title'] = 'Thuisbatterij installateur Amersfoort | Van Asch'

# ---------- 4. thuisbatterijblok op plaatspagina's ----------
NAMES = {'de-bilt': 'De Bilt', 'bunschoten-spakenburg': 'Bunschoten-Spakenburg', 'utrechtse-heuvelrug': 'Utrechtse Heuvelrug'}
def pname(slug):
    x = slug[len('elektricien-'):]
    return NAMES.get(x, x.replace('-', ' ').title())
places = [k for k in m if k.startswith('elektricien-') and k != 'elektricien-bedrijven-amersfoort']

# ---------- Hoevelaken (nieuw) ----------
if 'elektricien-hoevelaken' not in m:
    places.append('elektricien-hoevelaken')
    nij = rd('elektricien-nijkerk')
    rv = re.search(r'<section class="rv-mini">.*?</section>', nij, re.S).group(0)
    cards = re.search(r'<div class="x-cards">.*?</div>\s*</div></section>', nij, re.S).group(0)
    PH = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
    HV = ('<section class="x-hero"><div class="c x-hg">\n<div><nav class="crumb" aria-label="Kruimelpad"><a href="{{U}}/">Home</a> / <a href="{{U}}/werkgebied/">Werkgebied</a> / <span>Hoevelaken</span></nav>\n'
          '<h1>Elektricien in Hoevelaken</h1>\n<p class="x-lead">Zoekt u een elektricien in Hoevelaken? Hoevelaken ligt direct tegen Amersfoort aan, bij knooppunt Hoevelaken. Vanaf ons adres aan het Bitterkruid zijn wij er zo, voor particulieren en bedrijven.</p>\n'
          f'<div class="x-act"><a class="btn btn-cta" href="{{{{U}}}}/offerte/">Offerte aanvragen</a><a class="btn btn-line" href="tel:+31853039293">{PH} 085 303 92 93</a></div>\n'
          '<ul class="x-ticks"><li>24/7 storingsdienst</li><li>Vaste prijs vooraf</li><li>NEN 1010 en NEN 3140</li></ul></div>\n'
          '<div class="x-img"><img src="{{T}}/img/p/nieuwbouw-vloer.webp" alt="Werk van Van Asch Elektrotechniek, elektricien voor Hoevelaken" style="object-position:50% 55%" fetchpriority="high"></div>\n</div></section>\n\n'
          '<section class="x-sec"><div class="c">\n<div class="x-head"><h2>Wat wij doen in Hoevelaken</h2><p class="x-lead">Voor woningen en bedrijven in Hoevelaken en de buurtschappen eromheen.</p></div>\n' + cards + '\n\n'
          '<section class="x-sec x-sec--stone"><div class="c x-split">\n<div><h2>Woningen in Hoevelaken</h2></div>\n'
          '<div><p class="x-lead">Hoevelaken telt ruim 4.000 woningen, bijna 9 op de 10 zijn eengezinswoningen en de meeste zijn koopwoningen. Veel huizen hebben nog de groepenkast uit de bouwtijd.</p>'
          f'<p>Komt er inductie, een warmtepomp of een laadpaal bij, dan is die kast vaak te klein. Wij <a href="{{{{U}}}}/groepenkast-uitbreiden/">breiden hem uit</a> of <a href="{{{{U}}}}/groepenkast-vervangen/">vervangen hem</a>, met een vaste prijs vooraf.</p>'
          '<p>Hoevelaken hoort bij de gemeente Nijkerk, in Gelderland. De netbeheerder is hier Liander, niet Stedin zoals in Amersfoort. Moet uw aansluiting zwaarder, dan helpen wij met de aanvraag bij Liander.</p></div>\n</div></section>\n'
          '<section class="x-sec"><div class="c x-split">\n<div><h2>Uw elektricien voor Hoevelaken</h2></div>\n'
          '<div><p class="x-lead">Eigen monteurs, een vaste prijs vooraf en na afloop een nieuw groepenschema. Bij een storing zijn wij dag en nacht bereikbaar.</p>'
          '<ul class="x-ticks"><li>Gecertificeerd: NEN 1010, NEN 3140 en VCA</li><li>Vaste prijs vooraf, na opname of foto\'s</li><li>24/7 storingsdienst: 085 303 92 93</li></ul></div>\n</div></section>\n' + rv + '\n'
          '<section class="x-sec x-sec--stone"><div class="c"><div class="x-head"><h2>Vragen over elektra in Hoevelaken</h2></div><div class="faq">'
          '<details><summary>Werken jullie ook in Hoevelaken?</summary><p>Ja. Hoevelaken ligt direct naast Amersfoort en valt binnen ons vaste werkgebied.</p></details>'
          '<details><summary>Wie is de netbeheerder in Hoevelaken?</summary><p>Liander. Een zwaardere aansluiting vraagt u daar aan; wij helpen met de aanvraag en passen de groepenkast aan.</p></details>'
          '<details><summary>Krijg ik een vaste prijs?</summary><p>Ja, altijd vooraf, na een opname of op basis van foto\'s.</p></details>'
          '<details><summary>Zijn jullie 24/7 bereikbaar bij storing?</summary><p>Ja. Bij een storing belt u 085 303 92 93.</p></details></div></div></section>\n'
          '<section class="x-cta"><div class="c"><h2>Elektricien nodig in Hoevelaken?</h2><div class="x-act"><a class="btn btn-cta" href="{{U}}/offerte/">Offerte aanvragen</a><a class="btn btn-line" href="tel:+31853039293">Bel 085 303 92 93</a></div></div></section>\n')
    wr('elektricien-hoevelaken', HV)
    e = dict(m['elektricien-nijkerk'])
    e['title'] = 'Elektricien Hoevelaken | 24/7 storingsdienst | Van Asch'
    e['desc'] = 'Elektricien in Hoevelaken? Van Asch zit om de hoek in Amersfoort: groepenkast, keuken, thuisbatterij en elektra. Vaste prijs vooraf, storing 24/7: 085 303 92 93.'
    e['focus'] = 'Elektricien Hoevelaken'
    e['ld'] = e['ld'].replace('Elektricien Nijkerk', 'Elektricien Hoevelaken').replace('"Nijkerk"', '"Hoevelaken"').replace('elektricien-nijkerk', 'elektricien-hoevelaken').replace('/ Nijkerk', '/ Hoevelaken')
    m['elektricien-hoevelaken'] = e
    # link vanaf werkgebied, Nijkerk-pagina en footer
    w = rd('werkgebied')
    if 'elektricien-hoevelaken' not in w:
        w2 = w.replace(f'<a href="{U}/elektricien-nijkerk/">', f'<a href="{U}/elektricien-hoevelaken/">Hoevelaken</a> <a href="{U}/elektricien-nijkerk/">', 1)
        if w2 == w: w2 = w.replace(f'href="{U}/elektricien-nijkerk/"', f'href="{U}/elektricien-nijkerk/"', 1)
        wr('werkgebied', w2)
    n = rd('elektricien-nijkerk')
    if 'elektricien-hoevelaken' not in n:
        n = n.replace('<p><b>Hoevelaken.</b> Hier', f'<p><b><a href="{U}/elektricien-hoevelaken/">Hoevelaken</a>.</b> Hier', 1)
        wr('elektricien-nijkerk', n)

for p in sorted(set(places)):
    h = rd(p); nm = pname(p)
    h = re.sub(r'<section class="x-sec tbpl"[^>]*>.*?</section>\s*', '', h, flags=re.S)
    blk = (f'<section class="x-sec tbpl"><div class="c"><div class="tbpl-b"><div><p class="eyebrow">Thuisbatterij in {nm}</p>'
           f'<h2>Thuisbatterij installateur voor {nm}</h2><p>Wij installeren thuisbatterijen in {nm}: advies over het formaat, plaatsing, een eigen groep in uw meterkast en de aanmelding. '
           'Zo gebruikt u uw zonnestroom zelf, ook als salderen op 1 januari 2027 stopt.</p></div>'
           f'<div class="tbpl-a"><a class="btn btn-cta" href="{U}/thuisbatterij-keuzehulp/">Welke past bij u?</a><a class="btn btn-line" href="{U}/thuisbatterij/">Alles over thuisbatterijen</a></div></div></div></section>\n')
    k = h.find('<section class="rv-mini">')
    if k < 0: k = h.find('<section class="x-cta">')
    h = h[:k] + blk + h[k:]
    wr(p, h)

# ---------- 5. werkgebied = elektricien Midden-Nederland ----------
m['werkgebied']['title'] = 'Elektricien Midden-Nederland | Werkgebied | Van Asch'
w = rd('werkgebied')
w = re.sub(r'<h1>[^<]*</h1>', '<h1>Elektricien in Midden-Nederland</h1>', w, count=1)
wr('werkgebied', w)

json.dump(m, open(os.path.join(C, 'manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------- 3. menu rustiger ----------
hp = os.path.join(C, '_header.html'); hd = open(hp, encoding='utf-8').read()
CHK = (f'<p class="h2-chk"><span>Gratis checks</span><a href="{U}/meterkast-check/">Meterkast</a><a href="{U}/keuken-check/">Keuken</a><a href="{U}/thuisbatterij-keuzehulp/">Thuisbatterij</a></p>')
# desktop Particulier: thuisbatterij-item weg, meterkast-kaart -> checks-regel
hd = hd.replace(f'<li><a href="{U}/beveiliging/">Beveiliging</a></li><li><a href="{U}/thuisbatterij/">Thuisbatterij</a></li></ul>', f'<li><a href="{U}/beveiliging/">Beveiliging</a></li></ul>', 1)
hd = re.sub(r'<a class="dd2-ft" href="\{\{U\}\}/meterkast-check/">.*?</a>', CHK, hd, count=1, flags=re.S)
# mobiel Particulier
hd = hd.replace(f'<a href="{U}/thuisbatterij/">Thuisbatterij</a><a class="h2-mft" href="{U}/diensten/">Alle diensten bekijken</a><a class="h2-mft" href="{U}/meterkast-check/">Meterkast-check (keuzehulp)</a>',
                f'<a class="h2-mft" href="{U}/diensten/">Alle diensten bekijken</a>' + CHK, 1)
hd = hd.replace(f'<a class="h2-mft" href="{U}/keuken-check/">Keuken-check (keuzehulp)</a>', '', 1)
hd = hd.replace(f'<a class="h2-mft" href="{U}/thuisbatterij-keuzehulp/">Start de keuzehulp</a>', '', 1)
open(hp, 'w', encoding='utf-8').write(hd)

CSS = r'''/* tbsec */.tbn{background:#06140f;border-bottom:1px solid rgba(255,255,255,.08)}
.tbn .c{display:flex;align-items:center;gap:18px;min-height:52px}
.tbn-h{display:flex;align-items:center;gap:8px;color:#fff;font-weight:800;text-decoration:none;white-space:nowrap}.tbn-h .ic{width:20px;height:20px;color:#3fdc9a}
.tbn-l{display:flex;gap:4px;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch;mask-image:linear-gradient(90deg,#000 92%,transparent)}.tbn-l::-webkit-scrollbar{display:none}
.tbn-l a{flex:none;padding:8px 12px;border-radius:999px;color:rgba(233,241,238,.75);font-weight:600;font-size:14px;text-decoration:none;white-space:nowrap}
.tbn-l a:hover{color:#fff;background:rgba(255,255,255,.06)}.tbn-l a[aria-current]{color:#06140f;background:#f2b200}
@media(max-width:700px){.tbn .c{gap:10px;min-height:46px}.tbn-h span{display:none}.tbn-l a{padding:7px 10px;font-size:13.5px}}
.tbx3-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}.tbx3-g article{scroll-margin-top:120px;border:1px solid #e3e9e6;border-radius:20px;padding:24px;background:#fff}
.tbx3-g h3{margin:0 0 10px;font-size:20px}.tbx3-g p{font-size:15.5px;line-height:1.6;color:#3b4a44;margin:0 0 10px}.tbx3-g article>a{display:inline-flex;align-items:center;gap:6px;font-weight:700;color:#0b5c43;text-decoration:none}.tbx3-g .ic{width:16px;height:16px}
@media(max-width:900px){.tbx3-g{grid-template-columns:minmax(0,1fr)}}
.tbkw-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}.tbkw-c{border:1px solid #e3e9e6;border-radius:18px;padding:20px;background:#fff;display:flex;flex-direction:column;gap:6px}
.tbkw-c b{font-size:24px;letter-spacing:-.02em}.tbkw-c span{font-weight:700;color:#0b5c43;font-size:14px}.tbkw-c p{margin:0;font-size:15px;line-height:1.55;color:#3b4a44;flex:1}.tbkw-c small{font-weight:700;color:#06140f}
.tbkw-a{margin-top:18px}.tbkw-a .btn{white-space:normal;text-align:center;max-width:100%}@media(max-width:900px){.tbkw-g{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:520px){.tbkw-g{grid-template-columns:minmax(0,1fr)}}
.tbsp-b,.tbpl-b{display:flex;align-items:center;justify-content:space-between;gap:24px;border-radius:22px;padding:28px;background:#06140f;color:#e9f1ee}
.tbsp-b h2,.tbpl-b h2{color:#fff;margin:0 0 8px}.tbsp-b p,.tbpl-b p{margin:0;color:rgba(233,241,238,.8);max-width:640px}.tbpl-b .eyebrow{color:#7fd3b0}
.tbpl-a{display:flex;flex-direction:column;gap:10px;flex:none}.tbpl-b .btn-line{color:#fff;border-color:rgba(255,255,255,.3);background:transparent}
@media(max-width:800px){.tbsp-b,.tbpl-b{flex-direction:column;align-items:flex-start}}
.h2-chk{display:flex;flex-wrap:wrap;align-items:center;gap:6px 8px;margin:10px 0 0;padding-top:10px;border-top:1px solid #e3e9e6;font-size:14px}
.h2-chk span{font-weight:700;color:#6b7b75;font-size:12px;letter-spacing:.1em;text-transform:uppercase;margin-right:4px}
.h2-chk a{padding:6px 12px!important;border:1px solid #d7e2dd;border-radius:999px;font-weight:600;color:#0b3d2c!important;text-decoration:none;display:inline-block!important}
'''
t = open(CS, encoding='utf-8').read()
t = re.sub(r'\n/\* tbsec \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', t, flags=re.S)
open(CS, 'w', encoding='utf-8').write(t.rstrip('\n') + '\n' + CSS)
print('ok', len(places), 'plaatspagina\'s')
