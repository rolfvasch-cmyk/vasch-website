"""/zakelijk/ = zelfde opbouw en bewegingen als de homepage, maar zakelijk (Rolf 15 dec: 'voorpagina moet zelfde als
particulier zijn, ook bewegend, maar dan met een groot bedrijf; alleen alle indelingen zakelijk').
Bouwt content/zakelijk.html uit content/index.html: andere tekening in de hero (bedrijfshal, kantoortoren, laadplein),
zakelijke teksten, tegels, diensten, doelgroepen, projecten, werkwijze, vastgoedblok, FAQ en CTA.
Kleur blauw via body class 'zk' (tools/zakelijk.py). Draai NA trust_bar.py en hc_vw.py. Idempotent."""
import json, os, re, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
B = os.path.join(os.path.dirname(__file__), '..', 'vasch-site'); C = os.path.join(B, 'content'); IMG = os.path.join(B, 'assets', 'img')
U = '{{U}}'
def ic(d): return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
ARR = ic('<path d="M5 12h14M13 6l6 6-6 6"/>'); CK = ic('<path d="M5 12.5l4.5 4.5L19 7"/>')

def svg_zak():
    S, W, P = [], [], []
    st = lambda d, t: S.append((d, t))
    def wi(d, t, pulse=None):
        W.append((d, t))
        if pulse is not None: P.append((d, pulse))
    st('M0 580 H1200', 0.0); st('M0 596 H1200', 0.05)
    # bedrijfshal met sheddak
    st('M60 580 V360 H520 V580', 0.15)
    for i in range(5):
        x = 60 + i * 92; st(f'M{x} 360 L{x} 312 L{x+92} 360', 0.3 + i * 0.05); st(f'M{x+4} 316 V356', 0.35 + i * 0.05)
    st('M100 580 V495 H190 V580', 0.55)
    for y in (510, 525, 540, 555, 570): st(f'M100 {y} H190', 0.6 + (y - 510) / 300)
    st('M230 580 V535 H330 V580 M250 535 V515 H310 V535', 0.7)          # machine
    st('M440 492 H502 V576 H440 Z', 0.75)                                 # hoofdverdeler
    for i, y in enumerate((505, 520, 535, 550, 565)): st(f'M447 {y} H495', 0.8 + i * 0.03)
    for i in range(5):                                                    # zonnepanelen op de sheds
        x = 60 + i * 92; st(f'M{x+18} 342 L{x+70} 356 L{x+66} 362 L{x+14} 348 Z', 0.95 + i * 0.05)
    st('M532 522 H600 V580 H532 Z M540 534 H592 M540 546 H592 M540 558 H592', 1.0)   # batterijcontainer
    # kantoortoren
    st('M630 580 V200 H900 V580', 0.25)
    for i, y in enumerate((263, 326, 389, 452, 515)): st(f'M630 {y} H900', 0.4 + i * 0.05)
    st('M735 580 V530 H795 V580', 0.7)
    for r in range(3): st(f'M{655 + r*82} 200 L{672 + r*82} 184 H{730 + r*82} L{713 + r*82} 200', 0.95 + r * 0.06)
    # laadplein met overkapping
    st('M935 470 H1185 M935 470 V580 M1185 470 V580', 0.5)
    for i in range(5): st(f'M{945 + i*48} 470 L{960 + i*48} 456 H{990 + i*48} L{975 + i*48} 470', 1.0 + i * 0.05)
    chargers = [975, 1050, 1125]
    for i, x in enumerate(chargers): st(f'M{x} 580 V530 M{x-9} 530 H{x+9} V502 H{x-9} Z', 0.85 + i * 0.06)
    # maatvoering
    st('M60 236 V224 M1185 236 V224 M60 230 H1185', 1.3); st('M610 200 H602 M610 580 H602 M606 200 V580', 1.35)
    # bekabeling
    wi('M0 640 H470 V576', 1.4, 0.0)                                       # hoofdaansluiting -> hoofdverdeler
    wi('M445 500 V378 H120 M200 378 V372 M290 378 V372 M380 378 V372', 1.6, 0.6)   # hal-verlichting
    wi('M470 560 H330', 1.7, 0.9)                                         # krachtstroom machine
    wi('M520 330 Q566 330 566 522', 1.8, 0.4)                             # pv -> batterij
    wi('M502 540 H532', 1.85)                                             # batterij -> verdeler
    wi('M502 520 H660 V580', 1.9, 1.1)
    wi('M660 580 V220', 2.0, 1.4)                                          # stijgleiding toren
    for i, y in enumerate((240, 303, 366, 429, 492)): wi(f'M660 {y} H880', 2.1 + i * 0.06, 1.6 + i * 0.3)
    wi('M600 620 H1125 ' + ' '.join(f'M{x} 620 V580' for x in chargers), 2.0, 1.2)   # laadplein
    lamps = [(120, 372, 2.6), (200, 372, 2.75), (290, 372, 2.9), (380, 372, 3.05)]
    wins = []
    for f, y in enumerate((210, 273, 336, 399, 462, 525)):
        if y == 525: continue
        for c in range(4): wins.append((650 + c * 62, y + 10, 3.2 + (5 - f) * 0.3 + c * 0.06))
    leds = [(x, 510, 3.6 + i * 0.25) for i, x in enumerate(chargers)]
    labels = [('01', 'Hoofdaansluiting', 14, 604, 2.2), ('02', 'Hoofdverdeler', 300, 430, 2.4), ('03', 'Krachtstroom', 186, 470, 2.6),
              ('04', 'Zonnepanelen', 150, 262, 2.8), ('05', 'Laadplein', 990, 420, 3.0), ('06', 'Kantoorpand', 680, 150, 3.2)]
    o = ['<svg class="hcb" viewBox="0 130 1200 530" role="img" aria-label="Technische tekening: hoofdaansluiting, hoofdverdeler en krachtstroom in een bedrijfshal, een kantoorpand dat verdieping voor verdieping oplicht, zonnepanelen, batterijopslag en een laadplein">',
         '<defs><pattern id="hcbg" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="rgba(233,241,238,.05)" stroke-width="1"/></pattern>'
         '<filter id="hcgl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
         '<radialGradient id="hclc" cx=".5" cy="0" r="1"><stop offset="0" stop-color="#ffd54a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd54a" stop-opacity="0"/></radialGradient></defs>',
         '<rect y="120" width="1200" height="560" fill="url(#hcbg)"/>']
    for x, y, d in wins: o.append(f'<rect class="hcb-w" x="{x}" y="{y}" width="38" height="40" rx="1" style="--d:{d:.2f}s"/>')
    for x, y, d in lamps: o.append(f'<path class="hcb-c" d="M{x-6} {y+4} L{x-36} {y+90} H{x+36} L{x+6} {y+4} Z" style="--d:{d:.2f}s"/>')
    for d, t in S: o.append(f'<path class="hcb-s" d="{d}" pathLength="1" style="--d:{t:.2f}s"/>')
    for d, t in W: o.append(f'<path class="hcb-k" d="{d}" pathLength="1" style="--d:{t:.2f}s"/>')
    for d, t in P: o.append(f'<path class="hcb-p" d="{d}" pathLength="1" style="--d:{3.4 + t:.2f}s"/>')
    for x, y, d in lamps: o.append(f'<circle class="hcb-l" cx="{x}" cy="{y+4}" r="5" style="--d:{d:.2f}s"/>')
    for x, y, d in leds: o.append(f'<circle class="hcb-l" cx="{x}" cy="{y}" r="4" style="--d:{d:.2f}s"/>')
    o.append('<text class="hcb-t" x="580" y="220" style="--d:1.4s">125 m</text><text class="hcb-t" x="592" y="430" transform="rotate(-90 592 430)" style="--d:1.45s">6 bouwlagen</text>')
    for n, txt, x, y, d in labels:
        w = 30 + len(txt) * 9.6 + 30
        o.append(f'<g class="hcb-lb" style="--d:{d:.2f}s" transform="translate({x} {y})"><rect width="{w:.0f}" height="34" rx="17"/><text x="16" y="23"><tspan class="n">{n}</tspan> {txt}</text></g>')
    o.append('</svg>')
    return ''.join(o)

def img(f): return Image.open(os.path.join(IMG, f)).size
h = open(os.path.join(C, 'index.html'), encoding='utf-8').read()
def sub(pat, rep, s, flags=re.S):
    n = re.subn(pat, rep, s, count=1, flags=flags)
    assert n[1] == 1, pat[:60]
    return n[0]
# hero
h = sub(r'<svg class="hcb".*?</svg>', lambda m: svg_zak(), h)
h = sub(r'<h1>.*?</h1>', lambda m: '<h1><span class="hc-eb">Van Asch Zakelijk</span> Elektrotechniek voor bedrijven, vastgoed en bouw.</h1>', h)
h = sub(r'<p class="hc-lead">.*?</p>', lambda m: '<p class="hc-lead">Zakelijk partner voor kantoren, bedrijfshallen, VvE\'s en bouwprojecten. Van hoofdverdeler tot laadplein: wij leggen aan, inspecteren volgens NEN 3140 en blijven uw vaste aanspreekpunt, ook als er iets stilvalt.</p>', h)
h = h.replace(f'<a class="hc-btn hc-btn--y" href="{U}/offerte/">Offerte aanvragen', f'<a class="hc-btn hc-btn--y" href="{U}/offerte/?dienst=zakelijk">Zakelijke aanvraag', 1)
# vertrouwensbalk
for a, b in [('Veilig volgens de norm', 'Inspectie met rapport'), ('Dag en nacht bereikbaar', 'Ook bij stilstand, dag en nacht'),
             ('<b>Vaste prijs</b> vooraf', '<b>Vaste prijs</b> per project'), ('Geen verrassingen achteraf', 'Met planning vooraf')]:
    h = h.replace(a, b, 1)
# snelkeuze-tegels
Q = [('storingen/', True, 'Storing?', 'Bel 24/7: 033 202 24 55'), ('nen-3140-inspectie/', False, 'NEN 3140-inspectie', 'Keuring met rapport voor uw pand'),
     ('beheer-onderhoud/', False, 'Vastgoedbeheer', 'Eén vast aanspreekpunt'), ('https://laadpuntsnel.nl', False, 'Laadplein', 'Via ons zusterbedrijf Laadpuntsnel')]
q = '<section class="hc-quick"><div class="c hc-qg">' + ''.join(
    f'<a class="hc-q{" hc-q--s" if s else " "}" href="{x if x.startswith("http") else U + "/" + x}"><b>{t}</b><small>{d}</small>{ARR}</a>' for x, s, t, d in Q) + '</div></section>'
h = sub(r'<section class="hc-quick">.*?</section>', lambda m: q, h)
# grote zin + vier kaarten
h = sub(r'<p class="hc-big">.*?</p>', lambda m: '<p class="hc-big">Van Asch Zakelijk is de elektrotechnische partner voor bedrijven, vastgoed en aannemers in Midden-Nederland. <span>Van één verdeelkast tot de complete installatie van een bedrijfspand.</span></p>', h)
for a, b in [('Alles volgens NEN 1010 en NEN 3140, doorgemeten en vastgelegd bij oplevering.', 'Aanleg volgens NEN 1010 en inspecties volgens NEN 3140, met rapport per pand.'),
             ('Eigen gecertificeerde monteurs die hun vak verstaan, van woning tot bedrijfspand.', 'Eigen VCA-gecertificeerde monteurs, geen onderaannemers. Ook krachtstroom en utiliteit.'),
             ('Een vaste prijs vooraf. U weet precies wat er gebeurt en wat het kost.', 'Een vaste prijs per project, met planning. Meerwerk alleen na overleg.'),
             ('Storingsdienst 24/7 en meestal binnen 1 werkdag reactie op uw aanvraag.', 'Valt uw bedrijf stil, dan zijn wij dag en nacht bereikbaar. Eén nummer voor al uw panden.')]:
    h = h.replace(a, b, 1)
# disciplines
D = [('bedrijfsinstallaties', 'p/verdeelkast-bedrijf.webp', 'Bedrijfsinstallaties', 'Kantoor, winkel, praktijk of werkplaats.', '50% 30%'),
     ('nieuwbouw-renovatie', 'p/nieuwbouw-vloer.webp', 'Nieuwbouw en renovatie', 'Complete elektra voor aannemers.', '50% 50%'),
     ('beheer-onderhoud', 'p/meterruimte-vve.webp', 'Vastgoedbeheer en onderhoud', 'Technisch beheer voor eigenaren en VvE\'s.', '50% 40%'),
     ('nen-3140-inspectie', 'p/groepenkast-nieuw-3fase.webp', 'NEN 3140-inspectie', 'Keuring met rapport voor verzekeraar en Arbo.', '50% 40%'),
     ('https://laadpuntsnel.nl', 'p/batterijopslag-bedrijf.webp', 'Laadpleinen en energie', 'Laadpalen via Laadpuntsnel, opslag en zonnestroom.', '50% 50%'),
     ('storingen', 'p/groepenkast-abb-detail.webp', 'Storingsdienst 24/7', 'Dag en nacht bereikbaar bij stilstand.', '50% 40%')]
dg = ''
for n, (s, f, t, sb, pos) in enumerate(D, 1):
    w, hh = img(f); href = s if s.startswith('http') else f'{U}/{s}/'
    dg += (f'<a class="hc-dc" href="{href}"><img width="{w}" height="{hh}" src="{{{{T}}}}/img/{f}" alt="Zakelijk: {t}" loading="lazy" style="object-position:{pos}">'
           f'<span class="hc-dc-n">{n:02d}</span><span class="hc-dc-t"><b>{t}</b><small>{sb}</small></span><span class="hc-dc-a">{ARR}</span></a>')
h = sub(r'(<p class="hc-k">)Onze disciplines(</p><h2>)Alle elektrotechniek onder één dak(</h2>)', r'\1Zakelijke diensten\2Alle zakelijke elektrotechniek onder één dak\3', h)
h = sub(r'<div class="hc-dg">.*?</div>(?=</div></section>)', lambda m: f'<div class="hc-dg">{dg}</div>', h)
h = h.replace(f'<a class="hc-link" href="{U}/diensten/">Alle diensten', f'<a class="hc-link" href="{U}/bedrijfsinstallaties/">Bedrijfsinstallaties', 1)
# vastgoedblok na de disciplines
VG = ('<section class="hc-sec zk-vg"><div class="c zk-vg-g"><div><p class="hc-k">Vastgoed</p><h2>Technisch beheer voor vastgoed</h2>'
      '<p class="zk-lead">Voor vastgoedeigenaren, beheerders en VvE\'s zijn wij het vaste aanspreekpunt voor de elektrotechnische installatie van uw panden. Wij kennen de installatie, plannen onderhoud vooruit en zijn er bij storingen, ook buiten kantooruren.</p>'
      f'<a class="hc-btn hc-btn--y" href="{U}/beheer-onderhoud/">Meer over beheer en onderhoud {ARR}</a></div><ul class="zk-vl">'
      + ''.join(f'<li>{CK}<span><b>{t}</b>{p}</span></li>' for t, p in [
          ('Periodieke inspectie', 'NEN 3140-inspecties met rapport per pand.'), ('Onderhoud en herstel', 'Herstelpunten oplossen en onderhoud vooruit plannen.'),
          ('Storingen 24/7', 'Eén nummer voor al uw panden, dag en nacht.'), ('Meterruimtes en tussenmeters', 'Verdeling en verbruik per unit of woning.'),
          ('Laadpalen en laadpleinen', 'Installatie en onderhoud via ons zusterbedrijf <a href="https://laadpuntsnel.nl">Laadpuntsnel</a>.'),
          ('Alles op papier', 'Tekeningen, groepenschema\'s en meetrapporten per pand.')]) + '</ul></div></section>')
secs = re.split(r'(?=<section )', h)
for i, s in enumerate(secs):
    if 'zakelijke elektrotechniek onder één dak' in s: secs.insert(i + 1, VG + '\n'); break
h = ''.join(secs)
# over ons
h = sub(r'(<p class="hc-k">)Over Van Asch(</p><h2>).*?(</h2>)<p>.*?</p>', lambda m: m.group(1) + 'Van Asch Zakelijk' + m.group(2) + 'Eigen monteurs. Eigen bussen. Eén aanspreekpunt.' + m.group(3) +
        '<p>Vanuit Amersfoort werken wij voor bedrijven, vastgoedeigenaren, VvE\'s en aannemers in heel Midden-Nederland. Voor grotere projecten zijn wij landelijk actief.</p>', h)
for a, b in [('Nette oplevering met nieuw groepenschema', 'Tekeningen, schema\'s en meetrapporten bij oplevering'), ('Vaste prijs vooraf, geen verrassingen achteraf', 'Vaste prijs per project, met planning')]:
    h = h.replace(a, b, 1)
# voor wie
h = sub(r'<h2>Van woonhuis tot bedrijfspand</h2>', lambda m: '<h2>Van bedrijfshal tot vastgoedportefeuille</h2>', h)
WG = [('bedrijfsinstallaties', 'Bedrijven en kantoren', 'Installaties, uitbreiding en onderhoud voor panden en units.'),
      ('beheer-onderhoud', 'Vastgoed en VvE\'s', 'Technisch beheer, inspecties en planmatig onderhoud.'),
      ('nieuwbouw-renovatie', 'Aannemers en ontwikkelaars', 'Een vaste elektrotechnische partner voor uw projecten.'),
      ('keukenzaken', 'Keukenzaken', 'Elektra en leidingwerk rond uw keukenmontages.')]
h = sub(r'<div class="hc-wg">.*?</div>(?=</div></section>)', lambda m: '<div class="hc-wg">' + ''.join(
    f'<a class="hc-wc" href="{U}/{s}/"><b>{t}</b><p>{p}</p><span>Meer {ARR}</span></a>' for s, t, p in WG) + '</div>', h)
# projecten
PJ = [('p/verdeelkast-bedrijf.webp', 'Bedrijf', 'Verdeelkast bedrijfspand', True), ('p/tussenmeters-vve.webp', 'VvE', 'Tussenmeters per woning', False),
      ('p/batterijopslag-bedrijf.webp', 'Energie', 'Energieopslag bij een bedrijf', False), ('p/nieuwbouw-leidingen.webp', 'Nieuwbouw', 'Leidingwerk nieuwbouwproject', False),
      ('p/meterruimte-vve.webp', 'Vastgoed', 'Meterruimte appartementengebouw', False)]
pg = ''
for f, k, t, big in PJ:
    w, hh = img(f); pg += f'<figure class="hc-pf{" hc-pf--l" if big else ""}"><img width="{w}" height="{hh}" src="{{{{T}}}}/img/{f}" alt="{t}" loading="lazy"><figcaption><small>{k}</small>{t}</figcaption></figure>'
h = sub(r'<div class="hc-pg">.*?</div>(?=</div></section>)', lambda m: f'<div class="hc-pg">{pg}</div>', h)
h = h.replace('<h2>Uit ons eigen werk</h2>', '<h2>Uit ons zakelijke werk</h2>', 1)
# werkwijze
h = sub(r'<ol class="hc-st">.*?</ol>', lambda m: '<ol class="hc-st"><li><span>01</span><b>Kennismaking</b><p>Wij bekijken het pand, de tekening of het bestek.</p></li><li><span>02</span><b>Offerte</b><p>Een vaste prijs per project, met planning.</p></li><li><span>03</span><b>Uitvoering</b><p>Eigen monteurs, afgestemd op uw bedrijf of de aannemer.</p></li><li><span>04</span><b>Oplevering en beheer</b><p>Doorgemeten, gedocumenteerd en daarna onderhoud als u wilt.</p></li></ol>', h)
h = h.replace('<h2>Zo werken wij</h2>', '<h2>Zo werken wij zakelijk</h2>', 1)
# werkgebied-kaart eruit, zakelijke FAQ
h = sub(r'<section class="x-sec x-sec--stone wk-sec">.*?</section>\s*', lambda m: '', h)
FAQ = [('Werken jullie ook buiten Amersfoort?', 'Ja. Vanuit Amersfoort werken wij in heel Midden-Nederland. Voor bedrijven, vastgoed en grotere projecten zijn wij landelijk actief.'),
       ('Hoe vaak moet een NEN 3140-inspectie?', 'Dat hangt af van het soort pand en het risico. Veel verzekeraars en de Arbowet vragen om periodieke inspectie, vaak eens per vijf jaar en bij een hoger risico vaker. Wij adviseren wat voor uw pand geldt.'),
       ('Kunnen jullie werken terwijl ons bedrijf doordraait?', 'Ja. Wij plannen het werk in fasen en spreken vooraf af wanneer er spanningsloos gewerkt wordt, zo nodig vroeg in de ochtend, \'s avonds of in het weekend.'),
       ('Kunnen jullie ook laadpalen voor ons wagenpark plaatsen?', 'Ja, via ons zusterbedrijf Laadpuntsnel: van één laadpunt tot een compleet laadplein, inclusief beheer en onderhoud.'),
       ('Hoe snel zijn jullie er bij een storing?', 'Onze storingsdienst is 24/7 bereikbaar op 033 202 24 55. Wij komen zo snel mogelijk; hoe snel hangt af van de plek en het tijdstip.')]
h = sub(r'<section class="x-sec x-sec--stone"><div class="c x-split">\s*<div><h2>Veelgestelde vragen over uw elektricien in Amersfoort</h2>.*?</section>', lambda m:
        '<section class="x-sec x-sec--stone"><div class="c x-split">\n<div><h2>Veelgestelde vragen over Van Asch Zakelijk</h2><p class="x-lead">Staat uw vraag er niet tussen? Bel ons, wij denken graag mee.</p></div><div class="x-faq">'
        + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ) + '</div></div></section>', h)
# CTA
h = sub(r'(<section class="hc-cta">.*?<p class="hc-k">).*?(</p><h2>).*?(</h2><p>).*?(</p>)', lambda m: m.group(1) + 'Zakelijk project?' + m.group(2) + 'Vraag een zakelijke offerte aan.' + m.group(3) + 'Bedrijfspand, vastgoed of bouwproject: meestal binnen 1 werkdag reactie.' + m.group(4), h)
h = h.replace(f'<section class="hc-cta"><div class="c"><div><p class="hc-k">Zakelijk project?</p>', f'<section class="hc-cta"><div class="c"><div><p class="hc-k">Zakelijk project?</p>', 1)
h = re.sub(r'(<section class="hc-cta">.*?)<a class="hc-btn hc-btn--y" href="\{\{U\}\}/offerte/">Offerte aanvragen', lambda m: m.group(1) + f'<a class="hc-btn hc-btn--y" href="{U}/offerte/?dienst=zakelijk">Zakelijke aanvraag', h, count=1, flags=re.S)
open(os.path.join(C, 'zakelijk.html'), 'w', encoding='utf-8').write(h)
MP = os.path.join(C, 'manifest.json'); m = json.load(open(MP, encoding='utf-8'))
z = m.get('zakelijk', {}); z['bodycls'] = 'page-hc zk'
ld = json.loads(z['ld']) if z.get('ld') else {}
faq = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
svc = {k: v for k, v in ld.items() if k != '@graph'} if '@graph' not in ld else next(g for g in ld['@graph'] if g.get('@type') == 'Service')
svc.pop('@context', None)
z['ld'] = json.dumps({"@context": "https://schema.org", "@graph": [svc, faq]}, ensure_ascii=False)
z['focus'] = 'zakelijk'
z['title'] = 'Zakelijk: elektrotechniek voor bedrijven | Van Asch'
z['desc'] = "Zakelijk: elektrotechniek voor bedrijven, vastgoed en bouw in Midden-Nederland. Aanleg, NEN 3140-inspecties, vastgoedbeheer en storingsdienst 24/7."
m['zakelijk'] = z
json.dump(m, open(MP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('zakelijk-home ok', len(h))
