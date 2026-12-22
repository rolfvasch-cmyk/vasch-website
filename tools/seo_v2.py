"""SEO v2 (21 dec): dubbele pagina's samenvoegen, dunne pagina's aanvullen, plaatspagina's sterker.
Idempotent: elk ingevoegd blok heeft een <!--sv2:...--> marker. Draai daarna tools/seo_audit2.py.
Inhoud zonder prijzen of verzonnen feiten; teksten staan in seo_v2_data.py."""
import json, re, os, glob, sys
sys.path.insert(0, os.path.dirname(__file__))
from seo_v2_data import EXTRA, EXTRA2, FAQ_ADD, KOST
H = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
C = os.path.join(H, 'content')
mf = os.path.join(C, 'manifest.json'); m = json.load(open(mf, encoding='utf-8'))
rp = os.path.join(C, 'redirects.json'); rd = json.load(open(rp, encoding='utf-8'))
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def rd_html(s): return open(os.path.join(C, s + '.html'), encoding='utf-8').read()
def wr_html(s, t): open(os.path.join(C, s + '.html'), 'w', encoding='utf-8').write(t)

def before_tail(t, block):
    """Voeg in vóór de FAQ-sectie, anders vóór 'Ook interessant/Meer over', anders vóór de x-cta."""
    for key in ('x-faq', '<details', 'x-head', 'class="x-cta"'):
        i = t.rfind(key) if key == 'x-head' else t.find(key)
        if i > 0:
            s = t.rfind('<section', 0, i)
            if s > 0: return t[:s] + block + '\n\n' + t[s:]
    return t + '\n' + block

# 1. Samenvoegen: kennisbank-artikel -> dienstpagina met hetzelfde zoekwoord
GO = {'kennisbank-stopcontact-verplaatsen': 'stopcontacten',
      'kennisbank-meterkast-opruimen-verplaatsen': 'meterkast-verplaatsen'}
for old, new in GO.items():
    m.pop(old, None); rd[old] = new
    for k, v in list(rd.items()):
        if v == old: rd[k] = new
    f = os.path.join(C, old + '.html')
    if os.path.exists(f): os.remove(f)
A = re.compile(r'<a\b[^>]*href="\{\{U\}\}/([a-z0-9-]+)/"[^>]*>.*?</a>', re.S)
for f in glob.glob(os.path.join(C, '*.html')):
    slug = os.path.basename(f)[:-5]
    if slug == 'sitemap': continue
    t = open(f, encoding='utf-8').read(); t0 = t
    def fix(mt):
        tgt = mt.group(1)
        if tgt not in GO: return mt.group(0)
        new = GO[tgt]; tag = mt.group(0)
        card = re.match(r'<a\b[^>]*class="[^"]*(x-card|kb-c|rel)', tag)
        if slug == 'kennisbank' or (card and (slug == new or f'href="{{{{U}}}}/{new}/"' in t)):
            return ''
        if slug == new: return re.sub(r'<[^>]+>', '', tag)
        return tag.replace(f'href="{{{{U}}}}/{tgt}/"', f'href="{{{{U}}}}/{new}/"')
    t = A.sub(fix, t)
    if t != t0: open(f, 'w', encoding='utf-8').write(t); print('links', slug)

# kennisbank-hub: filtertellers opnieuw tellen
t = rd_html('kennisbank')
cnt = {}
for c in re.findall(r'class="x-card kb-c[^"]*" data-c="([^"]+)"', t): cnt[c] = cnt.get(c, 0) + 1
t = re.sub(r'(data-f="">Alles <small>)\d+', lambda x: x.group(1) + str(sum(cnt.values())), t)
t = re.sub(r'(data-f="([^"]+)">[^<]*<small>)\d+', lambda x: x.group(1) + str(cnt.get(x.group(2), 0)), t)
t = re.sub(r'(lo-lead">Onze kennisbank over elektra: )\d+', lambda x: x.group(1) + str(sum(cnt.values())), t)
# hub: twee extra H2's met korte uitleg (structuur voor Google)
if '<!--sv2:hub-->' not in t:
    intro = ('<!--sv2:hub--><section class="x-sec x-sec--tight"><div class="c x-split">\n'
             '<div><h2>Elektra-vragen, beantwoord door onze elektriciens</h2></div>\n'
             '<div class="sx2"><p>Elke vraag in deze kennisbank komt uit de praktijk: van klanten die ons bellen over een storing, '
             'een nieuwe keuken of een groepenkast die vol zit. Wij schrijven het antwoord zo dat u weet wat er aan de hand is, '
             'wat u zelf veilig kunt doen en wanneer u beter een erkend installateur inschakelt.</p></div>\n</div></section>\n\n')
    s = t.find('<section class="x-sec x-sec--tight">')
    t = t[:s] + intro + t[s:]
    outro = ('<!--sv2:hub2--><section class="x-sec x-sec--stone"><div class="c x-split">\n'
             '<div><h2>Staat uw vraag er niet bij?</h2></div>\n'
             '<div class="sx2"><p>Bel ons gerust op <a href="tel:+31332022455">033 202 24 55</a> of stuur een bericht via '
             '<a href="{{U}}/contact/">contact</a>. Heeft u een storing of is de stroom uitgevallen? Kijk dan op '
             '<a href="{{U}}/storingen/">storingen</a>. Wilt u weten wat een klus kost, vraag dan een '
             '<a href="{{U}}/offerte/">offerte</a> aan.</p></div>\n</div></section>\n\n')
    t = before_tail(t, outro) if 'class="x-cta"' in t else t + outro
wr_html('kennisbank', t)

# 2. Extra inhoud op dunne dienstpagina's
for s, (label, h2, lead, paras, items) in EXTRA.items():
    if s not in m: continue
    t = rd_html(s); mk = f'<!--sv2:{s}-->'
    if mk in t: continue
    li = ''.join(f'<li>{esc(x)}</li>' for x in items)
    blk = (f'{mk}<section class="x-sec"><div class="c x-split">\n<div><h2>{esc(h2)}</h2></div>\n'
           f'<div class="sx2"><p class="x-lead">{esc(lead)}</p>' + ''.join(f'<p>{esc(p)}</p>' for p in paras)
           + (f'<ul class="x-ticks">{li}</ul>' if li else '') + '</div>\n</div></section>')
    wr_html(s, before_tail(t, blk)); print('extra', s)

# 3. FAQ toevoegen (+ FAQPage in schema) waar die ontbrak
for s, qa in FAQ_ADD.items():
    t = rd_html(s); mk = f'<!--sv2faq:{s}-->'
    if mk not in t:
        d = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in qa)
        blk = (f'{mk}<section class="x-sec x-sec--stone"><div class="c x-split">\n<div><h2>Veelgestelde vragen</h2></div>'
               f'<div class="x-faq">{d}</div>\n</div></section>')
        wr_html(s, before_tail(t, blk)); print('faq', s)
    ld = json.loads(m[s]['ld']) if m[s].get('ld') else {'@context': 'https://schema.org', '@graph': []}
    if not any(n.get('@type') == 'FAQPage' for n in ld['@graph']):
        ld['@graph'].append({'@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa]})
        m[s]['ld'] = json.dumps(ld, ensure_ascii=False)

# 4. Plaatspagina's: veelgevraagde klussen + werkwijze
DL = [('keuken-voorbereiden', 'Keuken voorbereiden', 'groepen, perilex en aansluitpunten op de juiste plek, voordat de keuken komt.'),
      ('inductiekookplaat-aansluiten', 'Inductiekookplaat aansluiten', 'op een eigen kookgroep, 1-fase of 2-fase.'),
      ('groepenkast-vervangen', 'Groepenkast vervangen', 'of uitbreiden, met een nieuw groepenschema bij oplevering.'),
      ('3-fase-aansluiting', '3-fase-aansluiting', 'aanvragen bij de netbeheerder en de meterkast erop aanpassen.'),
      ('storingen', 'Storing of stroom uit', 'onze storingsdienst is dag en nacht bereikbaar op 033 202 24 55.'),
      ('warmtepomp-aansluiten', 'Warmtepomp aansluiten', 'met een eigen groep en zo nodig een zwaardere aansluiting.')]
places = sorted(s for s in m if s.startswith('elektricien-') and s != 'elektricien-bedrijven-amersfoort')
for n, s in enumerate(places):
    t = rd_html(s); mk = f'<!--sv2:plaats-->'
    if mk in t: continue
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S)
    P = m[s]['title'].split('|')[0].replace('Elektricien', '').strip(' :-')
    P = re.split(r'[:,]', P)[0].strip() or s[12:].replace('-', ' ').title()
    rot = DL[n % len(DL):] + DL[:n % len(DL)]
    li = ''.join(f'<li><a href="{{{{U}}}}/{u}/"><b>{esc(a)}</b></a>: {esc(b)}</li>' for u, a, b in rot)
    blk = (f'{mk}<section class="x-sec"><div class="c x-split">\n<div><h2>Veel gevraagd in {esc(P)}</h2></div>\n'
           f'<div class="sx2"><p class="x-lead">Een greep uit het werk dat wij in {esc(P)} en omgeving doen, voor woning en bedrijf.</p>'
           f'<ul class="sx2-l">{li}</ul></div>\n</div></section>\n\n'
           f'<section class="x-sec x-sec--stone"><div class="c">\n<div class="x-split"><div><h2>Zo werken wij in {esc(P)}</h2></div>'
           f'<p class="x-lead">Van eerste contact tot oplevering, met één aanspreekpunt.</p></div>\n'
           '<ol class="sd-st x-steps"><li><span>1</span><b>Contact</b><p>Bel, app of vraag online een offerte aan.</p></li>'
           f'<li><span>2</span><b>Opname</b><p>Wij bekijken de situatie bij u in {esc(P)}, of beoordelen foto\'s.</p></li>'
           '<li><span>3</span><b>Vaste prijs</b><p>U weet vooraf wat het kost en wanneer wij komen.</p></li>'
           '<li><span>4</span><b>Oplevering</b><p>Wij meten de installatie door en werken het groepenschema bij.</p></li></ol>\n'
           '</div></section>')
    c = t.rfind('<section class="x-cta"')  # na de FAQ, vlak voor de afsluitende oproep
    t = t[:c] + blk + '\n\n' + t[c:] if c > 0 else before_tail(t, blk)
    wr_html(s, t); print('plaats', s, P)

# 5. Pagina's met te weinig links naar andere pagina's
LINKS = {
 'projecten': ('pj-intro', 'Bekijk ook onze diensten: <a href="{{U}}/keuken-voorbereiden/">keuken voorbereiden</a>, '
               '<a href="{{U}}/groepenkast-vervangen/">groepenkast vervangen</a> en <a href="{{U}}/storingen/">storingen</a>.'),
 'meterkast-check': ('meer', 'Meer weten? Lees over <a href="{{U}}/groepenkast-vervangen/">groepenkast vervangen</a>, '
               '<a href="{{U}}/3-fase-aansluiting/">een 3-fase-aansluiting</a> of <a href="{{U}}/meterkast-verplaatsen/">meterkast verplaatsen</a>.'),
}
for s, (sid, html) in LINKS.items():
    t = rd_html(s); mk = f'<!--sv2:links-->'
    if mk in t: continue
    i = t.find(f'id="{sid}"')
    if i < 0: print('!! geen', sid, 'op', s); continue
    e = t.find('</section>', i)
    k = t.rfind('</div>', i, e)
    t = t[:k] + f'{mk}<p class="sx2-n">{html}</p>' + t[k:]
    wr_html(s, t); print('links+', s)

# 6. Focus beveiliging: zoekwoord dat ook de URL dekt
if m.get('beveiliging', {}).get('focus') == 'alarmsysteem':
    m['beveiliging']['focus'] = 'alarmsysteem en camerabeveiliging'

# 6b. Tweede ronde tekst (EXTRA2), beveiliging-omschrijving en focus nieuwbouw-renovatie
for s, (label, h2, lead, paras, items) in EXTRA2.items():
    if s not in m: continue
    t = rd_html(s); mk = f'<!--sv2b:{s}-->'
    if mk in t: continue
    li = ''.join(f'<li>{esc(x)}</li>' for x in items)
    cls = 'x-sec x-sec--stone' if f'<!--sv2:{s}-->' in t else 'x-sec'
    blk = (f'{mk}<section class="{cls}"><div class="c x-split">\n<div><h2>{esc(h2)}</h2></div>\n'
           f'<div class="sx2"><p class="x-lead">{esc(lead)}</p>' + ''.join(f'<p>{esc(p)}</p>' for p in paras)
           + (f'<ul class="x-ticks">{li}</ul>' if li else '') + '</div>\n</div></section>')
    wr_html(s, before_tail(t, blk)); print('extra2', s)
b = m.get('beveiliging')
if b and b['desc'].startswith('Alarmsysteem of camerabeveiliging'):
    b['desc'] = b['desc'].replace('Alarmsysteem of camerabeveiliging', 'Alarmsysteem en camerabeveiliging', 1)
t = rd_html('beveiliging')
t2 = t.replace('alt="Alarmsysteem: beveiliging door Van Asch Elektrotechniek"', 'alt="Alarmsysteem en camerabeveiliging door Van Asch Elektrotechniek"')
if t2 != t: wr_html('beveiliging', t2)
if m.get('nieuwbouw-renovatie', {}).get('focus') == 'elektricien voor aannemers':
    m['nieuwbouw-renovatie']['focus'] = 'nieuwbouw en renovatie'

# 6c. Wat kost het? Prijsfactoren zonder bedragen, met FAQ-vraag in de pagina en in het schema
for s, (ond, fac, ) in ((k, v[:2]) for k, v in KOST.items()):
    if s not in m: continue
    t = rd_html(s); mk = f'<!--sv2kost:{s}-->'
    q = f'Wat kost {ond}?'
    a = ('Dat hangt af van uw situatie: ' + ', '.join(f[0].lower() + f[1:] for f in fac[:3]).replace('1-fase', '1-fase') +
         '. Stuur ons foto\'s of laat ons komen kijken, dan krijgt u een vaste prijs vooraf.')
    if mk not in t:
        li = ''.join(f'<li>{esc(x)}</li>' for x in fac)
        blk = (f'{mk}<section class="x-sec"><div class="c x-split">\n<div><h2>Wat kost {esc(ond)}?</h2></div>\n'
               f'<div class="sx2"><p class="x-lead">Elke woning is anders. Daarom krijgt u van ons altijd een vaste prijs op maat, vooraf.</p>'
               f'<p>De prijs hangt vooral af van:</p><ul class="sx2-l sx2-d">{li}</ul>'
               f'<p>Stuur ons een paar foto\'s van uw meterkast en de plek van het werk, of laat ons langskomen voor een opname. '
               f'Wij reageren meestal binnen 1 werkdag. Pas als u akkoord bent met de prijs, plannen wij het werk.</p>'
               f'<p><a class="lo-btn" href="{{{{U}}}}/offerte/">Vraag een vaste prijs aan</a></p></div>\n</div></section>')
        t = before_tail(t, blk); wr_html(s, t); print('kost', s)
    if 'class="x-faq"' in t and '<summary>Wat kost' not in t:
        j = t.find('class="x-faq"'); i = t.rfind('</details>', j, t.find('</section>', j)) + len('</details>')
        t = t[:i] + f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' + t[i:]; wr_html(s, t); print('kostfaq', s)
    ld = json.loads(m[s]['ld']) if m[s].get('ld') else None
    if ld and '@graph' in ld and f'<summary>{esc(q)}' in t:
        for n in ld['@graph']:
            if n.get('@type') == 'FAQPage' and not any(x.get('name') == q for x in n.get('mainEntity', [])):
                n['mainEntity'].append({'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}})
        m[s]['ld'] = json.dumps(ld, ensure_ascii=False)

# 7. Opgeheven pagina's uit schema (kennisbank hasPart) en HTML-sitemap halen
for s in m:
    if not m[s].get('ld') or not any(o in m[s]['ld'] for o in GO): continue
    ld = json.loads(m[s]['ld'])
    def clean(x):
        if isinstance(x, list): return [clean(i) for i in x if not (isinstance(i, dict) and any(f'/{o}/' in str(i.get('url', '')) for o in GO))]
        if isinstance(x, dict): return {k: clean(v) for k, v in x.items()}
        return x
    m[s]['ld'] = json.dumps(clean(ld), ensure_ascii=False); print('ld', s)
t = rd_html('sitemap')
for o in GO: t = re.sub(r'<li><a href="\{\{U\}\}/' + o + r'/">[^<]*</a></li>', '', t)
wr_html('sitemap', t)

json.dump(m, open(mf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(rp, 'w', encoding='utf-8').write('{\n' + ',\n'.join(f'{json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}' for k, v in rd.items()) + '\n}\n')

# CSS voor de nieuwe blokken
cp = os.path.join(H, 'assets', 'style.css'); css = open(cp, encoding='utf-8').read()
if '/* sx2 */' not in css:
    css += ('\n/* sx2 */.sx2 p:not(.x-lead){font-size:16px;line-height:1.65;color:#40504a;max-width:40em;margin:14px 0 0}'
            '.sx2-l{list-style:none;margin:18px 0 0;padding:0;display:grid;gap:10px;font-size:16px;line-height:1.5;color:#40504a}'
            '.sx2-l a{color:var(--ink);text-decoration:none}.sx2-l a:hover b{text-decoration:underline}'
            '.sx2-d{list-style:disc;padding-left:20px;gap:6px}.sx2-n{margin:18px 0 0;font-size:15.5px;color:#40504a}.sx2-n a{color:inherit;text-decoration:underline}\n')
    open(cp, 'w', encoding='utf-8').write(css)
if '/* sx2d */' not in css:
    open(cp, 'a', encoding='utf-8').write('/* sx2d */.sx2-d{list-style:disc;padding-left:20px;gap:6px}.sx2 .lo-btn{margin-top:4px}\n')
print('ok', len(m))

# 8. Eemnes en Woudenberg leken te veel op elkaar: algemene zin vervangen door een zin over de ligging
BOIL = 'Elke kern en wijk heeft zijn eigen soort werk. Zo weet u wat u van ons kunt verwachten.'
LIG = {'elektricien-eemnes': 'Eemnes ligt naast Baarn, bij het knooppunt van de A1 en de A27. Vanuit Amersfoort zijn wij er via de A1 snel, voor Eemnes-Binnen en Eemnes-Buiten.',
       'elektricien-woudenberg': 'Woudenberg ligt tussen Amersfoort, Leusden en Veenendaal, aan de rand van de Utrechtse Heuvelrug. Vanuit Amersfoort zijn wij er binnen korte tijd.'}
for s, zin in LIG.items():
    t = rd_html(s)
    if BOIL in t: wr_html(s, t.replace(BOIL, zin)); print('ligging', s)
