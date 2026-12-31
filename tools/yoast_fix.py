"""Yoast: alle SEO-punten groen. Per pagina: focus/titel/omschrijving, koppen met het zoekwoord, eerste alinea,
uitgaande bron en het afschermen van rekentool-onderdelen voor de analyse (<!--yx-->).
Draai na tools/tb_seo3.py. Idempotent: een vervanging die al gedaan is, wordt overgeslagen."""
import json, os, re, sys
R = os.path.dirname(os.path.abspath(__file__))
C = os.path.join(R, '..', 'vasch-site', 'content')
M = os.path.join(C, 'manifest.json')
m = json.load(open(M))

def rd(slug): return open(os.path.join(C, (slug or 'index') + '.html')).read()
def wr(slug, s): open(os.path.join(C, (slug or 'index') + '.html'), 'w').write(s)

def heading(s, old, new, nth=None):
    """Vervang de tekst van een h2/h3 met exact deze tekst."""
    pat = re.compile(r'(<(h[23])\b[^>]*>)' + re.escape(old) + r'(</\2>)')
    hits = list(pat.finditer(s))
    if not hits:
        if re.search(r'<h[23]\b[^>]*>' + re.escape(new) + r'</h[23]>', s): return s
        raise SystemExit(f'kop niet gevonden: {old}')
    for i, h in reversed(list(enumerate(hits))):
        if nth is None or i == nth:
            s = s[:h.start()] + h.group(1) + new + h.group(3) + s[h.end():]
    return s

def rep(s, old, new):
    if new in s: return s
    if old in s: return s.replace(old, new, 1)
    raise SystemExit(f'tekst niet gevonden: {old[:80]}')

def wrap_div(s, start):
    """Zet <!--yx--> ... <!--/yx--> om het element dat begint met `start` (gebalanceerde divs/sections)."""
    i = s.find(start)
    if i < 0: raise SystemExit(f'blok niet gevonden: {start}')
    if s[max(0, i - 8):i] == '<!--yx-->': return s
    tag = re.match(r'<(\w+)', start).group(1)
    depth, j = 0, i
    for t in re.finditer(r'<(/?)' + tag + r'\b[^>]*>', s[i:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            j = i + t.end(); break
    return s[:i] + '<!--yx-->' + s[i:j] + '<!--/yx-->' + s[j:]

def meta(slug, **kw):
    for k, v in kw.items(): m[slug][k] = v

EXT = {
 'salderen': ('https://www.rijksoverheid.nl/onderwerpen/energie-thuis/salderingsregeling', 'Rijksoverheid over het einde van de salderingsregeling'),
 'enphase': ('https://enphase.com/nl-nl', 'de website van Enphase'),
 'sigenergy': ('https://www.sigenergy.com/', 'de website van Sigenergy'),
 'stedin': ('https://www.stedin.net/', 'netbeheerder Stedin'),
}
def ext(key, text=None):
    u, t = EXT[key]
    return f'<a href="{u}" target="_blank" rel="noopener">{text or t}</a>'

# ---------------- thuisbatterij (hub) ----------------
s = rd('thuisbatterij')
meta('thuisbatterij', focus='thuisbatterij')
s = rep(s, 'Per 1 januari 2027 is de salderingsregeling afgeschaft: teruggeleverde stroom mag u dan niet meer wegstrepen tegen uw verbruik',
        'Per 1 januari 2027 is de salderingsregeling afgeschaft (zie ' + ext('salderen', 'de uitleg van de Rijksoverheid') + '): teruggeleverde stroom mag u dan niet meer wegstrepen tegen uw verbruik')
wr('thuisbatterij', s)

# ---------------- kosten ----------------
s = rd('thuisbatterij-kosten')
meta('thuisbatterij-kosten', focus='thuisbatterij kosten',
     title='Thuisbatterij kosten: wat kost een thuisbatterij? | Van Asch',
     desc='Thuisbatterij kosten inclusief installatie: indicaties voor 5, 10, 15 en 20 kWh, de prijs per kWh, btw en subsidie. U betaalt pas na installatie.')
s = rep(s, 'Wat kost een thuisbatterij inclusief installatie? Hier ziet u de indicaties per capaciteit,',
        'Wat kost een thuisbatterij inclusief installatie? Hier ziet u de kosten van een thuisbatterij per capaciteit,')
s = heading(s, 'Wat kost een thuisbatterij?', 'Thuisbatterij kosten per capaciteit')
s = rep(s, '<h1>Wat kost een thuisbatterij?</h1>', '<h1>Thuisbatterij kosten: wat kost een thuisbatterij?</h1>')
s = rep(s, 'alt="Wat kost een thuisbatterij: Sigenergy-thuisbatterij geïnstalleerd door Van Asch"', 'alt="Thuisbatterij kosten: Sigenergy-thuisbatterij geïnstalleerd door Van Asch"')
s = heading(s, 'Prijs per kWh en per formaat', 'Kosten van een thuisbatterij per kWh en per formaat')
s = heading(s, 'Wat kost een thuisbatterij van 5 kWh?', 'Thuisbatterij van 5 kWh: de kosten')
s = heading(s, 'Wat kost een thuisbatterij van 10 kWh?', 'Thuisbatterij van 10 kWh: de kosten')
s = heading(s, 'Wat kost een thuisbatterij van 15 of 20 kWh?', 'Thuisbatterij van 15 of 20 kWh: de kosten')
s = heading(s, 'Wat kost de installatie?', 'Kosten voor het installeren van de thuisbatterij')
s = heading(s, 'Wat helpt wel om de kosten laag te houden?', 'Zo houdt u de kosten van uw thuisbatterij laag')
s = heading(s, 'Wat kost een thuisbatterij inclusief installatie?', 'Wat zijn de kosten van een thuisbatterij inclusief installatie?')
wr('thuisbatterij-kosten', s)

# ---------------- merken ----------------
s = rd('thuisbatterij-merken')
s = heading(s, 'Enphase thuisbatterij (IQ Battery 5P)', 'Thuisbatterij merken: Enphase IQ Battery 5P')
s = heading(s, 'Sigenergy thuisbatterij: zo zit hij in elkaar', 'Thuisbatterij merken: Sigenergy, zo zit hij in elkaar')
s = heading(s, 'Installatie door Van Asch', 'Installatie van alle thuisbatterij merken door Van Asch')
s = heading(s, 'Welke thuisbatterij is de beste?', 'Welke thuisbatterij merken zijn het beste?')
s = heading(s, 'Welk merk thuisbatterij past bij mijn zonnepanelen?', 'Welke thuisbatterij merken passen bij mijn zonnepanelen?')
s = heading(s, 'Installeren jullie ook stekkerbatterijen?', 'Installeren jullie naast deze thuisbatterij merken ook stekkerbatterijen?')
s = rep(s, 'Bovendien zijn de cellen van lithium-ijzerfosfaat (LFP).</p>',
        'Bovendien zijn de cellen van lithium-ijzerfosfaat (LFP). De technische gegevens vindt u op ' + ext('enphase') + '.</p>')
wr('thuisbatterij-merken', s)

# ---------------- configurator ----------------
s = rd('thuisbatterij-configurator')
s = wrap_div(s, '<div class="sgc-g">')
s = rep(s, 'Daarna maken wij er een vaste prijs van.', 'Daarna maken wij er een vaste prijs van. Meer over de techniek leest u op ' + ext('sigenergy') + '.')
uit = ('<section class="x-sec tb4-sec" id="zo-werkt-de-configurator"><div class="c tb4"><div class="tb4-h"><p class="eyebrow">Uitleg</p>'
       '<h2>Zo werkt de thuisbatterij configurator</h2></div><div class="tb4-b">'
       '<p>In de configurator kiest u eerst het merk. Daarna geeft u aan met hoeveel personen u bent en of er een elektrische auto of warmtepomp is. '
       'Vervolgens stapelt u modules tot de batterij groot genoeg is. U ziet meteen hoeveel van de avond en nacht hij dekt, in de zomer en in de winter.</p>'
       '<h3 id="vermogen">Capaciteit en vermogen</h3>'
       '<p>Capaciteit is hoeveel stroom de batterij opslaat, in kWh. Vermogen is hoeveel hij tegelijk kan leveren, in kW. '
       'Daarom ziet u ook welke apparaten tegelijk op de batterij kunnen draaien, zoals de kookplaat, de wasmachine of de laadpaal.</p>'
       '<h3 id="na-de-configurator">Na de configurator: een vaste prijs</h3>'
       '<p>Bent u klaar, dan stuurt u uw keuze met één klik naar ons. Wij bekijken uw meterkast en de plek van de batterij en sturen een offerte met een vaste prijs. '
       'U betaalt pas als de batterij is geïnstalleerd en alles werkt. Twijfelt u over het formaat? Gebruik dan liever de '
       '<a href="{{U}}/thuisbatterij-keuzehulp/">keuzehulp thuisbatterij</a>, of reken uit <a href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">wat de batterij u oplevert</a>.</p>'
       '</div></div></section>\n')
s = rep(s, '<section class="rv-mini">', uit + '<section class="rv-mini">')
wr('thuisbatterij-configurator', s)

wr_list = []
# ---------------- keuzehulp ----------------
s = rd('thuisbatterij-keuzehulp')
s = wrap_div(s, '<div class="sgc-g">')
s = rep(s, '<span class="tbw-cnt">1/6</span>', '<!--yx--><span class="tbw-cnt">1/6</span><!--/yx-->')
s = wrap_div(s, '<div class="tbw-card"')
s = wrap_div(s, '<div class="tbw-vis"')
s = wrap_div(s, '<div class="tbs">')
s = rep(s, '<div class="tbw-big">', '<p class="tbw-big">')
s = rep(s, '<span class="w" style="--i:6">u?</span></span></div>', '<span class="w" style="--i:6">u?</span></span></p>')
s = rep(s, '<p class="tbw-big">', '<!--yx--><p class="tbw-big">')
s = rep(s, '<span class="w" style="--i:6">u?</span></span></p>', '<span class="w" style="--i:6">u?</span></span></p><!--/yx-->')
s = rep(s, '<p class="tbw-lead">Beantwoord 6 korte vragen.', '<p class="tbw-lead">Met deze keuzehulp voor uw thuisbatterij beantwoordt u 6 korte vragen.')
s = heading(s, 'Is de uitkomst van de keuzehulp een offerte?', 'Is de uitkomst van de keuzehulp thuisbatterij een offerte?')
s = rep(s, 'en sturen een offerte met een vaste prijs vooraf.', 'en sturen een offerte met een vaste prijs vooraf. Waarom zelf opslaan nu meer oplevert, leest u bij ' + ext('salderen', 'de Rijksoverheid over het einde van salderen') + '.')
wr('thuisbatterij-keuzehulp', s)

# ---------------- terugverdientijd ----------------
s = rd('thuisbatterij-terugverdientijd-berekenen')
meta('thuisbatterij-terugverdientijd-berekenen', focus='terugverdientijd thuisbatterij')
s = rep(s, 'met een dynamisch contract en slim handelen op de stroommarkt verdient zichzelf een stuk sneller terug dan veel mensen denken.',
        'met een dynamisch contract en slim handelen op de stroommarkt verdient zichzelf een stuk sneller terug dan veel mensen denken. Bereken hier de terugverdientijd van uw thuisbatterij.')
for a, b in [
    ('Wat maakt de terugverdientijd korter of langer?', 'Wat maakt de terugverdientijd van een thuisbatterij korter of langer?'),
    ('Wanneer is een thuisbatterij rendabel?', 'Wanneer is de terugverdientijd van een thuisbatterij kort?'),
    ('Einde salderen 2027: wat kost het u?', 'Einde salderen 2027 en de terugverdientijd van uw thuisbatterij'),
    ('Slim handelen op de EPEX-stroommarkt', 'Slim handelen op de EPEX-markt: kortere terugverdientijd voor uw thuisbatterij'),
    ('Zo rekenen wij', 'Zo rekenen wij de terugverdientijd van de thuisbatterij uit'),
    ('Waarom verdien ik een batterij pas terug na 2027?', 'Waarom wordt de terugverdientijd van een thuisbatterij pas na 2027 kort?'),
    ('Telt de stijging van de stroomprijs mee?', 'Telt de stijging van de stroomprijs mee in de terugverdientijd van de thuisbatterij?'),
    ('Wat levert een thuisbatterij met een dynamisch contract op?', 'Wat doet een dynamisch contract met de terugverdientijd van een thuisbatterij?'),
]:
    s = heading(s, a, b)
s = rep(s, '<p class="x-lead">Per 1 januari 2027 is salderen afgeschaft.', '<p class="x-lead">Per 1 januari 2027 is salderen afgeschaft (lees ' + ext('salderen', 'de uitleg van de Rijksoverheid') + ').')
wr('thuisbatterij-terugverdientijd-berekenen', s)

# ---------------- amersfoort ----------------
s = rd('thuisbatterij-amersfoort')
for a, b in [
    ('Merken waarmee wij werken', 'Thuisbatterij merken die wij in Amersfoort installeren'),
    ('Past uw meterkast bij een thuisbatterij?', 'Past uw meterkast in Amersfoort bij een thuisbatterij?'),
    ('Installatie in Amersfoort', 'Installatie van uw thuisbatterij in Amersfoort'),
    ('Hoe lang duurt de installatie?', 'Hoe lang duurt het plaatsen van een thuisbatterij in Amersfoort?'),
    ('Wie installeert thuisbatterijen in Amersfoort?', 'Wie installeert een thuisbatterij in Amersfoort?'),
]:
    s = heading(s, a, b)
wr('thuisbatterij-amersfoort', s)

# ---------------- homepage ----------------
s = rd('')
s = rep(s, '<p class="nw-lbl">Elektrotechniek Amersfoort</p>', '<!--yx--><p class="nw-lbl">Elektrotechniek Amersfoort</p><!--/yx-->')
s = rep(s, 'is een gecertificeerd elektrotechnisch installatiebedrijf uit Amersfoort, voor heel Midden-Nederland.',
        'is een gecertificeerd elektrotechnisch installatiebedrijf en uw elektricien in Amersfoort, voor heel Midden-Nederland.')
s = heading(s, 'Alle elektrotechniek onder één dak', 'Uw elektricien in Amersfoort voor alle elektrotechniek')
s = rep(s, '<h2>Echte vakmensen.<br>Gewoon uit<br>Amersfoort.</h2>', '<h2>Echte vakmensen.<br>Uw elektricien<br>uit Amersfoort.</h2>')
wr('', s)


# ---------------- focus-zoekwoorden die beter passen bij de pagina (Yoast) ----------------
FOCUS = {
 'kennisbank-aardlek-slaat-af': 'aardlekschakelaar', 'kennisbank-aardlek-testknop': 'aardlekschakelaar', 'kennisbank-airco-aansluiten': 'airco',
 'kennisbank-alarmsysteem-kiezen': 'alarmsysteem', 'kennisbank-asbest-in-meterkast': 'asbest', 'kennisbank-bedrijfspand-elektra-huren': 'bedrijfspand',
 'kennisbank-camera-ophangen-regels': 'beveiligingscamera', 'kennisbank-elektra-badkamer-verbouwen': 'badkamer', 'kennisbank-elektra-zolder': 'zolder',
 'kennisbank-elektrische-boiler': 'elektrische boiler', 'kennisbank-hoofdschakelaar-meterkast': 'hoofdschakelaar', 'kennisbank-inbouwspots-plaatsen': 'inbouwspots',
 'kennisbank-infraroodpanelen': 'infraroodpanelen', 'kennisbank-kokendwaterkraan-aansluiten': 'kokendwaterkraan', 'kennisbank-krachtstroom-werkplaats': 'krachtstroom',
 'kennisbank-led-dimmer-kiezen': 'dimmer', 'kennisbank-leidingschema-lezen': 'leidingschema', 'kennisbank-meterkast-vol': 'meterkast',
 'kennisbank-nen-3140-verplicht': 'NEN 3140-inspectie', 'kennisbank-netwerkkabel-aanleggen': 'netwerkkabel', 'kennisbank-oven-eigen-groep': 'oven',
 'kennisbank-rookmelders-verplicht': 'rookmelders', 'kennisbank-scios-scope-8-10': 'Scios', 'kennisbank-stroomstoring-wat-te-doen': 'stroomstoring',
 'kennisbank-thermografie-elektra': 'thermografie', 'kennisbank-tussenmeter': 'tussenmeter', 'kennisbank-vaatwasser-aansluiten': 'vaatwasser',
 'kennisbank-wasmachine-droger-eigen-groep': 'wasmachine', 'meterkast-check': 'meterkast', 'storingen': 'storing', 'verlichting': 'verlichting',
 'aardlekschakelaar-vervangen': 'aardlekschakelaar', 'tuinverlichting-aanleggen': 'tuinverlichting', 'warmtepomp-aansluiten': 'warmtepomp',
 'zonnepanelen-aansluiten': 'zonnepanelen', 'ampere-berekenen': 'ampère', 'beveiliging': 'alarmsysteem', 'kennisbank-groepenkast-merk': 'groepenkast',
}
for k, v in FOCUS.items(): meta(k, focus=v)

# ---------------- uitgaande bron op pagina's zonder externe link ----------------
SRC = {
 'iplo': ('https://iplo.nl/regelgeving/regels-voor-activiteiten/technische-bouwactiviteit/nieuwbouw/rijksregels/installaties-gas-elektra/', 'de rijksregels voor elektrische installaties (IPLO)'),
 'asbest': ('https://iplo.nl/thema/asbest/asbestwegwijzer/binnen-huis/', 'de asbestwegwijzer van de overheid'),
 'mc': ('https://www.milieucentraal.nl/energie-besparen/', 'Milieu Centraal over energie besparen'),
 'mcbat': ('https://www.milieucentraal.nl/energie-besparen/zonnepanelen/thuisbatterij-zonne-energie-opslaan/', 'Milieu Centraal over zonnestroom opslaan'),
 'salderen': ('https://www.rijksoverheid.nl/onderwerpen/energie-thuis/salderingsregeling', 'de Rijksoverheid over het einde van salderen'),
 'stedin': ('https://www.stedin.net/', 'netbeheerder Stedin'),
 'laad': ('https://laadpuntsnel.nl/', 'ons zusterbedrijf Laadpuntsnel'),
 'cb': ('https://www.consumentenbond.nl/inductiekookplaat/op-gas-of-elektrisch-koken', 'de Consumentenbond over elektrisch koken'),
 'ap': ('https://www.autoriteitpersoonsgegevens.nl/', 'de Autoriteit Persoonsgegevens'),
 'kvk': ('https://www.kvk.nl/', 'de Kamer van Koophandel'),
 'rv': ('https://g.page/r/CUSOZhNLhjOJEBE', 'onze Google-reviews'),
}
RULES = [
 (('asbest',), 'asbest'), (('laadpaal',), 'laad'), (('zonnepanelen',), 'salderen'),
 (('slimme-meter', 'sluipverbruik', 'infrarood', 'warmtepomp', 'boiler', 'airco', 'vloerverwarming'), 'mc'),
 (('aansluiting-verzwaren', '1-fase', 'netbeheerder', 'hoofdzekering', 'stroomstoring', 'storing-bedrijf', 'krachtstroom', 'tussenmeter', 'ampere'), 'stedin'),
 (('afzuigkap', 'oven', 'keuken', 'leidingwerk', 'kokendwater', 'koelkast'), 'cb'),
 (('camera', 'video-intercom', 'privacy'), 'ap'), (('algemene-voorwaarden',), 'kvk'), (('projecten', 'sitemap', 'werkgebied'), 'rv'),
]
def src_for(slug):
    for keys, k in RULES:
        if any(x in slug for x in keys): return SRC[k]
    return SRC['iplo']
def lead(u, a, short=False):
    if u == SRC['rv'][0]: return f'Wat klanten over ons werk zeggen, leest u in {a}.'
    if u == SRC['kvk'][0]: return f'Van Asch Elektrotechniek staat ingeschreven bij {a}.'
    if u == SRC['laad'][0]: return f'Een laadpaal installeren wij via {a}.'
    return f'Meer achtergrond: {a}.' if short else f'Meer achtergrond leest u bij {a}.'
def add_source(slug):
    s = rd(slug)
    if any(u in s for u, _ in SRC.values()) and slug not in ('elektricien-hoevelaken',): pass
    u, t = src_for(slug)
    a = f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
    if u in s: return
    if '<div class="kb-auth"' in s:
        s = s.replace('<div class="kb-auth"', f'<p class="kb-bron">{lead(u, a, True)}</p><div class="kb-auth"', 1)
    else:
        i = s.find('</section>')  # einde hero
        k = -1
        for mm in re.finditer(r'<p>((?:(?!</p>).)*?)</p>', s[i:], re.S):
            if len(re.sub(r'<[^>]+>', '', mm.group(1))) > 80:
                k = i + mm.end() - 4; break
        if k < 0:
            j = s.find('</section>', i + 10)
            s = s[:j] + f'<div class="c"><p class="kb-bron">{lead(u, a, True)}</p></div>' + s[j:]
        else: s = s[:k] + ' ' + lead(u, a) + s[k:]
    wr(slug, s)
EXT_PAGES = os.environ.get('EXT_PAGES', '').split() or ['ampere-berekenen', 'elektricien-baarn', 'elektricien-barneveld', 'elektricien-bunnik', 'elektricien-bunschoten-spakenburg', 'elektricien-de-bilt', 'elektricien-eemnes', 'elektricien-hilversum', 'elektricien-hoevelaken', 'elektricien-hoogland', 'elektricien-houten', 'elektricien-leusden', 'elektricien-nieuwegein', 'elektricien-nijkerk', 'elektricien-scherpenzeel', 'elektricien-soest', 'elektricien-utrecht', 'elektricien-utrechtse-heuvelrug', 'elektricien-veenendaal', 'elektricien-woudenberg', 'elektricien-zeist', 'elektrische-vloerverwarming-aanleggen', 'groepen-berekenen', 'kennisbank-1-fase-of-3-fase', 'kennisbank-aansluiting-verzwaren', 'kennisbank-aardlek-slaat-af-bij-regen', 'kennisbank-aardlek-slaat-af', 'kennisbank-aardlek-testknop', 'kennisbank-aardlekautomaat-of-aardlekschakelaar', 'kennisbank-afzuigkap-aansluiten', 'kennisbank-airco-aansluiten', 'kennisbank-alarmsysteem-kiezen', 'kennisbank-asbest-in-meterkast', 'kennisbank-bedrijfspand-elektra-huren', 'kennisbank-bewegingsmelder', 'kennisbank-brandlucht-stopcontact-of-meterkast', 'kennisbank-buitenstopcontact', 'kennisbank-camera-ophangen-regels', 'kennisbank-draaistoppen-vervangen', 'kennisbank-elektra-aanbouw', 'kennisbank-elektra-badkamer-verbouwen', 'kennisbank-elektra-garage-oprit', 'kennisbank-elektra-keuring-woning-kopen', 'kennisbank-elektra-nieuwbouw-meerwerk', 'kennisbank-elektra-renovatie-bewoond', 'kennisbank-elektra-verzekering-schade', 'kennisbank-elektra-zolder', 'kennisbank-elektrische-boiler', 'kennisbank-elektrische-schok', 'kennisbank-geen-aarding', 'kennisbank-groep-bijplaatsen', 'kennisbank-groep-valt-steeds-uit', 'kennisbank-groepenkast-merk', 'kennisbank-groepenkast-warmtepomp', 'kennisbank-groepenschema', 'kennisbank-hoofdschakelaar-meterkast', 'kennisbank-hoofdzekering-doorgeslagen', 'kennisbank-huurwoning-elektra', 'kennisbank-inbouwspots-plaatsen', 'kennisbank-infraroodpanelen', 'kennisbank-kabelkleuren', 'kennisbank-koelkast-vriezer-groep', 'kennisbank-kokendwaterkraan-aansluiten', 'kennisbank-kortsluiting-herkennen', 'kennisbank-krachtstroom-werkplaats', 'kennisbank-laadpaal-thuis-voorbereiden', 'kennisbank-lampen-flikkeren', 'kennisbank-led-dimmer-kiezen', 'kennisbank-leidingschema-lezen', 'kennisbank-meterkast-eisen', 'kennisbank-meterkast-vol', 'kennisbank-nen-3140-verplicht', 'kennisbank-netbeheerder-midden-nederland', 'kennisbank-netwerkkabel-aanleggen', 'kennisbank-noodverlichting', 'kennisbank-oven-eigen-groep', 'kennisbank-overspanningsbeveiliging', 'kennisbank-rookmelders-verplicht', 'kennisbank-schakelmateriaal-vervangen', 'kennisbank-scios-scope-8-10', 'kennisbank-slimme-meter', 'kennisbank-slimme-schakelaars', 'kennisbank-sluipverbruik', 'kennisbank-stopcontact-badkamer', 'kennisbank-stopcontact-doet-het-niet', 'kennisbank-storing-bedrijf-stilstand', 'kennisbank-stroomstoring-wat-te-doen', 'kennisbank-thermografie-elektra', 'kennisbank-tuinhuis-stroom', 'kennisbank-tussenmeter', 'kennisbank-usb-stopcontact', 'kennisbank-vaatwasser-aansluiten', 'kennisbank-verlengsnoer-en-stekkerdoos', 'kennisbank-video-intercom', 'kennisbank-vve-elektra-verantwoordelijk', 'kennisbank-wasmachine-droger-eigen-groep', 'kennisbank-water-en-elektra', 'kennisbank-zonnepanelen-groepenkast', 'kennisbank', 'keuken-elektra-aanleggen', 'keukenzaken', 'leidingwerk-keuken-verleggen', 'meterkast-check', 'privacyverklaring', 'projecten', 'sitemap', 'tuinverlichting-aanleggen', 'warmtepomp-aansluiten', 'werkgebied', 'zonnepanelen-aansluiten']
for sl in EXT_PAGES:
    if sl != 'algemene-voorwaarden': add_source(sl)  # juridische tekst blijft zoals hij is (afspraak Rolf)

# ---------------- plaatspagina's: koppen en alt-tekst ----------------
import glob
for f in sorted(glob.glob(os.path.join(C, 'elektricien-*.html'))):
    sl = os.path.basename(f)[:-5]
    if sl == 'elektricien-bedrijven-amersfoort': continue
    t = rd(sl)
    t = re.sub(r'alt="(Elektricien [^":]+): werk van Van Asch Elektrotechniek, elektricien voor [^"]+"', r'alt="\1: werk van Van Asch Elektrotechniek"', t)
    if sl in ('elektricien-bunschoten-spakenburg', 'elektricien-utrechtse-heuvelrug'):  # meerwoordige plaatsnaam: koppen al genoeg
        wr(sl, t); continue
    mm = re.search(r'>Zo werken wij in ([^<]+)<', t) or re.search(r'>Zo werkt uw elektricien in ([^<]+)<', t)
    if not mm: continue
    P = mm.group(1)
    t = t.replace('>Elektricien in uw wijk<', f'>Elektricien in uw wijk in {P}<')
    t = t.replace(f'>Vragen over elektra in {P}<', f'>Vragen aan de elektricien in {P}<')
    t = t.replace(f'>Zo werken wij in {P}<', f'>Zo werkt uw elektricien in {P}<')
    t = re.sub(r'alt="(Elektricien [^":]+): werk van Van Asch Elektrotechniek, elektricien voor [^"]+"', r'alt="\1: werk van Van Asch Elektrotechniek"', t)
    wr(sl, t)

s = rd('elektricien-leusden'); s = heading(s, 'Onze diensten in Leusden', 'Diensten van uw elektricien in Leusden'); wr('elektricien-leusden', s)
s = rd('elektricien-hilversum'); s = rep(s, 'Van Asch Elektrotechniek, elektricien voor Hilversum"', 'Van Asch Elektrotechniek"'); wr('elektricien-hilversum', s)
s = rd('elektricien-bedrijven-amersfoort')
for a, b in [('Wat wij voor bedrijven doen', 'Wat wij als elektricien voor bedrijven doen'),
             ('Elektrotechnisch installatiebedrijf voor Amersfoortse ondernemers', 'Elektricien voor Amersfoortse bedrijven'),
             ('Doen jullie NEN 3140-inspecties in Amersfoort?', 'Doen jullie NEN 3140-inspecties bij bedrijven in Amersfoort?'),
             ('Werken jullie alleen in Amersfoort?', 'Werken jullie als elektricien alleen in Amersfoort?')]:
    s = heading(s, a, b)
s = re.sub(r'(<h2[^>]*>(?:<[^>]+>[^<]*</[^>]+>\s*)?)Wat wij voor Amersfoortse bedrijven doen', r'\1Wat wij voor bedrijven in Amersfoort doen', s, count=1)
wr('elektricien-bedrijven-amersfoort', s)

# ---------------- "één aanspreekpunt" is geen claim van Van Asch (Rolf, 14 dec) ----------------
CLAIM = [
 ('Van eerste contact tot oplevering, met één aanspreekpunt', 'Van eerste contact tot oplevering, met vaste afspraken'),
 ('Van aanvraag tot oplevering, met één aanspreekpunt', 'Van aanvraag tot oplevering, met vaste afspraken'),
 ('met een vast team en één aanspreekpunt', 'met een vast team'),
 ('Vast onderhoud voor VvE\'s, vastgoed en bedrijven, met één aanspreekpunt', 'Vast onderhoud voor VvE\'s, vastgoed en bedrijven, met vaste afspraken'),
 ('Uw klant krijgt van ons één vaste prijs, een planning en één aanspreekpunt', 'Uw klant krijgt van ons één vaste prijs en een duidelijke planning'),
 ('U heeft één aanspreekpunt, van de eerste opname tot de oplevering met tekeningen en meetrapport', 'Wij regelen alles, van de eerste opname tot de oplevering met tekeningen en meetrapport'),
 ('U heeft één aanspreekpunt voor de elektra, dat de bouwvergaderingen kent en weet wat er op de bouw speelt', 'Wij kennen de bouwvergaderingen en weten wat er op de bouw speelt'),
 ('U heeft één aanspreekpunt voor alle elektra in uw pand', 'Wij regelen alle elektra in uw pand'),
 ('Onze werkwijze: duidelijke afspraken, een vaste prijs vooraf en één aanspreekpunt', 'Onze werkwijze: duidelijke afspraken, een vaste prijs vooraf en u betaalt pas als alles werkt'),
 ('Met een onderhoudscontract heeft de VvE één aanspreekpunt voor onderhoud en storingen', 'Met een onderhoudscontract zijn onderhoud en storingen voor de VvE vast geregeld'),
 ('Wij installeren de batterij en passen uw meterkast aan, met één aanspreekpunt', 'Wij installeren de batterij en passen uw meterkast aan, in één keer'),
 ('U heeft één aanspreekpunt, van advies tot nazorg', 'Wij regelen alles, van advies tot nazorg'),
 ('U heeft één aanspreekpunt en één vaste prijs', 'U krijgt één vaste prijs'),
 ('U heeft één aanspreekpunt en onze eigen monteurs voeren', 'Onze eigen monteurs voeren'),
 ('U heeft dan één aanspreekpunt en één planning', 'U heeft dan één planning'),
 ('Met een onderhoudsafspraak heeft u één aanspreekpunt en plannen wij', 'Met een onderhoudsafspraak plannen wij'),
 ('Eén planning, één keer de meterkast open en één aanspreekpunt', 'Eén planning en één keer de meterkast open'),
 ('Eén aanspreekpunt en één offerte. Uw keukenzaak', 'Eén offerte voor al het voorwerk. Uw keukenzaak'),
 ('Eén aanspreekpunt voor de elektra van uw pand.', 'Ook het onderhoud van de elektra in uw pand.'),
 ('Eén aanspreekpunt voor de hele installatie.', 'Van aanleg tot onderhoud van de hele installatie.'),
 ('Eén aanspreekpunt van sloop tot tegel- en schilderwerk', 'Eén team van sloop tot tegel- en schilderwerk'),
 ('Eigen monteurs. Eigen bussen. Eén aanspreekpunt.', 'Eigen monteurs. Eigen bussen. Zakelijk goed geregeld.'),
]
import glob as _g
for f in _g.glob(os.path.join(C, '*.html')):
    t = open(f).read(); t0 = t
    for a, b in CLAIM: t = t.replace(a, b)
    t = t.replace('één vast aanspreekpunt', 'een vast aanspreekpunt').replace('Eén vast aanspreekpunt', 'Een vast aanspreekpunt')
    t = t.replace('<h3>Eén aanspreekpunt</h3><p>Sloop, elektra', '<h3>Eén team</h3><p>Sloop, elektra')
    t = t.replace('<b>Eén aanspreekpunt</b><p>Van de eerste vraag tot de oplevering praat u met dezelfde mensen.</p>', '<b>Eigen monteurs</b><p>Van de eerste vraag tot de oplevering werken onze eigen mensen aan uw klus.</p>')
    if t != t0: open(f, 'w').write(t)
mtxt = json.dumps(m, ensure_ascii=False)
for a, b in CLAIM: mtxt = mtxt.replace(a, b)
mtxt = mtxt.replace('één vast aanspreekpunt', 'een vast aanspreekpunt').replace('Eén vast aanspreekpunt', 'Een vast aanspreekpunt')
m = json.loads(mtxt)

# ---------------- dienstpagina's: koppen met het zoekwoord ----------------
H = {
 'groepenkast-vervangen': [('Zo verloopt het vervangen', 'Zo verloopt het vervangen van uw groepenkast'), ('Wat er bij het vervangen gebeurt', 'Wat er gebeurt bij het vervangen van de groepenkast'),
   ('Vervangen of uitbreiden?', 'Groepenkast vervangen of uitbreiden?'), ('Wat wij doen bij het vervangen', 'Wat wij doen bij het vervangen van een groepenkast'),
   ('Wat kost een nieuwe groepenkast?', 'Wat kost het vervangen van een groepenkast?'), ('Is een nieuwe groepenkast verplicht?', 'Is groepenkast vervangen verplicht?'),
   ('Wat doet een installateur na het vervangen?', 'Wat doet een installateur na het vervangen van de groepenkast?'), ('Waarom niet zelf?', 'Waarom de groepenkast niet zelf vervangen?')],
 'groepenkast-uitbreiden': [('Uitbreiden of vervangen?', 'Groepenkast uitbreiden of vervangen?'), ('Hoe gaat het aanleggen van een extra groep?', 'Hoe gaat het uitbreiden van de groepenkast?'),
   ('Wat bepaalt de prijs?', 'Wat bepaalt de prijs van groepenkast uitbreiden?'), ('Kan er altijd een groep bij?', 'Kan ik mijn groepenkast altijd uitbreiden?'),
   ('Is het werk in één dag klaar?', 'Is het uitbreiden van de groepenkast in één dag klaar?'), ('Groepen bijplaatsen in Midden-Nederland', 'Groepenkast uitbreiden in Midden-Nederland')],
 'inductiekookplaat-aansluiten': [('Wat heeft u nodig voor inductie?', 'Inductiekookplaat aansluiten: wat heeft u nodig?'), ('Zo werken wij', 'Zo werken wij bij het aansluiten van uw inductiekookplaat'),
   ('Mag ik zelf een kookplaat aansluiten?', 'Mag ik zelf een inductiekookplaat aansluiten?'), ('Inductie in een nieuwe keuken', 'Inductiekookplaat aansluiten in een nieuwe keuken')],
 'keuken-voorbereiden': [('Alles wat achter uw keuken zit', 'Keuken voorbereiden: alles wat achter uw keuken zit'), ('Complete voorbereiding', 'Uw keuken compleet voorbereiden'),
   ('Wij plannen terug vanaf uw leverdatum', 'Wij plannen het voorbereiden van uw keuken terug vanaf de leverdatum'), ('Vaste partner voor het voorwerk', 'Vaste partner voor keuken voorbereiden'),
   ('Bereiden jullie ook een IKEA-keuken voor?', 'Kunnen jullie ook een keuken van IKEA voorbereiden?'), ('Hoe lang zit ik zonder keuken?', 'Hoe lang zit ik zonder keuken tijdens het voorbereiden?')],
 'kookeiland-aansluiten': [('Kookplaat in het eiland', 'Kookplaat in het kookeiland aansluiten'), ('Kokendwaterkraan in het eiland', 'Kokendwaterkraan in het kookeiland aansluiten'),
   ('Stopcontacten in het eiland', 'Stopcontacten in het kookeiland aansluiten'), ('Wat kost het?', 'Wat kost een kookeiland aansluiten?')],
 'zakelijk': [('Eigen monteurs. Eigen bussen. Zakelijk goed geregeld.', 'Eigen monteurs. Eigen bussen. Zakelijk goed geregeld.'), ('Uit ons zakelijke werk', 'Zakelijk: uit ons eigen werk'), ('Wat klanten zeggen', 'Zakelijk werk: wat klanten zeggen')],
 'werkwijze': [('In vijf stappen', 'Onze werkwijze in vijf stappen'), ('Waar wij voor staan', 'Waar onze werkwijze voor staat'), ('Ook na de oplevering', 'Onze werkwijze na de oplevering'), ('Wat klanten zeggen', 'Wat klanten zeggen over onze werkwijze')],
 'contact': [('Stuur ons een bericht', 'Neem contact op met een bericht'), ('Wanneer zijn jullie bereikbaar?', 'Wanneer kan ik contact opnemen?')],
}
def apply_h():
    for sl, pairs in H.items():
        t = rd(sl)
        for a, b in pairs:
            if a == b: continue
            t = heading(t, a, b)
        wr(sl, t)
apply_h()

# ---------------- per pagina: focus, titel, omschrijving, eerste alinea en koppen ----------------
PAGES = json.load(open(os.path.join(R, 'yoast_pages.json')))
def apply_pages():
    for sl, c in PAGES.items():
        t = rd(sl)
        for a, b in c.get('rep', []): t = rep(t, a, b)
        for a, b in c.get('h', []): t = heading(t, a, b)
        wr(sl, t)
        meta(sl, **{k: c[k] for k in ('focus', 'title', 'desc') if k in c})
apply_pages()
json.dump(m, open(M, 'w'), ensure_ascii=False, indent=1)
print('ok')
