"""SEO quick wins (Search Console 90 dgn, 13 dec): titels laten aansluiten op zoekwoorden waarop we al op plek 8-30 staan.
Idempotent: zet titels en vult de homepage-intro aan."""
import json, os
C = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content')
T = {
 'kennisbank-tussenmeter': 'Tussenmeter plaatsen voor stroom: wanneer handig? | Van Asch',          # tussenmeter (plaatsen/elektriciteit/aansluiten) ~150 vertoningen, plek 20-28
 'meterkast-check': 'Meterkastcheck: is uw meterkast nog veilig? | Van Asch',                    # meterkastcheck 24,6 / wat is een meterkastcheck 29,5
 'kennisbank-elektrische-schok': 'Schok van stopcontact of apparaat: wat nu? | Van Asch',        # elektrische schok stopcontact 8,7 / schok van stopcontact 8
 'groepenkast-vervangen-amersfoort': 'Groepenkast vervangen Amersfoort | Meterkast | Van Asch',  # groepenkast vervangen amersfoort 10,3
 'kennisbank-rookmelders-verplicht': 'Rookmelders verplicht: regels en koppelen | Van Asch',     # rookmelders (koppelen) verplicht 22
 'kennisbank-afzuigkap-aansluiten': 'Afzuigkap aansluiten, ook op mechanische ventilatie | Van Asch',  # 17,3
}
mf = os.path.join(C, 'manifest.json')
m = json.load(open(mf, encoding='utf-8'))
for k, t in T.items():
    if k in m: m[k]['title'] = t
    else: print('ontbreekt', k)
json.dump(m, open(mf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# homepage: 'elektrotechniek amersfoort' staat op 8,3 -> zoekwoord letterlijk in de intro
ip = os.path.join(C, 'index.html'); h = open(ip, encoding='utf-8').read()
old = 'Uw <a href="{{U}}/">elektricien in Amersfoort</a> en elektrotechnisch installatiebedrijf voor heel Midden-Nederland.'
new = 'Van Asch is uw elektricien en installatiebedrijf voor elektrotechniek in Amersfoort en heel Midden-Nederland.'
if old in h:
    h = h.replace(old, new); open(ip, 'w', encoding='utf-8').write(h)
print('ok')
