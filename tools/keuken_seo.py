# Keuken-SEO: twee nieuwe dienstpagina's (elektra keuken aanleggen, leidingwerk keuken verleggen)
# + titels/teksten op bestaande keukenpagina's en interne links. Draaien vanuit repo-root: python3 tools/keuken_seo.py
import json, re, html, os

C = 'vasch-site/content/'
man = json.load(open(C + 'manifest.json'))
src = open(C + 'inductiekookplaat-aansluiten.html').read()

def sec(cls_start):
    a = src.index(cls_start); b = src.index('</section>', a) + 10
    return src[a:b]

MCTA = sec('<section class="mcta">')
RV = sec('<section class="rv-mini">')
ARROW = re.search(r'<a class="x-row"[^>]*>.*?(<svg.*?</svg>)</a>', src, re.S).group(1)
TEL_SVG = re.search(r'<a class="btn btn-line" href="tel:\+31853039293">(<svg.*?</svg>)', src, re.S).group(1)
STRIP_SVG = re.search(r'<a class="x-strip"[^>]*>.*?(<svg.*?</svg>)</a>', src, re.S).group(1)
CHIPS = re.search(r'<div class="x-chips">.*?</div>', src, re.S).group(0)
AREA = json.loads(man['inductiekookplaat-aansluiten']['ld'])['@graph'][0]['areaServed']

def slugid(t):
    t = t.lower()
    t = re.sub(r'[^a-z0-9 -]', '', t.replace('ë', 'e').replace('é', 'e').replace('ó', 'o'))
    return re.sub(r'\s+', '-', t.strip())[:48].rstrip('-')

def page(slug, crumb, h1, lead, img, alt, cta_dienst, intro_h2, intro_lead, ticks, strip, sections, steps, faq, related, near_label, cta_h2):
    toc = ''.join(f'<li><a href="#{slugid(h)}">{html.escape(h)}</a></li>' for h, _ in sections)
    art = ''.join(f'<h2 id="{slugid(h)}">{html.escape(h)}</h2>{body}' for h, body in sections)
    st = ''.join(f'<li><span>{i+1}</span><b>{html.escape(t)}</b><p>{html.escape(d)}</p></li>' for i, (t, d) in enumerate(steps))
    fq = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faq)
    rel = ''.join(f'<a class="x-row" href="{{{{U}}}}/{u}/"><b>{html.escape(t)}</b><span></span>{ARROW}</a>' for u, t in related)
    out = f'''<section class="x-hero"><div class="c x-hg">
<div><nav class="crumb" aria-label="Kruimelpad"><a href="{{{{U}}}}/">Home</a> / <a href="{{{{U}}}}/keuken-voorbereiden/">Keukens</a> / <span>{html.escape(crumb)}</span></nav>
<h1>{html.escape(h1)}</h1>
<p class="x-lead">{lead}</p>
<div class="x-act"><a class="btn btn-cta" href="{{{{U}}}}/offerte/?dienst={cta_dienst}">Offerte aanvragen</a><a class="btn btn-line" href="tel:+31853039293">{TEL_SVG} 085 303 92 93</a></div>
<ul class="x-ticks"><li>Vaste prijs vooraf</li><li>Meestal binnen 1 werkdag reactie</li><li>Volgens NEN 1010</li></ul></div>
<div class="x-img"><img src="{{{{T}}}}/img/p/{img}" alt="{html.escape(alt)}" style="object-position:50% 45%" fetchpriority="high"></div>
</div></section>
<section class="x-sec"><div class="c x-split">
<div><h2>{html.escape(intro_h2)}</h2><p class="x-lead">{intro_lead}</p></div>
<div><ul class="x-ticklist">{''.join('<li>' + html.escape(t) + '</li>' for t in ticks)}</ul><a class="x-strip" href="{{{{U}}}}/{strip[0]}/"><span class="x-strip-t"><b>{html.escape(strip[1])}</b><span>{html.escape(strip[2])}</span></span>{STRIP_SVG}</a></div>
</div></section>
<section class="x-sec lf"><div class="c lf-g">
<aside class="lf-toc"><p>Op deze pagina</p><ol>{toc}</ol><a class="btn btn-cta" href="{{{{U}}}}/offerte/?dienst={cta_dienst}">Offerte aanvragen</a></aside>
<article class="lf-a">{art}</article>
</div></section>
{MCTA}
<section class="x-sec x-sec--stone"><div class="c">
<div class="x-split"><div><h2>Zo werken wij</h2></div><p class="x-lead">Van tekening tot oplevering, met één aanspreekpunt.</p></div>
<ol class="sd-st x-steps">{st}</ol>
</div></section>
{RV}
<section class="x-sec"><div class="c x-split">
<div><h2>Veelgestelde vragen</h2></div><div class="x-faq">{fq}</div>
</div></section>
<section class="x-sec x-sec--stone"><div class="c x-split">
<div><h2>Ook interessant</h2></div>
<div><div class="x-rows x-rows--1">{rel}</div><div class="x-near" style="margin-top:28px"><b>{html.escape(near_label)}</b>{CHIPS}</div></div>
</div></section>
<section class="x-cta"><div class="c"><h2>{html.escape(cta_h2)}</h2><div class="x-cta-b"><a class="btn btn-cta" href="{{{{U}}}}/offerte/?dienst={cta_dienst}">Offerte aanvragen</a><a class="x-cta-tel" href="tel:+31853039293">{TEL_SVG} 085 303 92 93</a></div></div></section>
'''
    open(C + slug + '.html', 'w').write(out)
    return faq

def ld(slug, name, crumb, faq):
    g = [{"@type": "Service", "name": name, "serviceType": name, "provider": {"@id": "{{U}}/#org"}, "areaServed": AREA, "url": "{{U}}/" + slug + "/"},
         {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
         {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": "{{U}}/"},
                                                         {"@type": "ListItem", "position": 2, "name": "Keukens", "item": "{{U}}/keuken-voorbereiden/"},
                                                         {"@type": "ListItem", "position": 3, "name": crumb, "item": "{{U}}/" + slug + "/"}]}]
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)

P = lambda *ps: ''.join('<p>' + p + '</p>' for p in ps)
U = '{{U}}'

# ---------------- pagina 1: elektra keuken aanleggen ----------------
faq1 = page(
    'keuken-elektra-aanleggen', 'Elektra keuken aanleggen', 'Elektra voor uw keuken aanleggen',
    'Een nieuwe keuken vraagt meer van uw installatie dan u denkt: een kookgroep met perilex, eigen groepen voor oven en vaatwasser en genoeg stopcontacten boven het werkblad. Wij leggen de elektra van uw keuken aan volgens het leidingschema van uw keukenzaak, veilig en volgens NEN 1010.',
    'keuken-wcd-voorbereid.webp', 'Elektra voor een nieuwe keuken voorbereid door Van Asch Elektrotechniek', 'keuken',
    'Wat wij aanleggen in uw keuken', 'Precies wat uw keuken nodig heeft, op de plek en hoogte van de tekening.',
    ['Kookgroep met perilex, 2- of 3-fase', 'Eigen groep voor oven of combimagnetron', 'Eigen groep voor de vaatwasser', 'Eigen groep voor een kokendwaterkraan',
     'Stopcontacten boven het werkblad, op twee groepen bij veel apparaten', 'Aansluitingen voor afzuigkap en koelkast', 'Verlichting onder de kastjes of boven het eiland, met schakelaar of dimmer', 'Voeding naar het kookeiland via de vloer'],
    ('keuken-check', 'Hoeveel groepen heeft uw keuken nodig?', 'Doe de gratis keuken-check in 2 minuten.'),
    [
     ('Hoeveel groepen heeft een keuken nodig?', P(
        'Een moderne keuken heeft meestal vier tot zes eigen groepen. De kookplaat krijgt een kookgroep, en oven, vaatwasser en kokendwaterkraan krijgen elk een eigen groep. Zo valt er niets uit als alles tegelijk aan staat.',
        'Daarnaast komen de stopcontacten boven het werkblad op een eigen groep. Gebruikt u veel apparaten tegelijk, zoals een waterkoker, koffiemachine en airfryer, dan verdelen wij die stopcontacten over twee groepen. Wilt u het voor uw eigen keuken uitrekenen? Doe dan de <a href="' + U + '/keuken-check/">keuken-check</a> of lees <a href="' + U + '/kennisbank-hoeveel-groepen-keuken/">hoeveel groepen een keuken nodig heeft</a>.')),
     ('Kookgroep en perilex: 2-fase of 3-fase?', P(
        'Een inductiekookplaat sluiten wij aan op een eigen kookgroep, meestal via een perilex-contactdoos onder of achter de kookplaat. Bij een 2-fase aansluiting worden de kookzones over twee groepen verdeeld, bij 3-fase over drie. Welke u nodig heeft, staat in het voorschrift van de kookplaat en hangt af van uw aansluiting.',
        'Ook op een 1-fase aansluiting is een 2-fase kookgroep vaak mogelijk. Komen er meer grote verbruikers bij, zoals een warmtepomp of laadpaal, dan is 3-fase verstandiger. Meer hierover leest u bij <a href="' + U + '/inductiekookplaat-aansluiten/">inductiekookplaat aansluiten</a> en <a href="' + U + '/kennisbank-krachtstroom-perilex/">krachtstroom en perilex</a>.')),
     ('Stopcontacten en verlichting op de juiste hoogte', P(
        'Stopcontacten boven het werkblad komen meestal op ongeveer 10 tot 20 centimeter boven het blad, zodat ze net boven de achterwand of plint uitkomen. De aansluitingen voor vaatwasser, oven en koelkast zitten achter of onder de kasten, op de plek die de keukenzaak op de tekening aangeeft.',
        'Ook de verlichting nemen wij mee: spots onder de bovenkasten, een lamp boven het kookeiland of de eettafel, en desgewenst een dimmer of slimme schakelaar. Zie ook <a href="' + U + '/kennisbank-stopcontacten-keuken-hoogte/">stopcontacten in de keuken</a> en <a href="' + U + '/kennisbank-verlichting-keuken/">verlichting in de keuken</a>.')),
     ('Werken volgens het leidingschema', P(
        'Bij een nieuwe keuken krijgt u van de keukenzaak een leidingschema, ook wel technische tekening genoemd. Daarop staan alle aansluitpunten met hun hoogte en afstand. Wij zetten die punten vooraf op de wand uit en leggen alles op de millimeter aan, zodat de keukenmonteur direct kan plaatsen.',
        'Heeft u nog geen tekening, of klopt er iets niet? Dan denken wij mee en overleggen wij met de keukenzaak. Lees ook <a href="' + U + '/kennisbank-leidingschema-lezen/">hoe u een leidingschema leest</a>.')),
     ('Past het in uw meterkast?', P(
        'Een nieuwe keuken betekent vaak twee tot vier extra groepen. Is er ruimte in uw groepenkast, dan plaatsen wij die erbij. Is de kast vol, of zitten er nog draaistoppen in, dan breiden wij de groepenkast uit of <a href="' + U + '/groepenkast-vervangen/">vervangen wij hem</a>. Dat bespreken wij vooraf, zodat u niet voor verrassingen komt te staan.',
        'Twijfelt u? Doe dan de <a href="' + U + '/meterkast-check/">meterkast-check</a> of stuur ons een foto van uw meterkast met het deurtje open.')),
     ('Wat bepaalt de kosten?', P(
        'De prijs hangt af van het aantal groepen en aansluitpunten, de afstand tussen meterkast en keuken, of er sleuven in de muur of vloer nodig zijn, en of de groepenkast moet worden uitgebreid. Een kookeiland of een overstap van gas naar inductie vraagt meer werk dan een keuken die op dezelfde plek terugkomt.',
        'U krijgt van ons altijd een vaste prijs vooraf, op basis van de tekening en een paar foto\'s. Zo weet u precies waar u aan toe bent.')),
     ('Alleen de elektra, of de hele keuken voorbereiden?', P(
        'Wij leggen de elektra los aan, maar kunnen ook alles voor u regelen: de oude keuken slopen, het leidingwerk voor water en afvoer verleggen, en daarna stucwerk en schilderwerk. U heeft dan één aanspreekpunt en één planning, terugrekenend vanaf de leverdatum. Lees meer bij <a href="' + U + '/keuken-voorbereiden/">keuken voorbereiden</a> en <a href="' + U + '/leidingwerk-keuken-verleggen/">leidingwerk in de keuken verleggen</a>.')),
    ],
    [('Tekening en foto\'s', 'Stuur ons het leidingschema van uw keukenzaak en een foto van de meterkast.'),
     ('Vaste prijs', 'U krijgt een vaste prijs voor alle groepen en aansluitpunten.'),
     ('Aanleggen', 'Wij zetten de punten uit, leggen de leidingen aan en plaatsen de nieuwe groepen.'),
     ('Doormeten en opleveren', 'Wij meten alle groepen door en leveren op met een bijgewerkt groepenschema.')],
    [('Hoeveel groepen heeft een keuken nodig?', 'Meestal vier tot zes eigen groepen: een kookgroep voor de kookplaat, eigen groepen voor oven, vaatwasser en kokendwaterkraan, en één of twee groepen voor de stopcontacten boven het werkblad.'),
     ('Moet de oven op een eigen groep?', 'Ja, een oven of combimagnetron hoort op een eigen groep. Samen met andere apparaten op één groep slaat de zekering anders snel af.'),
     ('Wat is het verschil tussen een 2-fase en 3-fase perilex?', 'Bij 2-fase wordt de kookplaat over twee groepen verdeeld, bij 3-fase over drie. Welke u nodig heeft, staat in het voorschrift van de kookplaat en hangt af van uw aansluiting.'),
     ('Kan ik de elektra van mijn keuken zelf aanleggen?', 'Het aanleggen van nieuwe groepen en een kookgroep is werk voor een erkend installateur. Een fout kan brand veroorzaken en gevolgen hebben voor uw verzekering en de garantie van uw apparaten.'),
     ('Werken jullie met de tekening van mijn keukenzaak?', 'Ja. Wij werken precies volgens het leidingschema van uw keukenzaak en stemmen de planning af op de leverdatum.'),
     ('Hoe lang duurt het aanleggen van de elektra?', 'Bij een keuken op dezelfde plek vaak één tot twee dagen. Moet de groepenkast worden uitgebreid of komt er een kookeiland, dan plannen wij iets meer tijd in.')],
    [('keuken-voorbereiden', 'Keuken voorbereiden'), ('inductiekookplaat-aansluiten', 'Inductiekookplaat aansluiten'), ('leidingwerk-keuken-verleggen', 'Leidingwerk keuken verleggen'), ('kookeiland-aansluiten', 'Kookeiland aansluiten')],
    'Keuken elektra aanleggen in', 'Elektra voor uw keuken nodig?')

man['keuken-elektra-aanleggen'] = {
    'title': 'Elektra keuken aanleggen | Groepen en perilex | Van Asch',
    'desc': 'Elektra voor uw nieuwe keuken laten aanleggen? Kookgroep met perilex, eigen groepen voor oven en vaatwasser en stopcontacten volgens de tekening. Vaste prijs.',
    'ld': ld('keuken-elektra-aanleggen', 'Elektra keuken aanleggen', 'Elektra keuken aanleggen', faq1),
    'bodycls': 'page-ds2', 'scripts': [], 'focus': 'elektra keuken aanleggen'}

# ---------------- pagina 2: leidingwerk keuken verleggen ----------------
faq2 = page(
    'leidingwerk-keuken-verleggen', 'Leidingwerk keuken verleggen', 'Leidingwerk in de keuken verleggen',
    'Komt de spoelbak op een andere plek, of krijgt u een kookeiland? Dan moeten water, afvoer en elektra mee. Wij passen het leidingwerk van uw keuken aan volgens de tekening van uw keukenzaak, zodat alles klopt als de keuken wordt geplaatst.',
    'keuken-leidingen.webp', 'Leidingwerk voor een nieuwe keuken verlegd door Van Asch Elektrotechniek', 'keuken',
    'Wanneer moet het leidingwerk mee?', 'Bij bijna elke nieuwe indeling. Ook als de keuken op dezelfde plek komt, verschuiven de aansluitpunten vaak.',
    ['De spoelbak of vaatwasser komt op een andere plek', 'U krijgt een kookeiland met kookplaat of spoelbak', 'U stapt over van gas naar inductie', 'Er komt een kokendwaterkraan of koelkast met waterfilter',
     'De oude leidingen zitten in de weg of zijn verouderd', 'De keukenzaak heeft een nieuwe tekening gemaakt'],
    ('keuken-check', 'Wat heeft uw nieuwe keuken nodig?', 'Doe de gratis keuken-check in 2 minuten.'),
    [
     ('Wat verleggen wij?', P(
        'Wij verleggen of vernieuwen koud en warm water naar de spoelbak en de kraan, de afvoer van spoelbak en vaatwasser, en alle elektra: groepen, stopcontacten en de kookgroep. Onder het aanrecht plaatsen wij hoekstopkranen, zodat de kraan en vaatwasser later eenvoudig kunnen worden aangesloten.',
        'Stapt u over van gas naar inductie, dan doppen wij de gasleiding naar het oude kooktoestel veilig af. Zie ook <a href="' + U + '/kennisbank-van-gas-naar-inductie-stappen/">van gas naar inductie</a>.')),
     ('Afvoer: hoogte en afschot', P(
        'Een afvoer moet goed aflopen. Daarom leggen wij de afvoerleiding met voldoende afschot naar de standleiding, zodat het water niet blijft staan en er geen luchtjes ontstaan. De hoogte van het afvoerpunt in de wand staat op de tekening van uw keukenzaak en past bij de spoelbak en de vaatwasser die u kiest.',
        'Komt de spoelbak ver van de oude afvoer, of in een kookeiland, dan kijken wij hoe de afvoer het beste kan lopen: door de vloer, in de wand of langs een kastruimte. Dat bespreken wij vooraf.')),
     ('Leidingen in de vloer, wand of plafond', P(
        'Bij een kookeiland lopen water, afvoer en stroom meestal door de vloer. Bij een betonvloer kan dat via een sleuf of via de kruipruimte; bij een houten vloer vaak tussen de balken. Langs de wand frezen wij sleuven die na het stucwerk niet meer te zien zijn.',
        'Lees meer over het aansluiten van een eiland bij <a href="' + U + '/kookeiland-aansluiten/">kookeiland aansluiten</a>.')),
     ('Werken volgens de technische tekening', P(
        'De keukenzaak levert een leidingschema met alle aansluitpunten, hoogtes en maten. Wij zetten die punten vooraf op de wand uit, zodat alles op de juiste plek komt. Zo past de keuken op de dag van levering zonder gezaag of improvisatie. Lees ook <a href="' + U + '/kennisbank-leidingschema-lezen/">hoe u een leidingschema leest</a>.')),
     ('Wat bepaalt de kosten?', P(
        'De prijs hangt af van hoe ver de aansluitpunten verschuiven, of er door de vloer moet worden gewerkt, het aantal aansluitingen en of de wanden daarna moeten worden gestuct. Een keuken op dezelfde plek is eenvoudiger dan een nieuwe indeling met kookeiland.',
        'U krijgt van ons altijd een vaste prijs vooraf, op basis van de tekening en een paar foto\'s van de huidige keuken.')),
     ('Alles in één keer: van sloop tot schilderwerk', P(
        'Het leidingwerk is een onderdeel van het voorwerk voor een nieuwe keuken. Wij kunnen ook de oude keuken slopen, de elektra aanleggen en daarna het stucwerk en schilderwerk verzorgen. U heeft dan één aanspreekpunt en één planning. Lees meer bij <a href="' + U + '/keuken-voorbereiden/">keuken voorbereiden</a> en <a href="' + U + '/keuken-elektra-aanleggen/">elektra keuken aanleggen</a>.')),
    ],
    [('Tekening en foto\'s', 'Stuur ons de tekening van uw keukenzaak en foto\'s van de huidige keuken.'),
     ('Vaste prijs', 'U krijgt een vaste prijs voor water, afvoer en elektra.'),
     ('Verleggen', 'Wij zetten de punten uit en verleggen leidingen, afvoer en elektra.'),
     ('Controle', 'Wij testen alles op lekkage en meten de elektra door, vóórdat de wanden dicht gaan.')],
    [('Kan de spoelbak zomaar naar een andere plek?', 'Meestal wel. Water en elektra zijn flexibel; de afvoer is het belangrijkste punt, want die moet met afschot kunnen aflopen. Wij kijken vooraf hoe dat het beste kan.'),
     ('Kunnen jullie leidingen naar een kookeiland aanleggen?', 'Ja. Water, afvoer en stroom lopen dan meestal door de vloer naar het eiland. Hoe, hangt af van het soort vloer.'),
     ('Wie sluit de kraan en vaatwasser aan?', 'Wij leggen de leidingen aan tot en met de hoekstopkranen en de afvoer. Het aansluiten van kraan en apparaten doet meestal de keukenmonteur; dat kunnen wij ook verzorgen.'),
     ('Moet de gasleiding eruit bij inductie?', 'De gasleiding naar het kooktoestel wordt veilig afgedopt. Dat doen wij in hetzelfde werk.'),
     ('Werken jullie met mijn keukenzaak samen?', 'Ja. Wij werken volgens het leidingschema van de keukenzaak en stemmen de planning af op de leverdatum.'),
     ('Hoe lang duurt het verleggen?', 'Vaak één tot twee dagen, afhankelijk van hoeveel er verandert. Daarna volgt eventueel stucwerk, met droogtijd.')],
    [('keuken-voorbereiden', 'Keuken voorbereiden'), ('keuken-elektra-aanleggen', 'Elektra keuken aanleggen'), ('kookeiland-aansluiten', 'Kookeiland aansluiten'), ('kennisbank-keuken-water-afvoer-verleggen', 'Water en afvoer verleggen: waar let u op?')],
    'Leidingwerk keuken verleggen in', 'Leidingwerk in uw keuken verleggen?')

man['leidingwerk-keuken-verleggen'] = {
    'title': 'Leidingwerk keuken verleggen of aanpassen | Van Asch',
    'desc': 'Water, afvoer en elektra in de keuken verleggen voor een nieuwe indeling of kookeiland? Wij passen het leidingwerk aan volgens de tekening. Vaste prijs.',
    'ld': ld('leidingwerk-keuken-verleggen', 'Leidingwerk keuken verleggen', 'Leidingwerk keuken verleggen', faq2),
    'bodycls': 'page-ds2', 'scripts': [], 'focus': 'leidingwerk keuken verleggen'}

# ---------------- titels bestaande pagina's ----------------
man['inductiekookplaat-aansluiten']['title'] = 'Inductie aansluiten: kookgroep en perilex | Van Asch'
man['inductiekookplaat-aansluiten']['desc'] = 'Inductiekookplaat laten aansluiten of een kookgroep laten aanleggen? Wij plaatsen de perilex, 2- of 3-fase, ook bij overstap van gas. Vaste prijs vooraf.'
man['keuken-voorbereiden']['title'] = 'Keuken voorbereiden voor plaatsing | Van Asch'
man['kennisbank-keuken-slopen']['title'] = 'Oude keuken slopen en afvoeren: waar let u op? | Van Asch'
man['keuken-voorbereiden-amersfoort']['title'] = 'Keukeninstallateur Amersfoort | Keuken voorbereiden'
man['keuken-voorbereiden-amersfoort']['desc'] = 'Keukeninstallateur in Amersfoort: wij slopen, leggen elektra en leidingwerk aan en verzorgen stucwerk en schilderwerk. Klaar voor montage, vaste prijs.'

json.dump(man, open(C + 'manifest.json', 'w'), ensure_ascii=False, indent=1)

# ---------------- interne links ----------------
def sub(f, a, b, cnt=1):
    s = open(C + f).read()
    if b in s: return
    assert a in s, (f, a[:60])
    open(C + f, 'w').write(s.replace(a, b, cnt))

# menu en footer
sub('_header.html', '<li><a href="{{U}}/inductiekookplaat-aansluiten/">Inductiekookplaat aansluiten</a></li>',
    '<li><a href="{{U}}/keuken-elektra-aanleggen/">Elektra keuken aanleggen</a></li><li><a href="{{U}}/leidingwerk-keuken-verleggen/">Leidingwerk keuken verleggen</a></li><li><a href="{{U}}/inductiekookplaat-aansluiten/">Inductiekookplaat aansluiten</a></li>')
sub('_header.html', '<a href="{{U}}/inductiekookplaat-aansluiten/">Inductiekookplaat aansluiten</a><a href="{{U}}/kookeiland-aansluiten/">',
    '<a href="{{U}}/keuken-elektra-aanleggen/">Elektra keuken aanleggen</a><a href="{{U}}/leidingwerk-keuken-verleggen/">Leidingwerk keuken verleggen</a><a href="{{U}}/inductiekookplaat-aansluiten/">Inductiekookplaat aansluiten</a><a href="{{U}}/kookeiland-aansluiten/">')
