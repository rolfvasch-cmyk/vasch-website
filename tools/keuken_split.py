"""Keuken-voorbereiden opsplitsen: elektra en leidingwerk weer als eigen pagina (30 dec)."""
import re, json, os
C = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content') + '/'
s = open(C + 'keuken-voorbereiden.html').read()
ind = open(C + 'inductiekookplaat-aansluiten.html').read()
m = json.load(open(C + 'manifest.json'))

def sec(src, key):
    i = src.find(key); st = src.rfind('<section', 0, i); en = src.find('</section>', i) + 10
    return st, en, src[st:en]

hi = ind.find('<section class="x-hero'); he = ind.find('</section>', hi) + 10; HERO = ind[hi:he]
rv = s[s.find('<section class="rv-mini'):s.find('</section>', s.find('<section class="rv-mini')) + 10] if '<section class="rv-mini' in s else ''
if not rv:
    rv = ind[ind.find('<section class="rv-mini'):ind.find('</section>', ind.find('<section class="rv-mini')) + 10]

def hero(slug, crumb, h1, lead, ticks, img, alt):
    h = HERO
    h = re.sub(r'<nav class="crumb".*?</nav>', f'<nav class="crumb" aria-label="Kruimelpad"><a href="{{{{U}}}}/">Home</a> / <a href="{{{{U}}}}/keuken-voorbereiden/">Keuken voorbereiden</a> / <span>{crumb}</span></nav>', h, flags=re.S)
    h = re.sub(r'<h1>.*?</h1>', f'<h1>{h1}</h1>', h, flags=re.S)
    h = re.sub(r'<p class="x-lead">.*?</p>', f'<p class="x-lead">{lead}</p>', h, count=1, flags=re.S)
    h = re.sub(r'<ul class="x-ticks">.*?</ul>', '<ul class="x-ticks">' + ''.join(f'<li>{t}</li>' for t in ticks) + '</ul>', h, flags=re.S)
    h = h.replace('?dienst=kookgroep', '?dienst=keuken').replace('/inductiekookplaat-aansluiten/', f'/{slug}/')
    h = re.sub(r'<div class="x-img x-img--anim">.*?</svg>\s*</div>', f'<div class="x-img"><img width="1050" height="1400" src="{{{{T}}}}/img/p/{img}" alt="{alt}" fetchpriority="high"></div>', h, flags=re.S)
    assert f'/img/p/{img}' in h, 'hero-afbeelding niet vervangen'
    return h

def body(t):
    """Inhoud uit het uitklapblok halen en zichtbaar zetten."""
    a = t.find('<div class="tb5-mb">'); b = t.rfind('</details>')
    inner = t[a + len('<div class="tb5-mb">'):b]
    inner = inner[:inner.rfind('</div>')]
    return inner

def layout(b, p):
    """Uitklapinhoud omzetten naar dienstpagina-opbouw: wat wij doen, artikel met inhoudsopgave, FAQ."""
    intro_h = re.search(r'<h3>(.*?)</h3><p class="x-lead">(.*?)</p>', b, re.S)
    ticks = re.search(r'(<ul class="x-ticklist">.*?</ul>)(<a class="x-strip".*?</a>)?', b, re.S)
    art = re.search(r'<article class="lf-a[^"]*">(.*?)</article>', b, re.S).group(1)
    faq = re.search(r'(<div class="x-faq">.*?</div>)\s*</div>', b, re.S).group(1)
    art = re.sub(r'<h3 id="([^"]+)">(.*?)</h3>', r'<h2 id="\1">\2</h2>', art)
    toc = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', art)
    out = (f'<section class="x-sec"><div class="c x-split"><div><h2>{intro_h.group(1)}</h2><p class="x-lead">{intro_h.group(2)}</p></div>'
           f'<div>{ticks.group(1)}{ticks.group(2) or ""}</div></div></section>\n')
    out += ('<section class="x-sec lf"><div class="c lf-g"><aside class="lf-toc lf-toc--dp"><p>Op deze pagina</p><ol>'
            + ''.join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", h)}</a></li>' for i, h in toc)
            + '</ol><a class="btn btn-cta" href="{{U}}/offerte/?dienst=keuken">Offerte aanvragen</a></aside>'
            f'<article class="lf-a lfv lfv-auto">{art}</article></div></section>\n')
    out += f'<section class="x-sec x-sec--stone"><div class="c x-split"><div><h2>Veelgestelde vragen over {p["focus"]}</h2></div>{faq}</div></section>'
    return out

def cta(h2):
    return f'<section class="x-cta"><div class="c"><h2>{h2}</h2><div class="x-cta-b"><a class="btn btn-cta" href="{{{{U}}}}/offerte/?dienst=keuken">Offerte aanvragen</a><a class="x-cta-tel" href="tel:+31332022455"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg> 033 202 24 55</a></div></div></section>'

P = {
 'keuken-elektra-aanleggen': dict(key='id="elektra"', crumb='Elektra', h1='Keuken elektra aanleggen: groepen, perilex en stopcontacten',
   lead='Keuken elektra aanleggen voor uw nieuwe keuken: een kookgroep met perilex, eigen groepen voor oven, vaatwasser en kokendwaterkraan, en stopcontacten op de hoogte van uw leidingschema. Wij nemen de meterkast mee als die te klein is.',
   ticks=['Volgens het leidingschema van uw keukenzaak', 'Vaste prijs vooraf', 'U betaalt pas als alles werkt'],
   img='keuken-nieuw-kookplaat.webp', alt='Keuken elektra aanleggen: nieuwe keuken met kookplaat en stopcontacten op het werkblad',
   title='Keuken elektra aanleggen: groepen en perilex | Van Asch',
   desc='Keuken elektra aanleggen? Wij leggen de kookgroep met perilex, eigen groepen en stopcontacten aan volgens uw leidingschema. Vaste prijs vooraf.',
   focus='keuken elektra aanleggen', cta='Elektra voor uw keuken nodig?',
   faq=['Hoeveel groepen heeft een keuken nodig?', 'Moet de oven op een eigen groep?', 'Wat is het verschil tussen een 2-fase en 3-fase perilex?', 'Kan ik de elektra van mijn keuken zelf aanleggen?', 'Werken jullie met de tekening van mijn keukenzaak?', 'Hoe lang duurt het aanleggen van de elektra?']),
 'leidingwerk-keuken-verleggen': dict(key='id="water-en-afvoer"', crumb='Leidingwerk', h1='Leidingwerk keuken verleggen: water en afvoer op de juiste plek',
   lead='Leidingwerk in de keuken verleggen is nodig als de spoelbak, vaatwasser of kokendwaterkraan op een andere plek komt. Wij verleggen koud en warm water en de afvoer naar de plekken uit uw leidingschema, met goed afschot en hoekstopkranen onder het aanrecht.',
   ticks=['Water en afvoer volgens tekening', 'Ook naar een kookeiland', 'Eén partij van sloop tot schilderwerk'],
   img='keuken-koelkastpunt.webp', alt='Leidingwerk keuken verleggen: water en elektra in de wand voorbereid voor de nieuwe keuken',
   title='Leidingwerk keuken verleggen: water en afvoer | Van Asch',
   desc='Leidingwerk keuken verleggen? Wij verleggen water en afvoer naar de plek uit uw leidingschema, ook naar een kookeiland. Vaste prijs vooraf.',
   focus='leidingwerk keuken verleggen', cta='Leidingen in uw keuken verleggen?',
   faq=['Kan de spoelbak zomaar naar een andere plek?', 'Kunnen jullie leidingen naar een kookeiland aanleggen?', 'Wie sluit de kraan en vaatwasser aan?', 'Moet de gasleiding eruit bij inductie?', 'Werken jullie met mijn keukenzaak samen?', 'Hoe lang duurt het verleggen?']),
}
hub_ld = json.loads(m['keuken-voorbereiden']['ld'])
faqg = [g for g in hub_ld['@graph'] if g['@type'] == 'FAQPage'][0]
for slug, p in P.items():
    st, en, t = sec(s, p['key'])
    h2 = re.search(r'<h2>(.*?)</h2>', t).group(1)
    lead = re.search(r'<p class="x-lead kk-mg-l"[^>]*>(.*?)</p>', t, re.S).group(1)
    page = hero(slug, p['crumb'], p['h1'], p['lead'], p['ticks'], p['img'], p['alt']) + '\n'
    page += layout(body(t), p) + '\n' + rv + '\n' + cta(p['cta']) + '\n'
    open(C + slug + '.html', 'w').write(page)
    qs = [q for q in faqg['mainEntity'] if q['name'] in p['faq']]
    assert len(qs) == len(p['faq']), (slug, len(qs))
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Service', 'name': p['h1'].split(':')[0], 'serviceType': p['focus'], 'areaServed': 'Amersfoort en Midden-Nederland', 'provider': {'@id': '{{U}}/#org'}, 'url': '{{U}}/' + slug + '/'},
        {'@type': 'FAQPage', 'mainEntity': qs},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': '{{U}}/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Keuken voorbereiden', 'item': '{{U}}/keuken-voorbereiden/'}, {'@type': 'ListItem', 'position': 3, 'name': p['crumb'], 'item': '{{U}}/' + slug + '/'}]}]}
    m[slug] = {'title': p['title'], 'desc': p['desc'], 'bodycls': 'page-ds2 excl', 'scripts': [], 'focus': p['focus'], 'ld': json.dumps(ld, ensure_ascii=False)}
    faqg['mainEntity'] = [q for q in faqg['mainEntity'] if q['name'] not in p['faq']]
    # korte vervanger op de hub
    short = (f'<section class="x-sec kk-mg kk-tease" id="{p["key"][4:-1]}"><div class="c"><div class="x-head" data-kk-rv><div><p class="eyebrow">{p["crumb"]}</p><h2>{h2}</h2></div></div>'
             f'<p class="x-lead kk-mg-l" data-kk-rv>{lead}</p><a class="btn btn-line" href="{{{{U}}}}/{slug}/">Lees alles over {p["crumb"].lower()} in de keuken</a></div></section>')
    s = s[:st] + short + s[en:]
m['keuken-voorbereiden']['ld'] = json.dumps(hub_ld, ensure_ascii=False)
open(C + 'keuken-voorbereiden.html', 'w').write(s)
json.dump(m, open(C + 'manifest.json', 'w'), ensure_ascii=False, indent=1)
r = json.load(open(C + 'redirects.json'))
for slug in P: r.pop(slug, None)
json.dump(r, open(C + 'redirects.json', 'w'), ensure_ascii=False, indent=1)
print('ok')
