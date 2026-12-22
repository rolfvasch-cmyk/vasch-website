"""22 dec 20:00 (Rolf: 'plan voor vindbaarheid toepassen'). Spoor 2 'snel te winnen' uit het plan:
pagina's die Google al toont op plek 4-35 (Search Console 23 nov - 20 dec) beter laten aansluiten op waar mensen
echt op zoeken: titel en omschrijving (meer klikken), een extra stuk dat de zoekvraag direct beantwoordt,
extra vragen in de FAQ (ook in het schema). Geen prijzen, geen beloftes.
Backups: tools/backup/<slug>_voor_sp1.html en manifest_voor_sp1.json. Idempotent (markeert met data-sp1)."""
import os, json, re, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); C = os.path.join(R, 'vasch-site', 'content'); BK = os.path.join(R, 'tools', 'backup')
M = os.path.join(C, 'manifest.json')
if not os.path.exists(os.path.join(BK, 'manifest_voor_sp1.json')): shutil.copy(M, os.path.join(BK, 'manifest_voor_sp1.json'))
m = json.load(open(M, encoding='utf-8'))

META = {
 'kennisbank-hoofdschakelaar-meterkast': ('Hoofdschakelaar meterkast: plaatsen en gebruiken | Van Asch',
   'Hoofdschakelaar meterkast laten plaatsen of zoekt u hem? Waar hij zit, wanneer u hem gebruikt en wanneer er een nieuwe in moet. Vaste prijs vooraf.'),
 'kennisbank-tussenmeter': ('Tussenmeter plaatsen voor stroom: wat is het? | Van Asch',
   'Tussenmeter plaatsen voor elektriciteit: wat is een tussenmeter, wanneer is hij handig en hoe wordt hij aangesloten? Geijkt (MID) om af te rekenen.'),
 'kennisbank-afzuigkap-aansluiten': ('Afzuigkap aansluiten: buiten, recirculatie of MV? | Van Asch', None),
 'kennisbank-elektrische-schok': ('Elektrische schok van stopcontact? Dit doet u nu | Van Asch', None),
 'kennisbank-koelkast-vriezer-groep': ('Koelkast eigen groep of met vriezer op 1 groep? | Van Asch', None),
 'kennisbank-buitenstopcontact': ('Buitenstopcontact plaatsen: veilig in de regen? | Van Asch',
   'Buitenstopcontact laten plaatsen? Welke uitvoering u nodig heeft (minimaal IP44), of het veilig is in de regen en waarom een aardlek erbij hoort.'),
 'kennisbank-rookmelders-verplicht': ('Rookmelders verplicht: koppelen en NEN 2555 | Van Asch',
   'Rookmelders verplicht: waar ze moeten hangen, of koppelen verplicht is, wat NEN 2555 zegt en welke soort u kiest.'),
 'ampere-berekenen': ('Ampère berekenen: watt naar ampère, ook 3-fase | Van Asch', None),
 'kennisbank-draaistoppen-vervangen': ('Draaistoppen of smeltzekering vervangen | Van Asch', None),
 # ronde 2 (22 dec 20:50)
 'kennisbank-kortsluiting-herkennen': ('Kortsluiting: wat is het en wat doet u dan? | Van Asch',
   'Kortsluiting: een knal, een flits en de groep valt uit? Wat kortsluiting is, hoe u het herkent, bijvoorbeeld bij de wasmachine, en wat u veilig zelf doet.'),
 'kennisbank-meterkast-eisen': ('Eisen meterkast: indeling, ruimte en regels | Van Asch',
   'Eisen meterkast: hoe de meterkast is ingedeeld, hoeveel ruimte er moet zijn, wat er niet in mag en welke regels gelden bij een verbouwing.'),
 'elektricien-barneveld': ('Elektricien Barneveld en Voorthuizen | Van Asch', None),
}

H2REN = {
 'kennisbank-hoofdschakelaar-meterkast': [('Hoofdschakelaar meterkast: waar zit hij en wanneer gebruikt u hem?</h1>', 'Hoofdschakelaar meterkast: vinden, gebruiken en laten plaatsen</h1>')],
 'kennisbank-tussenmeter': [('Een tussenmeter plaatsen: wanneer is dat handig?</h1>', 'Tussenmeter plaatsen: wat is het en wanneer is het handig?</h1>'), ('>Wanneer handig?</h2>', '>Wanneer is een tussenmeter handig?</h2>'), ('>Hoe gaat het?</h2>', '>Tussenmeter aansluiten: zo gaat het</h2>'),
                            ('>Wanneer handig?</a>', '>Wanneer is een tussenmeter handig?</a>'), ('>Hoe gaat het?</a>', '>Tussenmeter aansluiten</a>')],
 'kennisbank-afzuigkap-aansluiten': [('>Mechanische ventilatie</h2>', '>Afzuigkap aansluiten op mechanische ventilatie?</h2>'), ('>Mechanische ventilatie</a>', '>Op mechanische ventilatie?</a>')],
}

# nieuw stuk: (slug, id, kop, html, voor welke kop het komt)
SECT = [
 ('kennisbank-hoofdschakelaar-meterkast', 'hoofdschakelaar-plaatsen', 'Hoofdschakelaar laten plaatsen',
  '<p>Heeft uw groepenkast geen hoofdschakelaar, of is hij oud of beschadigd? Dan kunnen wij er een plaatsen. Hij komt direct na de meter, vóór alle groepen. Bij 3-fase schakelt hij alle fasen en de nul tegelijk.</p>'
  '<ul><li>In een oudere kast is een hoofdschakelaar bijplaatsen soms mogelijk. Vaak is de kast zelf ook aan vervanging toe; wij kijken wat het verstandigst is.</li>'
  '<li>Bij een nieuwe groepenkast hoort er altijd een bij.</li>'
  '<li>Het werk zit vlak achter de meter, waar uw eigen schakelaars de stroom niet uitzetten. Laat dit daarom altijd door een erkend installateur doen.</li></ul>'
  '<p>Stuur een foto van uw meterkast, dan zeggen wij wat er nodig is en krijgt u een vaste prijs vooraf. <a href="{{U}}/offerte/?dienst=groepenkast&amp;bron=kb-hoofdschakelaar">Prijs aanvragen</a></p>',
  '<h2>Vragen over de hoofdschakelaar'),
 ('kennisbank-tussenmeter', 'wat-is-een-tussenmeter', 'Wat is een tussenmeter?',
  '<p>Een tussenmeter is een extra kWh-meter achter de slimme meter van de netbeheerder. Hij meet alleen het verbruik van de groepen die erachter zitten, bijvoorbeeld een laadpaal, een warmtepomp of een verhuurde ruimte.</p>'
  '<p>De meter van de netbeheerder blijft het totaal meten waarop u wordt afgerekend. De tussenmeter is van u en laat zien welk deel daarvan bij één onderdeel hoort.</p>',
  '<h2 id="wanneer'),
 ('kennisbank-buitenstopcontact', 'buiten-in-de-regen', 'Stopcontact buiten in de regen: is dat veilig?',
  '<p>Ja, als het stopcontact daarvoor gemaakt is en goed is aangesloten. Een buitenstopcontact met klapdeksel van minimaal IP44 kan tegen regen, zolang het deksel dicht is. Een binnenstopcontact buiten is niet veilig, ook niet onder een afdakje.</p>'
  '<ul><li>Sluit het deksel als u het stopcontact niet gebruikt.</li>'
  '<li>Laat een stekker of verlengsnoer niet in een plas liggen. Leg verbindingen hoog en droog.</li>'
  '<li>Gebruik buiten alleen snoeren en kabelhaspels die voor buiten bedoeld zijn.</li>'
  '<li>Slaat de aardlek af bij regen, dan komt er vocht bij de stroom. Gebruik het stopcontact dan niet tot het is nagekeken.</li></ul>',
  '<h2>Buitenstopcontact: veelgestelde vragen'),
 ('kennisbank-rookmelders-verplicht', 'koppelen', 'Rookmelders koppelen: verplicht?',
  '<p>In een bestaande woning is koppelen niet verplicht. Losse melders op een batterij zijn genoeg, zolang er op elke verdieping met een verblijfsruimte een hangt op de route naar buiten.</p>'
  '<p>In nieuwbouw gelden strengere regels: daar worden rookmelders op het lichtnet aangesloten en met elkaar gekoppeld, zodat ze allemaal afgaan als er één alarm geeft. NEN 2555 is de norm die beschrijft waar rookmelders moeten hangen en hoe ze worden aangesloten.</p>'
  '<p>Ook in een bestaand huis is koppelen verstandig als u een grotere woning heeft of boven slaapt: dan hoort u een melder beneden ook boven.</p>',
  '<h2>Rookmelders verplicht: veelgestelde vragen'),
]

FAQ = {
 'kennisbank-hoofdschakelaar-meterkast': [
  ('Mag ik zelf een hoofdschakelaar plaatsen?', 'Nee. U werkt dan vlak achter de meter, waar de stroom niet uit kan met uw eigen schakelaars. Laat dit door een erkend installateur doen.'),
  ('Wat kost een hoofdschakelaar plaatsen?', 'Dat hangt af van uw groepenkast. Stuur een foto van uw meterkast, dan krijgt u een vaste prijs vooraf.')],
 'kennisbank-tussenmeter': [
  ('Waar komt een tussenmeter?', 'In of naast de groepenkast, achter de meter van de netbeheerder.'),
  ('Kan ik een tussenmeter op afstand uitlezen?', 'Ja, er zijn tussenmeters die u via een app of een systeem voor doorberekenen uitleest.')],
 'kennisbank-buitenstopcontact': [
  ('Is een stopcontact buiten in de regen veilig?', 'Ja, als het een buitenstopcontact met klapdeksel is (minimaal IP44), het deksel dicht is en er een aardlekbeveiliging voor zit.')],
 'kennisbank-rookmelders-verplicht': [
  ('Is rookmelders koppelen verplicht?', 'In een bestaande woning niet. In nieuwbouw worden rookmelders op het lichtnet aangesloten en gekoppeld.'),
  ('Wat is NEN 2555?', 'De norm die beschrijft waar rookmelders in een woning moeten hangen en hoe ze worden aangesloten.')],
}

def slugtxt(s): return re.sub(r'\s+', ' ', s).strip().lower()

out = []
for slug in set(list(META) + list(H2REN) + [s[0] for s in SECT] + list(FAQ)):
    p = os.path.join(C, slug + '.html'); h = open(p, encoding='utf-8').read()
    b = os.path.join(BK, slug + '_voor_sp1.html')
    if not os.path.exists(b): shutil.copy(p, b)
    h = open(b, encoding='utf-8').read()  # altijd vanaf de backup, dus idempotent
    for a, z in H2REN.get(slug, []): h = h.replace(a, z)
    for s, sid, kop, html, voor in [x for x in SECT if x[0] == slug]:
        i = h.find(voor); assert i > 0, (slug, voor)
        h = h[:i] + f'<h2 id="{sid}" data-sp1>{kop}</h2>{html}\n' + h[i:]
        # inhoudsopgave
        toc = h.find('</ol><a class="btn btn-cta"')
        if toc > 0: h = h[:toc] + f'<li><a href="#{sid}">{kop}</a></li>' + h[toc:]
    for q, a in FAQ.get(slug, []):
        k = h.find('<div class="x-faq">')
        if k > 0:
            e = h.find('</div>', k)
            h = h[:e] + f'<details><summary>{q}</summary><p>{a}</p></details>' + h[e:]
    open(p, 'w', encoding='utf-8').write(h)
    out.append(slug)

# manifest vanaf backup-waarden opnieuw opbouwen
base = json.load(open(os.path.join(BK, 'manifest_voor_sp1.json'), encoding='utf-8'))
for slug, (t, d) in META.items():
    m[slug]['title'] = t
    m[slug]['desc'] = d or base[slug]['desc']
for slug, qs in FAQ.items():
    ld = json.loads(base[slug]['ld'])
    for node in ld.get('@graph', [ld]):
        if node.get('@type') == 'FAQPage':
            have = {slugtxt(x['name']) for x in node['mainEntity']}
            for q, a in qs:
                if slugtxt(q) not in have:
                    node['mainEntity'].append({'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}})
    m[slug]['ld'] = json.dumps(ld, ensure_ascii=False)
json.dump(m, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(sorted(out))
