"""Zoekwoordkaart vasch.nl (14 dec, onderzoek: Search Console 3 mnd, Google-suggesties, SEO-zoekwoordenonderzoek nov 2026)
en toepassen tot 100% op de strikte meting (tools/seo_audit.py). Draait als ALLERLAATSTE (na seo_onpage.py). Idempotent."""
import json, os, re, html
C = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content')
IMG = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'assets', 'img')
MP = os.path.join(C, 'manifest.json'); m = json.load(open(MP, encoding='utf-8'))
def rd(s): return open(os.path.join(C, (s or 'index') + '.html'), encoding='utf-8').read()
def wr(s, h): open(os.path.join(C, (s or 'index') + '.html'), 'w', encoding='utf-8').write(h)
import sys; sys.path.insert(0, os.path.dirname(__file__)); from seo_audit import has, text

# ---------- 1. hoofdzoekwoord per pagina (alleen waar het afwijkt van wat er stond) ----------
F = {
 'storingen': 'storing meterkast', '3-fase-aansluiting': 'krachtstroom aansluiten', 'zonnepanelen-aansluiten': 'zonnepanelen aansluiten',
 'groepen-berekenen': 'groepen berekenen', 'stopcontacten': 'stopcontact verplaatsen',
 'kennisbank-salderen-stopt-thuisbatterij': 'salderen stopt wat nu', 'kennisbank-thuisbatterij-hoeveel-kwh': 'hoeveel kWh',
 'kennisbank-aardlek-testknop': 'aardlekschakelaar testen', 'kennisbank-airco-aansluiten': 'airco aansluiten',
 'kennisbank-elektra-nieuwbouw-meerwerk': 'elektra nieuwbouwwoning', 'kennisbank-elektrische-schok': 'schok van stopcontact',
 'kennisbank-groepenkast-warmtepomp': 'groepenkast en warmtepomp', 'kennisbank-hoeveel-groepen-keuken': 'groepen in de keuken',
 'kennisbank-huurwoning-elektra': 'elektra huurwoning', 'kennisbank-keuken-groepen-1-fase': 'inductie op 1 fase',
 'kennisbank-keuken-stucwerk-schilderen': 'stucwerk keuken', 'kennisbank-krachtstroom-perilex': 'krachtstroom en perilex',
 'kennisbank-netbeheerder-midden-nederland': 'wie is mijn netbeheerder', 'kennisbank-wasmachine-droger-eigen-groep': 'wasmachine eigen groep',
 'kennisbank-zonnepanelen-groepenkast': 'zonnepanelen en groepenkast', 'kennisbank-tussenmeter': 'tussenmeter plaatsen',
}
for s, f in F.items(): m[s]['focus'] = f

# ---------- 2. titels, H1 en omschrijvingen per pagina ----------
T = {
 'storingen': 'Storing meterkast oplossen | 24/7 elektricien | Van Asch',
 '3-fase-aansluiting': 'Krachtstroom aansluiten en 3-fase aansluiting | Van Asch',
 'thuisbatterij-amersfoort': 'Thuisbatterij Amersfoort en omgeving | Installateur',
 'keuken-voorbereiden-amersfoort': 'Keuken voorbereiden Amersfoort | Keukeninstallateur',
 'elektra-aanleggen-amersfoort': 'Elektra aanleggen Amersfoort | Vaste prijs | Van Asch',
 'elektricien-bedrijven-amersfoort': 'Elektricien voor bedrijven Amersfoort | Van Asch',
 'groepen-berekenen': 'Groepen berekenen voor uw meterkast | Van Asch',
 'thuisbatterij-dynamisch-contract-berekenen': 'Thuisbatterij dynamisch contract berekenen | Van Asch',
 'tuinverlichting-aanleggen': 'Tuinverlichting aanleggen en buitenstopcontact | Van Asch',
 'stopcontacten': 'Stopcontact verplaatsen of bijplaatsen | Van Asch',
 'kennisbank-aardlek-testknop': 'Aardlekschakelaar testen: waarom en hoe vaak? | Van Asch',
 'kennisbank-airco-aansluiten': 'Airco aansluiten: eigen groep en buitenunit | Van Asch',
 'kennisbank-elektra-nieuwbouw-meerwerk': 'Elektra nieuwbouwwoning: meerwerk of later? | Van Asch',
 'kennisbank-elektrische-boiler': 'Elektrische boiler aansluiten, ook close-in | Van Asch',
 'kennisbank-hoeveel-groepen-keuken': 'Groepen in de keuken: hoeveel heeft u nodig? | Van Asch',
 'kennisbank-hoofdschakelaar-meterkast': 'Hoofdschakelaar meterkast: waar zit hij? | Van Asch',
 'kennisbank-huurwoning-elektra': 'Elektra huurwoning: wie is verantwoordelijk? | Van Asch',
 'kennisbank-infraroodpanelen': 'Infraroodpanelen aansluiten en elektrisch verwarmen',
 'kennisbank-kabelkleuren': 'Kleuren elektriciteitsdraden: wat betekenen ze?',
 'kennisbank-keuken-groepen-1-fase': 'Inductie op 1 fase: kan dat in uw keuken? | Van Asch',
 'kennisbank-keuken-stopcontact-eiland': 'Stopcontact kookeiland: kan dat en hoe? | Van Asch',
 'kennisbank-keuken-stucwerk-schilderen': 'Stucwerk keuken en schilderwerk vooraf | Van Asch',
 'kennisbank-keuken-voorbereiden-checklist': 'Keuken voorbereiden checklist en planning | Van Asch',
 'kennisbank-koelkast-vriezer-groep': 'Koelkast eigen groep: nodig of niet? | Van Asch',
 'kennisbank-krachtstroom-werkplaats': 'Krachtstroom werkplaats of garage | Van Asch',
 'kennisbank-leidingschema-lezen': 'Leidingschema keuken lezen: zo werkt het | Van Asch',
 'kennisbank-meterkast-eisen': 'Eisen meterkast: waar moet hij aan voldoen? | Van Asch',
 'kennisbank-oven-eigen-groep': 'Oven eigen groep: nodig of niet? | Van Asch',
 'kennisbank-stopcontact-badkamer': 'Stopcontact badkamer: wat mag waar? | Van Asch',
 'kennisbank-storing-bedrijf-stilstand': 'Stroomstoring bedrijf: zo beperkt u stilstand',
 'kennisbank-thermografie-elektra': 'Thermografie verdeelkast: warmte zichtbaar maken',
 'kennisbank-tuinhuis-stroom': 'Stroom naar tuinhuis of schuur aanleggen | Van Asch',
 'kennisbank-wasmachine-droger-eigen-groep': 'Wasmachine eigen groep, en de droger? | Van Asch',
 'kennisbank-salderen-stopt-thuisbatterij': 'Salderen stopt, wat nu? Thuisbatterij na 2027 | Van Asch',
 'kennisbank-zonnepanelen-groepenkast': 'Zonnepanelen en groepenkast: wat is er nodig? | Van Asch',
}
H1 = {
 '': ('<span class="hc-eb">Elektricien in Amersfoort</span>', '<span class="hc-eb">Elektricien Amersfoort</span>'),
 'storingen': 'Storing meterkast oplossen: 24/7 elektricien',
 '3-fase-aansluiting': 'Krachtstroom aansluiten: 3-fase aansluiting aanleggen',
 'verlichting': 'Verlichting aanleggen, binnen en buiten',
 'keuken-elektra-aanleggen': 'Elektra keuken aanleggen: groepen, perilex en stopcontacten',
 'leidingwerk-keuken-verleggen': 'Leidingwerk keuken verleggen',
 'groepenkast-vervangen-amersfoort': 'Meterkast vervangen Amersfoort',
 'elektra-aanleggen-amersfoort': 'Elektra aanleggen Amersfoort',
 'krachtstroom-amersfoort': 'Krachtstroom aanleggen Amersfoort',
 'elektricien-bedrijven-amersfoort': 'Elektricien voor bedrijven Amersfoort',
 'spoed-elektricien-amersfoort': 'Spoed elektricien Amersfoort, 24/7',
 'keuken-voorbereiden-amersfoort': 'Keuken voorbereiden Amersfoort',
 'thuisbatterij-amersfoort': 'Thuisbatterij Amersfoort',
 'salderen-stopt-berekenen': 'Salderen stopt 2027: bereken wat het u kost',
 'thuisbatterij-dynamisch-contract-berekenen': 'Thuisbatterij dynamisch contract: bereken de besparing',
 'tuinverlichting-aanleggen': 'Tuinverlichting aanleggen, ook buitenstopcontacten',
 'groepen-berekenen': 'Groepen berekenen: hoeveel groepen heeft uw meterkast nodig?',
 'stopcontacten': 'Stopcontact verplaatsen of bijplaatsen, ook schakelaars',
 'kennisbank-aardlek-testknop': 'Aardlekschakelaar testen: waarom en hoe vaak?',
 'kennisbank-airco-aansluiten': 'Airco aansluiten: eigen groep en buitenunit',
 'kennisbank-elektra-nieuwbouw-meerwerk': 'Elektra nieuwbouwwoning: aanpassen via meerwerk of later?',
 'kennisbank-elektrische-boiler': 'Elektrische boiler aansluiten, ook een close-in boiler',
 'kennisbank-elektrische-schok': 'Schok van stopcontact of apparaat gehad: wat nu?',
 'kennisbank-hoeveel-groepen-keuken': 'Groepen in de keuken: hoeveel heeft u nodig?',
 'kennisbank-hoofdschakelaar-meterkast': 'Hoofdschakelaar meterkast: waar zit hij en wanneer gebruikt u hem?',
 'kennisbank-huurwoning-elektra': 'Elektra huurwoning: wie is verantwoordelijk?',
 'kennisbank-infraroodpanelen': 'Infraroodpanelen aansluiten en elektrisch verwarmen',
 'kennisbank-kabelkleuren': 'Kleuren elektriciteitsdraden: wat betekenen ze?',
 'kennisbank-keuken-groepen-1-fase': 'Inductie op 1 fase: kan dat in uw keuken?',
 'kennisbank-keuken-stopcontact-eiland': 'Stopcontact kookeiland: kan dat en hoe?',
 'kennisbank-keuken-stucwerk-schilderen': 'Stucwerk keuken en schilderwerk: klaar vóór de keuken komt',
 'kennisbank-keuken-voorbereiden-checklist': 'Keuken voorbereiden checklist en planning',
 'kennisbank-koelkast-vriezer-groep': 'Koelkast eigen groep: nodig of niet? En de vriezer?',
 'kennisbank-krachtstroom-werkplaats': 'Krachtstroom werkplaats of garage: zo pakt u het aan',
 'kennisbank-leidingschema-lezen': 'Leidingschema keuken lezen: zo werkt het',
 'kennisbank-meterkast-eisen': 'Eisen meterkast: waar moet een meterkast aan voldoen?',
 'kennisbank-oven-eigen-groep': 'Oven eigen groep: heeft een oven een eigen groep nodig?',
 'kennisbank-stopcontact-badkamer': 'Stopcontact badkamer: wat mag waar?',
 'kennisbank-storing-bedrijf-stilstand': 'Stroomstoring bedrijf: zo beperkt u stilstand',
 'kennisbank-thermografie-elektra': 'Thermografie verdeelkast: warmte zichtbaar maken',
 'kennisbank-tuinhuis-stroom': 'Stroom naar tuinhuis of schuur',
 'kennisbank-wasmachine-droger-eigen-groep': 'Wasmachine eigen groep: en de droger?',
 'kennisbank-thuisbatterij-subsidie': 'Subsidie thuisbatterij: wat is er wel en niet?',
 'kennisbank-salderen-stopt-thuisbatterij': 'Salderen stopt, wat nu? Thuisbatterij na 2027',
 'kennisbank-zonnepanelen-groepenkast': 'Zonnepanelen en groepenkast: wat is er nodig?',
}
for s in m:  # plaatspagina's: 'Elektricien in X' wordt 'Elektricien X'
    if s.startswith('elektricien-') and s not in H1 and s != 'elektricien-bedrijven-amersfoort':
        h = rd(s); mt = re.search(r'<h1\b[^>]*>Elektricien in ([^<]+)</h1>', h)
        if mt: H1[s] = 'Elektricien ' + mt.group(1)
D = {
 'storingen': 'Storing meterkast? Stroom uitgevallen, aardlek die blijft afslaan of brandlucht: onze elektricien is 24/7 bereikbaar in Amersfoort en omgeving.',
 'beveiliging': 'Alarmsysteem of camerabeveiliging laten plaatsen voor woning of bedrijf. Wij adviseren, installeren en koppelen aan uw telefoon. Vaste prijs vooraf.',
 'salderen-stopt-berekenen': 'Salderen stopt 2027: op 1 januari is het voorbij. Bereken wat dat u kost en hoeveel u terugwint met een thuisbatterij. Gratis rekentool.',
 'kennisbank-groepenkast-warmtepomp': 'Groepenkast en warmtepomp: wat betekent een warmtepomp voor uw groepenkast? Van een eigen groep tot 3-fase en genoeg ruimte.',
 'nen-3140-inspectie': 'NEN 3140-inspectie voor uw bedrijf: wij keuren de elektrische installatie en arbeidsmiddelen, met rapport en advies. Ook Scios Scope 8 en 10.',
 '3-fase-aansluiting': 'Krachtstroom aansluiten: van 1-fase naar 3-fase voor inductie, warmtepomp of werkplaats. Wij regelen groepenkast en netbeheerder. Vaste prijs.',
 'kennisbank-aardlek-testknop': 'Aardlekschakelaar testen: waarom u de testknop met de T af en toe indrukt, hoe vaak en wat u doet als hij niet uitschakelt.',
 'kennisbank-aardlekautomaat-of-aardlekschakelaar': 'Aardlekautomaat of aardlekschakelaar: wat is het verschil, en waarom krijgt een nieuwe groepenkast meestal een aardlekautomaat per groep?',
 'kennisbank-hoofdschakelaar-meterkast': 'Hoofdschakelaar meterkast: waar zit hij, wat doet hij en wanneer zet u hem uit, bijvoorbeeld bij lekkage, brandlucht of klussen.',
 'kennisbank-hoofdzekering-doorgeslagen': 'Hoofdzekering doorgeslagen? Het hele huis zonder stroom terwijl alles in de groepenkast aan staat. Lees hoe dat komt en wie u belt.',
 'kennisbank-keuken-voorbereiden-checklist': 'Keuken voorbereiden checklist: wat moet er vóór de montage gebeuren, in welke volgorde en wie doet wat? Met planning per week.',
 'kennisbank-koelkast-vriezer-groep': 'Koelkast eigen groep: is dat nodig, en geldt het ook voor de vriezer? Kort antwoord, de reden erachter en wanneer u een groep bijplaatst.',
 'kennisbank-krachtstroom-perilex': 'Krachtstroom en perilex: wat betekenen 400 volt, perilex en 3-fase, en wat heeft u nodig om een inductiekookplaat aan te sluiten?',
 'kennisbank-leidingschema-lezen': 'Leidingschema keuken lezen: wat betekenen de symbolen en maten, en hoe controleert u of de aansluitingen op de goede plek komen?',
 'kennisbank-salderen-stopt-thuisbatterij': 'Salderen stopt wat nu? Per 1 januari 2027 is het voorbij. Wat betekent dat voor uw zonnepanelen en wanneer loont een thuisbatterij?',
 'kennisbank-storing-bedrijf-stilstand': 'Stroomstoring bedrijf: stilstand kost geld. Zo beperkt u het risico met een goede installatie, een groepenschema en vast onderhoud.',
 'thuisbatterij-dynamisch-contract-berekenen': 'Thuisbatterij dynamisch contract: bereken wat laden bij lage en gebruiken bij hoge stroomprijzen oplevert, met of zonder zonnepanelen.',
 'sitemap': "Sitemap van vasch.nl: alle pagina's van Van Asch Elektrotechniek op een rij, van diensten en thuisbatterijen tot rekentools en kennisbank.",
}
for s, t in T.items():
    assert 30 <= len(t) <= 60, (s, len(t), t); m[s]['title'] = t
for s, d in D.items():
    assert 70 <= len(d) <= 155, (s, len(d)); m[s]['desc'] = d
for s, new in H1.items():
    h = rd(s)
    if isinstance(new, tuple):
        if new[0] in h: h = h.replace(new[0], new[1], 1)
    else:
        mt = re.search(r'(<h1\b[^>]*>)(.*?)(</h1>)', h, re.S)
        if '<span class="w"' in mt.group(2): continue  # woord-animatie (meterkast-check): apart
        h = h[:mt.start(2)] + new + h[mt.end(2):]
    wr(s, h)

# ---------- 3. omschrijving: zoekwoord vooraan als het ontbreekt ----------
def cap(k): return k[0].upper() + k[1:]
GAP = r'(?:\s+(?:in|de|het|een|voor|van|op|uw|en|bij)\s+|\s+|-)'
for s in m:
    if s == 'bedankt' or s in D: continue
    kw = m[s]['focus']; d = html.unescape(m[s]['desc'])
    if not has(d, kw):
        pat = GAP.join(re.escape(w) for w in re.split(r'[\s-]+', kw))
        mt = re.search(pat, d, re.I)
        if mt: d = d[:mt.start()] + (cap(kw) if mt.start() == 0 else kw) + d[mt.end():]
        else:
            sents = re.split(r'(?<=[?.!])\s+', d)
            rest = ' '.join(sents[1:])
            low = lambda x: x if re.match(r'^[A-Z]{2}|^Van |^NEN', x) else x[:1].lower() + x[1:]
            if len(sents) > 1 and sents[0].endswith('?') and len(rest) >= 50:
                d = f'{cap(kw)}: ' + low(rest)
            else:
                d = f'{cap(kw)}: ' + low(d)
    if len(d) > 155:
        e = d.rstrip('.!? '); cut = max(e.rfind('. '), e.rfind('? '), e.rfind('! '))
        while cut > 0 and cut + 1 > 155:
            e = e[:cut]; cut = max(e.rfind('. '), e.rfind('? '), e.rfind('! '))
        if 110 <= cut + 1 <= 155: d = d[:cut + 1]
        else:
            part = d[:154]; c2 = max(part.rfind(', '), part.rfind(' en '), part.rfind(' of '))
            d = (part[:c2] if c2 > 100 else part.rsplit(' ', 1)[0]).rstrip(',;:- ')
            while d.split()[-1].lower() in {'met','te','een','de','het','en','of','van','voor','bij','aan','in','op','zodat','u','hoe','wat'}:
                d = d.rsplit(' ', 1)[0].rstrip(',;:- ')
            d += '.'
    if len(d) < 70: d += ' Vaste prijs vooraf, storingen 24/7.'
    m[s]['desc'] = d

# ---------- 4. tussenkop (H2) met het zoekwoord ----------
H2 = {
 '': ('>Elektricien in Amersfoort en omgeving</h2>', '>Elektricien Amersfoort en omgeving</h2>'),
 'storingen': ('>Veelgestelde vragen over storingen</h2>', '>Veelgestelde vragen bij een storing meterkast</h2>'),
 'keuken-elektra-aanleggen': ('>Welke elektra wij in uw keuken aanleggen</h2>', '>Elektra keuken aanleggen: wat wij doen</h2>'),
 'leidingwerk-keuken-verleggen': ('>Wat verleggen wij?</h2>', '>Leidingwerk keuken verleggen: wat wij doen</h2>'),
 'verlichting': ('>Veelgestelde vragen</h2>', '>Veelgestelde vragen over verlichting aanleggen</h2>'),
 'groepen-berekenen': ('>Zo rekenen wij hoeveel groepen uw meterkast nodig heeft</h2>', '>Zo werkt groepen berekenen</h2>'),
 'salderen-stopt-berekenen': ('>Zo rekenen wij: wat kost het dat salderen stopt in 2027?</h2>', '>Zo rekenen wij: salderen stopt 2027</h2>'),
 'thuisbatterij-dynamisch-contract-berekenen': ('>Thuisbatterij met dynamisch contract, ook zonder zonnepanelen</h2>', '>Thuisbatterij dynamisch contract, ook zonder zonnepanelen</h2>'),
 'thuisbatterij-terugverdientijd-berekenen': ('>Zo berekenen wij de terugverdientijd van uw thuisbatterij</h2>', '>Terugverdientijd thuisbatterij berekenen: zo rekenen wij</h2>'),
 'ampere-berekenen': ('>Zo berekenen wij de ampère</h2>', '>Ampère berekenen: zo rekenen wij</h2>'),
 'thuisbatterij-keuzehulp': ('>Liever zelf samenstellen?</h2>', '>Liever zelf samenstellen dan de keuzehulp thuisbatterij?</h2>'),
 'keuken-check': ('>Groepen in de keuken</h2>', '>Hoeveel groepen in de keuken?</h2>'),
 'meterkast-check': ('>Gratis offerte aanvragen</h2>', '>Na de meterkast-check: gratis offerte aanvragen</h2>'),
 'nieuwbouw-renovatie': ('>Zo werken wij</h2>', '>Zo werken wij als elektricien voor aannemers</h2>'),
 'kennisbank': ('>Hulp nodig van een elektricien?</h2>', '>Niet gevonden in de kennisbank elektra?</h2>'),
}
GEN = ['Wat wij doen in ', 'Uitleg en veelgestelde vragen', 'Veelgestelde vragen', 'Elektricien in uw wijk', 'Advies of een offerte?']
for s in m:
    if s == 'bedankt': continue
    kw = m[s]['focus']; h = rd(s)
    h2s = [text(x) for x in re.findall(r'<h2\b[^>]*>(.*?)</h2>', h, re.S)]
    if any(has(x, kw) for x in h2s): continue
    if s in H2 and H2[s][0] in h:
        h = h.replace(H2[s][0], H2[s][1], 1); wr(s, h); continue
    done = False
    for g in GEN:
        if g == 'Wat wij doen in ':
            mt = re.search(r'>Wat wij doen in ([^<]+)</h2>', h)
            if mt: h = h[:mt.start()] + f'>{cap(kw)}: wat wij doen</h2>' + h[mt.end():]; wr(s, h); done = True; break
            continue
        if f'>{g}</h2>' in h:
            new = {'Uitleg en veelgestelde vragen': f'Uitleg en vragen over {kw}', 'Veelgestelde vragen': f'Veelgestelde vragen over {kw}',
                   'Elektricien in uw wijk': f'{cap(kw)} in uw wijk', 'Advies of een offerte?': f'{cap(kw)}: advies of een offerte?'}[g]
            h = h.replace(f'>{g}</h2>', f'>{new}</h2>', 1); wr(s, h); done = True; break
    if done: continue
    if '<article class="lf-a">' in h:  # kennisbank: afsluitende tussenkop met hulpaanbod
        i = h.index('</article>', h.index('<article class="lf-a">'))
        blok = (f'<h2 id="hulp">{cap(kw)}: hulp nodig?</h2><p>Twijfelt u, of laat u het liever door een vakman doen? '
                f'Stuur ons een foto of <a href="{{{{U}}}}/offerte/">vraag een vrijblijvende offerte aan</a>. Wij werken in Amersfoort en heel Midden-Nederland.</p>')
        h = h[:i] + blok + h[i:]; wr(s, h)
    else:
        print('H2 handmatig nodig:', s)

# ---------- 5. alt-tekst met zoekwoord; kennisbank en pagina's zonder foto krijgen een eigen werkfoto ----------
from PIL import Image
def foto(kw, s):
    k = (kw + ' ' + s).lower()
    R = [(r'thuisbatterij|thuisaccu|salder|sigenergy|enphase|dyness|solis|pylontech|kwh|noodstroom|dynamisch|terugverdien|subsidie|stekkerbatterij|terugleverkosten', 'p/thuisbatterij-sigenergy-1.webp'),
         (r'leidingschema|water|afvoer|spoelbak|kokendwater|vaatwasser', 'p/keuken-leidingen.webp'),
         (r'stucwerk|schilder|sloop|slopen', 'p/keuken-sloop.webp'),
         (r'keuken|kookplaat|inductie|perilex|kookgroep|oven|afzuigkap|kookeiland|koelkast|levertijd', 'p/keuken-nieuw-kookplaat.webp'),
         (r'verlichting|spots|lamp|flikker|dimmer|led', 'p/verlichting-hal.webp'),
         (r'tuin|buiten|schuur|garage|oprit', 'p/verbouwing-aanbouw-elektra.webp'),
         (r'aanbouw|zolder|renovatie|verbouw|nieuwbouw|meerwerk|bedrading|oud huis|jaren', 'p/renovatie-leidingen.webp'),
         (r'vve|tussenmeter|huurwoning|netbeheerder', 'p/tussenmeters-vve.webp'),
         (r'bedrijf|nen 3140|scios|scope|noodverlichting|thermografie|werkplaats|stilstand|verdeelkast', 'p/verdeelkast-bedrijf.webp'),
         (r'alarm|camera|intercom|rookmelder|beveilig', 'woning-avond.webp'),
         (r'krachtstroom|fase|aansluiting|verzwaren|warmtepomp|airco|boiler|infrarood|zonnepanelen|laadpaal', 'p/groepenkast-abb-krachtgroep.webp'),
         (r'aardlek|aarding|aardpen|schok|kortsluiting|storing|stroomstoring|zekering|hoofdschakelaar', 'p/groepenkast-abb-detail.webp'),
         (r'stopcontact|schakelaar|kabel|draden|netwerk|usb', 'p/groepenkast-schneider-8.webp')]
    for pat, f in R:
        if re.search(pat, k): return f
    return 'p/groepenkast-nieuw-3fase.webp'
def fig(kw, s, h):
    f = foto(kw, s); w, hh = Image.open(os.path.join(IMG, f)).size
    title = text(re.search(r'<h1\b[^>]*>(.*?)</h1>', h, re.S).group(1)) if '<h1' in h else kw
    return (f'<figure class="seo-fig"><img src="{{{{T}}}}/img/{f}" alt="{cap(kw)}: eigen werk van Van Asch Elektrotechniek" '
            f'width="{w}" height="{hh}" loading="lazy" decoding="async"><figcaption>Eigen werk van Van Asch Elektrotechniek</figcaption></figure>')
n_fig = n_alt = 0
for s in m:
    if s == 'bedankt': continue
    kw = m[s]['focus']; h = rd(s)
    alts = re.findall(r'<img\b[^>]*\balt="([^"]*)"', h)
    if any(has(a, kw) for a in alts) or 'class="seo-fig"' in h: continue
    mt = re.search(r'<img\b[^>]*\balt="([^"]*)"', h)
    if mt and '<article class="lf-a">' not in h:
        old = mt.group(1)
        PROPER = ('Van ', 'Sigenergy', 'ABB', 'Hager', 'Zaptec', 'Dyness', 'KSTAR', 'Enphase', 'Solis', 'Pylontech', 'NEN', 'VvE', 'Amersfoort', 'Schneider')
        o2 = old if old.startswith(PROPER) or old[:2].isupper() else (old[:1].lower() + old[1:])
        h = h[:mt.start(1)] + (f'{cap(kw)}: {o2}' if old else cap(kw)) + h[mt.end(1):]; wr(s, h); n_alt += 1; continue
    if '<article class="lf-a">' in h:  # na de eerste alinea/lijst van het artikel
        a = h.index('<article class="lf-a">'); e = re.search(r'</(p|ul|ol)>', h[a:])
        i = a + e.end(); h = h[:i] + fig(kw, s, h) + h[i:]; wr(s, h); n_fig += 1
    else:  # pagina zonder foto: foto onder de eerste sectie
        i = h.index('</section>') + len('</section>')
        h = h[:i] + '<div class="c seo-figw">' + fig(kw, s, h) + '</div>' + h[i:]; wr(s, h); n_fig += 1

# ---------- 6. kleine aanvullingen ----------
s = 'diensten'; h = rd(s)
if 'id="over-diensten"' not in h:
    blok = ('<section class="x-sec x-sec--tight" id="over-diensten"><div class="c"><h2>Alle diensten van uw elektricien</h2>'
            '<p>Van Asch Elektrotechniek is een gecertificeerd elektrotechnisch installatiebedrijf uit Amersfoort. Wij werken voor particulieren, bedrijven, VvE\'s en aannemers in heel Midden-Nederland. '
            'Bij woningen vervangen en breiden wij groepenkasten uit, leggen wij krachtstroom, kookgroepen en nieuwe elektra aan, en sluiten wij warmtepompen, zonnepanelen en thuisbatterijen aan. '
            'Voor een nieuwe keuken doen wij het hele voorwerk: slopen, elektra, water en afvoer, stucwerk en schilderwerk. Voor bedrijven verzorgen wij installaties, NEN 3140-inspecties en technisch beheer en onderhoud.</p>'
            '<p>Elke klus begint met een duidelijke vaste prijs vooraf, na een opname of op basis van foto\'s. U heeft één aanspreekpunt en onze eigen monteurs voeren het werk uit volgens NEN 1010 en NEN 3140. '
            'Bij een storing zijn wij 24 uur per dag bereikbaar op 033 202 24 55. Twijfelt u welke dienst u nodig heeft? Bel ons of stuur een foto van uw meterkast, dan denken wij met u mee.</p></div></section>')
    i = h.rfind('</section>') + len('</section>'); h = h[:i] + blok + h[i:]; wr(s, h)
if not m['sitemap'].get('ld'):
    m['sitemap']['ld'] = json.dumps({'@context': 'https://schema.org', '@type': 'WebPage', 'name': 'Sitemap', 'url': '{{U}}/sitemap/'}, ensure_ascii=False)
s = 'sitemap'; h = rd(s)
if '>Sitemap: diensten<' not in h and '>Diensten</h2>' in h: h = h.replace('>Diensten</h2>', '>Sitemap: diensten</h2>', 1); wr(s, h)
s = 'projecten'; h = rd(s)
if 'id="pj-intro"' not in h:
    i = h.index('</section>') + len('</section>')
    h = h[:i] + ('<section class="x-sec x-sec--tight" id="pj-intro"><div class="c"><h2>Recente projecten in Amersfoort en omgeving</h2><p>Een greep uit ons eigen werk: '
                 'nieuwe groepenkasten, keukens die wij van sloop tot schilderwerk voorbereidden, verlichting, thuisbatterijen en installaties voor bedrijven. Alle foto\'s zijn van onze eigen monteurs.</p></div></section>') + h[i:]
    wr(s, h)
EXTRA = {
 'beveiliging': ('Welk alarmsysteem past bij u?', 'Een alarmsysteem voor een woning is meestal draadloos: een centrale, bewegingsmelders, deur- en raamcontacten en een sirene, die u met een app op uw telefoon bedient. Voor een bedrijfspand kiest u vaak een bedraad systeem met doormelding naar een meldkamer, eventueel met camerabeveiliging en toegangscontrole. Wij kijken eerst samen naar uw pand, uw gewoonten en wat de verzekeraar vraagt. Daarna adviseren wij een systeem dat past, plaatsen wij alles netjes en leggen wij uit hoe u het gebruikt. Camera\'s plaatsen wij zo dat u ziet wat nodig is, zonder de buren in beeld. U krijgt vooraf een vaste prijs en weet precies wat er geplaatst wordt.'),
 'groepen-berekenen': ('Groepen berekenen in de praktijk', 'Bij groepen berekenen tellen wij niet alleen het aantal ruimtes, maar vooral de zware apparaten. Een inductiekookplaat, oven, vaatwasser, wasmachine, droger, warmtepomp, airco en laadpaal krijgen elk een eigen groep. Voor verlichting en stopcontacten rekenen wij met meerdere ruimtes per groep, zolang de belasting laag blijft. Een gemiddelde woning komt zo al snel op acht tot twaalf groepen, met ruimte over voor later. Twijfelt u of uw huidige groepenkast genoeg groepen heeft? Stuur ons een foto van uw meterkast en een lijst van uw apparaten, dan rekenen wij het voor u na en vertellen wij of uitbreiden kan of vervangen slimmer is.'),
}
for s, (kop, tekst) in EXTRA.items():
    h = rd(s)
    if f'>{kop}</h2>' in h: continue
    i = h.rfind('</section>') + len('</section>')
    j = h.rfind('</section>', 0, i - 12); j = h.rfind('</section>', 0, j) if False else j
    blok = f'<section class="x-sec x-sec--tight"><div class="c"><h2>{kop}</h2><p>{tekst}</p></div></section>'
    k = h.find('<section', h.find('</section>') + 10)
    h = h[:k] + blok + h[k:] if k > 0 else h + blok
    wr(s, h)
s = 'projecten'; h = rd(s)
if 'pj-intro' in h and 'seo-fig' not in h[h.index('pj-intro'):h.index('pj-intro') + 2000]:
    w, hh = Image.open(os.path.join(IMG, 'p/groepenkast-uitgebreid.webp')).size
    h = h.replace('Alle foto\'s zijn van onze eigen monteurs.</p>', 'Alle foto\'s zijn van onze eigen monteurs.</p>' + f'<figure class="seo-fig"><img src="{{{{T}}}}/img/p/groepenkast-uitgebreid.webp" alt="Projecten van Van Asch Elektrotechniek: uitgebreide groepenkast" width="{w}" height="{hh}" loading="lazy" decoding="async"><figcaption>Eigen werk van Van Asch Elektrotechniek</figcaption></figure>', 1)
    wr(s, h)
s = 'privacyverklaring'; h = rd(s)
if '>Wie wij zijn</h2>' in h: h = h.replace('>Wie wij zijn</h2>', '>Wie wij zijn en waarom deze privacyverklaring</h2>', 1); wr(s, h)

json.dump(m, open(MP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
CS = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'assets', 'style.css'); c = open(CS, encoding='utf-8').read()
if '/* seofig */' not in c:
    c = c.rstrip('\n') + ('\n/* seofig */.seo-fig{margin:22px 0 26px}.seo-fig img{width:100%;height:auto;max-height:360px;object-fit:cover;border-radius:12px;display:block}'
                          '.seo-fig figcaption{font-size:13px;color:#5d6b66;margin-top:8px}.seo-figw{margin-top:24px;margin-bottom:0}.seo-figw .seo-fig img{max-height:300px}\n')
    open(CS, 'w', encoding='utf-8').write(c)
print('ok foto\'s toegevoegd:', n_fig, 'alt aangepast:', n_alt)
