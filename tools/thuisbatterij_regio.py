"""Thuisbatterij vindbaar in de regio zonder extra pagina's (Rolf 14 dec: 'wat het beste is, niet veel pagina's').
- /thuisbatterij-amersfoort/ wordt de regiopagina: blok per plaats (ankers), titel 'en omgeving', areaServed.
  De oude plaats-URL's (thuisbatterij-utrecht, -soest, ...) sturen al met 301 hierheen.
- Plaatspagina's: thuisbatterij-blok linkt naar het eigen plaatsanker met 'thuisbatterij installateur <plaats>'.
- Hub /thuisbatterij/: formaten-kop noemt ook de kosten.
Draai voor seo_kaart.py (of daarna opnieuw seo_kaart.py). Idempotent."""
import json, os, re
C = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content')
MP = os.path.join(C, 'manifest.json'); m = json.load(open(MP, encoding='utf-8'))
def rd(s): return open(os.path.join(C, s + '.html'), encoding='utf-8').read()
def wr(s, h): open(os.path.join(C, s + '.html'), 'w', encoding='utf-8').write(h)
# netbeheerders zoals op de plaatspagina's (STATUS 6 dec: provincie Utrecht Stedin; Nijkerk, Hilversum Liander; Veenendaal grotendeels Stedin)
P = [('utrecht', 'Utrecht', 'Stedin', 'In Utrecht staan veel appartementen en rijwoningen met een kleine meterkast. Wij kijken eerst of er ruimte is voor een eigen groep en waar de batterij veilig kan staan, bijvoorbeeld in de berging.'),
     ('soest', 'Soest', 'Stedin', 'In Soest en Soesterberg hebben veel woningen zonnepanelen op een groot dak. Een batterij van 10 kWh of meer vangt dat overschot op voor de avond.'),
     ('leusden', 'Leusden', 'Stedin', 'Leusden ligt om de hoek van ons bedrijf in Amersfoort. Advies, plaatsing en aanmelding regelen wij vaak binnen een paar weken.'),
     ('zeist', 'Zeist', 'Stedin', 'In Zeist, Den Dolder en Austerlitz plaatsen wij de batterij in garage, berging of meterkastruimte, met een eigen groep en de juiste beveiliging.'),
     ('nijkerk', 'Nijkerk', 'Liander', 'In Nijkerk en Hoevelaken is Liander de netbeheerder. Wij melden de batterij voor u aan en letten op het vermogen van uw aansluiting.'),
     ('baarn', 'Baarn', 'Stedin', 'In Baarn staan veel oudere woningen. Is de groepenkast verouderd, dan vervangen wij die in dezelfde dag, zodat alles in één keer klopt.'),
     ('veenendaal', 'Veenendaal', 'Stedin (in het oosten Liander)', 'In Veenendaal zien wij veel nieuwbouw met 3-fase aansluiting: daarop past ook een grotere batterij met meer vermogen.'),
     ('hilversum', 'Hilversum', 'Liander', 'In Hilversum plaatsen wij thuisbatterijen in villa\'s en rijwoningen, ook in combinatie met een warmtepomp of laadpaal.')]
s = 'thuisbatterij-amersfoort'; h = rd(s)
if 'id="regio"' not in h:
    blok = ('<h2 id="regio">Thuisbatterij installateur in de regio</h2><p>Vanuit Amersfoort installeren wij thuisbatterijen in heel Midden-Nederland. '
            'Werkwijze en prijs zijn overal gelijk: eerlijk advies over het formaat, een eigen groep in de meterkast, aanmelding bij de netbeheerder, en u betaalt pas na installatie.</p>')
    for slug, naam, nb, tekst in P:
        blok += f'<h3 id="{slug}">Thuisbatterij {naam}</h3><p>{tekst} Netbeheerder: {nb}.</p>'
    h = h.replace('<h2 id="veel-gestelde-zoekvragen">', blok + '<h2 id="veel-gestelde-zoekvragen">', 1)
    toc = '<li><a href="#regio">Thuisbatterij in de regio</a></li>'
    if '</ol><a class="btn btn-cta" href="{{U}}/offerte/?dienst=duurzaam">' in h and toc not in h:
        h = h.replace('</ol><a class="btn btn-cta" href="{{U}}/offerte/?dienst=duurzaam">', toc + '</ol><a class="btn btn-cta" href="{{U}}/offerte/?dienst=duurzaam">', 1)
    wr(s, h)
m[s]['title'] = 'Thuisbatterij Amersfoort en omgeving | Installateur'
m[s]['desc'] = 'Thuisbatterij Amersfoort en omgeving: installateur voor Leusden, Soest, Utrecht, Zeist en Nijkerk. Eerlijk advies, vaste prijs, u betaalt na installatie.'
assert len(m[s]['title']) <= 60 and 70 <= len(m[s]['desc']) <= 155, (len(m[s]['title']), len(m[s]['desc']))
ld = json.loads(m[s]['ld']) if m[s].get('ld') else {}
for g in ld.get('@graph', [ld]):
    if g.get('@type') == 'Service':
        g['areaServed'] = ['Amersfoort'] + [p[1] for p in P]
m[s]['ld'] = json.dumps(ld, ensure_ascii=False)
# plaatspagina's: thuisbatterij-blok naar het eigen anker
for slug, naam, nb, tekst in P:
    ps = 'elektricien-' + slug
    if ps not in m: continue
    h = rd(ps)
    old = f'<a class="btn btn-line" href="{{{{U}}}}/thuisbatterij/">Alles over thuisbatterijen</a>'
    new = f'<a class="btn btn-line" href="{{{{U}}}}/thuisbatterij-amersfoort/#{slug}">Thuisbatterij installateur {naam}</a>'
    if old in h: h = h.replace(old, new, 1); wr(ps, h)
# hub: formaten-kop noemt de kosten
s = 'thuisbatterij'; h = rd(s)
h = h.replace('<p class="eyebrow">Formaten</p><h2>Welke thuisbatterij past bij u?</h2>', '<p class="eyebrow">Formaten en kosten</p><h2>Welke thuisbatterij past bij u, en wat kost hij?</h2>', 1)
wr(s, h)
json.dump(m, open(MP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
