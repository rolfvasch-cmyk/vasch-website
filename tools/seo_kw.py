"""Zoekwoorden uit 'SEO-zoekwoordenonderzoek Van Asch' (nov 2026) laatste gaten dichten, zonder nieuwe pagina's (Rolf 14 dec).
Draai als laatste. Idempotent."""
import json, os, re
C = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content')
MP = os.path.join(C, 'manifest.json'); m = json.load(open(MP, encoding='utf-8'))
def rd(s): return open(os.path.join(C, (s or 'index') + '.html'), encoding='utf-8').read()
def wr(s, h): open(os.path.join(C, (s or 'index') + '.html'), 'w', encoding='utf-8').write(h)
def sub1(h, old, new, s):
    if new in h: return h
    assert old in h, (s, old[:60]); return h.replace(old, new, 1)

# 1. titels en omschrijvingen
T = {
 '': ('Elektricien Amersfoort | Installatiebedrijf Midden-Nederland | Van Asch',
      'Elektricien en elektrotechnisch installatiebedrijf in Amersfoort en Midden-Nederland. Groepenkast, keuken, bedrijfspand of storing: vaste prijs vooraf, 24/7 bereikbaar.'),
 'groepenkast-vervangen': ('Meterkast of groepenkast vervangen | Vaste prijs | Van Asch',
      'Meterkast of groepenkast vervangen? Nieuwe kast volgens NEN 1010, meestal in één dag klaar en met groepenschema. Vaste prijs vooraf. Bel 085 303 92 93.'),
 'groepenkast-vervangen-amersfoort': ('Meterkast vervangen Amersfoort | Groepenkast | Van Asch', None),
 'storingen': ('Elektrische storing oplossen | 24/7 elektricien | Van Asch',
      'Elektrische storing oplossen? Stroom uitgevallen, aardlek die blijft afslaan of brandlucht: onze elektricien is 24/7 bereikbaar in Amersfoort en omgeving.'),
}
for s, (t, d) in T.items():
    m[s]['title'] = t
    if d: m[s]['desc'] = d
m['']['focus'] = 'elektricien Amersfoort'

# 2. homepage: zoekwoord installatiebedrijf Midden-Nederland in de hero en het statement + FAQ 'wat kost een elektricien'
h = rd('')
h = sub1(h, 'Van Asch Elektrotechniek is een gecertificeerd installatiebedrijf uit Amersfoort.',
         'Van Asch Elektrotechniek is een gecertificeerd elektrotechnisch installatiebedrijf uit Amersfoort, voor heel Midden-Nederland.', '')
FQ_HOME = ('Wat kost een elektricien?',
           'Dat hangt af van de klus: hoeveel werk het is, welk materiaal nodig is en of er gezocht moet worden naar een oorzaak. Daarom werken wij met een vaste prijs vooraf, na een opname of op basis van foto\'s. Zo weet u vóór de start precies waar u aan toe bent, zonder verrassingen achteraf.')
def add_faq(h, s, q, a):
    if q not in h:
        i = h.index('<div class="x-faq">') + len('<div class="x-faq">')
        h = h[:i] + f'<details><summary>{q}</summary><p>{a}</p></details>' + h[i:]
    ld = json.loads(m[s]['ld'])
    for g in ld.get('@graph', []):
        if g.get('@type') == 'FAQPage':
            if not any(x.get('name') == q for x in g['mainEntity']):
                g['mainEntity'].insert(0, {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}})
    m[s]['ld'] = json.dumps(ld, ensure_ascii=False)
    return h
# (homepage had al 'Wat kost een elektricien in Amersfoort?', geen dubbele vraag)
# plaatsen met kansen (Eemnes 12, Soest 21, Barneveld 22, Baarn 30) en A-plaatsen uit het onderzoek een link vanaf de homepage geven
EXTRA = ''.join(f'<a href="{{{{U}}}}/elektricien-{s}/">{n}</a>' for s, n in [('eemnes', 'Eemnes'), ('barneveld', 'Barneveld'), ('utrecht', 'Utrecht'), ('hilversum', 'Hilversum'), ('veenendaal', 'Veenendaal')])
if 'elektricien-eemnes/' not in h:
    h = sub1(h, '<a href="{{U}}/werkgebied/">Heel het werkgebied</a>', EXTRA + '<a href="{{U}}/werkgebied/">Heel het werkgebied</a>', '')
wr('', h)

# 3. elektra aanleggen: FAQ 'wat kost elektra aanleggen'
s = 'elektrotechnische-installaties'; h = rd(s)
h = add_faq(h, s, 'Wat kost elektra aanleggen?',
            'Dat hangt af van de grootte van de woning, hoeveel punten er bij komen, of de bedrading vervangen moet worden en of er gefreesd of gesleufd wordt. Wij komen kijken of beoordelen het op tekening en foto\'s, en geven daarna een vaste prijs vooraf.')
wr(s, h)

# 4. storing oplossen in H1
s = 'storingen'; h = rd(s)
h = sub1(h, '<h1>24-uurs storingsdienst: hulp bij storingen en calamiteiten</h1>', '<h1>Elektrische storing oplossen: 24/7 storingsdienst</h1>', s)
wr(s, h)

# 5. VvE en renovatie als kop op de bestaande pagina's
s = 'beheer-onderhoud'; h = rd(s)
h = h.replace(">Elektrotechniek voor VvE's<", ">Elektricien en elektrotechniek voor VvE's<"); wr(s, h)
s = 'nieuwbouw-renovatie'; h = rd(s)
h = h.replace('>Elektra bij renovatie en transformatie<', '>Elektrotechnische renovatie en transformatie<'); wr(s, h)

# 6. Ede in het werkgebied (B-plaats, geen eigen pagina)
s = 'werkgebied'; h = rd(s)
h = sub1(h, 'de Gelderse Vallei en de rest van Midden-Nederland.', 'de Gelderse Vallei (zoals Veenendaal, Barneveld en Ede) en de rest van Midden-Nederland.', s); wr(s, h)

json.dump(m, open(MP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
