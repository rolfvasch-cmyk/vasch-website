"""Thuisbatterij ronde 3 (21 dec), n.a.v. scan van ±55 thuisbatterij-sites in Midden-Nederland.
Blijft bij 9 pagina's + keuzehulp (keuze Rolf 13 dec): geen nieuwe plaats- of merkpagina's,
wel de onderwerpen die concurrenten wel en wij niet hadden, en een themablok met alle links.
Idempotent: markers <!--tbv3:slug--> en <!--tbc-->...<!--/tbc-->. Draai na seo_v2/keuken-scripts."""
import json, re, os
H = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
C = os.path.join(H, 'content')
M = os.path.join(C, 'manifest.json')
m = json.load(open(M, encoding='utf-8'))
AR = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
U = '{{U}}'

def rd(s): return open(os.path.join(C, s + '.html'), encoding='utf-8').read()
def wr(s, t): open(os.path.join(C, s + '.html'), 'w', encoding='utf-8').write(t)
def strip(t, mk): return re.sub(r'\n*<!--' + mk + r'-->.*?<!--/' + mk + r'-->\n*', '\n', t, flags=re.S)

# ---------- 1. hub: 'Voordat u kiest' (6 onderwerpen die bij ons ontbraken) ----------
def art(i, h, ps, href, link):
    return (f'<article id="{i}"><h3>{h}</h3>' + ''.join(f'<p>{p}</p>' for p in ps)
            + f'<a href="{U}/{href}">{link} {AR}</a></article>')
HUB = ('<section class="x-sec tbx3 tbv3"><div class="c"><div class="x-head"><p class="eyebrow">Voordat u kiest</p>'
       '<h2>Zonder zonnepanelen, levensduur en veilig plaatsen</h2></div><div class="tbx3-g">'
 + art('zonder-zonnepanelen', 'Thuisbatterij zonder zonnepanelen?',
       ['Dat kan, met een dynamisch energiecontract. De batterij laadt als stroom goedkoop is, bijvoorbeeld \'s nachts of op een zonnige middag, en u gebruikt die stroom als hij duur is.',
        'Het verschil tussen goedkope en dure uren bepaalt wat het oplevert. Levert u netstroom later terug, dan speelt de dubbele energiebelasting. Wij rekenen eerlijk voor u uit of het loont.'],
       'thuisbatterij-dynamisch-contract-berekenen/', 'Bereken het met een dynamisch contract')
 + art('levensduur', 'Levensduur en garantie',
       ['De batterijen die wij plaatsen gebruiken LFP-cellen (lithium-ijzerfosfaat). Die gaan duizenden laadbeurten mee en zijn stabieler dan oudere lithiumtypes.',
        'Garantie verschilt per merk en geldt meestal voor een aantal jaren of een aantal laadbeurten. In de offerte staat precies welke garantie u krijgt, op de batterij, de omvormer en ons werk.'],
       'kennisbank-sigenergy-thuisbatterij/', 'Bekijk de Sigenergy-batterij')
 + art('winter', 'Wat doet de batterij in de winter?',
       ['In de winter leveren zonnepanelen minder, dus raakt de batterij minder vaak vol met eigen stroom. In de zomer haalt u het meeste voordeel.',
        'Met een dynamisch contract kan de batterij in de winter laden op goedkope uren. Zo blijft hij het hele jaar nuttig. Hoe groot de batterij moet zijn, stemmen wij af op uw verbruik in zomer én winter.'],
       'kennisbank-thuisbatterij-hoeveel-kwh/', 'Hoeveel kWh heeft u nodig?')
 + art('netcongestie', 'Terugleverkosten en een vol stroomnet',
       ['Veel energieleveranciers rekenen terugleverkosten: u betaalt voor stroom die u teruglevert. Met een batterij levert u minder terug en gebruikt u meer zelf.',
        'Op veel plekken in Midden-Nederland is het stroomnet vol (netcongestie). Een batterij vangt uw pieken op, zodat u minder het net op stuurt op drukke momenten.'],
       'kennisbank-salderen-stopt-thuisbatterij/', 'Wat verandert er in 2027?')
 + art('veilig-plaatsen', 'Veilig geplaatst',
       ['Een batterij hangt of staat binnen: droog, vorstvrij en uit de zon, bijvoorbeeld in de garage, berging, bijkeuken of op zolder. Liever niet in een slaapkamer of op de vluchtroute, zoals een gang of trap.',
        'Wij volgen de installatievoorschriften van de fabrikant, sluiten aan op een eigen groep met de juiste beveiliging en werken volgens NEN 1010.'],
       'groepenkast-uitbreiden/', 'Groepenkast uitbreiden voor uw batterij')
 + art('warmtepomp-laadpaal', 'Met warmtepomp of laadpaal',
       ['Heeft u een warmtepomp of een elektrische auto, dan gebruikt u \'s avonds en in de winter meer stroom. Dan past vaak een grotere batterij of een 3-fase systeem.',
        'Een slim systeem stuurt de batterij, de warmtepomp en de laadpaal samen aan. Wij kijken of uw meterkast dat aankan en wat de beste volgorde is.'],
       'thuisbatterij-keuzehulp/', 'Stel uw batterij samen')
 + '</div></div></section>')

def put_hub():
    s = 'thuisbatterij'; t = strip(rd(s), 'tbv3:hub')
    i = t.find('<section class="x-sec tbx3">'); j = t.find('</section>', i) + len('</section>')
    t = t[:j] + '\n<!--tbv3:hub-->' + HUB + '<!--/tbv3:hub-->' + t[j:]
    wr(s, t)

# ---------- 2. rekentools: uitleg die bij concurrenten wel en bij ons niet stond ----------
def split(h, lead, items, extra=''):
    li = ''.join(f'<li>{x}</li>' for x in items)
    return (f'<section class="x-sec x-sec--stone"><div class="c x-split"><div><h2>{h}</h2><p class="x-lead">{lead}</p></div>'
            f'<div class="sx2"><ul class="sx2-d">{li}</ul>{extra}</div></div></section>')
TOOLS = {
 'thuisbatterij-terugverdientijd-berekenen': split(
    'Wat maakt de terugverdientijd korter of langer?',
    'Dezelfde batterij verdient zich in het ene huis sneller terug dan in het andere. Dit zijn de grootste verschillen.',
    ['<b>Uw overschot aan zonnestroom.</b> Hoe meer u overdag teruglevert, hoe vaker de batterij vol raakt en hoe meer hij oplevert.',
     '<b>Uw avond- en nachtverbruik.</b> De batterij levert alleen op als u de opgeslagen stroom ook gebruikt. Een warmtepomp of elektrische auto helpt daarbij.',
     '<b>Uw energiecontract.</b> Met een dynamisch contract kan de batterij ook verdienen aan het verschil tussen goedkope en dure uren.',
     '<b>Terugleverkosten.</b> Rekent uw leverancier kosten voor teruglevering, dan bespaart elke kWh die u zelf gebruikt extra.',
     '<b>De juiste grootte.</b> Een te grote batterij raakt zelden vol; een te kleine is snel leeg. Wij stemmen de capaciteit af op uw verbruik.',
     '<b>Uw meterkast.</b> Is er ruimte en een vrije groep, dan blijven de installatiekosten lager. Soms is uitbreiden nodig.'],
    f'<p>Wilt u het precies weten? Wij rekenen het bij de offerte na met uw eigen verbruik. <a href="{U}/thuisbatterij-keuzehulp/">Start de keuzehulp</a> of <a href="{U}/offerte/">vraag een offerte aan</a>.</p>'),
 'salderen-stopt-berekenen': split(
    'Wat kunt u doen als salderen stopt?',
    'Vanaf 1 januari 2027 loont het om zoveel mogelijk van uw eigen zonnestroom zelf te gebruiken. Dit zijn de mogelijkheden, van eenvoudig tot grotere stap.',
    ['<b>Verbruik verschuiven.</b> Zet de wasmachine, vaatwasser en droger overdag aan als de zon schijnt. Dat kost niets en helpt meteen.',
     '<b>Contract vergelijken.</b> Let op de terugleverkosten en de terugleververgoeding. Die verschillen per leverancier.',
     '<b>Overdag verwarmen of laden.</b> Een warmtepomp, boiler of laadpaal die overdag draait, gebruikt uw zonnestroom direct.',
     '<b>Een thuisbatterij.</b> De batterij bewaart uw overschot voor de avond en nacht. Zo gebruikt u veel meer van uw eigen stroom.',
     '<b>Een dynamisch contract.</b> Met een batterij kunt u ook laden als stroom goedkoop is en gebruiken als hij duur is.',
     '<b>Niet zomaar panelen bijplaatsen.</b> Extra panelen leveren vooral extra teruglevering op. Kijk eerst of u die stroom zelf kunt gebruiken, bijvoorbeeld met een batterij of warmtepomp.',
     '<b>Teruglevering begrenzen.</b> Bij veel omvormers kunt u instellen hoeveel stroom maximaal teruggaat naar het net. Dat beperkt terugleverkosten, maar u benut dan minder van uw panelen.',
     '<b>Uw meterkast nakijken.</b> Voor een batterij of laadpaal is vaak een extra groep nodig. Wij kijken of uw groepenkast dat aankan.'],
    f'<p>Lees meer in <a href="{U}/kennisbank-salderen-stopt-thuisbatterij/">salderen stopt, wat nu?</a> of bereken <a href="{U}/thuisbatterij-terugverdientijd-berekenen/">de terugverdientijd van een thuisbatterij</a>.</p>'),
}

def put_tools():
    for s, b in TOOLS.items():
        t = strip(rd(s), 'tbv3:' + s)
        i = t.find('<section class="x-sec tbt-sec"')
        t = t[:i] + '<!--tbv3:' + s + '-->' + b + '<!--/tbv3:' + s + '-->\n' + t[i:]
        wr(s, t)

# ---------- 3. keuzehulp: veelgestelde vragen + FAQPage ----------
KFAQ = [
 ('Hoe werkt de keuzehulp thuisbatterij?', 'U kiest een merk, stelt de batterij samen met het aantal modules en het vermogen, en ziet in een dagsimulatie hoe de batterij laadt en ontlaadt. Aan het eind neemt u uw keuze mee naar de offerte. Het kost ongeveer een minuut en u hoeft geen gegevens achter te laten.'),
 ('Is de uitkomst van de keuzehulp een offerte?', 'Nee. De keuzehulp geeft een eerste richting op basis van gemiddelden. Wij kijken daarna naar uw verbruik, zonnepanelen en meterkast en sturen een offerte met een vaste prijs vooraf.'),
 ('Welke merken kan ik kiezen?', 'In de keuzehulp staan de merken waarmee wij werken, zoals Sigenergy, KSTAR en Dyness met een Solis-omvormer. Twijfelt u tussen merken, dan leggen wij de verschillen graag uit.'),
 ('Wat als ik niet weet hoeveel kWh ik nodig heb?', 'Kies dan in de keuzehulp de knop om u te laten helpen. Op basis van een paar vragen stelt de keuzehulp een formaat voor. Meer uitleg vindt u bij hoeveel kWh u nodig heeft.'),
]
def put_keuzehulp():
    s = 'thuisbatterij-keuzehulp'; t = strip(rd(s), 'tbv3:' + s)
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in KFAQ)
    b = (f'<section class="x-sec x-sec--stone"><div class="c x-split"><div><h2>Vragen over de keuzehulp thuisbatterij</h2>'
         f'<p class="x-lead">Kort antwoord op wat mensen vaak vragen voordat ze beginnen.</p>'
         f'<a class="btn btn-dark" href="{U}/offerte/">Offerte aanvragen</a></div><div class="x-faq">{faq}</div></div></section>')
    i = t.find('<section class="x-sec tbk-more">')
    t = t[:i] + '<!--tbv3:' + s + '-->' + b + '<!--/tbv3:' + s + '-->\n' + t[i:]
    wr(s, t)
    ld = json.loads(m[s]['ld']); g = ld['@graph'] if '@graph' in ld else [ld]
    g = [x for x in g if x.get('@type') != 'FAQPage']
    g.append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in KFAQ]})
    m[s]['ld'] = json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False)

# ---------- 4. themablok op alle thuisbatterijpagina's ----------
COLS = [
 ('Kiezen en installeren', [('thuisbatterij', 'Thuisbatterij laten installeren'), ('thuisbatterij-keuzehulp', 'Keuzehulp: stel uw batterij samen'),
   ('kennisbank-thuisbatterij-hoeveel-kwh', 'Hoeveel kWh heeft u nodig?'), ('kennisbank-sigenergy-thuisbatterij', 'Sigenergy thuisbatterij'),
   ('thuisbatterij-amersfoort', 'Thuisbatterij in Amersfoort')]),
 ('Rekentools', [('thuisbatterij-terugverdientijd-berekenen', 'Terugverdientijd berekenen'), ('salderen-stopt-berekenen', 'Salderen stopt: wat kost het u?'),
   ('thuisbatterij-dynamisch-contract-berekenen', 'Dynamisch contract berekenen')]),
 ('Goed om te weten', [('kennisbank-salderen-stopt-thuisbatterij', 'Salderen stopt, wat nu?'), ('kennisbank-thuisbatterij-subsidie', 'Subsidie en btw'),
   ('thuisbatterij/#zonder-zonnepanelen', 'Zonder zonnepanelen?'), ('thuisbatterij/#noodstroom', 'Noodstroom bij een storing'),
   ('thuisbatterij/#levensduur', 'Levensduur en garantie'), ('thuisbatterij/#veilig-plaatsen', 'Veilig plaatsen'),
   ('thuisbatterij/#winter', 'In de winter'), ('thuisbatterij/#warmtepomp-laadpaal', 'Met warmtepomp of laadpaal')]),
]
PAGES = [s for c in COLS for s, _ in c[1] if '#' not in s]
def cluster(cur):
    def col(h, items):
        li = ''.join(f'<li><b>{l}</b></li>' if s == cur else
                     (f'<li><a href="{U}/{s}">{l}</a></li>' if '#' in s else f'<li><a href="{U}/{s}/">{l}</a></li>') for s, l in items)
        return f'<div><h3>{h}</h3><ul>{li}</ul></div>'
    return ('<!--tbc--><section class="x-sec x-sec--stone kcl tbcl"><div class="c">'
            '<div class="x-head"><h2>Alles over uw thuisbatterij</h2></div><div class="kc-g">'
            + ''.join(col(h, it) for h, it in COLS) + '</div></div></section><!--/tbc-->')
def put_cluster():
    for s in PAGES:
        t = strip(rd(s), 'tbc').rstrip('\n') + '\n'
        c = t.rfind('<section class="x-cta"'); b = cluster(s) + '\n\n'
        t = t[:c] + b + t[c:] if c > 0 else t + b
        wr(s, t)

put_hub(); put_tools(); put_keuzehulp(); put_cluster()
json.dump(m, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('thuisbatterij v3 toegepast op', len(PAGES), "pagina's")
