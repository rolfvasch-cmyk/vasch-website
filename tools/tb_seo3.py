"""Thuisbatterij SEO-ronde 3 (30-31 dec 2026).
Zoekvraag (DataForSEO, NL/mnd): wat kost een thuisbatterij 8.100, thuisbatterij 10 kWh 5.400, enphase thuisbatterij 6.600,
sigenergy thuisbatterij 3.600, thuisbatterij kosten 3.600, beste thuisbatterij 2.900, thuisbatterij 5 kWh 2.400,
is een thuisbatterij rendabel 1.600. Kosten- en merkenpagina waren dun; die krijgen eigen secties en FAQ.
Idempotent t.o.v. tools/backup/*_voor_tbseo3.*"""
import json, os, re, subprocess
R = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(R, 'backup')
C = os.path.join(R, '..', 'vasch-site', 'content')
def rd(n, e='html'): return open(os.path.join(B, f'{n}_voor_tbseo3.{e}')).read()
def wr(n, s, e='html'): open(os.path.join(C, f'{n}.{e}'), 'w').write(s)
U = '{{U}}'
def L(slug, txt, anchor=''): return f'<a href="{U}/{slug}/{anchor}">{txt}</a>'
def faq(qs, title, eb='Vragen', sid='veelgestelde-vragen'):
    d = ''.join(f'<details><summary><h3 class="fq">{q}</h3></summary><p>{a}</p></details>' for q, a in qs)
    return (f'<section class="x-sec tb4-sec tb4-faq" id="{sid}"><div class="c tb4"><div class="tb4-h"><p class="eyebrow">{eb}</p>'
            f'<h2>{title}</h2></div><div class="tb4-b"><div class="x-faq">{d}</div></div></div></section>\n')
def sec(sid, eb, h2, body):
    return (f'<section class="x-sec tb4-sec" id="{sid}"><div class="c tb4"><div class="tb4-h"><p class="eyebrow">{eb}</p>'
            f'<h2>{h2}</h2></div><div class="tb4-b">{body}</div></div></section>\n')
BR = 'Sigenergy, Enphase, Dyness, Solis en Pylontech'

# ---------- kosten ----------
s = rd('thuisbatterij-kosten')
tab = ('<div class="tbp-w"><table class="tbp-t"><thead><tr><th>Capaciteit</th><th>Indicatie incl. installatie en btw</th><th>Per kWh</th><th>Past vaak bij</th></tr></thead><tbody>'
       '<tr><td>5 kWh</td><td>ca. € 4.500</td><td>ca. € 900</td><td>Klein huishouden of weinig zonnepanelen</td></tr>'
       '<tr><td>10 kWh</td><td>ca. € 6.500</td><td>ca. € 650</td><td>Gemiddeld gezin met zonnepanelen</td></tr>'
       '<tr><td>15 kWh</td><td>ca. € 8.000</td><td>ca. € 530</td><td>Groot gezin of woning met warmtepomp</td></tr>'
       '<tr><td>20 kWh</td><td>ca. € 9.500</td><td>ca. € 475</td><td>Warmtepomp én elektrische auto</td></tr>'
       '</tbody></table></div><p class="tbp-n">Indicaties inclusief installatie en 21% btw. Uw vaste prijs staat in de offerte.</p>')
body = ('<p>Hoe groter de batterij, hoe lager de prijs per kWh. De vaste kosten voor advies, aansluiten en instellen verdeelt u dan over meer opslag. '
        'Zo ziet dat eruit op basis van onze indicaties:</p>' + tab +
        '<h3 id="prijs-5-kwh">Wat kost een thuisbatterij van 5 kWh?</h3>'
        '<p>Een thuisbatterij van 5 kWh kost inclusief installatie en btw ongeveer € 4.500. Dat is een goede start bij een klein huishouden of een dak met weinig panelen. '
        'Kiest u een modulair systeem, dan zetten wij er later gewoon een module bij als u meer nodig heeft.</p>'
        '<h3 id="prijs-10-kwh">Wat kost een thuisbatterij van 10 kWh?</h3>'
        '<p>Een thuisbatterij van 10 kWh kost inclusief installatie en btw ongeveer € 6.500. Voor veel gezinnen met zonnepanelen is dit het formaat dat het best past: '
        'groot genoeg om de zonnestroom van overdag in de avond en nacht te gebruiken, zonder dat u betaalt voor opslag die leeg blijft.</p>'
        '<h3 id="prijs-15-20-kwh">Wat kost een thuisbatterij van 15 of 20 kWh?</h3>'
        '<p>Reken op ongeveer € 8.000 voor 15 kWh en € 9.500 voor 20 kWh. Zo’n grote batterij past bij een hoog verbruik, bijvoorbeeld met een warmtepomp of een elektrische auto, '
        'of als u met een dynamisch contract slim wilt laden en ontladen. Wij rekenen vooraf uit of de extra kWh’s zich terugverdienen.</p>'
        '<h3 id="installatiekosten">Wat kost de installatie?</h3>'
        '<p>Bij ons zit de installatie in de prijs: een eigen groep in de groepenkast, de bekabeling, het aansluiten, instellen en uitleg van de app. '
        'Alleen als de groepenkast vol is, er verzwaard moet worden of u noodstroom wilt, komt er iets bij. Dat staat vooraf in de offerte.</p>'
        '<h3 id="goedkope-thuisbatterij">Is een goedkope stekkerbatterij een alternatief?</h3>'
        '<p>Een stekkerbatterij is goedkoper, maar levert via het stopcontact maar een beperkt vermogen. Voor een kookplaat, warmtepomp of laadpaal is dat vaak te weinig. '
        'Een vaste thuisbatterij op een eigen groep kan veel meer vermogen leveren. ' + L('thuisbatterij', 'Lees het verschil tussen een stekkerbatterij en een vaste thuisbatterij', '#stekkerbatterij-of-vaste-batterij') + '.</p>'
        '<p>Welk merk past bij uw zonnepanelen? Bekijk de ' + L('thuisbatterij-merken', 'thuisbatterij merken') + ' die wij installeren. Woont u in de regio? '
        'Lees meer over onze ' + L('thuisbatterij-amersfoort', 'thuisbatterij-installatie in Amersfoort') + '.</p>')
s = s.replace('<section class="x-sec tb4-sec" id="subsidie-en-aanmelden">', sec('prijs-per-kwh', 'Per formaat', 'Prijs per kWh en per formaat', body) + '<section class="x-sec tb4-sec" id="subsidie-en-aanmelden">', 1)
kfaq = [
 ('Wat kost een thuisbatterij inclusief installatie?', 'Gemiddeld ongeveer € 4.500 voor 5 kWh, € 6.500 voor 10 kWh, € 8.000 voor 15 kWh en € 9.500 voor 20 kWh, inclusief installatie en btw. Uw vaste prijs staat in de offerte.'),
 ('Wat is de prijs van een thuisbatterij per kWh?', 'Bij een kleine batterij ongeveer € 900 per kWh, bij 10 kWh ongeveer € 650 en bij 20 kWh ongeveer € 475. Hoe groter de batterij, hoe lager de prijs per kWh.'),
 ('Welk btw-tarief geldt voor een thuisbatterij?', 'Op een thuisbatterij zit 21% btw. Het btw-nultarief geldt alleen voor zonnepanelen op een woning.'),
 ('Is er subsidie voor een thuisbatterij?', 'Er is geen landelijke subsidie voor particulieren. Soms heeft een provincie of gemeente een eigen regeling met een vast budget. Kijk op de website van uw gemeente en provincie.'),
 ('Wanneer betaal ik de thuisbatterij?', 'Pas na de installatie en oplevering, als alles naar wens werkt. U betaalt niets vooraf.'),
 ('Verdien ik een thuisbatterij terug?', 'Dat hangt af van uw zonnepanelen, uw verbruik en uw energiecontract. Met de terugverdientijd-rekentool ziet u na hoeveel jaar de batterij zich terugverdient.'),
]
kfaq[-1] = (kfaq[-1][0], kfaq[-1][1].replace('terugverdientijd-rekentool', L('thuisbatterij-terugverdientijd-berekenen', 'terugverdientijd-rekentool')))
s = s.replace('<section class="rv-mini">', faq(kfaq, 'Vragen over de kosten van een thuisbatterij') + '<section class="rv-mini">', 1)
wr('thuisbatterij-kosten', s)

# ---------- merken ----------
s = rd('thuisbatterij-merken')
s = s.replace('Naast Sigenergy installeren wij onder meer Bliq.', 'Naast Sigenergy installeren wij ook Enphase, Dyness, Solis en Pylontech.')
s = s.replace('<h2>Zo zit een Sigenergy-thuisbatterij in elkaar</h2>', '<h2>Sigenergy thuisbatterij: zo zit hij in elkaar</h2>')
enp = ('<p>De Enphase thuisbatterij heet IQ Battery 5P. Elke unit heeft 5 kWh opslag en zes ingebouwde micro-omvormers. Het is bovendien een AC-gekoppelde batterij: '
       'hij sluit aan op de wisselstroom in uw huis en werkt daardoor naast bestaande zonnepanelen, ook als die al een eigen omvormer hebben.</p>'
       '<h3 id="enphase-uitbreiden">Uitbreiden per 5 kWh</h3><p>U begint bijvoorbeeld met één of twee units en breidt later uit. Daarnaast zijn er uitvoeringen voor een 1-fase en een 3-fase aansluiting.</p>'
       '<h3 id="enphase-noodstroom">Noodstroom met Enphase</h3><p>Met de IQ System Controller kan het systeem noodstroom leveren als het net uitvalt. Zonder die controller werkt de batterij daarentegen alleen voor zelfverbruik.</p>'
       '<h3 id="enphase-garantie">Garantie</h3><p>Enphase geeft 15 jaar beperkte garantie, tot 6.000 laadcycli. Bovendien zijn de cellen van lithium-ijzerfosfaat (LFP).</p>'
       '<h3 id="enphase-voor-wie">Voor wie past Enphase?</h3><p>Enphase past het best als u al Enphase micro-omvormers heeft, want dan werkt alles in één app. '
       'Heeft u een string-omvormer, dan kan het ook. Toch is een hybride systeem dan soms voordeliger. Dat rekenen wij voor u uit.</p>')
rest = ('<h3 id="dyness">Dyness thuisbatterij</h3><p>Dyness maakt modulaire LFP-batterijen in een laagspanning- en een hoogspanningsuitvoering. '
        'De modules schakelt u naast elkaar of stapelt u op elkaar. Daarbij werkt Dyness samen met een hybride omvormer, bijvoorbeeld van Solis.</p>'
        '<h3 id="solis">Solis omvormer en thuisbatterij</h3><p>Solis maakt hybride omvormers die klaar zijn voor een batterij, voor 1-fase en 3-fase. Sinds 2026 heeft Solis ook eigen SolisStorage-batterijen. '
        'Zo’n hybride omvormer is vooral handig als u zonnepanelen en een batterij tegelijk neemt, of als uw oude omvormer aan vervanging toe is.</p>'
        '<h3 id="pylontech">Pylontech thuisbatterij</h3><p>Pylontech heeft 48-volt-modules (US-serie), stapelbare torens (Force) en de Force H3X, een alles-in-één-systeem tot 35 kWh. '
        'Net als Dyness combineren wij Pylontech met een hybride omvormer.</p>'
        '<p>Wat kost een batterij van deze merken? Zie ' + L('thuisbatterij-kosten', 'wat een thuisbatterij kost') + ' en reken uit ' + L('thuisbatterij-terugverdientijd-berekenen', 'wat hij u oplevert') + '.</p>')
mfaq = [
 ('Welke thuisbatterij is de beste?', 'Er is niet één beste thuisbatterij. De beste is de batterij die past bij uw zonnepanelen, omvormer, aansluiting en verbruik. Wij adviseren eerlijk welk merk en formaat bij u past.'),
 ('Welk merk thuisbatterij past bij mijn zonnepanelen?', 'Heeft u Enphase micro-omvormers, dan ligt een Enphase-batterij voor de hand. Neemt u nieuwe zonnepanelen en een batterij tegelijk, dan is een alles-in-één-systeem zoals Sigenergy vaak handig. Bij een string-omvormer kijken wij of een AC-gekoppelde batterij of een hybride omvormer beter past.'),
 ('Wat is het verschil tussen een AC- en een DC-gekoppelde batterij?', 'Een AC-gekoppelde batterij sluit aan op de wisselstroom in huis en werkt naast uw bestaande omvormer. Een DC-gekoppelde batterij zit via een hybride omvormer direct aan de zonnepanelen. Dat is iets efficiënter, maar vraagt meestal een nieuwe omvormer.'),
 ('Hoeveel kWh is een Enphase-batterij?', 'Een Enphase IQ Battery 5P heeft 5 kWh. U kunt meerdere units combineren, bijvoorbeeld twee voor 10 kWh.'),
 ('Heeft een Enphase thuisbatterij noodstroom?', 'Ja, in combinatie met de IQ System Controller. Die schakelt bij een stroomstoring automatisch over op de batterij.'),
 ('Installeren jullie ook stekkerbatterijen?', 'Nee, wij installeren vaste thuisbatterijen op een eigen groep. Die leveren veel meer vermogen dan een stekkerbatterij. Lees op onze thuisbatterijpagina wat het verschil is.'),
 ('Wanneer betaal ik de thuisbatterij?', 'Pas na de installatie en oplevering, als alles naar wens werkt.'),
]
s = s.replace('<section class="x-sec sgx" id="sigenergy"', sec('enphase', 'Enphase', 'Enphase thuisbatterij (IQ Battery 5P)', enp) + sec('dyness-solis-pylontech', 'Meer merken', 'Meer thuisbatterij merken: Dyness, Solis en Pylontech', rest) + '<section class="x-sec sgx" id="sigenergy"', 1)
s = s.replace('<section class="rv-mini">', faq(mfaq, 'Vragen over thuisbatterij merken') + '<section class="rv-mini">', 1)
wr('thuisbatterij-merken', s)

# ---------- terugverdientijd ----------
s = rd('thuisbatterij-terugverdientijd-berekenen')
rb = ('<p>Voor veel huishoudens met zonnepanelen wel, zeker nu salderen is afgeschaft. Teruggeleverde stroom levert dan weinig op, terwijl stroom van het net de volle prijs kost. '
      'Elke kWh die u zelf opslaat en later gebruikt, hoeft u niet in te kopen.</p>'
      '<h3 id="wel-rendabel">Wanneer is een thuisbatterij rendabel?</h3><ul class="tbp-l">'
      '<li>U levert overdag veel zonnestroom terug en verbruikt vooral ’s avonds.</li>'
      '<li>Uw leverancier rekent terugleverkosten.</li>'
      '<li>U heeft een dynamisch contract en laat de batterij slim laden en ontladen.</li>'
      '<li>De batterij heeft het juiste formaat: niet groter dan u gebruikt.</li></ul>'
      '<h3 id="minder-rendabel">Wanneer minder?</h3><ul class="tbp-l">'
      '<li>U heeft weinig zonnepanelen en levert bijna niets terug.</li>'
      '<li>U bent vooral overdag thuis en gebruikt de zonnestroom al direct.</li>'
      '<li>De batterij is veel groter dan nodig.</li></ul>'
      '<p>Wat het bij u oplevert, ziet u met de rekentool bovenaan deze pagina. Vul uw panelen, verbruik en contract in. Wilt u eerst weten wat een batterij kost? Lees '
      + L('thuisbatterij-kosten', 'wat een thuisbatterij kost') + '.</p>')
anchor = '<section class="x-sec tb5-sec" id="salderen">'
assert anchor in s
s = s.replace(anchor, sec('rendabel', 'Rendabel?', 'Is een thuisbatterij rendabel?', rb) + anchor, 1)
q = '<details><summary><h3 class="fq">Wat is de terugverdientijd van een thuisbatterij?</h3></summary>'
assert q in s
s = s.replace(q, '<details><summary><h3 class="fq">Is een thuisbatterij rendabel?</h3></summary><p>Voor veel huishoudens met zonnepanelen wel, nu salderen is afgeschaft: elke kWh die u zelf opslaat en gebruikt, hoeft u niet tegen de volle prijs in te kopen. Het meest levert hij op bij veel teruglevering, terugleverkosten en een dynamisch contract.</p></details>' + q, 1)
wr('thuisbatterij-terugverdientijd-berekenen', s)

# ---------- hub, amersfoort, kennisbank: Bliq eruit, kaarten naar de juiste pagina ----------
s = rd('thuisbatterij-amersfoort').replace(', en met Bliq.', '. Daarnaast installeren wij Enphase, Dyness, Solis en Pylontech.')
wr('thuisbatterij-amersfoort', s)
s = rd('thuisbatterij')
wr('thuisbatterij', s)
s = rd('kennisbank')
cards = {
 'Enphase thuisbatterij (IQ Battery 5P): wat is het?': ('thuisbatterij-merken/#enphase', 'De Enphase IQ Battery 5P: 5 kWh per unit, AC-gekoppeld en uit te breiden, met 15 jaar garantie.'),
 'Dyness thuisbatterij: laag- en hoogspanning, modulair': ('thuisbatterij-merken/#dyness', 'Modulaire LFP-batterijen van Dyness, in laag- en hoogspanning, met een hybride omvormer.'),
 'Solis hybride omvormer en thuisbatterij: zo werkt het': ('thuisbatterij-merken/#solis', 'Hybride omvormers van Solis voor 1-fase en 3-fase, en de SolisStorage-batterijen.'),
 'Pylontech thuisbatterij: US, Force en Force H3X': ('thuisbatterij-merken/#pylontech', 'Pylontech US-modules, Force-torens en de Force H3X tot 35 kWh.'),
 'Hoe werkt een thuisbatterij?': ('thuisbatterij/', 'Hoe een thuisbatterij zonnestroom opslaat, wat hij in uw meterkast nodig heeft en wat hij oplevert.'),
 'Thuisbatterij met noodstroom: hoe werkt het?': ('thuisbatterij/#noodstroom', 'Stroom bij een storing: wat een batterij met noodstroom nodig heeft en welke groepen blijven werken.'),
 'Thuisbatterij: de voor- en nadelen op een rij': ('thuisbatterij-terugverdientijd-berekenen/#rendabel', 'Wanneer een thuisbatterij rendabel is en wanneer minder, eerlijk op een rij.'),
 'Thuisbatterij zelf installeren: mag dat en is het slim?': ('thuisbatterij/#veelgestelde-vragen', 'Mag u een thuisbatterij zelf installeren? Wat de regels zijn en waarom een eigen groep nodig is.'),
 'Thuisbatterij aanmelden bij Energieleveren.nl: zo werkt het': ('thuisbatterij-kosten/#subsidie-en-aanmelden', 'Na de installatie meldt u de batterij verplicht aan. Wij geven u alle gegevens.'),
 'Stekkerbatterij of vaste thuisbatterij: wat past bij u?': ('thuisbatterij/#stekkerbatterij-of-vaste-batterij', 'Het verschil in vermogen, veiligheid en opbrengst tussen een stekkerbatterij en een vaste thuisbatterij.'),
 'Thuisbatterij plaatsen: waar mag hij staan?': ('thuisbatterij/#veelgestelde-vragen', 'Waar een thuisbatterij veilig kan staan: in de meterkast, berging, garage of op zolder.'),
}
for t, (href, d) in cards.items():
    pat = re.compile(r'href="\{\{U\}\}/thuisbatterij/">' + re.escape(t) + r'</a></h3><p class="xcs">[^<]*')
    s, n = pat.subn(f'href="{U}/{href}">{t}</a></h3><p class="xcs">{d}', s)
    assert n == 1, t
wr('kennisbank', s)

# ---------- manifest ----------
m = json.loads(rd('manifest', 'json'))
m['thuisbatterij']['desc'] = 'Thuisbatterij installeren door uw eigen elektricien: eerlijk advies, eigen groep in de meterkast, Sigenergy of Enphase. U betaalt pas na installatie.'
m['thuisbatterij-kosten']['title'] = 'Wat kost een thuisbatterij? Prijs per kWh in 2027 | Van Asch'
m['thuisbatterij-kosten']['desc'] = 'Wat kost een thuisbatterij inclusief installatie? Indicaties voor 5, 10, 15 en 20 kWh, de prijs per kWh, btw en subsidie. U betaalt pas na installatie.'
m['thuisbatterij-merken']['title'] = 'Thuisbatterij merken: Enphase, Sigenergy en meer | Van Asch'
m['thuisbatterij-merken']['desc'] = 'Thuisbatterij merken vergeleken: Enphase, Sigenergy, Dyness, Solis en Pylontech. Welke past bij uw zonnepanelen? Eerlijk advies en installatie.'
json.dump(m, open(os.path.join(C, 'manifest.json'), 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', os.path.join(R, 'faq_sync.py'), 'thuisbatterij-kosten', 'thuisbatterij-merken', 'thuisbatterij-terugverdientijd-berekenen'], check=True)
print('ok')
