"""Keuken-SEO v3 (21 dec): keukenpagina's op concurrentieniveau brengen.
Eis: dienstpagina's >= 1000 eigen woorden, kennisbank >= 600 (exclusief keukencluster).
Algemene vakkennis, geen prijzen. Idempotent via <!--kv3:slug--> markers."""
import json, re, os
H = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
C = os.path.join(H, 'content')
mf = os.path.join(C, 'manifest.json'); m = json.load(open(mf, encoding='utf-8'))
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def before_tail(t, block):
    for key in ('x-faq', '<details', 'x-head', 'class="x-cta"'):
        i = t.rfind(key) if key == 'x-head' else t.find(key)
        if i > 0:
            s = t.rfind('<section', 0, i)
            if s > 0: return t[:s] + block + '\n\n' + t[s:]
    return t + '\n' + block

# slug: [(h2, lead, [alinea's], [lijst])]
ADD = {
'keukenzaken': [
 ('Veelvoorkomende knelpunten bij de keukenmontage', 'Wat bij de montage misgaat, ligt bijna altijd aan de voorbereiding.',
  ['Een perilex-aansluiting op de verkeerde hoogte, geen eigen groep voor de oven, een afvoer die niet past bij de plek van de spoelbak, of een meterkast zonder ruimte voor extra groepen: het komt vaak pas aan het licht als uw monteur er staat. Dat kost uw monteur tijd en uw klant geld.',
   'Wij voorkomen dat door het leidingschema vooraf door te nemen. Wat niet klopt of ontbreekt, melden wij voordat wij beginnen. Zo zitten alle aansluitpunten op de plek en hoogte die op de tekening staan.',
   'Naast de elektra kunnen wij ook het voorwerk eromheen doen: de oude keuken slopen en afvoeren, water en afvoer verleggen, en stucwerk en schilderwerk. Uw klant heeft dan één partij voor alles wat vóór de montage moet gebeuren. U kiest zelf welke onderdelen u bij ons neerlegt.',
   'Heeft uw klant een oudere woning? Dan kijken wij ook naar de rest van de installatie: de aarding, de staat van de bedrading en of de groepenkast nog veilig is. Wat wij tegenkomen, bespreken wij eerst met u, zodat u het samen met uw klant kunt afstemmen voordat er iets extra gebeurt. Zo weet iedereen vooraf waar hij aan toe is.'],
  ['Perilex of vaste aansluiting op de juiste hoogte', 'Eigen groepen voor oven, vaatwasser en combi-magnetron', 'Water en afvoer volgens het leidingschema', 'Meterkast vooraf gecontroleerd en waar nodig uitgebreid'])],
'kookeiland-aansluiten': [
 ('Afzuiging, water en stopcontacten in het kookeiland', 'Een kookeiland is meer dan een kookplaat in het midden van de keuken.',
  ['Een spoelbak, kokendwaterkraan of vaatwasser in het eiland vraagt om water en een afvoer onder de vloer. Een afvoer heeft afschot nodig. Bij een betonvloer bepaalt dat vaak welke route mogelijk is, dus dat bekijken wij vooraf.',
   'Bij een kookplaat met geïntegreerde afzuiging gaat de lucht via een kanaal naar buiten, of wordt hij gefilterd en teruggeblazen (recirculatie). Afvoer naar buiten vanuit een eiland vraagt om een kanaal onder de vloer of door het plafond naar de gevel. Een plafondunit boven het eiland krijgt een eigen voeding vanuit het plafond.',
   'Stopcontacten in een eiland kunnen in de zijkant, als pop-up in het werkblad of verwerkt in de plint. Wij leggen er een eigen leiding voor aan, los van de kookgroep, en laten waar het kan een extra lege buis meeliggen voor later.',
   'Bespreek het kookeiland daarom vroeg met ons, liefst als de keukentekening nog niet definitief is. Dan denken wij mee over de plek van kookplaat, spoelbak en stopcontacten, zodat de leidingen de kortste en veiligste route krijgen en er geen verrassingen zijn als de vloer erin ligt.'],
  ['Water en afvoer met voldoende afschot', 'Kanaal voor afzuiging naar buiten of recirculatie', 'Stopcontacten in zijkant, werkblad of plint', 'Extra lege buis voor later'])],
'keuken-voorbereiden-amersfoort': [
 ('Keuken voorbereiden in oudere en nieuwere Amersfoortse woningen', 'Elke wijk in Amersfoort heeft zijn eigen aandachtspunten.',
  ['In vooroorlogse woningen rond de binnenstad, in het Bergkwartier en het Soesterkwartier treffen wij bij een nieuwe keuken nog regelmatig oude bedrading, stopcontacten zonder randaarde en een kleine groepenkast. Dan is een nieuwe keuken een goed moment om dat meteen goed te regelen.',
   'In nieuwere wijken zoals Kattenbroek, Nieuwland en Vathorst is de installatie jonger, maar ook daar is de groepenkast vaak niet berekend op inductie, een combi-oven en een kokendwaterkraan tegelijk. Wij rekenen vooraf uit hoeveel groepen u nodig heeft.',
   'Gaat u van gas naar inductie? Dan is een kookgroep nodig en soms een 3-fase-aansluiting. In Amersfoort vraagt u die verzwaring aan bij Stedin. Reken op een levertijd van weken tot maanden, dus vraag het aan zodra uw keukenplannen vastliggen.',
   'Wij werken in heel Amersfoort: van de binnenstad en Hoogland tot Schothorst, Zielhorst, Liendert en Vathorst. Omdat wij zelf in Amersfoort zitten, zijn wij snel ter plaatse voor een opname en stemmen wij het voorwerk af op de leverdatum van uw keuken. Ook in Leusden, Soest en Hooglanderveen.'],
  [])],
'kookgroep-aanleggen': [
 ('Wat is een kookgroep precies?', 'Een kookgroep is een aparte groep in de meterkast, alleen voor de kookplaat.',
  ['Bij een 2-fase kookgroep gebruikt de kookplaat twee fasen, beveiligd met een eigen aardlekautomaat. Vanuit de meterkast loopt een kabel met voldoende doorsnede naar de keuken. Daar eindigt hij in een perilex-wandcontactdoos of in een vaste aansluitdoos.',
   'De perilexdoos zit meestal in de kast onder de kookplaat, zodat de stekker van de kookplaat er direct in kan. Bij een kookeiland loopt de kabel door de vloer naar het eiland. Na het aanleggen meten wij de groep door en passen wij het groepenschema aan, zodat u in de meterkast ziet welke groep bij de kookplaat hoort.'],
  ['Eigen groep met aardlekautomaat', 'Kabel met de juiste doorsnede', 'Perilex of vaste aansluiting', 'Doorgemeten en in het groepenschema'])],
'leidingwerk-keuken-verleggen': [
 ('Tip: neem alles in één ronde mee', 'Liggen de leidingen toch open, denk dan ook aan later.',
  ['Laat bij het verleggen meteen een kraan voor de vaatwasser en een aansluiting voor een kokendwaterkraan of close-in boiler meenemen. Zo hoeft er na de montage niets meer open.'], [])],
'kennisbank-keuken-slopen': [
 ('Asbest en oude leidingen', 'Kijk vóór het slopen wat er achter de oude keuken zit.',
  ['In woningen van vóór 1994 kan asbest zitten, bijvoorbeeld in oude afdichtingen, platen achter het fornuis of in de vloerbedekking. Twijfelt u, laat het dan eerst onderzoeken voordat u gaat slopen.',
   'Oude elektra- en waterleidingen die niet meer gebruikt worden, halen wij weg of sluiten wij veilig af. Zo blijven er geen losse draden of open leidingen in de muur achter als de nieuwe keuken erin gaat.'], [])],
'kennisbank-keuken-stopcontact-eiland': [
 ('Tip: een lege buis voor later', 'Een kleine extra die later veel breekwerk scheelt.',
  ['Laat een extra lege buis naar het eiland meeleggen. Dan kunt u later nog een kabel bijtrekken, bijvoorbeeld voor een extra stopcontact of verlichting, zonder dat de vloer open hoeft.'], [])],
'kennisbank-afzuigkap-aansluiten': [
 ('Tip: kort kanaal, weinig bochten', 'De route van het kanaal bepaalt hoe goed de kap werkt.',
  ['Kies bij een afzuigkap naar buiten een zo kort mogelijk kanaal met zo min mogelijk bochten. Elke bocht kost afzuigkracht en geeft meer geluid. Gebruik een glad, rond kanaal in plaats van een flexibele slang.'], [])],
'kennisbank-keuken-water-afvoer-verleggen': [
 ('Tip: neem extra aansluitingen meteen mee', 'Liggen de leidingen open, denk dan aan wat er later bij kan komen.',
  ['Laat bij het verleggen meteen een kraan voor de vaatwasser en eventueel een aansluiting voor een kokendwaterkraan of close-in boiler meenemen. Die heeft naast water ook een stopcontact in de kast nodig. Zo hoeft er na de montage niets meer open.'], [])],
'kennisbank-keuken-zelf-plaatsen-elektra': [
 ('Tip: maak foto\'s vóór de kasten erin gaan', 'Een paar foto\'s besparen u later veel zoekwerk.',
  ['Maak foto\'s van de leidingen, dozen en buizen voordat de kasten en het werkblad erin gaan, met een rolmaat erbij in beeld. Dan weet u later precies waar de kabels lopen en boort u er bij het ophangen van de bovenkasten niet in.'], [])],
'kennisbank-vaatwasser-aansluiten': [
 ('Tip: een bereikbare kraan', 'Zo sluit u het water snel af als het nodig is.',
  ['Zet de kraan van de vaatwasser op een plek waar u erbij kunt zonder de machine eruit te halen, bijvoorbeeld in de kast ernaast. Zo sluit u bij een lekkage of een lange vakantie snel het water af.'], [])],
'kennisbank-verlichting-keuken': [
 ('Tip: houd de driver bereikbaar', 'De voeding van ledverlichting gaat eerder stuk dan de led zelf.',
  ['Plaats de driver of transformator van ledstrips op een plek die bereikbaar blijft, bijvoorbeeld boven de bovenkasten of achter een plint die los kan. Een driver gaat eerder stuk dan de ledstrip zelf, en dan wilt u hem kunnen vervangen zonder de keuken te demonteren.'], [])],
}
FAQ = {
'keukenzaken': [('Kunnen jullie ook alleen de sloop en het leidingwerk doen?', 'Ja. U kiest zelf welke onderdelen wij doen: alleen de elektra, of het hele voorwerk van sloop tot schilderwerk.'),
                ('Werken jullie in heel Midden-Nederland?', 'Ja. Wij werken vanuit Amersfoort voor keukenzaken en hun klanten in heel Midden-Nederland.')],
}

for s, blocks in ADD.items():
    if s not in m: continue
    f = os.path.join(C, s + '.html'); t = open(f, encoding='utf-8').read(); mk = f'<!--kv3:{s}-->'
    if mk in t: continue
    out = ''
    for h2, lead, paras, items in blocks:
        li = ''.join(f'<li>{esc(x)}</li>' for x in items)
        out += (f'<section class="x-sec"><div class="c x-split">\n<div><h2>{esc(h2)}</h2></div>\n'
                f'<div class="sx2"><p class="x-lead">{esc(lead)}</p>' + ''.join(f'<p>{esc(p)}</p>' for p in paras)
                + (f'<ul class="x-ticks">{li}</ul>' if li else '') + '</div>\n</div></section>')
    t = before_tail(t, mk + out)
    open(f, 'w', encoding='utf-8').write(t); print('kv3', s)

for s, qa in FAQ.items():
    f = os.path.join(C, s + '.html'); t = open(f, encoding='utf-8').read()
    new = [(q, a) for q, a in qa if f'<summary>{esc(q)}' not in t]
    if new and 'class="x-faq"' in t:
        j = t.find('class="x-faq"'); i = t.rfind('</details>', j, t.find('</section>', j)) + len('</details>')
        t = t[:i] + ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in new) + t[i:]
        open(f, 'w', encoding='utf-8').write(t); print('kv3faq', s)
    ld = json.loads(m[s]['ld'])
    for n in ld.get('@graph', []):
        if n.get('@type') == 'FAQPage':
            have = {x['name'] for x in n['mainEntity']}
            n['mainEntity'] += [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa if q not in have]
    m[s]['ld'] = json.dumps(ld, ensure_ascii=False)
json.dump(m, open(mf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
