"""Rolf 22 dec 22:23 punt 4 en 5. Werkt op de huidige bestanden (NIET vanaf backups), idempotent via data-r3.
Bronnen meterkastmaten: Liander richtlijn meterkast nov 2024 (240x77x35 cm hxbxd, onderkant groepenkast 160 cm, zones met kleurcode),
Stedin richtlijn meterruimte (doorgang 700x2050 mm, ventilatie 2x200 cm2, rode mantelbuis elektra, vooroverleg).
Let op: seo_plan_v1.py schrijft pagina's vanaf oude backups; niet opnieuw draaien zonder daarna gkm_v1, kb_datum_v1, hx_v1 en dit script."""
import os, json, re, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); C = os.path.join(R, 'vasch-site', 'content'); BK = os.path.join(R, 'tools', 'backup')
M = os.path.join(C, 'manifest.json')
def bk(p):
    d = os.path.join(BK, os.path.basename(p).rsplit('.', 1)[0] + '_voor_r3.' + p.rsplit('.', 1)[1])
    if not os.path.exists(d): shutil.copy(p, d)
bk(M); m = json.load(open(M, encoding='utf-8'))

SECT = {
 'kennisbank-meterkast-eisen': ('<h2 id="bereikbaar">', [
  ('afmetingen', 'Hoe groot moet een meterkast zijn?',
   '<p>Voor nieuwbouw geeft netbeheerder Liander in de richtlijn voor meterkasten (2024, gebaseerd op NEN 2768) een minimale binnenmaat van 240 cm hoog, 77 cm breed en 35 cm diep. Is dat te klein voor alles wat erin moet, dan staat de norm in beperkte mate een grotere meterkast toe.</p>'
   '<ul><li>De deur geeft een vrije doorgang van minimaal 70 cm breed en 205 cm hoog.</li>'
   '<li>De onderkant van de groepenkast komt in nieuwbouw op 160 cm boven de vloer.</li>'
   '<li>Boven en onder in de deur zitten ventilatieopeningen van elk minimaal 200 cm².</li></ul>'
   '<p>Andere netbeheerders, zoals Stedin, gebruiken vergelijkbare maten. In een bestaande woning is de meterkast vaak kleiner. Dat is niet fout: daar gelden de eisen van het bouwjaar.</p>'),
  ('indeling', 'Indeling en inrichting van de meterkast',
   '<p>Een meterkast in nieuwbouw is verdeeld in zones: vaste plekken voor de aansluitingen van de netbeheerders, zoals elektriciteit, gas of warmte, water en telecom. Elke zone heeft een eigen kleurcode, zodat iedere installateur weet waar zijn deel komt.</p>'
   '<p>De ruimte die niet voor de netbeheerders is gereserveerd, is voor de installateur. Daar komen de groepenkast en bijvoorbeeld een stopcontact voor de router.</p>'),
  ('invoer', 'Invoer en mantelbuizen',
   '<p>De kabels en leidingen van de netbeheerders komen via mantelbuizen door sparingen in de vloer de meterkast in. Waar die sparingen zitten, staat in NEN 2768. De mantelbuis voor elektriciteit is rood.</p>'
   '<p>Welke invoerbocht of vloerplaat er komt en hoe groot die is, spreken aannemer en netbeheerder bij nieuwbouw af in het vooroverleg. Verbouwt u en schuift de invoer mee, overleg dan eerst met de netbeheerder.</p>')]),
 'kennisbank-kortsluiting-herkennen': ('<h2 id="wanneer-bellen"', [
  ('opsporen', 'Kortsluiting opsporen in de vaste installatie',
   '<p>Valt de groep ook uit zonder stekkers in de stopcontacten? Dan zit de fout in de vaste installatie. Een paar dingen kunt u veilig nagaan:</p>'
   '<ul><li>Zet alle lampen op die groep uit en zet de groep weer aan. Valt hij pas uit als u één bepaalde lamp aanzet, dan zit het in die lamp of fitting.</li>'
   '<li>Gebeurt het na regen? Kijk dan naar buitenlampen en buitenstopcontacten op die groep.</li>'
   '<li>Heeft u net iets aan de muur opgehangen? Een spijker of schroef kan door een leiding zijn gegaan.</li></ul>'
   '<p>Verder zoeken doet u niet zelf. Laat de groep uit en bel een elektricien: wij meten de groep door en vinden zo de plek.</p>'),
  ('stopcontact', 'Kortsluiting in een stopcontact',
   '<p>Een knal of vonk bij het insteken van een stekker, een zwarte rand rond het stopcontact of een brandlucht: gebruik dat stopcontact niet meer. Zet de groep uit en laat het stopcontact vervangen. Vaak zit er een losse of verbrande draad achter. Meer over <a href="{{U}}/stopcontacten/">stopcontacten vervangen</a>.</p>'),
  ('wasmachine', 'Kortsluiting door de wasmachine',
   '<p>Slaat de groep of de aardlek uit zodra de wasmachine gaat verwarmen of pompen? Dan zit het defect vaak in het apparaat zelf, bijvoorbeeld het verwarmingselement. Haal de stekker eruit. Blijft de groep dan aan, laat dan de wasmachine nakijken. Valt de groep ook zonder wasmachine uit, dan zit het in de installatie.</p>'),
  ('in-de-meterkast', 'Kortsluiting in de meterkast',
   '<p>Ziet of ruikt u iets in de meterkast zelf, zoals een zwarte plek, smeltend plastic of een automaat die heet wordt? Kom er niet aan en bel direct. Onze <a href="{{U}}/storingen/">storingsdienst</a> is 24/7 bereikbaar op <a href="tel:+31332022455">033 202 24 55</a>. Bij rook of vuur belt u 112.</p>')]),
}
FAQ = {
 'kennisbank-meterkast-eisen': [
  ('Hoe diep moet een meterkast zijn?', 'Voor nieuwbouw minimaal 35 cm, volgens de richtlijn van netbeheerder Liander uit 2024. In oudere woningen is de meterkast vaak minder diep; daar gelden de eisen van het bouwjaar.'),
  ('Op welke hoogte hangt de groepenkast?', 'In nieuwbouw komt de onderkant van de groepenkast op 160 cm boven de vloer. In een bestaande woning hangt hij waar de ruimte het toelaat.'),
  ('Mag een waterontharder in de meterkast?', 'Wij raden het af. Een waterontharder kan lekken, en in de meterkast zit de elektra. Zet hem liever ergens anders, of in elk geval uit de buurt van de groepenkast en de meters.')],
 'kennisbank-kortsluiting-herkennen': [
  ('Hoe spoor ik kortsluiting op?', 'Haal alle stekkers uit de stopcontacten op die groep en zet de groep weer aan. Blijft hij aan, steek de stekkers dan één voor één terug tot hij uitvalt. Valt hij ook zonder stekkers uit, dan zit het in de vaste installatie en belt u een elektricien.'),
  ('Kan een wasmachine kortsluiting geven?', 'Ja. Vaak zit het defect in het verwarmingselement. Valt de groep alleen uit als de wasmachine aanstaat, laat dan het apparaat nakijken.')],
}
def low(s): return re.sub(r'\s+', ' ', s).strip().lower()
for slug, (voor, secs) in SECT.items():
    p = os.path.join(C, slug + '.html'); h = open(p, encoding='utf-8').read(); bk(p)
    for sid, kop, html in secs:
        if f'id="{sid}" data-r3' in h: continue
        i = h.find(voor); assert i > 0, (slug, voor)
        h = h[:i] + f'<h2 id="{sid}" data-r3>{kop}</h2>{html}\n' + h[i:]
        toc = h.find(f'<li><a href="#{voor.split(chr(34))[1]}">')
        if toc > 0: h = h[:toc] + f'<li><a href="#{sid}">{kop}</a></li>' + h[toc:]
    for q, a in FAQ.get(slug, []):
        if f'<summary>{q}</summary>' in h: continue
        k = h.find('<div class="x-faq">'); e = h.find('</div>', k)
        h = h[:e] + f'<details><summary>{q}</summary><p>{a}</p></details>' + h[e:]
    open(p, 'w', encoding='utf-8').write(h)
    ld = json.loads(m[slug]['ld'])
    for node in ld.get('@graph', [ld]):
        if node.get('@type') == 'FAQPage':
            have = {low(x['name']) for x in node['mainEntity']}
            for q, a in FAQ.get(slug, []):
                if low(q) not in have: node['mainEntity'].append({'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}})
    m[slug]['ld'] = json.dumps(ld, ensure_ascii=False)

# homepage: H1 met 'Elektricien in Amersfoort', sticker 'Elektrotechniek Amersfoort'
p = os.path.join(C, 'index.html'); h = open(p, encoding='utf-8').read(); bk(p)
h = h.replace('<h1><span class="nw-lbl">Elektricien Amersfoort</span>Elektrotechniek voor woning, bedrijf en bouw.</h1>',
              '<h1><span class="nw-lbl">Elektrotechniek Amersfoort</span>Elektricien Amersfoort voor woning, bedrijf en bouw.</h1>')
open(p, 'w', encoding='utf-8').write(h)
m['elektricien-soest']['title'] = 'Elektricien Soest en Soesterberg | Van Asch'
json.dump(m, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', 'Elektricien Amersfoort voor' in h)
