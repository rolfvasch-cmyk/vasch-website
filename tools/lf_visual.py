"""Lange tekstpagina's visueler (Rolf 15 dec: 'andere pagina's zijn ook lang met tekst').
Zet in elk <article class="lf-a"> (dienst-, plaats- en kennisbankpagina's) zonder tekst te verliezen:
- H2 krijgt een klein label erboven (Herkent u dit?, Prijs, Werkwijze, ...) als het onderwerp herkenbaar is
- <ul> wordt kaarten met een passend icoon (titel/tekst gesplitst op ':' of <b>)
- lijsten onder 'wanneer/signalen/gevaar' worden waarschuwingskaarten
- <ol> wordt een stappen-tijdlijn
- alinea's met 'Twijfelt u', 'stuur ... foto' of 'meterkast-check' worden een opvallend blok met knop
Gebruikt de CSS van /* lfv */ (tools/dienst_concept.py). Idempotent: artikelen met class lfv worden overgeslagen."""
import glob, html, os, re, sys
B = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
C = os.path.join(B, 'content'); CSSP = os.path.join(B, 'assets', 'style.css')
sys.path.insert(0, os.path.dirname(__file__))
U = '{{U}}'
def ic(d, c='ic'): return f'<svg class="{c}" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
I = dict(
 kast='<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 8v4M10 8v4M13 8v4M16 8v4M6 15.5h12"/>',
 fuse='<rect x="8" y="3" width="8" height="18" rx="3"/><path d="M12 7v10M10 10h4"/>',
 shield='<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 alert='<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.01"/>',
 flame='<path d="M12 3c1 3 5 5 5 10a5 5 0 01-10 0c0-2 1-3 2-4 0 2 1 3 2 3 0-3-1-6 1-9z"/>',
 lamp='<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 00-4 10.5c.7.7 1 1.5 1 2.5h6c0-1 .3-1.8 1-2.5A6 6 0 0012 3z"/>',
 wash='<rect x="4" y="3" width="16" height="18" rx="2"/><circle cx="12" cy="13" r="4.5"/><path d="M7 6.5h2"/>',
 hob='<rect x="3" y="4" width="18" height="16" rx="2.5"/><circle cx="8.5" cy="9.5" r="2.2"/><circle cx="15.5" cy="9.5" r="2.2"/><circle cx="8.5" cy="15.5" r="1.6"/><circle cx="15.5" cy="15.5" r="1.6"/>',
 pump='<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="10" cy="12" r="4"/><path d="M10 8v8M6 12h8M17 9h1M17 12h1M17 15h1"/>',
 bat='<rect x="3" y="7" width="16" height="10" rx="2"/><path d="M21 11v2"/><path d="M11 9l-2 3h4l-2 3"/>',
 sun='<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 plug='<path d="M9 3v5M15 3v5M6 8h12v3a6 6 0 01-12 0zM12 17v4"/>',
 cable='<path d="M4 18c4 0 4-12 8-12s4 12 8 12"/><circle cx="4" cy="18" r="1.5"/><circle cx="20" cy="18" r="1.5"/>',
 earth='<path d="M12 3v10M6 13h12M8 16.5h8M10.5 20h3"/>',
 euro='<path d="M17 6.5A7 7 0 1017 17.5"/><path d="M4 10.5h9M4 13.5h9"/>',
 clock='<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 drop='<path d="M12 3s6 7 6 11a6 6 0 01-12 0c0-4 6-11 6-11z"/>',
 cam='<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7l2-3h4l2 3"/><circle cx="12" cy="13.5" r="3.5"/>',
 doc='<path d="M14 3H7a2 2 0 00-2 2v14a2 2 0 002 2h10a2 2 0 002-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
 home='<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>',
 build='<rect x="4" y="3" width="16" height="18" rx="1.5"/><path d="M8 7h2M14 7h2M8 11h2M14 11h2M8 15h2M14 15h2"/>',
 tool='<path d="M14.5 6.5a4 4 0 00-5.4 5.4L3 18l3 3 6.1-6.1a4 4 0 005.4-5.4l-2.5 2.5-2.5-.5-.5-2.5z"/>',
 meter='<path d="M4 15a8 8 0 0116 0"/><path d="M12 15l4-5"/><circle cx="12" cy="15" r="1.2"/>',
 users='<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0113 0"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14.5a5 5 0 015.5 5"/>',
 cart='<path d="M3 4h2l2.5 11h11L21 7H6.5"/><circle cx="9" cy="19.5" r="1.5"/><circle cx="17" cy="19.5" r="1.5"/>',
 snow='<path d="M12 2v20M4 7l16 10M4 17L20 7"/>',
 wifi='<path d="M2 9a15 15 0 0120 0M5 12.5a10 10 0 0114 0M8.5 16a5 5 0 017 0"/><circle cx="12" cy="19.5" r="1"/>',
 pin='<path d="M12 21s-7-6.5-7-12a7 7 0 0114 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 check='<path d="M5 12.5l4.5 4.5L19 7"/>', arrow='<path d="M5 12h14M13 6l6 6-6 6"/>',
 plus='<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M12 9v6M9 12h6"/>',
 power='<path d="M12 3v8"/><path d="M6.5 7.5a7 7 0 1011 0"/>', key='<circle cx="8" cy="15" r="4"/><path d="M11 12l8-8M16 4l3 3M14 6l2 2"/>',
)
KW = [  # volgorde = prioriteit
 (('warmtepomp', 'airco'), 'pump'), (('brandlucht', 'brand', 'verkleur', 'wordt warm', 'smelt', 'rook', 'heet'), 'flame'), (('schok', 'gevaar', 'onveilig', 'tinteling'), 'alert'),
 (('draaistop', 'smeltzekering', 'zekering'), 'fuse'), (('aardlek', 'aardlekautomaat'), 'shield'),
 (('aarding', 'aardpen', 'aarde'), 'earth'), (('warmtepomp', 'airco'), 'pump'), (('thuisbatterij', 'batterij', 'accu'), 'bat'),
 (('zonnepane', 'omvormer', 'zon'), 'sun'), (('laadpaal', 'laadpunt', 'auto'), 'plug'),
 (('inductie', 'kookplaat', 'kookgroep', 'perilex', 'kookeiland', 'oven', 'afzuig'), 'hob'),
 (('wasmachine', 'droger', 'vaatwas', 'witgoed', 'koelkast', 'boiler', 'quooker', 'kokendwater'), 'wash'),
 (('water', 'leiding', 'afvoer', 'kraan', 'badkamer', 'vocht'), 'drop'), (('vloerverwarming', 'verwarm', 'vorst'), 'snow'),
 (('licht', 'lamp', 'verlicht', 'led', 'dimmer', 'spot'), 'lamp'), (('stopcontact', 'schakelaar', 'stekker'), 'plug'),
 (('kabel', 'bedrading', 'draad', 'leidingen'), 'cable'), (('groepenkast', 'groepen', 'groep', 'meterkast', 'kast', 'fase', 'ampère', 'aansluiting'), 'kast'),
 (('prijs', 'kost', 'euro', '€', 'btw', 'subsidie', 'besparen', 'terugverdien'), 'euro'), (('dag', 'uur', 'tijd', 'planning', 'snel'), 'clock'),
 (('foto', 'camera'), 'cam'), (('alarm', 'beveilig', 'inbraak'), 'shield'), (('internet', 'wifi', 'netwerk', 'data'), 'wifi'),
 (('keuken', 'keukenzaak', 'leverancier'), 'cart'), (('vve', 'bedrijf', 'pand', 'kantoor', 'winkel', 'huurder', 'verhuur'), 'build'),
 (('woning', 'huis', 'jaren', 'bouwjaar', 'wijk'), 'home'), (('nen', 'keuring', 'inspectie', 'meten', 'doormeten', 'test'), 'meter'),
 (('schema', 'rapport', 'tekening', 'offerte', 'papier', 'garantie', 'verzekering'), 'doc'), (('monteur', 'installateur', 'elektricien'), 'users'),
 (('uitbreid', 'extra', 'ruimte', 'vrij'), 'plus'), (('hoofdschakelaar', 'stroom uit', 'uitschakel'), 'power'), (('bereikbaar', 'sleutel', 'toegang'), 'key'),
]
def pick(t):
    t = t.lower()
    for keys, k in KW:
        if any(x in t for x in keys): return k
    return 'check'
KICK = [(r'^(wanneer|signalen|herken|hoe weet|symptom|wat zijn de risico|gevaar)', 'Herkent u dit?'),
        (r'(kost|prijs|tarief|subsidie|btw|terugverdien)', 'Prijs'), (r'^(zo verloopt|hoe verloopt|stappen|stap voor stap|zo werken|werkwijze|zo gaat)', 'Werkwijze'),
        (r'^(hoeveel|welke|wat heeft u nodig|wat heb je nodig)', 'Richtlijn'), (r'^(waarom|wat is|wat zijn|hoe werkt|uitleg)', 'Uitleg'),
        (r'(veilig|nen 1010|nen 3140|regels|eisen|mag ik|zelf)', 'Regels en veiligheid'),
        (r'(amersfoort|leusden|soest|utrecht|zeist|nijkerk|baarn|hilversum|veenendaal|regio|wijk|omgeving|midden-nederland)', 'Werkgebied'),
        (r'(tip|let op|voorkom|checklist)', 'Tips')]
WARN = re.compile(r'(wanneer|signalen|herken|gevaar|risico|symptom|let op|voorkom)', re.I)
def txt(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()

def split_li(inner):
    m = re.match(r'\s*<(b|strong)>(.*?)</\1>\s*:?\s*(.*)$', inner, re.S)
    if m and txt(m.group(2)): return m.group(2).rstrip(':'), m.group(3).strip()
    t = txt(inner)
    m = re.match(r'([^:<]{3,48}):\s*(.+)$', inner, re.S)
    if m and '<' not in m.group(1) and len(txt(m.group(2))) > 8: return m.group(1).strip(), m.group(2).strip()
    return None, inner.strip()

def conv_ul(ul, warn):
    lis = re.findall(r'<li>(.*?)</li>', ul, re.S)
    if not (2 <= len(lis) <= 10): return ul
    parts = [split_li(x) for x in lis]
    short = all(t is None and len(txt(b)) <= 70 for t, b in parts)
    if warn:
        out = '<ul class="lfv-warn lfv-warn--a">'
        for t, b in parts:
            k = pick(txt((t or '') + ' ' + b)); hot = ' class="lfv-hot"' if k in ('flame', 'alert') else ''
            out += f'<li{hot}><span class="lfv-wi">{ic(I[k])}</span>' + (f'<b>{t}</b><span>{b}</span>' if t else f'<span class="lfv-t">{b}</span>') + '</li>'
        return out + '</ul>'
    if short:
        return '<ul class="lfv-ch">' + ''.join(f'<li><span class="lfv-gi">{ic(I[pick(txt(b))])}</span><span>{b}</span></li>' for t, b in parts) + '</ul>'
    out = '<ul class="lfv-gr lfv-gr--a">'
    for t, b in parts:
        out += f'<li><span class="lfv-gi">{ic(I[pick(txt((t or "") + " " + b))])}</span>' + (f'<b>{t}</b><span>{b}</span>' if t else f'<span class="lfv-t">{b}</span>') + '</li>'
    return out + '</ul>'

def conv_ol(ol):
    lis = re.findall(r'<li>(.*?)</li>', ol, re.S)
    if not (2 <= len(lis) <= 10): return ol
    out = '<ol class="lfv-tl lfv-tl--n">'
    for n, x in enumerate(lis, 1):
        t, b = split_li(x)
        out += f'<li><span class="lfv-ti lfv-tn">{n}</span>' + (f'<b>{t}</b><span>{b}</span>' if t else f'<span class="lfv-t">{b}</span>') + '</li>'
    return out + '</ol>'

def conv_p(p):
    t = txt(p).lower()
    if not (t.startswith('twijfelt u') or 'meterkast-check' in t or re.search(r'stuur (ons )?(een )?foto', t) or t.startswith('tip:') or t.startswith('let op')):
        return p
    inner = re.match(r'<p>(.*)</p>$', p, re.S)
    if not inner: return p
    inner = inner.group(1)
    if t.startswith('let op') or t.startswith('tip:'):
        return f'<p class="lfv-note lfv-note--y">{ic(I["alert"] if t.startswith("let op") else I["check"])}<span>{inner}</span></p>'
    if 'meterkast-check' in t and '/meterkast-check/' not in inner:
        btn = f'<a class="btn btn-cta" href="{U}/meterkast-check/">Start de meterkast-check {ic(I["arrow"])}</a>'; k, cls = 'meter', ''
    elif re.search(r'foto', t) and 'href' not in inner:
        btn = f'<a class="btn btn-line" href="{U}/offerte/">Foto meesturen {ic(I["arrow"])}</a>'; k, cls = 'cam', ' lfv-call--g'
    elif 'href' not in inner:
        btn = f'<a class="btn btn-cta" href="{U}/offerte/">Vraag advies aan {ic(I["arrow"])}</a>'; k, cls = 'meter', ''
    else:
        btn = ''; k, cls = 'meter', ' lfv-call--g'
    return f'<div class="lfv-call{cls}"><span class="lfv-call-i">{ic(I[k])}</span><div><p>{inner}</p></div>{btn}</div>'


# eigen foto's met bijschrift (Rolf: 'die foto's zijn goed, zo wil ik het meer')
FOTO = {
 'groepenkast-uitgebreid': ('Extra kast erbij', 'Meer groepen zonder alles te vervangen.'),
 'groepenkast-schneider-20': ('Twee kasten, 20 groepen', 'Met een aparte groep voor de laadpaal.'),
 'groepenkast-oud-stoppen': ('Oude kast met draaistoppen', 'Hier is vervangen de enige goede keuze.'),
 'groepenkast-nieuw-3fase': ('Nieuwe 3-fase groepenkast', 'Netjes gelabeld, met ruimte voor later.'),
 'groepenkast-abb-detail': ('Aardlekautomaat per groep', 'Valt er één uit, dan blijft de rest werken.'),
 'groepenkast-abb-krachtgroep': ('Krachtgroep in de kast', 'Voor kookplaat, warmtepomp of laadpaal.'),
 'groepenkast-schneider-8': ('Compacte groepenkast', 'Overzichtelijk opgebouwd en gelabeld.'),
 'groepenkast-schneider': ('Nieuwe groepenkast', 'Strak aangesloten, met groepenschema.'),
 'keuken-leidingen': ('Leidingwerk voor de keuken', 'Water en afvoer op de juiste plek.'),
 'keuken-sloop': ('De oude keuken eruit', 'Wij beginnen bij het slopen.'),
 'keuken-nieuw-kookplaat': ('Kookplaat aangesloten', 'Op een eigen kookgroep.'),
 'keuken-nieuw-ovens': ('Ovens ingebouwd', 'Elk apparaat op een eigen groep.'),
 'keuken-klaar-1': ('Keuken opgeleverd', 'Van ruwbouw tot werkende keuken.'),
 'keuken-klaar-2': ('Klaar voor gebruik', 'Alles aangesloten en getest.'),
 'keuken-wand-voorbereid': ('Wand voorbereid', 'Leidingen en dozen volgens de tekening.'),
 'keuken-wcd-voorbereid': ('Stopcontacten op maat', 'Precies waar de keukentekening ze wil.'),
 'keuken-koelkastpunt': ('Aansluitpunt koelkast', 'Voorbereid voor de inbouwkoelkast.'),
 'keuken-ruw-1': ('Ruwbouw keuken', 'Eerst de leidingen, dan de kasten.'),
 'keuken-tijdens-1': ('Tijdens de verbouwing', 'Elektra en water in één planning.'),
 'renovatie-leidingen': ('Nieuwe leidingen bij renovatie', 'Oude bedrading eruit, nieuwe erin.'),
 'renovatie-vloer-leidingen': ('Leidingen in de vloer', 'Voordat de dekvloer erover gaat.'),
 'renovatie-wand': ('Wand opnieuw bedraad', 'Dozen en leidingen voor het stucwerk.'),
 'nieuwbouw-dozen': ('Inbouwdozen nieuwbouw', 'Alles op de juiste hoogte.'),
 'nieuwbouw-leidingen': ('Leidingen nieuwbouw', 'Netjes gebundeld richting de meterkast.'),
 'nieuwbouw-vloer': ('Leidingwerk in de vloer', 'Voor de vloer wordt gestort.'),
 'verlichting-hal': ('Verlichting in de hal', 'Sfeer en zicht in één.'),
 'verlichting-cove': ('Indirecte verlichting', 'LED weggewerkt in het plafond.'),
 'verlichting-nissen': ('Verlichte nissen', 'Rustig licht in de woonkamer.'),
 'verlichting-trap': ('Trapverlichting', 'Veilig en mooi in het donker.'),
 'verlichting-tv-wand': ('Tv-wand met licht', 'Alle aansluitingen weggewerkt.'),
 'verlichting-wandlampen': ('Wandlampen', 'Op een eigen schakelaar.'),
 'thuisbatterij-sigenergy-1': ('Sigenergy thuisbatterij', 'Geplaatst en aangesloten door ons.'),
 'thuisbatterij-sigenergy-2': ('Modulaire thuisbatterij', 'Later uit te breiden met extra modules.'),
 'batterijopslag-bedrijf': ('Batterijopslag bij een bedrijf', 'Grotere opslag voor een bedrijfspand.'),
 'tussenmeters-vve': ('Tussenmeters bij een VvE', 'Per woning of laadpunt apart gemeten.'),
 'meterruimte-vve': ('Meterruimte VvE', 'Overzichtelijk en veilig ingericht.'),
 'verdeelkast-vve': ('Verdeelkast VvE', 'Voor algemene ruimtes en laadpunten.'),
 'verdeelkast-bedrijf': ('Verdeelkast bedrijfspand', 'Opgebouwd volgens NEN 1010.'),
 'verbouwing-aanbouw-elektra': ('Elektra in de aanbouw', 'Meegenomen tijdens de verbouwing.'),
}
TOPIC = [
 (r'thuisbatterij|thuisaccu|salder|sigenergy|dyness|kwh|noodstroom|dynamisch|terugverdien|stekkerbatterij', ['thuisbatterij-sigenergy-1', 'thuisbatterij-sigenergy-2', 'groepenkast-abb-krachtgroep', 'batterijopslag-bedrijf']),
 (r'leidingwerk|water|afvoer|kokendwater|vaatwasser|boiler', ['keuken-leidingen', 'keuken-wand-voorbereid', 'keuken-ruw-1', 'keuken-klaar-1']),
 (r'keuken|kookplaat|inductie|perilex|kookgroep|oven|afzuig|kookeiland|koelkast', ['keuken-nieuw-kookplaat', 'keuken-wcd-voorbereid', 'keuken-nieuw-ovens', 'keuken-klaar-2', 'keuken-koelkastpunt']),
 (r'verlichting|lamp|spot|led|dimmer|trap', ['verlichting-cove', 'verlichting-hal', 'verlichting-nissen', 'verlichting-trap']),
 (r'vve|tussenmeter|huurwoning|appartement', ['tussenmeters-vve', 'meterruimte-vve', 'verdeelkast-vve']),
 (r'bedrijf|nen-3140|nen 3140|scios|beheer|onderhoud|werkplaats|stilstand|verdeelkast|zakelijk', ['verdeelkast-bedrijf', 'meterruimte-vve', 'batterijopslag-bedrijf']),
 (r'nieuwbouw|renovatie|verbouw|aanbouw|zolder|meerwerk|oud huis|bedrading|elektra-aanleggen|elektrotechnische-installaties', ['renovatie-leidingen', 'nieuwbouw-dozen', 'renovatie-wand', 'verbouwing-aanbouw-elektra']),
 (r'tuin|buiten|schuur|vloerverwarming', ['verbouwing-aanbouw-elektra', 'renovatie-vloer-leidingen', 'nieuwbouw-vloer']),
 (r'3-fase|krachtstroom|fase|verzwaren|warmtepomp|airco|zonnepanelen|laadpaal', ['groepenkast-abb-krachtgroep', 'groepenkast-nieuw-3fase', 'groepenkast-schneider-20']),
 (r'aardlek|aarding|aardpen|schok|kortsluiting|storing|zekering|stroom', ['groepenkast-abb-detail', 'groepenkast-oud-stoppen', 'groepenkast-nieuw-3fase']),
 (r'uitbreid|groepen', ['groepenkast-uitgebreid', 'groepenkast-schneider-20', 'groepenkast-abb-krachtgroep']),
]
DEFAULT = ['groepenkast-nieuw-3fase', 'groepenkast-abb-detail', 'groepenkast-oud-stoppen', 'groepenkast-schneider']
IMG = os.path.join(B, 'assets', 'img', 'p')
def fotos(slug, page):
    title = txt(re.search(r'<h1\b[^>]*>(.*?)</h1>', page, re.S).group(1)) if '<h1' in page else ''
    key = (slug + ' ' + title).lower()
    used = set(re.findall(r'/img/p/([a-z0-9-]+)\.webp', page))
    cand = []
    for pat, L in TOPIC:
        if re.search(pat, key): cand += L
    cand += DEFAULT
    out = []
    for f in cand:
        if f not in used and f not in out and f in FOTO and os.path.exists(os.path.join(IMG, f + '.webp')): out.append(f)
    return out
def pics(L):
    from PIL import Image
    o = '<div class="lfv-pics">'
    for f in L:
        w, hh = Image.open(os.path.join(IMG, f + '.webp')).size
        t, c = FOTO[f]
        o += (f'<figure><img src="{{{{T}}}}/img/p/{f}.webp" alt="{t}: eigen werk van Van Asch Elektrotechniek" width="{w}" height="{hh}" loading="lazy" decoding="async">'
              f'<figcaption><b>{t}</b>{c}</figcaption></figure>')
    return o + '</div>'

# informatieve schema's (Rolf: 'informatie over aardlekschakelaar etc, zoals dit')
def _kast(states):
    return '<div class="lfv-kz">' + ''.join(f'<span class="lfv-b lfv-b--{s}"><i></i><em>{n}</em></span>' for s, n in states) + '</div>'
def D_aardlek():
    oud = _kast([('x', 'Was'), ('x', 'Koel'), ('x', 'Licht'), ('x', 'CV'), ('on', 'Oven'), ('on', 'Boven')])
    nw = _kast([('x', 'Was'), ('on', 'Koel'), ('on', 'Licht'), ('on', 'CV'), ('on', 'Oven'), ('on', 'Boven')])
    return ('<div class="lfv-al lfv-dg-aardlek"><figure class="lfv-al-f"><figcaption><b>Oude kast</b><small>1 aardlekschakelaar voor meerdere groepen</small></figcaption>' + oud +
            '<p class="lfv-al-r lfv-al-r--x">Wasmachine lekt → halve huis zonder stroom</p></figure>'
            '<figure class="lfv-al-f lfv-al-f--ok"><figcaption><b>Nieuwe kast</b><small>Aardlekautomaat per groep</small></figcaption>' + nw +
            '<p class="lfv-al-r">Wasmachine lekt → alleen die groep valt uit</p></figure></div>')
def D_fase():
    return ('<div class="lfv-ph lfv-dg-fase"><div class="lfv-p"><span class="lfv-pn">1<small>fase</small></span><div><b>1-fase</b>'
            '<p>De standaard in de meeste woningen. Prima voor verlichting, stopcontacten en een gewone keuken.</p></div></div>'
            '<div class="lfv-p lfv-p--3"><span class="lfv-pn">3<small>fase</small></span><div><b>3-fase (krachtstroom)</b>'
            '<p>Meer vermogen, verdeeld over drie fasen. Handig bij inductie, een warmtepomp, laadpaal of thuisbatterij tegelijk.</p></div></div></div>')
def D_aarde():
    return ('<div class="lfv-cmp lfv-dg-aarde"><div class="lfv-c lfv-c--on"><span class="lfv-ci">' + ic(I['shield']) + '</span><span class="lfv-tag lfv-tag--y">Veilig</span><h3>Met aarding</h3>'
            '<p>Raakt een stroomdraad de metalen behuizing, dan loopt de stroom weg via de aardedraad. De aardlekschakelaar merkt dat en schakelt direct uit.</p></div>'
            '<div class="lfv-c lfv-c--x"><span class="lfv-ci">' + ic(I['alert']) + '</span><span class="lfv-tag lfv-tag--r">Gevaarlijk</span><h3>Zonder aarding</h3>'
            '<p>De stroom kan nergens heen. De behuizing blijft onder spanning tot iemand hem aanraakt; dan loopt de stroom via die persoon.</p></div></div>')
def D_stoppen():
    return ('<div class="lfv-cmp lfv-dg-stop"><div class="lfv-c lfv-c--x"><span class="lfv-ci">' + ic(I['fuse']) + '</span><span class="lfv-tag lfv-tag--r">Verouderd</span><h3>Draaistoppen</h3>'
            '<p>Een smeltzekering brandt door bij overbelasting en moet u vervangen. Vaak zonder aardlekbeveiliging: bij een lekstroom gebeurt er niets.</p></div>'
            '<div class="lfv-c lfv-c--on"><span class="lfv-ci">' + ic(I['kast']) + '</span><span class="lfv-tag lfv-tag--y">Huidige norm</span><h3>Aardlekautomaten</h3>'
            '<p>Schakelt uit bij overbelasting, kortsluiting én lekstroom. Na het oplossen zet u hem met één klik weer aan.</p></div></div>')
DIAG = [(r'aardlek', 'lfv-dg-aardlek', D_aardlek), (r'\b(1|3|een|drie)[- ]fase|krachtstroom', 'lfv-dg-fase', D_fase),
        (r'aarding|\baarde\b|randaarde', 'lfv-dg-aarde', D_aarde), (r'draaistop|smeltzeker|stoppen', 'lfv-dg-stop', D_stoppen)]
def add_diag(blk, title, page_has):
    for pat, cls, fn in DIAG:
        if cls in page_has or not re.search(pat, title.lower()): continue
        if cls == 'lfv-dg-aardlek' and 'lfv-al' in page_has: continue
        if cls == 'lfv-dg-fase' and 'lfv-ph' in page_has: continue
        m = re.search(r'</p>', blk)
        if not m: continue
        page_has.add(cls)
        return blk[:m.end()] + fn() + blk[m.end():]
    return blk

def conv_article(a, slug='', page=''):
    # per H2-blok werken zodat we weten of een lijst onder een 'wanneer'-kop staat
    head, *rest = re.split(r'(?=<h2[ >])', a)
    out = head
    F = fotos(slug, page) if 'lfv-pics' not in a else []
    has = set(c for c in ('lfv-dg-aardlek','lfv-dg-fase','lfv-dg-aarde','lfv-dg-stop','lfv-al','lfv-ph') if c in page)
    for bi, blk in enumerate(rest):
        m = re.match(r'<h2([^>]*)>(.*?)</h2>', blk, re.S)
        title = txt(m.group(2)) if m else ''
        warn = bool(WARN.search(title))
        kick = next((k for pat, k in KICK if re.search(pat, title.lower())), None)
        if m and kick and 'lfv-k' not in m.group(2):
            blk = f'<h2{m.group(1)}><span class="lfv-k">{kick}</span>{m.group(2)}</h2>' + blk[m.end():]
        blk = add_diag(blk, title, has)
        blk = re.sub(r'<ul>.*?</ul>', lambda x: conv_ul(x.group(0), warn), blk, flags=re.S)
        blk = re.sub(r'<ol>.*?</ol>', lambda x: conv_ol(x.group(0)), blk, flags=re.S)
        blk = re.sub(r'<p>(?:(?!</p>).)*</p>', lambda x: conv_p(x.group(0)), blk, flags=re.S)
        out += blk
        if bi == 1 and len(F) >= 2 and len(rest) >= 3: out += pics(F[:2])
        if bi == 3 and len(F) >= 4 and len(rest) >= 5: out += pics(F[2:4])
    return out

def run(files):
    n = 0
    for f in files:
        h = open(f, encoding='utf-8').read()
        if '<article class="lf-a">' not in h: continue
        h2 = re.sub(r'<article class="lf-a">(.*?)</article>', lambda m: '<article class="lf-a lfv lfv-auto">' + conv_article(m.group(1), os.path.basename(f)[:-5], h) + '</article>', h, flags=re.S)
        if h2 != h: open(f, 'w', encoding='utf-8').write(h2); n += 1
    return n

CSS = """
/* lfva */
.lfv-c--x{background:#fff8f7;border-color:#f5d5d0}.lfv-c--x .lfv-ci{background:#fde3df;color:#c0392b}.lfv-tag--r{background:#fde3df;color:#c0392b}
.lfv-pics{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:30px 0 10px}
.lfv-pics figure{margin:0;position:relative;border-radius:18px;overflow:hidden;background:#eef2f0}
.lfv-pics img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover;transition:transform .6s ease}
.lfv-pics figure:hover img{transform:scale(1.04)}
.lfv-pics figcaption{position:absolute;left:0;right:0;bottom:0;padding:48px 16px 14px;color:#fff;font-size:14px;line-height:1.4;background:linear-gradient(transparent,rgba(7,29,22,.88))}
.lfv-pics figcaption b{display:block;font-size:16px;margin-bottom:2px}
@media(max-width:560px){.lfv-pics{gap:10px}.lfv-pics figcaption{padding:36px 10px 10px;font-size:12.5px}.lfv-pics figcaption b{font-size:14px}}
.lfv-ch{list-style:none;margin:18px 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:10px}
.lfv-ch li{display:flex;align-items:center;gap:12px;padding:12px 14px!important;border-radius:14px;background:#f6f8f7;font-size:15px;line-height:1.45}
.lfv-ch .lfv-gi{width:38px;height:38px;margin:0;flex:none}.lfv-ch .lfv-gi .ic{width:20px;height:20px}
.lfv-t{font-size:15px;color:#33433d;line-height:1.5}
.lfv-gr--a li .lfv-t{font-size:14.5px}
.lfv-tn{font-weight:800;font-size:20px;color:#f2b200}
.lfv-tl--n{grid-template-columns:1fr!important;row-gap:0!important}
.lfv-tl--n li{padding-bottom:18px;position:relative}
.lfv-tl--n li:not(:last-child)::after{content:""!important;display:block!important;position:absolute;left:25px;top:56px;bottom:4px;border-left:2px dashed #b9d8cb}
.lfv-tl--n .lfv-t,.lfv-tl--n li>span:last-child{align-self:center}
.lfv-note--y{background:#fff8e6}.lfv-note--y>.ic{color:#b77a00}
.lfv-auto h2:first-of-type{margin-top:12px}
.lfv-auto table{width:100%;border-collapse:separate;border-spacing:0;border:1px solid #e3ebe7;border-radius:14px;overflow:hidden;margin:18px 0;font-size:15px}
.lfv-auto th{background:#0b2c22;color:#fff;text-align:left;padding:12px 14px;font-weight:700}
.lfv-auto td{padding:11px 14px;border-top:1px solid #e3ebe7}.lfv-auto tr:nth-child(even) td{background:#f6f8f7}
"""
if __name__ == '__main__':
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(C, '*.html')))
    files = [f if os.path.isabs(f) else os.path.join(C, f if f.endswith('.html') else f + '.html') for f in files]
    print('artikelen omgezet:', run(files))
    c = open(CSSP, encoding='utf-8').read()
    c = re.sub(r'\n/\* lfva \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', c, flags=re.S)
    open(CSSP, 'w', encoding='utf-8').write(c.rstrip() + '\n' + CSS)
