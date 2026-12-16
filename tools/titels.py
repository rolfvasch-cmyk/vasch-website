"""Titels voor Google (16 dec): één scheidingsteken, natuurlijke zin, merk 'Van Asch Elektrotechniek' waar het past
(<= 60 tekens), anders 'Van Asch'. Google herschreef titels met meerdere | (homepage werd 'Elektricien Amersfoort').
Kennisbank: alleen merk-achtervoegsel bijwerken. Idempotent."""
import json, os, re
P = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content', 'manifest.json')
m = json.load(open(P, encoding='utf-8'))
B, b = ' | Van Asch Elektrotechniek', ' | Van Asch'
T = {
 '': 'Elektricien Amersfoort',
 '3-fase-aansluiting': 'Krachtstroom aansluiten en 3-fase aansluiting',
 'groepenkast-vervangen': 'Groepenkast vervangen, ook meterkast',
 'inductiekookplaat-aansluiten': 'Inductiekookplaat aansluiten met kookgroep',
 'storingen': 'Storing meterkast? 24/7 elektricien',
 'werkgebied': 'Werkgebied: elektricien in Midden-Nederland',
 'groepenkast-vervangen-amersfoort': 'Meterkast vervangen Amersfoort',
 'elektra-aanleggen-amersfoort': 'Elektra aanleggen Amersfoort',
 'krachtstroom-amersfoort': 'Krachtstroom aanleggen Amersfoort',
 'spoed-elektricien-amersfoort': 'Spoed elektricien Amersfoort, 24/7',
 'keuken-voorbereiden-amersfoort': 'Keuken voorbereiden Amersfoort',
 'thuisbatterij-amersfoort': 'Thuisbatterij Amersfoort: installateur',
 'keuken-elektra-aanleggen': 'Elektra keuken aanleggen: groepen en perilex',
 'aardlekschakelaar-vervangen': 'Aardlekschakelaar vervangen',
 'ampere-berekenen': 'Watt naar ampère berekenen',
 'zakelijk': 'Zakelijk: elektrotechniek voor bedrijven',
 'contact': 'Contact',
 'over-ons': 'Over ons: Van Asch Elektrotechniek uit Amersfoort',
 'sitemap': "Sitemap: alle pagina's",
 'offerte': 'Offerte aanvragen bij uw elektricien',
 'diensten': 'Diensten voor woning en bedrijf',
 'projecten': 'Projecten: groepenkasten, keukens en elektra',
}
def brand(body):
    body = body.strip()
    if 'Van Asch' in body: return body
    return body + (B if len(body + B) <= 60 else b if len(body + b) <= 60 else '')
for k, p in m.items():
    if k == 'home-concept': continue
    t = p['title']
    if k in T: body = T[k]
    elif re.match(r'elektricien-[a-z-]+$', k) and k not in ('elektricien-bedrijven-amersfoort',):
        body = re.split(r' \| ', t)[0]
    else:
        parts = t.split(' | ')
        if len(parts) > 2: print('LET OP meerdere |:', k, t)
        body = parts[0] if parts[-1].startswith('Van Asch') else t
        if len(parts) == 2 and not parts[-1].startswith('Van Asch'): print('LET OP achtervoegsel:', k, t)
    p['title'] = brand(body)
json.dump(m, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('titels ok')
