"""Rekenhulp /thuisbatterij-berekenen/: pagina, JS, CSS, manifest en links. Idempotent."""
import os, re, json
os.chdir('/home/claude/vasch-website/vasch-site')
import importlib.util
spec = importlib.util.spec_from_file_location('anim', '/home/claude/vasch-website/tools/thuisbatterij_anim.py')
anim = importlib.util.module_from_spec(spec); spec.loader.exec_module(anim)

# Prijzen incl. installatie en btw per formaat. Leeg (None) = nog niet bekend -> "vaste prijs op aanvraag".
PRIJZEN = {"5": 4500, "10": 6500, "15": 8000, "20": 9500}  # gemiddelde marktprijs incl. installatie en btw (keuze Rolf 13 dec)

ARR = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
TEL = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'

FAQ = [
 ("Hoe groot moet mijn thuisbatterij zijn?", "Dat hangt af van hoeveel zonnestroom u overdag overhoudt en hoeveel stroom u 's avonds en 's nachts gebruikt. Voor een gemiddeld huishouden met 10 tot 14 zonnepanelen is 5 tot 10 kWh vaak genoeg. Met een warmtepomp, elektrische auto of dynamisch contract kan een grotere batterij lonen."),
 ("Hoe nauwkeurig is deze berekening?", "Het is een indicatie op basis van gemiddelden. Uw echte besparing hangt af van uw energiecontract, de terugleverkosten van uw leverancier, de ligging van uw panelen en wanneer u stroom gebruikt. Bij een offerte rekenen wij het met uw eigen gegevens na."),
 ("Wat bespaar ik met een thuisbatterij na 2027?", "Vanaf 1 januari 2027 stopt salderen. Stroom die u teruglevert, levert dan veel minder op dan stroom die u inkoopt kost. Elke kWh die u uit uw eigen batterij haalt, hoeft u niet in te kopen. Dat verschil is uw besparing."),
 ("Heeft een thuisbatterij zin zonder zonnepanelen?", "Alleen met een dynamisch energiecontract. Dan laadt de batterij als stroom goedkoop is en gebruikt u hem als stroom duur is. Zonder zonnepanelen en met een vast contract levert een batterij weinig op."),
 ("Kan de batterij ook noodstroom leveren?", "Sommige systemen wel, zoals Sigenergy en Solis met een noodstroomaansluiting en Enphase met een System Controller. Dan blijven de belangrijkste groepen werken bij een stroomstoring. Dit moet bij de installatie worden aangelegd."),
 ("Is 1-fase of 3-fase belangrijk?", "Ja. Bij een 3-fase aansluiting kiest u meestal een 3-fase omvormer, zodat de batterij alle fasen kan bedienen. Weet u het niet? Wij kijken het bij u in de meterkast na."),
]

def page():
    prijs = json.dumps(PRIJZEN)
    chips = lambda name, opts: ''.join(
        f'<label class="tbc-chip"><input type="radio" name="{name}" value="{v}"{" checked" if c else ""}><span>{t}</span></label>' for v, t, c in opts)
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
    return f'''<section class="x-hero tbc-hero"><div class="c tbc-g"> <div class="tbc-i"><nav class="crumb" aria-label="Kruimelpad"><a href="{{{{U}}}}/">Home</a> / <a href="{{{{U}}}}/thuisbatterij/">Thuisbatterij</a> / <span>Berekenen</span></nav> <p class="eyebrow">Rekenhulp thuisbatterij</p> <h1>Thuisbatterij berekenen: welk formaat past bij u?</h1> <p class="x-lead">Vul uw zonnepanelen en stroomverbruik in. U ziet direct welke batterij bij u past, hoeveel van uw zonnestroom u zelf gaat gebruiken en wat dat ongeveer per jaar bespaart nu salderen stopt.</p> <ul class="x-ticks"><li>In 1 minuut</li><li>Gratis en vrijblijvend</li><li>Eerlijk advies van de installateur</li></ul> <p class="tbc-note"><b data-salderen>Salderen stopt 1 januari 2027</b></p><div class="x-img--tba tbc-anim">{anim.block()}</div></div>
<div class="tbc" id="rekenhulp" data-tbc data-prijzen='{prijs}'>
<form class="tbc-f" onsubmit="return false">
<div class="tbc-q"><label for="tbc-pv">Aantal zonnepanelen <output id="tbc-pvo">12</output></label><input id="tbc-pv" type="range" min="0" max="40" step="1" value="12"><small id="tbc-pvh">Ongeveer 4.300 kWh zonnestroom per jaar</small></div>
<div class="tbc-q"><label for="tbc-v">Stroomverbruik per jaar <output id="tbc-vo">3.500 kWh</output></label><input id="tbc-v" type="range" min="1500" max="10000" step="100" value="3500"><small>Staat op uw jaarafrekening. Met warmtepomp of elektrische auto vaak 5.000 kWh of meer.</small></div>
<fieldset class="tbc-q"><legend>Energiecontract</legend><div class="tbc-chips">{chips('c', [('vast','Vast of variabel',1),('dyn','Dynamisch',0)])}</div></fieldset>
<fieldset class="tbc-q"><legend>Aansluiting in de meterkast</legend><div class="tbc-chips">{chips('f', [('1','1-fase',0),('3','3-fase',0),('?','Weet ik niet',1)])}</div></fieldset>
<fieldset class="tbc-q"><legend>Noodstroom bij een storing?</legend><div class="tbc-chips">{chips('n', [('nee','Niet nodig',1),('ja','Ja, graag',0)])}</div></fieldset>
</form>
<div class="tbc-r" aria-live="polite">
<p class="tbc-k">Ons advies</p>
<div class="tbc-big"><b id="tbc-kwh">10</b><span>kWh<br>thuisbatterij</span></div>
<p class="tbc-k">Eigen zonnestroom zelf gebruiken</p>
<div class="tbc-bars"><div><span>Zonder batterij</span><i><em id="tbc-b0" style="width:30%"></em></i><b id="tbc-p0">30%</b></div><div><span>Met batterij</span><i><em id="tbc-b1" class="on" style="width:65%"></em></i><b id="tbc-p1">65%</b></div></div>
<div class="tbc-sum"><div><p class="tbc-k">Besparing per jaar</p><b id="tbc-eur">€ 300 – € 400</b><small>indicatie vanaf 2027</small></div><div><p class="tbc-k">Indicatieprijs</p><b id="tbc-prijs">ca. € 6.500</b><small id="tbc-tvt">indicatie · exacte prijs via offerte</small></div></div>
<p class="tbc-adv" id="tbc-adv"></p>
<a class="btn btn-cta tbc-cta" id="tbc-cta" href="{{{{U}}}}/offerte/?dienst=duurzaam&amp;bron=thuisbatterij-berekenen">Vraag een vaste prijs aan {ARR}</a>
<a class="tbc-call" href="tel:+31332022455">{TEL} Of bel 033 202 24 55</a>
</div>
</div></div></section>
<section class="x-sec"><div class="c x-split"><div><h2>Zo rekenen wij</h2><p class="x-lead">Een eerlijke indicatie, geen verkooppraatje. Dit zijn de aannames achter de rekenhulp.</p></div><div><ul class="x-ticklist">
<li>Een zonnepaneel levert gemiddeld ongeveer 360 kWh per jaar.</li>
<li>Zonder batterij gebruikt u ongeveer 30 procent van uw zonnestroom direct zelf.</li>
<li>Ongeveer 90 procent van de batterij is bruikbaar en hij maakt zo'n 230 volle laadbeurten per jaar op zonnestroom.</li>
<li>Stroom kost gemiddeld ongeveer € 0,27 per kWh inclusief belastingen.</li>
<li>Voor teruggeleverde stroom krijgt u vanaf 2027 tot 2030 minimaal de helft van het kale leveringstarief, min eventuele terugleverkosten.</li>
<li>Met een dynamisch contract rekenen wij daarnaast met laden bij lage en ontladen bij hoge stroomprijzen.</li>
<li>Prijzen zijn indicaties op basis van gemiddelde marktprijzen inclusief installatie en btw: 5 kWh ca. € 4.500, 10 kWh ca. € 6.500, 15 kWh ca. € 8.000, 20 kWh ca. € 9.500. Uw exacte prijs hangt af van merk, meterkast en plaatsing; die krijgt u als vaste prijs in onze vrijblijvende offerte.</li>
</ul><p class="tbc-small">Lees meer over <a href="{{{{U}}}}/kennisbank-thuisbatterij-hoeveel-kwh/">welk formaat u nodig heeft</a>, de <a href="{{{{U}}}}/kennisbank-thuisbatterij-terugverdientijd/">terugverdientijd</a> en <a href="{{{{U}}}}/kennisbank-terugleverkosten-2027/">terugleverkosten in 2027</a>.</p></div></div></section>
<section class="x-sec x-sec--stone"><div class="c x-split"><div><h2>Veelgestelde vragen over thuisbatterij berekenen</h2><p class="x-lead">Twijfelt u over het formaat? Wij rekenen het graag met u na.</p><a class="btn btn-dark" href="{{{{U}}}}/thuisbatterij/">Alles over thuisbatterijen</a></div><div class="x-faq">{faq}</div></div></section>
<section class="x-cta"><div class="c"><h2>Wilt u weten wat het bij u oplevert?</h2><div class="x-cta-b"><a class="btn btn-cta" href="{{{{U}}}}/offerte/?dienst=duurzaam&amp;bron=thuisbatterij-berekenen">Vraag een vaste prijs aan</a><a class="x-cta-tel" href="tel:+31332022455">{TEL} 033 202 24 55</a></div></div></section>
'''

JS = r'''(function(){var R=document.querySelector('[data-tbc]');if(!R)return;
var P={};try{P=JSON.parse(R.getAttribute('data-prijzen')||'{}')}catch(e){}
var $=function(i){return document.getElementById(i)},f=R.querySelector('form'),nl=function(n){return Math.round(n).toLocaleString('nl-NL')},r10=function(n){return Math.round(n/10)*10};
function val(n){var x=f.querySelector('input[name='+n+']:checked');return x?x.value:''}
function calc(){var n=+$('tbc-pv').value,V=+$('tbc-v').value,dyn=val('c')==='dyn',fa=val('f'),nood=val('n')==='ja';
var O=n*360,direct=Math.min(O*.3,V*.35),sur=Math.max(0,O-direct),night=V*.55,need=0;
if(O>0)need=Math.min(sur/200,night/365*1.1);if(dyn)need=Math.max(need,night/365*.9);
var S=[5,10,15,20],size=0;if(need>0){size=20;for(var i=0;i<S.length;i++){if(S[i]>=need*.85){size=S[i];break}}}
var use=size*.9,cap=Math.min(use,Math.max(0,V-direct)/365),days=cap>0?Math.min(230,sur*.9/cap):0,st=cap*days,cyc=0,lo=0,hi=0;
if(size){lo=st*.2;hi=st*.25;if(dyn){cyc=Math.min(use,V*.65/365)*Math.max(0,330-days);lo+=cyc*.08;hi+=cyc*.14}}
$('tbc-pvo').textContent=n;$('tbc-pvh').textContent=n?'Ongeveer '+nl(O)+' kWh zonnestroom per jaar':'Geen zonnepanelen';
$('tbc-vo').textContent=nl(V)+' kWh';
var p0=O?Math.round(direct/O*100):0,p1=O?Math.min(95,Math.round((direct+st/.9)/O*100)):0;
$('tbc-b0').style.width=p0+'%';$('tbc-b1').style.width=p1+'%';$('tbc-p0').textContent=O?p0+'%':'–';$('tbc-p1').textContent=O?p1+'%':'–';
$('tbc-kwh').textContent=size||'–';
$('tbc-eur').textContent=size?'€ '+nl(r10(lo))+' – € '+nl(r10(hi)):'Weinig';
var pr=size&&P[String(size)];
if(pr){$('tbc-prijs').textContent='ca. € '+nl(pr);var a=Math.round(pr/hi),b=Math.round(pr/lo);$('tbc-tvt').textContent='indicatie · exacte prijs via offerte'+(hi>0?' · terugverdiend in ca. '+a+(b>a?'–'+b:'')+' jaar':'')}
else{$('tbc-prijs').textContent='Op aanvraag';$('tbc-tvt').textContent='vaste prijs vooraf, incl. installatie'}
var t;if(!size)t='Zonder zonnepanelen en zonder dynamisch contract levert een thuisbatterij weinig op. Overweeg eerst zonnepanelen of een dynamisch contract, of bel ons voor advies.';
else{t='Een batterij van ongeveer '+size+' kWh past bij uw situatie.';
if(fa==='3')t+=' Met uw 3-fase aansluiting adviseren wij een 3-fase hybride omvormer, bijvoorbeeld Sigenergy of Solis.';else if(fa==='1')t+=' Op een 1-fase aansluiting is een 1-fase systeem voldoende.';else t+=' Of u 1-fase of 3-fase heeft, kijken wij bij u in de meterkast na.';
if(nood)t+=' Voor noodstroom leggen wij een aparte noodstroomgroep aan, zodat de belangrijkste apparaten blijven werken bij een storing.';
if(dyn)t+=' Met uw dynamische contract laadt de batterij ook als stroom goedkoop is.'}
$('tbc-adv').textContent=t;
var u='Advies '+(size?size+' kWh':'geen batterij')+'; '+n+' panelen; '+V+' kWh/jaar; '+(dyn?'dynamisch':'vast/variabel')+'; fase '+fa+'; noodstroom '+(nood?'ja':'nee')+(size?'; besparing ca. €'+r10(lo)+'-'+r10(hi):'');
$('tbc-cta').href=$('tbc-cta').href.split('&uitslag=')[0]+'&uitslag='+encodeURIComponent(u)}
f.addEventListener('input',calc);f.addEventListener('change',calc);calc()})();'''

CSS = r'''/* ===== Rekenhulp thuisbatterij (tbc) ===== */
.tbc-g{display:grid;grid-template-columns:minmax(0,.78fr) minmax(0,1.22fr);gap:clamp(28px,4vw,64px);align-items:start}
.tbc-i h1{margin:.2em 0 .4em;hyphens:manual;font-size:clamp(32px,3.3vw,48px)}.tbc-anim{margin-top:28px}
.tbc-note{margin-top:18px}.tbc-note b{display:inline-block;background:var(--y);color:#0b2c22;font-weight:800;font-size:14px;padding:7px 14px;border-radius:999px}
.tbc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);background:#fff;border:1px solid var(--line);border-radius:24px;box-shadow:0 24px 50px rgba(8,36,30,.1);overflow:hidden}
.tbc-f{padding:24px 24px 8px}
.tbc-q{border:0;margin:0 0 20px;padding:0;min-width:0}
.tbc-q label,.tbc-q legend{display:flex;justify-content:space-between;gap:10px;font-weight:700;font-size:15.5px;margin-bottom:10px;padding:0}
.tbc-q output{color:#0b3d2c;background:var(--mint);border-radius:8px;padding:1px 9px;font-weight:800;white-space:nowrap}
.tbc-q small{display:block;color:var(--muted);font-size:13.5px;line-height:1.45;margin-top:8px}
.tbc input[type=range]{width:100%;accent-color:#f2b200;height:28px;margin:0}
.tbc-chips{display:flex;flex-wrap:wrap;gap:8px}
.tbc-chip input{position:absolute;opacity:0;pointer-events:none}
.tbc-chip span{display:inline-flex;align-items:center;min-height:40px;padding:8px 14px;border:1.5px solid var(--line);border-radius:999px;font-size:14.5px;font-weight:600;cursor:pointer;transition:all .15s}
.tbc-chip input:checked+span{background:#0b3d2c;border-color:#0b3d2c;color:#fff}
.tbc-chip input:focus-visible+span{outline:3px solid #f2b200;outline-offset:2px}
.tbc-r{background:radial-gradient(120% 90% at 80% 0%,#16463a 0%,#0b2c22 55%,#071d16 100%);color:#fff;padding:24px;display:flex;flex-direction:column}
.tbc-k{font-size:12.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#9fc3b4;margin:0 0 8px}
.tbc-big{display:flex;align-items:center;gap:12px;margin-bottom:22px}.tbc-big b{font-size:64px;line-height:1;font-weight:800;color:#f2b200;font-family:var(--f-head)}.tbc-big span{font-weight:700;line-height:1.25;color:#e8efe9}
.tbc-bars{display:grid;gap:10px;margin-bottom:22px}
.tbc-bars div{display:grid;grid-template-columns:104px 1fr 42px;align-items:center;gap:10px;font-size:13.5px;color:#cfe0d8}
.tbc-bars i{height:10px;border-radius:99px;background:rgba(255,255,255,.12);overflow:hidden}
.tbc-bars em{display:block;height:100%;border-radius:99px;background:#9fc3b4;transition:width .5s cubic-bezier(.2,.7,.2,1)}.tbc-bars em.on{background:linear-gradient(90deg,#3dd68c,#f2b200)}
.tbc-bars b{text-align:right;color:#fff}
.tbc-sum{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:16px}
.tbc-sum>div{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12);border-radius:14px;padding:12px 14px}
.tbc-sum b{display:block;font-size:18px;line-height:1.25;font-weight:800;color:#fff}.tbc-sum small{display:block;font-size:12.5px;color:#9fc3b4;margin-top:3px;line-height:1.35}
.tbc-sum #tbc-eur{white-space:nowrap}.tbc-sum>div{min-width:0}
.tbc-adv{font-size:14.5px;line-height:1.55;color:#e8efe9;margin:0 0 18px}
.tbc-cta{margin-top:auto;justify-content:center}
.tbc-call{display:flex;align-items:center;justify-content:center;gap:8px;color:#fff;font-weight:700;margin-top:12px;text-decoration:none;min-height:24px}.tbc-call .ic{width:18px;height:18px}
.tbc-small{color:var(--muted);margin-top:16px}
.tbh-calc{display:inline-flex;align-items:center;gap:8px;font-weight:800;color:#0b3d2c;margin-top:14px;text-decoration:underline;text-underline-offset:4px}
.tbh-calc .ic{width:18px;height:18px}
@media (max-width:1100px){.tbc-g{grid-template-columns:1fr}.tbc-anim{display:none}}
@media (max-width:700px){.tbc{grid-template-columns:1fr}.tbc-f,.tbc-r{padding:20px}.tbc-big b{font-size:54px}}
/* ===== /tbc ===== */'''

def put():
    open('content/thuisbatterij-berekenen.html', 'w').write(page())
    open('assets/thuisbatterij-calc.js', 'w').write(JS + '\n')
    p = 'assets/style.css'; s = open(p).read()
    s = re.sub(r'\n?/\* ===== Rekenhulp thuisbatterij \(tbc\) ===== \*/.*?/\* ===== /tbc ===== \*/', '', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n' + CSS + '\n')
    # manifest
    mp = 'content/manifest.json'; m = json.load(open(mp))
    U = '{{U}}'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": "Thuisbatterij berekenen", "description": "Rekenhulp: welke thuisbatterij past bij uw zonnepanelen en verbruik, en wat bespaart u na het einde van salderen?",
         "applicationCategory": "UtilitiesApplication", "operatingSystem": "Web", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
         "url": f"{U}/thuisbatterij-berekenen/", "inLanguage": "nl-NL", "provider": {"@id": f"{U}/#org"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{U}/"},
            {"@type": "ListItem", "position": 2, "name": "Thuisbatterij", "item": f"{U}/thuisbatterij/"},
            {"@type": "ListItem", "position": 3, "name": "Thuisbatterij berekenen", "item": f"{U}/thuisbatterij-berekenen/"}]}]}
    e = {"title": "Thuisbatterij berekenen | Welk formaat en wat bespaart u? | Van Asch",
         "desc": "Bereken gratis welke thuisbatterij past bij uw zonnepanelen en verbruik, hoeveel zonnestroom u zelf gebruikt en wat u bespaart nu salderen stopt.",
         "ld": json.dumps(ld, ensure_ascii=False), "bodycls": "page-ds2", "scripts": ["thuisbatterij-calc.js"], "focus": "thuisbatterij berekenen"}
    old = m.get('thuisbatterij-berekenen')
    if old:
        for k in old:
            if k not in e: e[k] = old[k]
    m['thuisbatterij-berekenen'] = e
    if 'order' in m['thuisbatterij'] and 'order' not in e: e['order'] = m['thuisbatterij']['order']
    open(mp, 'w').write(json.dumps(m, ensure_ascii=False, indent=1))
    # links: hub-hero, homepage-blok, hoeveel-kwh artikel
    CAL = f'<a class="tbh-calc" href="{{{{U}}}}/thuisbatterij-berekenen/">{ARR}Bereken in 1 minuut welke batterij bij u past</a>'
    for f, anchor in (('content/thuisbatterij.html', '<ul class="x-ticks">'), ('content/index.html', '<p class="tbh-more">')):
        s = open(f).read(); s = re.sub(r'<a class="tbh-calc"[^>]*>.*?</a>', '', s, flags=re.S)
        k = s.find(anchor); assert k > 0, f
        if f.endswith('index.html'):
            k = s.find('</p>', k) + 4
            s = s[:k] + CAL + s[k:]
        else:
            k = s.find('</ul>', k) + 5
            s = s[:k] + CAL + s[k:]
        open(f, 'w').write(s)
    f = 'content/kennisbank-thuisbatterij-hoeveel-kwh.html'; s = open(f).read()
    s = re.sub(r'<p class="tbc-kb">.*?</p>', '', s, flags=re.S)
    k = s.find('<article class="lf-a">'); assert k > 0; k += len('<article class="lf-a">')
    s = s[:k] + f'<p class="tbc-kb"><a class="tbh-calc" href="{{{{U}}}}/thuisbatterij-berekenen/">{ARR}Reken het direct uit met onze rekenhulp</a></p>' + s[k:]
    open(f, 'w').write(s)
    print('tbc ok')

if __name__ == '__main__':
    put()
