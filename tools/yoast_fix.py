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

json.dump(m, open(M, 'w'), ensure_ascii=False, indent=1)
print('ok')
