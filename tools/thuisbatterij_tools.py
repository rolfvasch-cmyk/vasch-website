"""Rekentools thuisbatterij: 3 nieuwe pagina's (terugverdientijd, salderen 2027, dynamisch contract),
gedeelde JS/CSS, manifest, en een toolstrook. Idempotent. Draai na thuisbatterij_calc.py."""
import os, re, json
os.chdir('/home/claude/vasch-website/vasch-site')
import importlib.util as _iu
_sp = _iu.spec_from_file_location('anim', '/home/claude/vasch-website/tools/thuisbatterij_anim.py'); anim = _iu.module_from_spec(_sp); _sp.loader.exec_module(anim)

# Gemiddelde marktprijzen incl. installatie en btw (december 2026; bronnen: Techpunt, Stroomvoorspeller,
# Thuisbatterij Nederland, Samenstromen). Bewust middenwaarden.
PRIJS = {5: 4500, 10: 6500, 15: 8000, 20: 9500}

ARR = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
TEL = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'
U = '{{U}}'

# ---------- toolkaarten (hub + onderaan elke tool) ----------
IC = {
 'past': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="7" width="16" height="11" rx="2"/><path d="M21 11v3M7 11v3M11 11v3"/></svg>',
 'terug': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 17l5-5 4 3 8-8"/><path d="M15 7h5v5"/></svg>',
 'sald': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5 19 19M5 19l1.5-1.5M17.5 6.5 19 5"/></svg>',
 'dyn': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 18h3l3-9 4 12 3-7 2 4h3"/></svg>',
}
TOOLS = [
 ('past', 'thuisbatterij-berekenen', 'Welke batterij past?', 'Advies in kWh op basis van uw panelen en verbruik.'),
 ('terug', 'thuisbatterij-terugverdientijd-berekenen', 'Terugverdientijd', 'Na hoeveel jaar heeft de batterij zichzelf terugverdiend?'),
 ('sald', 'salderen-stopt-berekenen', 'Salderen stopt in 2027', 'Wat kost het einde van salderen u, met en zonder batterij?'),
 ('dyn', 'thuisbatterij-dynamisch-contract-berekenen', 'Dynamisch contract', 'Wat levert slim laden bij lage en hoge stroomprijzen op?'),
]

def toolcards(skip=None, title='Rekentools thuisbatterij', lead='Gratis, in 1 minuut en zonder dat u gegevens hoeft achter te laten.'):
    cards = ''.join(
        f'<a class="tbt-card" href="{U}/{slug}/"><span class="tbt-ic">{IC[k]}</span><b>{t}</b><small>{d}</small><span class="tbt-go">Bereken {ARR}</span></a>'
        for k, slug, t, d in TOOLS if slug != skip)
    return (f'<section class="x-sec tbt-sec" data-tbt-tools><div class="c"><div class="tbt-head"><p class="eyebrow">Rekenen</p><h2>{title}</h2>'
            f'<p class="x-lead">{lead}</p></div><div class="tbt-grid">{cards}</div></div></section>')

# ---------- formulier-bouwstenen ----------
def rng(i, label, mn, mx, st, val, out, hint=''):
    h = f'<small id="{i}-h">{hint}</small>' if hint else ''
    return (f'<div class="tbc-q"><label for="{i}">{label} <output id="{i}-o">{out}</output></label>'
            f'<input id="{i}" type="range" min="{mn}" max="{mx}" step="{st}" value="{val}">{h}</div>')

def chips(name, legend, opts, hint=''):
    h = f'<small>{hint}</small>' if hint else ''
    c = ''.join(f'<label class="tbc-chip"><input type="radio" name="{name}" value="{v}"{" checked" if ck else ""}><span>{t}</span></label>' for v, t, ck in opts)
    return f'<fieldset class="tbc-q"><legend>{legend}</legend><div class="tbc-chips">{c}</div>{h}</fieldset>'

SIZE = lambda d=10: chips('s', 'Thuisbatterij', [(str(k), f'{k} kWh', k == d) for k in (5, 10, 15, 20)])
NET = chips('net', 'Wat krijgt u netto voor teruggeleverde stroom?', [
    ('0.04', 'Goed (+4 ct)', 0), ('0.015', 'Gemiddeld (+1,5 ct)', 1), ('0', 'Niets (0 ct)', 0), ('-0.02', 'U betaalt (−2 ct)', 0)],
    'Terugleververgoeding min terugleverkosten. In 2027 bij vaste contracten meestal tussen 0 en 4 cent per kWh.')

def faq_html(F):
    return ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in F)

def page(slug, crumb, eyebrow, h1, lead, ticks, form, result, how, F, extra=''):
    t = ''.join(f'<li>{x}</li>' for x in ticks)
    return f'''<section class="x-hero tbc-hero tbc-hero--wide"><div class="c tbc-g"> <div class="tbc-i"><nav class="crumb" aria-label="Kruimelpad"><a href="{U}/">Home</a> / <a href="{U}/thuisbatterij/">Thuisbatterij</a> / <span>{crumb}</span></nav> <p class="eyebrow">{eyebrow}</p> <h1>{h1}</h1> <p class="x-lead">{lead}</p> <ul class="x-ticks">{t}</ul> <p class="tbc-note"><b data-salderen>Salderen stopt 1 januari 2027</b></p></div>
<div class="x-img--tba tbc-anim2">{anim.block()}</div>
<div class="tbc tbc--tool" data-tbt="{slug}" data-prijs='{json.dumps(PRIJS)}'>
<form class="tbc-f" onsubmit="return false"><div class="tbt-live" aria-hidden="true"></div>{form}</form>
<div class="tbc-r" aria-live="polite">{result}
<a class="btn btn-cta tbc-cta" data-tbt-cta href="{U}/offerte/?dienst=duurzaam&amp;bron={slug}">Vraag een vaste prijs aan {ARR}</a>
<a class="tbc-call" href="tel:+31332022455">{TEL} Of bel 033 202 24 55</a>
</div></div></div></section>
{extra}<section class="x-sec"><div class="c x-split"><div><h2>Zo rekenen wij</h2><p class="x-lead">Een eerlijke indicatie met gemiddelden. Uw eigen situatie rekenen wij bij de offerte na.</p></div><div><ul class="x-ticklist">{''.join(f'<li>{x}</li>' for x in how)}</ul></div></div></section>
{toolcards(skip=slug, title='Meer rekentools', lead='Reken ook uit welke batterij past en wat hij oplevert.')}
<section class="x-sec x-sec--stone"><div class="c x-split"><div><h2>Veelgestelde vragen</h2><p class="x-lead">Twijfelt u? Wij rekenen het graag met u na.</p><a class="btn btn-dark" href="{U}/thuisbatterij/">Alles over thuisbatterijen</a></div><div class="x-faq">{faq_html(F)}</div></div></section>
<section class="x-cta"><div class="c"><h2>Wilt u weten wat het bij u oplevert?</h2><div class="x-cta-b"><a class="btn btn-cta" href="{U}/offerte/?dienst=duurzaam&amp;bron={slug}">Vraag een vaste prijs aan</a><a class="x-cta-tel" href="tel:+31332022455">{TEL} 033 202 24 55</a></div></div></section>
'''

HOW_BASE = ['Een zonnepaneel levert gemiddeld ongeveer 360 kWh per jaar. Zonder batterij gebruikt u daarvan ongeveer 30 procent direct zelf.',
            'Ongeveer 90 procent van de batterij is bruikbaar en hij maakt op zonnestroom zo\'n 230 volle laadbeurten per jaar.',
            'Stroom kost in 2027 naar verwachting ongeveer € 0,22 tot € 0,28 per kWh inclusief belastingen; wij rekenen standaard met € 0,25.',
            'Vanaf 2027 krijgt u voor teruggeleverde stroom de terugleververgoeding min terugleverkosten. Bij vaste contracten blijft daar meestal 0 tot 4 cent per kWh van over.']

PAGES = {}

# ---------- 1. terugverdientijd ----------
F1 = [
 ('Wat is de terugverdientijd van een thuisbatterij?', 'Met zonnepanelen en een vast contract ligt die vanaf 2027 meestal tussen de 8 en 15 jaar. Met een dynamisch contract, een grote overschot aan zonnestroom of een gunstige aanschafprijs kan het sneller. Reken het hierboven uit met uw eigen gegevens.'),
 ('Wat kost een thuisbatterij inclusief installatie?', 'Gemiddeld ongeveer € 3.500 tot € 6.000 voor 5 kWh, € 4.500 tot € 8.500 voor 10 kWh en € 7.500 tot € 10.500 voor 20 kWh, inclusief installatie en btw. De rekentool vult een gemiddelde in; u kunt het bedrag zelf aanpassen. Van ons krijgt u een vaste prijs vooraf.'),
 ('Hoe lang gaat een thuisbatterij mee?', 'Een LFP-batterij gaat ongeveer 6.000 laadcycli of 15 jaar mee. Wij rekenen met 15 jaar en elk jaar 1,5 procent minder capaciteit.'),
 ('Waarom verdien ik een batterij pas terug na 2027?', 'Tot en met 2026 kunt u salderen: teruggeleverde stroom wordt verrekend tegen de volle prijs. Een batterij levert dan weinig op. Vanaf 1 januari 2027 stopt salderen en is elke kWh die u zelf opslaat ongeveer 20 cent waard.'),
 ('Telt de stijging van de stroomprijs mee?', 'Ja, u kunt kiezen met welke jaarlijkse prijsstijging u rekent. Bij een hogere stroomprijs verdient de batterij zich sneller terug.'),
]
PAGES['thuisbatterij-terugverdientijd-berekenen'] = dict(
 title='Terugverdientijd thuisbatterij berekenen | Rekentool 2027 | Van Asch',
 desc='Bereken gratis na hoeveel jaar een thuisbatterij zichzelf terugverdient, met uw panelen, verbruik, contract en de gemiddelde prijs inclusief installatie.',
 focus='terugverdientijd thuisbatterij berekenen', name='Terugverdientijd thuisbatterij berekenen', crumb='Terugverdientijd berekenen', F=F1,
 html=page('thuisbatterij-terugverdientijd-berekenen', 'Terugverdientijd berekenen', 'Rekentool terugverdientijd',
  'Terugverdientijd thuisbatterij berekenen',
  'Na hoeveel jaar verdient een thuisbatterij zichzelf terug? Vul uw situatie in en zie het direct, jaar voor jaar, nu salderen stopt.',
  ['Met gemiddelde marktprijzen', 'Jaar voor jaar uitgerekend', 'Gratis en vrijblijvend'],
  SIZE() + rng('t-pr', 'Aanschafprijs incl. installatie', 2000, 15000, 100, 6500, '€ 6.500', 'Indicatieprijs voor dit formaat. Heeft u een offerte? Vul dan die prijs in.')
  + rng('t-pv', 'Aantal zonnepanelen', 0, 40, 1, 16, '16') + rng('t-v', 'Stroomverbruik per jaar', 1500, 10000, 100, 4500, '4.500 kWh')
  + chips('c', 'Energiecontract', [('vast', 'Vast of variabel', 0), ('dyn', 'Dynamisch', 1)], 'De meeste batterijbezitters kiezen een dynamisch contract.') + NET
  + chips('g', 'Stijging stroomprijs per jaar', [('0', '0%', 0), ('0.02', '2%', 1), ('0.04', '4%', 0)]),
  '<p class="tbc-k">Terugverdiend in</p><div class="tbc-big"><b id="t-jr">9,5</b><span>jaar</span></div>'
  '<div class="tbt-chart"><svg id="t-ch" viewBox="0 0 600 240" role="img" aria-label="Opbrengst van de thuisbatterij per jaar ten opzichte van de aanschafprijs"></svg></div>'
  '<div class="tbc-sum"><div><p class="tbc-k">Besparing jaar 1</p><b id="t-y1">€ 600</b><small>vanaf 2027</small></div><div><p class="tbc-k">Na 15 jaar over</p><b id="t-15">€ 3.000</b><small id="t-15s">na aftrek aanschaf</small></div></div>'
  '<p class="tbc-adv" id="t-adv"></p>',
  HOW_BASE + ['Wij rekenen met een levensduur van 15 jaar en elk jaar 1,5 procent minder capaciteit.',
              'Met een dynamisch contract tellen wij daar slim laden bij: ongeveer 12 cent per kWh verschil tussen goedkope en dure uren.',
              'Indicatieprijzen inclusief installatie en btw: 5 kWh ca. € 4.500, 10 kWh ca. € 6.500, 15 kWh ca. € 8.000, 20 kWh ca. € 9.500. De exacte prijs staat in onze vrijblijvende offerte.'],
  F1))

# ---------- 2. salderen ----------
F2 = [
 ('Wanneer stopt salderen?', 'Salderen stopt op 1 januari 2027. Vanaf dan wordt teruggeleverde stroom niet meer verrekend met de stroom die u van het net haalt.'),
 ('Wat kost het einde van salderen mij?', 'Dat hangt vooral af van hoeveel stroom u teruglevert. Een huishouden met 10 tot 12 zonnepanelen levert vaak 2.000 tot 3.000 kWh terug. Vanaf 2027 krijgt u daarvoor netto nog maar 0 tot 4 cent per kWh, terwijl u voor stroom van het net ongeveer 25 cent betaalt. Dat kan een paar honderd euro per jaar schelen.'),
 ('Wat zijn terugleverkosten?', 'Kosten die uw energieleverancier rekent voor elke kWh die u teruglevert. Vanaf 2027 staan die per kWh op de factuur. Wat u netto overhoudt is de terugleververgoeding min de terugleverkosten.'),
 ('Hoe beperk ik de gevolgen van het einde van salderen?', 'Gebruik zoveel mogelijk zonnestroom zelf: wasmachine, vaatwasser, warmtepomp en auto overdag laten draaien. Een thuisbatterij slaat het overschot op voor de avond. Vergelijk ook de netto terugleververgoeding van leveranciers.'),
 ('Zijn zonnepanelen na 2027 nog rendabel?', 'Ja. Stroom die u direct zelf gebruikt blijft volle waarde houden. Alleen de stroom die u teruglevert, levert minder op.'),
]
PAGES['salderen-stopt-berekenen'] = dict(
 title='Salderen stopt 2027 berekenen | Wat kost het u? | Van Asch',
 desc='Bereken wat het einde van salderen op 1 januari 2027 u kost en hoeveel u daarvan terugwint met een thuisbatterij. Gratis rekentool.',
 focus='salderen stopt berekenen', name='Einde salderen berekenen', crumb='Salderen stopt berekenen', F=F2,
 html=page('salderen-stopt-berekenen', 'Salderen stopt berekenen', 'Rekentool salderen 2027',
  'Salderen stopt in 2027: bereken wat het u kost',
  'Per 1 januari 2027 stopt salderen. Bereken wat u straks meer betaalt voor stroom en hoeveel u daarvan terugwint met een thuisbatterij.',
  ['Uw situatie in 1 minuut', 'Met en zonder thuisbatterij', 'Met de tarieven van 2027'],
  rng('s-pv', 'Aantal zonnepanelen', 1, 40, 1, 12, '12', 'Ongeveer 4.300 kWh zonnestroom per jaar')
  + rng('s-v', 'Stroomverbruik per jaar', 1500, 10000, 100, 3500, '3.500 kWh')
  + rng('s-d', 'Direct zelf gebruikt', 15, 60, 5, 30, '30%', 'Zonnestroom die u gebruikt op het moment dat hij wordt opgewekt. Gemiddeld ongeveer 30 procent.')
  + NET + chips('s', 'Thuisbatterij erbij', [('5', '5 kWh', 0), ('10', '10 kWh', 1), ('15', '15 kWh', 0), ('20', '20 kWh', 0)]),
  '<p class="tbc-k">Einde salderen kost u</p><div class="tbc-big"><b id="s-extra">€ 650</b><span>per jaar<br>extra</span></div>'
  '<div class="tbt-bars" id="s-bars"></div>'
  '<div class="tbc-sum"><div><p class="tbc-k">U levert terug</p><b id="s-tl">3.000 kWh</b><small>per jaar</small></div><div><p class="tbc-k">Batterij wint terug</p><b id="s-win">€ 250</b><small>per jaar</small></div></div>'
  '<p class="tbc-adv" id="s-adv"></p>',
  ['Tot en met 2026 verrekenen wij teruggeleverde stroom met stroom van het net tegen dezelfde prijs (salderen). Wat u meer teruglevert dan u gebruikt, levert ongeveer 7 cent per kWh op.',
   'Vanaf 2027 betaalt u voor alle stroom van het net de volle prijs, gemiddeld ongeveer € 0,25 per kWh, en krijgt u voor teruglevering alleen de netto vergoeding die u kiest.']
  + HOW_BASE[0:2] + ['Vaste leveringskosten en netbeheerkosten laten wij buiten beschouwing, die veranderen niet door het einde van salderen.'],
  F2))

# ---------- 3. dynamisch ----------
F3 = [
 ('Wat levert een thuisbatterij met een dynamisch contract op?', 'Met een dynamisch contract laadt de batterij in goedkope uren en gebruikt u de stroom in dure uren. Het verschil tussen het goedkoopste en duurste deel van de dag is gemiddeld ongeveer 10 tot 15 cent per kWh. Voor een batterij van 10 kWh is dat ongeveer € 200 tot € 350 per jaar extra, bovenop wat hij met uw zonnestroom bespaart.'),
 ('Heeft een thuisbatterij met dynamisch contract zin zonder zonnepanelen?', 'Het kan, maar de terugverdientijd is dan langer. Zonder zonnepanelen verdient de batterij alleen aan prijsverschillen. Met zonnepanelen slaat hij zomers uw eigen stroom op en verdient hij in de winter aan goedkope uren.'),
 ('Moet ik zelf de batterij aansturen?', 'Nee. Het energiemanagementsysteem van de batterij of een app van de leverancier laadt automatisch op de goedkoopste uren. Wij stellen dat bij de installatie voor u in.'),
 ('Welk dynamisch energiecontract past bij een thuisbatterij?', 'Kijk naar de maandelijkse vaste kosten, de opslag per kWh en of de leverancier batterijsturing ondersteunt. Een leverancier die de marktprijs voor teruglevering betaalt, zonder hoge terugleverkosten, werkt het best.'),
 ('Wat is handelen met een thuisbatterij?', 'Sommige leveranciers laten uw batterij meedoen op de onbalansmarkt. Dat kan extra opleveren, maar is niet gegarandeerd. In deze rekentool rekenen wij daar niet mee.'),
]
CURVE = '<div class="tbt-chart tbt-day"><svg id="d-ch" viewBox="0 0 600 220" role="img" aria-label="Voorbeeld van stroomprijzen per uur met laden in goedkope uren en ontladen in dure uren"></svg><div class="tbt-leg"><span class="l1">Laden (goedkoop)</span><span class="l2">Ontladen (duur)</span></div></div>'
PAGES['thuisbatterij-dynamisch-contract-berekenen'] = dict(
 title='Thuisbatterij met dynamisch contract berekenen | Besparing | Van Asch',
 desc='Bereken wat een thuisbatterij met een dynamisch energiecontract oplevert: laden bij lage, gebruiken bij hoge stroomprijzen, met of zonder zonnepanelen.',
 focus='thuisbatterij dynamisch contract', name='Thuisbatterij met dynamisch contract berekenen', crumb='Dynamisch contract berekenen', F=F3,
 html=page('thuisbatterij-dynamisch-contract-berekenen', 'Dynamisch contract berekenen', 'Rekentool dynamisch contract',
  'Thuisbatterij met dynamisch contract: bereken de besparing',
  'Laad de batterij als stroom goedkoop is en gebruik hem als stroom duur is. Bereken wat dat oplevert naast uw eigen zonnestroom.',
  ['Met of zonder zonnepanelen', 'Vast en dynamisch vergeleken', 'Gratis en vrijblijvend'],
  SIZE() + rng('d-pv', 'Aantal zonnepanelen', 0, 40, 1, 16, '16') + rng('d-v', 'Stroomverbruik per jaar', 1500, 10000, 100, 4500, '4.500 kWh')
  + rng('d-sp', 'Prijsverschil goedkoop en duur uur', 5, 25, 1, 13, '13 cent', 'Gemiddeld per dag in 2025 en 2026 ongeveer 10 tot 15 cent per kWh.'),
  '<p class="tbc-k">Met dynamisch contract</p><div class="tbc-big"><b id="d-tot">€ 600</b><span>per jaar<br>besparing</span></div>'
  '<div class="tbt-bars" id="d-bars"></div>'
  '<div class="tbc-sum"><div><p class="tbc-k">Extra door slim laden</p><b id="d-arb">€ 250</b><small id="d-cyc">per jaar</small></div><div><p class="tbc-k">Terugverdientijd</p><b id="d-tvt">10 jaar</b><small id="d-tvs">bij gemiddelde prijs</small></div></div>'
  '<p class="tbc-adv" id="d-adv"></p>',
  ['De batterij laadt in de goedkoopste uren (vaak \'s nachts of midden op de dag) en levert stroom in de duurste uren (\'s ochtends en \'s avonds).',
   'Op dagen dat de zon de batterij vult, rekenen wij met uw eigen zonnestroom. Op de andere dagen, tot ongeveer 330 laaddagen per jaar, met slim laden. De batterij levert per dag niet meer dan u \'s ochtends en \'s avonds gebruikt.',
   'Door laden en ontladen gaat ongeveer 10 procent verloren; dat zit in de berekening.',
   'De batterij levert alleen aan uw eigen huis. Extra handel op de onbalansmarkt rekenen wij niet mee.'] + HOW_BASE[0:1]
  + ['Terugverdientijd met indicatieprijzen inclusief installatie en btw: 5 kWh ca. € 4.500, 10 kWh ca. € 6.500, 15 kWh ca. € 8.000, 20 kWh ca. € 9.500. De exacte prijs staat in onze vrijblijvende offerte.'],
  F3, extra=f'<section class="x-sec tbt-daysec"><div class="c x-split"><div><h2>Zo verdient de batterij aan prijsverschillen</h2><p class="x-lead">Een dynamisch contract volgt de stroomprijs per uur. De batterij laadt in de dalen en ontlaadt op de pieken.</p></div><div>{CURVE}</div></div></section>'))

# ---------- JS ----------
JS = r'''(function(){var R=document.querySelector('[data-tbt]');if(!R)return;
var T=R.getAttribute('data-tbt'),PR={};try{PR=JSON.parse(R.getAttribute('data-prijs'))}catch(e){}
var f=R.querySelector('form'),$=function(i){return document.getElementById(i)},nl=function(n){return Math.round(n).toLocaleString('nl-NL')},eur=function(n){return(n<0?'− ':'')+'€ '+nl(Math.abs(n))},r10=function(n){return Math.round(n/10)*10};
function v(n){var x=f.querySelector('input[name='+n+']:checked');return x?x.value:''}
function sun(n,V,dpct,size){var O=n*360,direct=Math.min(O*dpct,V*.35),sur=Math.max(0,O-direct),night=Math.max(0,V-direct),use=size*.9,cap=Math.min(use,night/365),days=cap>0?Math.min(230,sur*.9/cap):0,st=cap*days,capD=Math.min(use,V*.65/365),arbDays=Math.max(0,330-days);return{O:O,direct:direct,sur:sur,night:night,use:use,st:st,days:days,arbK:capD*arbDays}}
function cta(u){var a=R.querySelector('[data-tbt-cta]');a.href=a.href.split('&uitslag=')[0]+'&uitslag='+encodeURIComponent(u)}
function bars(el,items){var mx=Math.max.apply(null,items.map(function(i){return Math.abs(i[1])}))||1;el.innerHTML=items.map(function(i){return'<div><span>'+i[0]+'</span><i><em class="'+(i[2]||'')+'" style="width:'+Math.max(2,Math.abs(i[1])/mx*100)+'%"></em></i><b>'+eur(i[1])+'</b></div>'}).join('')}
var last=null;
function terug(){var s=+v('s'),n=+$('t-pv').value,V=+$('t-v').value,dyn=v('c')==='dyn',net=+v('net'),g=+v('g'),p=.25;
if(last!==s){last=s;$('t-pr').value=PR[s]||6500}
var pr=+$('t-pr').value,m=sun(n,V,.3,s),yr=m.st*p-m.st/.9*net;
if(dyn)yr+=m.arbK*.12;
$('t-pr-o').textContent='€ '+nl(pr);$('t-pv-o').textContent=n;$('t-v-o').textContent=nl(V)+' kWh';
var cum=[-pr],pay=null;for(var k=1;k<=15;k++){var sk=yr*Math.pow(.985,k-1)*Math.pow(1+g,k-1),c=cum[k-1]+sk;if(pay===null&&c>=0&&sk>0)pay=k-1+(-cum[k-1])/sk;cum.push(c)}
$('t-jr').textContent=pay===null?'15+':pay.toFixed(1).replace('.',',');
$('t-y1').textContent=eur(r10(yr));$('t-15').textContent=eur(r10(cum[15]));$('t-15s').textContent=cum[15]>=0?'na aftrek aanschaf':'nog niet terugverdiend';
var W=600,H=240,L=92,B=26,mn=Math.min(0,cum[0]),mx=Math.max(1,cum[15]),X=function(i){return L+(W-L-14)*i/15},Y=function(c){return 12+(H-12-B)*(mx-c)/(mx-mn)};
var d=cum.map(function(c,i){return(i?'L':'M')+X(i).toFixed(1)+' '+Y(c).toFixed(1)}).join(''),z=Y(0),o='';
o+='<line x1="'+L+'" x2="'+(W-14)+'" y1="'+z+'" y2="'+z+'" class="ax0"/>';
for(var i=0;i<=15;i+=5)o+='<text x="'+X(i)+'" y="'+(H-6)+'" text-anchor="'+(i==15?'end':i?'middle':'start')+'">'+(i?'jaar '+i:'start')+'</text>';
o+='<text x="'+(L-8)+'" y="'+(Y(mx)+4)+'" text-anchor="end">'+eur(r10(mx))+'</text><text x="'+(L-8)+'" y="'+(Y(mn)+4)+'" text-anchor="end">'+eur(r10(mn))+'</text>';
var ap=d+'L'+X(15)+' '+z+'L'+X(0)+' '+z+'Z';o+='<clipPath id="t-cp1"><rect x="0" y="0" width="'+W+'" height="'+z+'"/></clipPath><clipPath id="t-cp2"><rect x="0" y="'+z+'" width="'+W+'" height="'+(H-z)+'"/></clipPath><path d="'+ap+'" class="ar ap" clip-path="url(#t-cp1)"/><path d="'+ap+'" class="ar an" clip-path="url(#t-cp2)"/><path d="'+d+'" class="ln"/>';
if(pay!==null){var px=X(pay);o+='<circle cx="'+px+'" cy="'+z+'" r="7" class="pt"/><text x="'+px+'" y="'+(z-14)+'" text-anchor="middle" class="pl">'+pay.toFixed(1).replace('.',',')+' jaar</text>'}
$('t-ch').innerHTML=o;
$('t-adv').textContent=n?('Met '+n+' panelen slaat een batterij van '+s+' kWh ongeveer '+nl(m.st)+' kWh zonnestroom per jaar op'+(dyn?' en laadt hij daarnaast in goedkope uren.':'.')+' De prijs is een indicatie; de exacte prijs krijgt u in onze offerte.'):'Zonder zonnepanelen verdient een batterij alleen met een dynamisch contract iets op. Kies hierboven \'Dynamisch\'.';
cta('Terugverdientijd: '+s+' kWh, prijs €'+pr+', '+n+' panelen, '+V+' kWh, '+(dyn?'dynamisch':'vast')+', ca. '+(pay===null?'15+':pay.toFixed(1))+' jaar')}
function sald(){var n=+$('s-pv').value,V=+$('s-v').value,dp=+$('s-d').value/100,net=+v('net'),s=+v('s'),p=.25;
var O=n*360,direct=Math.min(O*dp,V),T=O-direct,I=V-direct;
var c26=I>=T?(I-T)*p:-(T-I)*.07,c27=I*p-T*net;
var m=sun(n,V,dp,s),st=Math.min(m.st,I),c27b=(I-st)*p-(T-st/.9)*net;
$('s-pv-o').textContent=n;$('s-pv-h').textContent='Ongeveer '+nl(O)+' kWh zonnestroom per jaar';$('s-v-o').textContent=nl(V)+' kWh';$('s-d-o').textContent=Math.round(dp*100)+'%';
$('s-extra').textContent=eur(r10(c27-c26));$('s-tl').textContent=nl(T)+' kWh';$('s-win').textContent=eur(r10(c27-c27b));
bars($('s-bars'),[['2026 met salderen',r10(c26),'a'],['2027 zonder batterij',r10(c27),'b'],['2027 met '+s+' kWh',r10(c27b),'c']]);
$('s-adv').textContent='U levert ongeveer '+nl(T)+' kWh per jaar terug. Tot en met 2026 telt die stroom volledig mee; vanaf 2027 levert hij netto nog maar '+(net*100).toLocaleString('nl-NL')+' cent per kWh op. Een batterij van '+s+' kWh slaat ongeveer '+nl(st)+' kWh daarvan op voor de avond.';
cta('Salderen: '+n+' panelen, '+V+' kWh, terug '+Math.round(T)+' kWh, extra ca. €'+r10(c27-c26)+'/jr, batterij '+s+' kWh wint ca. €'+r10(c27-c27b)+'/jr')}
var BASE=[.10,.09,.085,.08,.085,.10,.17,.23,.20,.13,.08,.05,.04,.045,.07,.12,.17,.22,.26,.25,.21,.17,.14,.12];
function dynam(){var s=+v('s'),n=+$('d-pv').value,V=+$('d-v').value,sp=+$('d-sp').value/100,p=.25,net=.015;
var m=sun(n,V,.3,s),sunC=m.days,arbK=m.arbK,sunS=m.st*p-m.st/.9*net,arb=arbK*sp,tot=sunS+arb,pr=PR[s]||6500;
$('d-pv-o').textContent=n;$('d-v-o').textContent=nl(V)+' kWh';$('d-sp-o').textContent=Math.round(sp*100)+' cent';
$('d-tot').textContent=eur(r10(tot));$('d-arb').textContent=eur(r10(arb));$('d-cyc').textContent='op ca. '+Math.round(Math.max(0,330-m.days))+' dagen per jaar';
var tv=tot>0?pr/tot:0;$('d-tvt').textContent=tot>0?('ca. '+(tv>25?'25+':tv.toFixed(1).replace('.',','))+' jaar'):'–';$('d-tvs').textContent='bij gemiddeld € '+nl(pr)+' incl. installatie';
bars($('d-bars'),[['Vast contract',r10(sunS),'b'],['Dynamisch contract',r10(tot),'c']]);
$('d-adv').textContent=(n?'Uw zonnestroom vult de batterij op ongeveer '+Math.round(sunC)+' dagen per jaar. Op de andere dagen laadt hij in goedkope uren.':'Zonder zonnepanelen verdient de batterij alleen aan prijsverschillen.')+' Met een prijsverschil van '+Math.round(sp*100)+' cent levert slim laden ongeveer '+eur(r10(arb))+' per jaar extra op.';
var W=600,H=220,L=40,B=26,mean=.14,pr2=BASE.map(function(x){return Math.max(-.02,mean+(x-mean)*sp/.21)}),mx=.45,mn=-.05,X=function(h){return L+(W-L-10)*h/23},Y=function(c){return 10+(H-10-B)*(mx-c)/(mx-mn)};
var srt=pr2.map(function(x,i){return[x,i]}).sort(function(a,b){return a[0]-b[0]}),lo=srt.slice(0,5).map(function(a){return a[1]}),hi=srt.slice(-5).map(function(a){return a[1]}),o='';
pr2.forEach(function(x,h){var c=lo.indexOf(h)>=0?'lo':hi.indexOf(h)>=0?'hi':'';o+='<rect x="'+(X(h)-9)+'" y="'+Y(x)+'" width="18" height="'+Math.max(1,Y(mn)-Y(x))+'" rx="3" class="'+c+'"/>'});
[0,6,12,18,23].forEach(function(h){o+='<text x="'+X(h)+'" y="'+(H-6)+'" text-anchor="middle">'+(h<10?'0':'')+h+':00</text>'});
[0,.1,.2,.3,.4].forEach(function(c){o+='<text x="'+(L-6)+'" y="'+(Y(c)+4)+'" text-anchor="end">€ '+c.toFixed(2).replace('.',',')+'</text>'});
var ch=$('d-ch');if(ch)ch.innerHTML=o;
cta('Dynamisch: '+s+' kWh, '+n+' panelen, '+V+' kWh, spread '+Math.round(sp*100)+' ct, besparing ca. €'+r10(tot)+'/jr')}
var run={'thuisbatterij-terugverdientijd-berekenen':terug,'salderen-stopt-berekenen':sald,'thuisbatterij-dynamisch-contract-berekenen':dynam}[T];
if(!run)return;var lv=R.querySelector('.tbt-live'),go=function(){run();var k=R.querySelector('.tbc-r .tbc-k'),b=R.querySelector('.tbc-big b'),sp=R.querySelector('.tbc-big span');if(lv&&k&&b)lv.innerHTML='<span>'+k.textContent+'</span><b>'+b.textContent+' '+(sp?sp.innerHTML.replace(/<br\s*\/?>/g,' '):'')+'</b>'};f.addEventListener('input',go);f.addEventListener('change',go);go()})();'''

CSS = r'''/* ===== Rekentools thuisbatterij (tbt) ===== */
.tbt-sec{background:linear-gradient(180deg,#fff 0%,var(--mint) 100%)}
.tbt-head{max-width:720px;margin-bottom:34px}.tbt-head h2{margin:.1em 0 .35em}
.tbt-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.tbt-card{position:relative;display:flex;flex-direction:column;gap:8px;padding:24px 22px 22px;background:#fff;border:1px solid var(--line);border-radius:20px;color:var(--ink);text-decoration:none;box-shadow:0 10px 30px rgba(8,36,30,.06);transition:transform .2s,box-shadow .2s,border-color .2s;overflow:hidden}
.tbt-card:hover{transform:translateY(-4px);box-shadow:0 18px 40px rgba(8,36,30,.12);border-color:#0b3d2c}
.tbt-card:after{content:"";position:absolute;right:-40px;top:-40px;width:120px;height:120px;border-radius:50%;background:radial-gradient(circle,rgba(242,178,0,.18),transparent 70%)}
.tbt-ic{display:grid;place-items:center;width:52px;height:52px;border-radius:14px;background:#0b3d2c;margin-bottom:6px}
.tbt-ic svg{width:28px;height:28px;fill:none;stroke:#f2b200;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.tbt-card b{font-size:19px;font-weight:800;line-height:1.25;font-family:var(--f-head)}
.tbt-card small{font-size:14.5px;line-height:1.45;color:var(--muted);flex:1}
.tbt-go{display:inline-flex;align-items:center;gap:6px;font-weight:800;font-size:15px;color:#0b3d2c;margin-top:6px}.tbt-go .ic{width:16px;height:16px;transition:transform .2s}.tbt-card:hover .tbt-go .ic{transform:translateX(4px)}
.tbt-chart{background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);border-radius:14px;padding:8px 6px 2px;margin:-6px 0 18px}
.tbt-chart svg{display:block;width:100%;height:auto}
.tbt-chart text{fill:#9fc3b4;font-size:15px;font-family:var(--f-body)}
.tbt-chart .ax0{stroke:rgba(255,255,255,.35);stroke-dasharray:4 5}
.tbt-chart .ln{fill:none;stroke:#f2b200;stroke-width:4;stroke-linejoin:round;stroke-linecap:round}
.tbt-chart .ap{fill:rgba(61,214,140,.22)}.tbt-chart .an{fill:rgba(255,138,101,.16)}
.tbt-chart .pt{fill:#3dd68c;stroke:#0b2c22;stroke-width:3}.tbt-chart .pl{fill:#fff;font-weight:800;font-size:15px}
.tbt-bars{display:grid;gap:10px;margin-bottom:20px}
.tbt-bars div{display:grid;grid-template-columns:132px 1fr 70px;align-items:center;gap:10px;font-size:13.5px;color:#cfe0d8}
.tbt-bars i{height:14px;border-radius:99px;background:rgba(255,255,255,.1);overflow:hidden}
.tbt-bars em{display:block;height:100%;border-radius:99px;background:#9fc3b4;transition:width .5s cubic-bezier(.2,.7,.2,1)}
.tbt-bars em.b{background:#ff8a65}.tbt-bars em.c{background:linear-gradient(90deg,#3dd68c,#f2b200)}
.tbt-bars b{text-align:right;color:#fff;white-space:nowrap}
.tbt-daysec .tbt-chart{background:#0b2c22;border:0;border-radius:20px;padding:18px 14px 8px;margin:0}
.tbt-day rect{fill:#2f5f50}.tbt-day rect.lo{fill:#3dd68c}.tbt-day rect.hi{fill:#f2b200}
.tbt-leg{display:flex;gap:18px;justify-content:center;padding:8px 0 4px;font-size:13.5px;color:#cfe0d8}
.tbt-leg span:before{content:"";display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}
.tbt-leg .l1:before{background:#3dd68c}.tbt-leg .l2:before{background:#f2b200}
@media (max-width:1100px){.tbt-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.tbt-grid{grid-template-columns:1fr}.tbt-card{padding:20px}.tbt-bars div{grid-template-columns:104px 1fr 62px}}
.tbc-hero--wide .tbc-g{grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:28px 48px;align-items:center}.tbc-hero--wide .tbc-i{max-width:640px}.tbc-hero--wide .tbc{grid-column:1/-1;margin-top:12px}.tbc-anim2{max-width:560px;justify-self:end;width:100%}
.tbc-hero--wide .tbc{grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr)}.tbc-hero--wide .tbc-f,.tbc-hero--wide .tbc-r{padding:30px}
.tbt-live{display:none}
@media (max-width:900px){.tbc-hero--wide .tbc-g{grid-template-columns:1fr}.tbc-anim2{order:3;justify-self:stretch;max-width:none}.tbc-hero--wide .tbc{grid-template-columns:1fr;overflow:clip}.tbt-live{display:flex;justify-content:space-between;align-items:center;gap:10px;position:sticky;top:76px;z-index:5;margin:-4px -6px 18px;padding:12px 16px;border-radius:14px;background:#0b2c22;color:#fff;box-shadow:0 10px 24px rgba(8,36,30,.25);font-size:13px}.tbt-live span{color:#9fc3b4;font-weight:700;text-transform:uppercase;letter-spacing:.06em;font-size:11.5px}.tbt-live b{color:#f2b200;font-size:17px;white-space:nowrap}}
@media (max-width:700px){.tbc-hero--wide .tbc-f,.tbc-hero--wide .tbc-r{padding:20px}}
/* ===== /tbt ===== */'''

def ld(slug, name, F, crumb):
    return json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": name, "url": f"{U}/{slug}/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Web",
         "inLanguage": "nl-NL", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "provider": {"@id": f"{U}/#org"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in F]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{U}/"},
            {"@type": "ListItem", "position": 2, "name": "Thuisbatterij", "item": f"{U}/thuisbatterij/"},
            {"@type": "ListItem", "position": 3, "name": crumb, "item": f"{U}/{slug}/"}]}]}, ensure_ascii=False)

def put():
    mp = 'content/manifest.json'; m = json.load(open(mp))
    for slug, P in PAGES.items():
        open(f'content/{slug}.html', 'w').write(P['html'])
        e = m.get(slug, {})
        e.update({"title": P['title'], "desc": P['desc'], "ld": ld(slug, P['name'], P['F'], P['crumb']), "bodycls": "page-ds2",
                  "scripts": ["tb-tools.js"], "focus": P['focus']})
        m[slug] = e
    open(mp, 'w').write(json.dumps(m, ensure_ascii=False, indent=1))
    open('assets/tb-tools.js', 'w').write(JS + '\n')
    p = 'assets/style.css'; s = open(p).read()
    s = re.sub(r'\n?/\* ===== Rekentools thuisbatterij \(tbt\) ===== \*/.*?/\* ===== /tbt ===== \*/', '', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n' + CSS + '\n')
    # toolstrook onder de rekenhulp 'welke batterij past'
    p = 'content/thuisbatterij-berekenen.html'; s = open(p).read()
    s = re.sub(r'<section class="x-sec tbt-sec" data-tbt-tools>.*?</section>\n?', '', s, flags=re.S)
    k = s.find('<section class="x-sec x-sec--stone">')
    s = s[:k] + toolcards(skip='thuisbatterij-berekenen', title='Meer rekentools', lead='Reken ook de terugverdientijd, het einde van salderen en een dynamisch contract uit.') + '\n' + s[k:]
    open(p, 'w').write(s)
    print('tbt ok', list(PAGES))

if __name__ == '__main__':
    put()
