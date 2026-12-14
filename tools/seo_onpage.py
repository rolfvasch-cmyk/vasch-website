"""On-page SEO zoals het rapport van de Laadpuntsnel-bouwer (14 dec): per pagina het focuszoekwoord in titel, omschrijving,
H1, eerste 100 woorden, een H2 en een alt-tekst; titel 30-60 tekens, omschrijving 70-155, alle foto's met alt-tekst.
Draait als LAATSTE. Idempotent (vervangingen alleen als de oude tekst er nog staat)."""
import json, os, re
C = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content')
MP = os.path.join(C, 'manifest.json'); m = json.load(open(MP, encoding='utf-8'))
def rd(s): return open(os.path.join(C, (s or 'index') + '.html'), encoding='utf-8').read()
def wr(s, h): open(os.path.join(C, (s or 'index') + '.html'), 'w', encoding='utf-8').write(h)

# 1. titels en omschrijvingen (lengte + zoekwoord)
T = {
 '': 'Elektricien Amersfoort | Installatiebedrijf | Van Asch',
 'inductiekookplaat-aansluiten': 'Inductiekookplaat aansluiten | Kookgroep | Van Asch',
 'kennisbank-afzuigkap-aansluiten': 'Afzuigkap aansluiten, ook op ventilatie | Van Asch',
 'kennisbank-groepenschema': 'Groepenschema: wat is het en waarom? | Van Asch',
 'kennisbank-thuisbatterij-hoeveel-kwh': 'Thuisbatterij 5 tot 40 kWh: hoeveel kWh nodig? | Van Asch',
 'thuisbatterij-terugverdientijd-berekenen': 'Terugverdientijd thuisbatterij berekenen | Van Asch',
 'thuisbatterij-dynamisch-contract-berekenen': 'Thuisbatterij met dynamisch contract | Van Asch',
 'ampere-berekenen': 'Watt naar ampère berekenen | Rekentool | Van Asch',
 'groepen-berekenen': 'Hoeveel groepen heeft uw meterkast nodig? | Van Asch',
 'meterkast-check': 'Meterkast-check: is uw meterkast nog veilig? | Van Asch',
}
D = {
 '': 'Elektricien Amersfoort en installatiebedrijf voor Midden-Nederland. Groepenkast, keuken, bedrijfspand of storing: vaste prijs vooraf, 24/7 bereikbaar.',
 '3-fase-aansluiting': 'Krachtstroom aanleggen? Van 1-fase naar 3-fase voor inductie, warmtepomp of werkplaats. Wij regelen groepenkast en netbeheerder. Vaste prijs.',
 'elektricien-zeist': 'Elektricien in Zeist? Van Asch komt snel langs in Austerlitz, Den Dolder en Bosch en Duin voor groepenkast, keuken en elektra. Storingen 24/7.',
 'elektricien-hoevelaken': 'Elektricien in Hoevelaken? Van Asch zit om de hoek in Amersfoort: groepenkast, keuken, thuisbatterij en elektra. Vaste prijs vooraf, storing 24/7.',
 'groepenkast-uitbreiden': 'Groepenkast uitbreiden? Wij plaatsen een extra groep voor inductie, oven, warmtepomp of laadpaal, of adviseren eerlijk als vervangen slimmer is.',
 'inductiekookplaat-aansluiten': 'Inductiekookplaat aansluiten? Wij leggen de kookgroep en perilex aan, 2- of 3-fase, en sluiten uw kookplaat veilig aan. Vaste prijs vooraf.',
 'kennisbank-groepenkast-vervangen-kosten': 'Wat kost een groepenkast vervangen? Dit bepaalt de prijs: aantal groepen, 1- of 3-fase en de bedrading. Daarna een vaste prijs, na foto\'s of opname.',
 'kennisbank-groepenschema': 'Een groepenschema laat zien welke groep bij welke ruimte of welk apparaat hoort. Waarom het handig is bij storingen en bij oplevering hoort.',
 'kennisbank-infraroodpanelen': 'Infraroodpanelen of elektrische radiatoren aansluiten? Wat dat vraagt van uw groepen en aansluiting, en waar u op let bij het aansluiten.',
 'kennisbank-kabelkleuren': 'Bruin, blauw, geel-groen, zwart of grijs: wat betekenen de kleuren van elektriciteitsdraden in huis, en welke kleuren ziet u in oudere installaties?',
 'kennisbank-keuken-water-afvoer-verleggen': 'Komt de spoelbak op een andere plek? Lees wat er nodig is om water en afvoer te verleggen en waarom afschot bij de afvoer belangrijk is.',
 'keuken-voorbereiden-amersfoort': 'Keuken voorbereiden in Amersfoort: wij slopen, leggen elektra en leidingwerk aan en verzorgen stuc- en schilderwerk. Klaar voor montage, vaste prijs.',
 'keuken-elektra-aanleggen': 'Elektra voor uw keuken aanleggen? Kookgroep met perilex, eigen groepen voor oven en vaatwasser en stopcontacten volgens de tekening. Vaste prijs.',
 'kennisbank-sigenergy-thuisbatterij': 'Sigenergy thuisbatterij (SigenStor): omvormer, batterij en energiebeheer in één modulair systeem. Werking, uitbreiden, noodstroom en installatie.',
 'thuisbatterij-terugverdientijd-berekenen': 'Terugverdientijd thuisbatterij berekenen: zie gratis na hoeveel jaar een batterij zich terugverdient, met uw panelen, verbruik en contract.',
 'salderen-stopt-berekenen': 'Salderen stopt op 1 januari 2027. Bereken wat dat u kost en hoeveel u daarvan terugwint met een thuisbatterij. Gratis rekentool.',
 'thuisbatterij-dynamisch-contract-berekenen': 'Thuisbatterij met dynamisch contract: bereken wat laden bij lage en gebruiken bij hoge stroomprijzen oplevert, met of zonder zonnepanelen.',
 'tuinverlichting-aanleggen': 'Tuinverlichting aanleggen, buitenstopcontacten en stroom naar de schuur: veilig met grondkabel, eigen groep en aardlek. Vaste prijs vooraf.',
 'elektrische-vloerverwarming-aanleggen': 'Elektrische vloerverwarming aanleggen in badkamer, keuken of uitbouw: matten op een eigen groep met thermostaat en aardlek. Vaste prijs vooraf.',
 'ampere-berekenen': 'Ampère berekenen: reken watt om naar ampère, op 1- of 3-fase, en zie wat een apparaat per uur en per jaar aan stroom kost. Met advies over de groep.',
 'thuisbatterij-keuzehulp': 'Keuzehulp thuisbatterij: beantwoord 6 korte vragen en zie direct welk merk, hoeveel kWh en wat de batterij in uw huis doet. Offerte met één klik.',
}
# focuszoekwoord dat niet meer paste bij de pagina (kWh-pagina en salderen-tool zijn omgebouwd)
F = {'kennisbank-thuisbatterij-hoeveel-kwh': 'hoeveel kWh thuisbatterij', 'salderen-stopt-berekenen': 'salderen stopt 2027'}
for s, t in T.items():
    assert 30 <= len(t) <= 60, (s, len(t)); m[s]['title'] = t
for s, d in D.items():
    assert 70 <= len(d) <= 155, (s, len(d)); m[s]['desc'] = d
for s, f in F.items(): m[s]['focus'] = f

# 2. koppen (H1/H2) met het zoekwoord
H = {
 '': [('<h1><span class="hc-eb">Elektricien in Amersfoort</span>Elektrotechniek', '<h1><span class="hc-eb">Elektricien in Amersfoort</span> Elektrotechniek')],
 'bedrijfsinstallaties': [('<h1>Elektrotechnische installaties voor bedrijven en utiliteit</h1>', '<h1>Elektricien voor bedrijven: elektrotechnische installaties en utiliteit</h1>')],
 'beveiliging': [('<h1>Camerabeveiliging en alarm laten installeren</h1>', '<h1>Alarmsysteem en camerabeveiliging laten installeren</h1>')],
 'keuken-voorbereiden': [('<h1>U kiest de keuken. Wij maken de ruimte klaar.</h1>', '<h1>Keuken voorbereiden: u kiest de keuken, wij maken de ruimte klaar.</h1>')],
 'meterkast-check': [('<h1><span class="w" style="--i:0">Is</span>', '<h1><span class="w" style="--i:0">Meterkast-check:</span> <span class="w" style="--i:0">is</span>')],
 'nieuwbouw-renovatie': [('<h1>Elektra voor nieuwbouw en renovatie, voor aannemers en particulieren</h1>', '<h1>Elektricien voor aannemers en particulieren: nieuwbouw en renovatie</h1>')],
 'stopcontacten': [('<h1>Stopcontacten en schakelaars bijplaatsen of verplaatsen</h1>', '<h1>Stopcontact of schakelaar bijplaatsen en verplaatsen</h1>')],
 'storingen': [('<h1>Elektrische storing oplossen: 24/7 storingsdienst</h1>', '<h1>Elektrische storing oplossen: 24/7 elektricien</h1>')],
 'thuisbatterij': [('>Merken waarmee wij werken</h2>', '>Thuisbatterij installeren: merken waarmee wij werken</h2>')],
 'keuken-elektra-aanleggen': [('>Wat wij aanleggen in uw keuken</h2>', '>Welke elektra wij in uw keuken aanleggen</h2>')],
 'kennisbank-thuisbatterij-subsidie': [('>Is er een landelijke subsidie?</h2>', '>Is er een landelijke subsidie voor een thuisbatterij?</h2>')],
 'kennisbank-thuisbatterij-hoeveel-kwh': [('>Zo kiest u het juiste formaat</h2>', '>Hoeveel kWh moet uw thuisbatterij zijn?</h2>'), ('<h1>Thuisbatterij 5, 10, 20 of 40 kWh: welke heeft u nodig?', '<h1>Thuisbatterij 5, 10, 20 of 40 kWh: hoeveel kWh heeft u nodig?')],
 'thuisbatterij-terugverdientijd-berekenen': [('>Zo rekenen wij</h2>', '>Zo berekenen wij de terugverdientijd van uw thuisbatterij</h2>')],
 'salderen-stopt-berekenen': [('>Zo rekenen wij</h2>', '>Zo rekenen wij: wat kost het dat salderen stopt in 2027?</h2>')],
 'thuisbatterij-dynamisch-contract-berekenen': [('>Thuisbatterij zonder zonnepanelen</h2>', '>Thuisbatterij met dynamisch contract, ook zonder zonnepanelen</h2>')],
 'elektrische-vloerverwarming-aanleggen': [('>Elektrische vloerverwarming nodig?</h2>', '>Elektrische vloerverwarming laten aanleggen?</h2>')],
 'zonnepanelen-aansluiten': [('>Zonnepanelen aansluiten nodig?</h2>', '>Zonnepanelen aansluiten op de meterkast?</h2>')],
 'ampere-berekenen': [('>Zo rekenen wij</h2>', '>Zo berekenen wij de ampère</h2>')],
 'groepen-berekenen': [('>Zo rekenen wij</h2>', '>Zo rekenen wij hoeveel groepen uw meterkast nodig heeft</h2>')],
}
for s, reps in H.items():
    h = rd(s)
    for old, new in reps:
        if new in h: continue
        if old not in h: print('LET OP niet gevonden', s, old[:50]); continue
        h = h.replace(old, new, 1)
    wr(s, h)

# 2b. lege alt-teksten bij de getekende batterijtorens
for s in ('thuisbatterij', 'thuisbatterij-keuzehulp'):
    h = rd(s)
    h = re.sub(r'(<img src="[^"]*/(top|mod|bot)\.webp") alt=""', lambda mm: mm.group(1) + ' alt="' + {'top': 'Thuisbatterij omvormer', 'mod': 'Thuisbatterij module', 'bot': 'Thuisbatterij voet'}[mm.group(2)] + '"', h)
    h = h.replace('<img alt="" data-s=', '<img alt="Thuisbatterij" data-s=')
    wr(s, h)

# 3. alt-tekst met zoekwoord op de eerste foto van elke pagina (als die het zoekwoord nog niet heeft)
SW = set('de het een in op van voor met en of uw je bij aan te tot naar door over om is zijn wat hoe'.split())
def norm(x): return re.sub(r'[^a-z0-9]+', ' ', x.lower().replace('è', 'e').replace('é', 'e').replace('ë', 'e')).split()
def has(txt, kw): w = set(norm(txt)); return all(x in w for x in norm(kw) if x not in SW)
n_alt = 0
for s in m:
    if s in ('bedankt',): continue
    kw = m[s].get('focus', '')
    h = rd(s); mt = re.search(r'<img\b[^>]*\balt="([^"]*)"', h)
    if not mt or not kw: continue
    alts = re.findall(r'<img\b[^>]*\balt="([^"]*)"', h)
    if any(has(a, kw) for a in alts): continue
    old = mt.group(1); kwc = kw[0].upper() + kw[1:]
    PROPER = ('Van ', 'Sigenergy', 'ABB', 'Hager', 'Zaptec', 'Dyness', 'KSTAR', 'Enphase', 'Solis', 'Pylontech', 'NEN', 'VvE', 'Amersfoort', 'Schneider')
    o2 = old if old.startswith(PROPER) or old[:2].isupper() else (old[0].lower() + old[1:] if old else old)
    new = f'{kwc}: {o2}' if old else kwc
    h = h[:mt.start(1)] + new + h[mt.end(1):]; wr(s, h); n_alt += 1
json.dump(m, open(MP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok, alt-teksten aangevuld:', n_alt)
