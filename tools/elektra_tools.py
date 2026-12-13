"""Rekentools elektra: /ampere-berekenen/ (watt, ampère, kosten) en /groepen-berekenen/ (hoeveel groepen).
Hergebruikt de tbc-opmaak. Idempotent."""
import os, re, json
os.chdir('/home/claude/vasch-website/vasch-site')
U = '{{U}}'
ARR = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
TEL = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'

def chips(name, legend, opts, multi=False, hint=''):
    t = 'checkbox' if multi else 'radio'
    c = ''.join(f'<label class="tbc-chip"><input type="{t}" name="{name}" value="{v}"{" checked" if ck else ""}><span>{l}</span></label>' for v, l, ck in opts)
    h = f'<small>{hint}</small>' if hint else ''
    return f'<fieldset class="tbc-q"><legend>{legend}</legend><div class="tbc-chips">{c}</div>{h}</fieldset>'

def rng(i, label, mn, mx, st, val, out, hint=''):
    h = f'<small id="{i}-h">{hint}</small>' if hint else ''
    return f'<div class="tbc-q"><label for="{i}">{label} <output id="{i}-o">{out}</output></label><input id="{i}" type="range" min="{mn}" max="{mx}" step="{st}" value="{val}">{h}</div>'

TOOLS2 = [('ampere-berekenen', 'Watt, ampère en kosten', 'Hoeveel ampère trekt een apparaat en wat kost het?'),
          ('groepen-berekenen', 'Hoeveel groepen?', 'Hoeveel groepen heeft uw meterkast nodig?'),
          ('meterkast-check', 'Meterkast-check', 'Is uw groepenkast nog veilig?'),
          ('thuisbatterij-berekenen', 'Thuisbatterij berekenen', 'Welke batterij past en wat levert hij op?')]

def page(slug, crumb, h1, lead, ticks, form, result, how, F, cta_dienst):
    t = ''.join(f'<li>{x}</li>' for x in ticks)
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in F)
    more = ''.join(f'<a class="tbt-card" href="{U}/{s}/"><b>{a}</b><small>{b}</small><span class="tbt-go">Bereken {ARR}</span></a>' for s, a, b in TOOLS2 if s != slug)
    return f'''<section class="x-hero tbc-hero tbc-hero--wide tbc-hero--solo"><div class="c tbc-g"> <div class="tbc-i"><nav class="crumb" aria-label="Kruimelpad"><a href="{U}/">Home</a> / <a href="{U}/kennisbank/">Kennisbank</a> / <span>{crumb}</span></nav> <p class="eyebrow">Rekentool</p> <h1>{h1}</h1> <p class="x-lead">{lead}</p> <ul class="x-ticks">{t}</ul></div>
<div class="tbc tbc--tool" data-elt="{slug}">
<form class="tbc-f" onsubmit="return false"><div class="tbt-live" aria-hidden="true"></div>{form}</form>
<div class="tbc-r" aria-live="polite">{result}
<a class="btn btn-cta tbc-cta" data-tbt-cta href="{U}/offerte/?dienst={cta_dienst}&amp;bron={slug}">Vraag een vaste prijs aan {ARR}</a>
<a class="tbc-call" href="tel:+31853039293">{TEL} Of bel 085 303 92 93</a>
</div></div></div></section>
<section class="x-sec tbx-sec tbx-faq"><div class="c"><div class="tbx-2"><div><h2>Zo rekenen wij</h2><ul class="x-ticklist">{''.join(f'<li>{x}</li>' for x in how)}</ul></div><div><h2>Veelgestelde vragen</h2><div class="x-faq">{faq}</div></div></div></div></section>
<section class="x-sec tbt-sec"><div class="c"><div class="tbt-head"><p class="eyebrow">Rekenen</p><h2>Meer rekentools</h2></div><div class="tbt-grid tbt-grid--3">{more}</div></div></section>
<section class="x-cta"><div class="c"><h2>Hulp nodig in de meterkast?</h2><div class="x-cta-b"><a class="btn btn-cta" href="{U}/offerte/?dienst={cta_dienst}&amp;bron={slug}">Offerte aanvragen</a><a class="x-cta-tel" href="tel:+31853039293">{TEL} 085 303 92 93</a></div></div></section>
'''

PRESETS = [('2200', 'Waterkoker'), ('2000', 'Wasmachine'), ('3500', 'Oven'), ('7400', 'Inductie'), ('2500', 'Droger'), ('1000', 'Airco'), ('11000', 'Laadpaal 11 kW'), ('100', 'Tv')]
F_A = [('Hoe reken ik watt om naar ampère?', 'Deel het vermogen door de spanning. Op 230 volt is 2.300 watt dus 10 ampère. Bij 3-fase (400 volt) deelt u door 400 en door de wortel van 3, ongeveer 1,73.'),
       ('Wat kost 1000 watt per uur?', '1000 watt een uur lang is 1 kWh. Bij een stroomprijs van € 0,25 per kWh kost dat dus 25 cent.'),
       ('Hoeveel watt kan op een groep van 16 ampère?', 'Op 230 volt maximaal ongeveer 3.680 watt. Voor zware apparaten die lang aan staan houden wij ruim marge aan.'),
       ('Waarom slaat mijn groep af?', 'Meestal staan er te veel apparaten tegelijk op één groep. Een eigen groep voor zware apparaten lost dat op.'),
       ('Wat is het verschil tussen kW en kWh?', 'kW is het vermogen op een moment, kWh is de hoeveelheid energie over een uur. Een apparaat van 2 kW gebruikt in een uur 2 kWh.')]
FORM_A = (chips('pre', 'Kies een apparaat (of vul zelf in)', [(v, l, v == '2200') for v, l in PRESETS])
          + '<div class="tbc-q"><label for="a-w">Vermogen in watt <output id="a-w-o">2.200 W</output></label><input id="a-w" type="number" min="1" max="50000" step="10" value="2200" inputmode="numeric" class="tbc-num"></div>'
          + chips('f', 'Aansluiting', [('1', '1-fase (230 V)', 1), ('3', '3-fase (400 V)', 0)])
          + rng('a-h', 'Gebruik per dag', 0.25, 24, 0.25, 1, '1 uur') + rng('a-p', 'Stroomprijs per kWh', 15, 40, 1, 25, '€ 0,25'))
RES_A = ('<p class="tbc-k">Stroomsterkte</p><div class="tbc-big"><b id="a-amp">9,6</b><span>ampère</span></div>'
         '<div class="tbc-sum"><div><p class="tbc-k">Kosten per uur</p><b id="a-uur">€ 0,55</b><small id="a-kwh">2,2 kWh per uur</small></div><div><p class="tbc-k">Kosten per jaar</p><b id="a-jr">€ 200</b><small id="a-jrs">bij 1 uur per dag</small></div></div>'
         '<p class="tbc-adv" id="a-adv"></p><p class="tbc-adv tbc-f2" id="a-f"></p>')

APP = [('ind', 'Inductiekookplaat', 2), ('oven', 'Oven', 1), ('combi', 'Combimagnetron', 1), ('vaat', 'Vaatwasser', 1), ('was', 'Wasmachine', 1), ('droog', 'Droger', 1),
       ('kwk', 'Kokendwaterkraan', 1), ('boiler', 'Elektrische boiler', 1), ('wp', 'Warmtepomp', 1), ('airco', 'Airco', 1), ('lp', 'Laadpaal', 1), ('pv', 'Zonnepanelen', 1),
       ('bat', 'Thuisbatterij', 1), ('vv', 'Vloerverwarming', 1), ('tuin', 'Tuin of schuur', 1)]
F_B = [('Hoeveel groepen heeft een gemiddeld huis nodig?', 'Een gemiddelde eengezinswoning met inductie en de gebruikelijke apparaten heeft vaak 10 tot 14 groepen. Met warmtepomp, laadpaal en zonnepanelen worden het er meer.'),
       ('Hoeveel groepen mogen achter één aardlekschakelaar?', 'Bij nieuwe of gewijzigde installaties maximaal vier eindgroepen. Met aardlekautomaten heeft elke groep zijn eigen aardlekbeveiliging.'),
       ('Welke apparaten moeten op een eigen groep?', 'Zware apparaten die lang aan staan: kookplaat, oven, vaatwasser, wasmachine, droger, boiler, warmtepomp, airco, laadpaal en de omvormer van zonnepanelen.'),
       ('Moet ik ruimte overhouden in de groepenkast?', 'Ja. Wij adviseren altijd een paar reserveplaatsen, zodat u later zonder verbouwing kunt uitbreiden.'),
       ('Heb ik 3-fase nodig?', 'Bij inductie, een warmtepomp, een laadpaal of veel zonnepanelen is een 3x25A aansluiting meestal de beste keuze.')]
FORM_B = (rng('g-m', 'Woonoppervlak', 40, 300, 10, 120, '120 m²', 'Voor verlichting en stopcontacten.')
          + chips('app', 'Welke apparaten heeft u of komen er?', [(k, l, k in ('ind', 'oven', 'vaat', 'was', 'droog')) for k, l, n in APP], multi=True))
RES_B = ('<p class="tbc-k">U heeft ongeveer nodig</p><div class="tbc-big"><b id="g-tot">12</b><span>groepen<br>+ reserve</span></div>'
         '<div class="tbt-bars" id="g-bars"></div>'
         '<div class="tbc-sum"><div><p class="tbc-k">Aansluiting</p><b id="g-fase">3x25A</b><small id="g-fs">advies</small></div><div><p class="tbc-k">Groepenkast</p><b id="g-kast">16 groepen</b><small>incl. reserve</small></div></div>'
         '<p class="tbc-adv" id="g-adv"></p>')

JS = r'''(function(){var R=document.querySelector('[data-elt]');if(!R)return;var T=R.getAttribute('data-elt'),f=R.querySelector('form'),$=function(i){return document.getElementById(i)},nl=function(n,d){return n.toLocaleString('nl-NL',{minimumFractionDigits:d||0,maximumFractionDigits:d||0})};
function cta(u){var a=R.querySelector('[data-tbt-cta]');a.href=a.href.split('&uitslag=')[0]+'&uitslag='+encodeURIComponent(u)}
function amp(){var W=Math.max(0,+$('a-w').value||0),fz=(f.querySelector('input[name=f]:checked')||{}).value||'1',h=+$('a-h').value,p=+$('a-p').value/100;
var A=fz==='3'?W/(Math.sqrt(3)*400):W/230,kwh=W/1000,uur=kwh*p,jr=uur*h*365;
$('a-w-o').textContent=nl(W)+' W';$('a-h-o').textContent=(h<1?nl(h*60)+' min':nl(h,h%1?2:0)+' uur');$('a-p-o').textContent='€ '+nl(p,2);
$('a-amp').textContent=nl(A,1);$('a-uur').textContent='€ '+nl(uur,2);$('a-kwh').textContent=nl(kwh,kwh<10?2:1)+' kWh per uur';$('a-jr').textContent='€ '+nl(Math.round(jr/5)*5);$('a-jrs').textContent='bij '+$('a-h-o').textContent+' per dag';
var g;if(fz==='3')g=A<=16?'Past op een 3-fase groep van 3x16 ampère.':A<=25?'Vraagt een zwaardere 3-fase groep, bijvoorbeeld 3x25 ampère.':'Dit is meer dan een gewone woningaansluiting levert.';
else g=A<=10?'Kan op een gewone groep, als er niet te veel andere zware apparaten op staan.':A<=16?'Hoort op een eigen groep van 16 ampère.':A<=20?'Vraagt een eigen groep van 20 ampère.':'Dit is te veel voor één groep op 230 volt: verdelen over 2 of 3 fasen.';
$('a-adv').textContent=g;$('a-f').textContent=fz==='3'?'Berekening: '+nl(W)+' W ÷ (1,73 × 400 V) = '+nl(A,1)+' A per fase':'Berekening: '+nl(W)+' W ÷ 230 V = '+nl(A,1)+' A';
cta('Ampère: '+W+' W, '+(fz==='3'?'3-fase':'1-fase')+', '+nl(A,1)+' A')}
var APP={ind:2,oven:1,combi:1,vaat:1,was:1,droog:1,kwk:1,boiler:1,wp:1,airco:1,lp:1,pv:1,bat:1,vv:1,tuin:1},NM={ind:'Inductie',oven:'Oven',combi:'Combimagnetron',vaat:'Vaatwasser',was:'Wasmachine',droog:'Droger',kwk:'Kokendwaterkraan',boiler:'Boiler',wp:'Warmtepomp',airco:'Airco',lp:'Laadpaal',pv:'Zonnepanelen',bat:'Thuisbatterij',vv:'Vloerverwarming',tuin:'Tuin of schuur'};
function grp(){var m=+$('g-m').value,sel=[].slice.call(f.querySelectorAll('input[name=app]:checked')).map(function(x){return x.value});
var alg=Math.max(4,Math.ceil(m/30)+1),ded=sel.reduce(function(s,k){return s+APP[k]},0),tot=alg+ded,res=Math.max(2,Math.ceil(tot*.2)),kast=tot+res;
var drie=sel.indexOf('ind')>=0&&(sel.indexOf('wp')>=0||sel.indexOf('lp')>=0)||sel.indexOf('lp')>=0||(sel.indexOf('wp')>=0&&sel.indexOf('pv')>=0);
$('g-m-o').textContent=m+' m²';$('g-tot').textContent=tot;$('g-kast').textContent=kast+' groepen';$('g-fase').textContent=drie?'3x25A':(sel.indexOf('ind')>=0?'3x25A':'1-fase kan');$('g-fs').textContent=drie||sel.indexOf('ind')>=0?'advies, aanvragen bij de netbeheerder':'zolang er geen zware apparaten bijkomen';
var b=$('g-bars'),mx=Math.max(alg,ded,1);b.innerHTML='<div><span>Licht en stopcontacten</span><i><em class="b" style="width:'+alg/mx*100+'%"></em></i><b>'+alg+'</b></div><div><span>Eigen groepen apparaten</span><i><em class="c" style="width:'+Math.max(2,ded/mx*100)+'%"></em></i><b>'+ded+'</b></div><div><span>Reserve</span><i><em style="width:'+res/mx*100+'%"></em></i><b>'+res+'</b></div>';
$('g-adv').textContent=(sel.length?'Eigen groepen voor: '+sel.map(function(k){return NM[k]+(APP[k]>1?' ('+APP[k]+')':'')}).join(', ')+'. ':'')+'Met aardlekautomaten heeft elke groep zijn eigen aardlekbeveiliging; met aardlekschakelaars zijn er minimaal '+Math.ceil(tot/4)+' nodig (maximaal 4 groepen per schakelaar).';
cta('Groepen: '+m+' m2, '+sel.join('+')+' -> '+tot+' groepen, kast '+kast)}
var run={'ampere-berekenen':amp,'groepen-berekenen':grp}[T];if(!run)return;
if(T==='ampere-berekenen')f.addEventListener('change',function(e){if(e.target.name==='pre'){$('a-w').value=e.target.value}});
var lv=R.querySelector('.tbt-live'),go=function(){run();var k=R.querySelector('.tbc-r .tbc-k'),b=R.querySelector('.tbc-big b'),sp=R.querySelector('.tbc-big span');if(lv&&k&&b)lv.innerHTML='<span>'+k.textContent+'</span><b>'+b.textContent+' '+(sp?sp.innerHTML.replace(/<br\s*\/?>/g,' '):'')+'</b>'};
f.addEventListener('input',function(e){if(e.target.id==='a-w'){var c=f.querySelector('input[name=pre]:checked');if(c)c.checked=false}go()});f.addEventListener('change',go);go()})();'''

CSS = r'''/* ===== Elektra-rekentools (elt) ===== */
.tbc-hero--solo .tbc-g{grid-template-columns:1fr}.tbc-hero--solo .tbc-i{max-width:820px}
.tbc-num{width:100%;font:inherit;font-size:18px;font-weight:700;padding:10px 14px;border:1.5px solid var(--line);border-radius:12px}
.tbc-f2{font-size:13.5px;color:#9fc3b4;font-family:ui-monospace,Menlo,monospace}
.tbt-grid--3{grid-template-columns:repeat(3,minmax(0,1fr))}
@media (max-width:1100px){.tbt-grid--3{grid-template-columns:1fr 1fr}}@media (max-width:560px){.tbt-grid--3{grid-template-columns:1fr}}
/* ===== /elt ===== */'''

PAGES = {
 'ampere-berekenen': dict(title='Watt naar ampère berekenen + stroomkosten | Rekentool | Van Asch', focus='ampère berekenen', crumb='Ampère berekenen', F=F_A,
   desc='Reken watt om naar ampère, op 1-fase of 3-fase, en zie wat een apparaat per uur en per jaar aan stroom kost. Met advies over de juiste groep.',
   html=page('ampere-berekenen', 'Ampère berekenen', 'Watt naar ampère berekenen, en wat kost het?',
    'Hoeveel ampère trekt uw apparaat, past het op een gewone groep en wat kost het per uur en per jaar? Vul het vermogen in en u ziet het direct.',
    ['1-fase en 3-fase', 'Met advies over de groep', 'Kosten per uur en per jaar'], FORM_A, RES_A,
    ['Ampère = watt ÷ spanning. Op 1-fase rekenen wij met 230 volt.', 'Op 3-fase: ampère per fase = watt ÷ (1,73 × 400 volt).', 'Kosten = kWh × stroomprijs. 1000 watt een uur lang is 1 kWh.', 'Het advies over de groep is een richtlijn. Wat er al op de groep staat telt ook mee.'],
    F_A, 'groepenkast')),
 'groepen-berekenen': dict(title='Hoeveel groepen heb ik nodig? | Groepen berekenen | Van Asch', focus='hoeveel groepen meterkast', crumb='Groepen berekenen', F=F_B,
   desc='Bereken hoeveel groepen uw meterkast nodig heeft voor verlichting, stopcontacten en apparaten als inductie, warmtepomp, laadpaal en zonnepanelen.',
   html=page('groepen-berekenen', 'Groepen berekenen', 'Hoeveel groepen heeft uw meterkast nodig?',
    'Kies uw woonoppervlak en de apparaten die u heeft of krijgt. U ziet hoeveel groepen nodig zijn, hoe groot de groepenkast moet zijn en of 3-fase verstandig is.',
    ['In 1 minuut', 'Met reserve voor later', 'Advies over 1-fase of 3-fase'], FORM_B, RES_B,
    ['Voor verlichting en stopcontacten rekenen wij ongeveer één groep per 30 m², met minimaal 4 groepen.', 'Zware apparaten krijgen een eigen groep. Een inductiekookplaat telt meestal als 2 groepen.', 'Wij tellen ongeveer 20 procent reserve op, minimaal 2 plaatsen.', 'Bij nieuwe installaties mogen er maximaal 4 groepen achter één aardlekschakelaar.'],
    F_B, 'groepenkast')),
}

def ld(slug, P):
    return json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": P['title'].split('|')[0].strip(), "url": f"{U}/{slug}/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Web", "inLanguage": "nl-NL",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "provider": {"@id": f"{U}/#org"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in P['F']]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": f"{U}/"},
            {"@type": "ListItem", "position": 2, "name": "Kennisbank", "item": f"{U}/kennisbank/"}, {"@type": "ListItem", "position": 3, "name": P['crumb'], "item": f"{U}/{slug}/"}]}]}, ensure_ascii=False)

def put():
    mp = 'content/manifest.json'; m = json.load(open(mp))
    for slug, P in PAGES.items():
        open(f'content/{slug}.html', 'w').write(P['html'])
        e = m.get(slug, {}); e.update({"title": P['title'], "desc": P['desc'], "ld": ld(slug, P), "bodycls": "page-ds2", "scripts": ["el-tools.js"], "focus": P['focus']}); m[slug] = e
    open(mp, 'w').write(json.dumps(m, ensure_ascii=False, indent=1))
    open('assets/el-tools.js', 'w').write(JS + '\n')
    c = 'assets/style.css'; t = open(c).read()
    t = re.sub(r'\n?/\* ===== Elektra-rekentools \(elt\) ===== \*/.*?/\* ===== /elt ===== \*/', '', t, flags=re.S)
    open(c, 'w').write(t.rstrip('\n') + '\n' + CSS + '\n')
    # footer keuzehulpen + links vanuit verwante pagina's
    fp = 'content/_footer.html'; ft = open(fp).read()
    ft = re.sub(r'<li data-elt><a[^>]*>[^<]*</a></li>', '', ft)
    k = ft.find('<li><a href="{{U}}/keuken-check/">Keuken-check</a></li>') + len('<li><a href="{{U}}/keuken-check/">Keuken-check</a></li>')
    ft = ft[:k] + f'<li data-elt><a href="{U}/groepen-berekenen/">Groepen berekenen</a></li><li data-elt><a href="{U}/ampere-berekenen/">Ampère berekenen</a></li>' + ft[k:]
    open(fp, 'w').write(ft)
    for src, slug, txt in [('groepenkast-vervangen', 'groepen-berekenen', 'Bereken hoeveel groepen u nodig heeft'), ('groepenkast-uitbreiden', 'groepen-berekenen', 'Bereken hoeveel groepen u nodig heeft'),
                           ('kennisbank-hoeveel-groepen-woning', 'groepen-berekenen', 'Reken het direct uit met onze rekentool'), ('kennisbank-hoeveel-groepen-keuken', 'groepen-berekenen', 'Reken uw groepen direct uit met onze rekentool'), ('3-fase-aansluiting', 'ampere-berekenen', 'Reken watt om naar ampère'),
                           ('kennisbank-groep-valt-steeds-uit', 'ampere-berekenen', 'Reken uit hoeveel ampère uw apparaten trekken')]:
        p = f'content/{src}.html'
        if not os.path.exists(p):
            print('mist', src); continue
        t = open(p).read()
        t = re.sub(rf'<p class="tbc-kb elt-kb">.*?</p>', '', t, flags=re.S)
        k = t.find('<article class="lf-a">')
        if k < 0:
            print('geen artikel in', src); continue
        k += len('<article class="lf-a">')
        t = t[:k] + f'<p class="tbc-kb elt-kb"><a class="tbh-calc" href="{U}/{slug}/">{ARR}{txt}</a></p>' + t[k:]
        open(p, 'w').write(t)
    print('elt ok')

if __name__ == '__main__':
    put()
