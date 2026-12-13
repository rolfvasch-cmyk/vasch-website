"""Keuzehulp thuisbatterij vraag voor vraag (zoals de meterkast-check).
Eerst alleen de openingstekst; daarna komt de batterij in beeld. 'Start' opent de keuzehulp schermvullend:
6 korte vragen, de toren bouwt mee, aan het eind advies + offerte met alle gegevens.
Gebruikt de samensteller (sgc.js) als rekenhart via window.vaSgcSet. Vervangt tbk_intro.py.
Draai als LAATSTE in de thuisbatterij-keten: sigen_config -> tb_bohmstyle -> tb_journey -> tb_keuzehulp_page -> tbk_wizard."""
import json, re, os
R = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
KP = os.path.join(R, 'content', 'thuisbatterij-keuzehulp.html')
MF = os.path.join(R, 'content', 'manifest.json')
CS = os.path.join(R, 'assets', 'style.css')
TJ = os.path.join(R, 'assets', 'tbj.js')
SG = os.path.join(R, 'assets', 'sgc.js')
WJ = os.path.join(R, 'assets', 'tbw.js')

ARW = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def ic(d): return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
I = {
 'p': ic('<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>'),
 'sun': ic('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'),
 'no': ic('<circle cx="12" cy="12" r="9"/><path d="M6 6l12 12"/>'),
 'soon': ic('<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>'),
 'car': ic('<path d="M5 17h14M3 13l2-6h14l2 6v4H3z"/><circle cx="7.5" cy="17" r="1.5"/><circle cx="16.5" cy="17" r="1.5"/>'),
 'wp': ic('<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="12" cy="12" r="4"/><path d="M12 8v8M8 12h8"/>'),
 'ind': ic('<path d="M3 11h18M5 11v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7"/><path d="M9 7c0-1.5 1-2 1-3M14 7c0-1.5 1-2 1-3"/>'),
 'ok': ic('<path d="M20 6 9 17l-5-5"/>'),
 'f1': ic('<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>'),
 'q': ic('<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3M12 17h.01"/>'),
 'sh': ic('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>'),
 'box': ic('<rect x="6" y="3" width="12" height="18" rx="2"/><path d="M6 9h12M6 15h12"/>'),
 'stack': ic('<rect x="4" y="3" width="16" height="5" rx="1"/><rect x="4" y="10" width="16" height="5" rx="1"/><rect x="4" y="17" width="16" height="4" rx="1"/>'),
 'plug': ic('<path d="M9 2v6M15 2v6M6 8h12v4a6 6 0 0 1-12 0zM12 18v4"/>'),
 'tool': ic('<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>'),
}
def opt(v, ico, b, s): return f'<button type="button" class="tbw-o" data-v="{v}"><span class="tbw-oi">{I[ico]}</span><b>{b}</b><small>{s}</small></button>'
Q = [
 ('pers', 'Uw huishouden', 'Met hoeveel personen woont u?', 'Meer mensen in huis betekent meer stroom in de avond.', False,
  [('1','p','1 persoon','Klein verbruik'),('2','p','2 personen','Gemiddeld'),('3','p','3 personen','Gezin'),('4','p','4 personen','Gezin'),('5','p','5 of meer','Groot gezin')]),
 ('zon', 'Zonnepanelen', 'Heeft u zonnepanelen?', 'De batterij slaat uw zonnestroom op voor de avond.', False,
  [('ja','sun','Ja','Ze liggen er al'),('komt','soon','Komen er','Binnenkort'),('nee','no','Nee','Ook dan kan een batterij lonen')]),
 ('xtra', 'Grote verbruikers', 'Wat heeft u nog meer?', 'Kies alles wat van toepassing is.', True,
  [('ev','car','Elektrische auto','Of plannen daarvoor'),('wp','wp','Warmtepomp','Hybride of volledig'),('ind','ind','Inductie koken','Kookgroep'),('geen','ok','Geen van deze','Gewoon huishouden')]),
 ('fase', 'Uw aansluiting', 'Welke aansluiting heeft u?', 'Staat op de sticker van uw elektriciteitsmeter.', False,
  [('1','plug','230V','1-fase'),('3','f1','3x230V','3-fase'),('?','q','Weet ik niet','Wij kijken het na')]),
 ('nood', 'Noodstroom', 'Wilt u stroom houden bij een storing?', 'Bij een stroomstoring in de wijk blijft uw huis dan (deels) aan.', False,
  [('ja','sh','Ja, graag','Noodstroom erbij'),('nee','no','Niet nodig','Alleen opslag')]),
 ('prio', 'Uw voorkeur', 'Wat vindt u het belangrijkst?', 'Hiermee kiezen wij het merk dat bij u past.', False,
  [('neo','box','Compact en alles in één','Weinig ruimte, strak aan de wand of vloer'),('kstar','stack','Veel opslag voor uw geld','Makkelijk uit te breiden'),
   ('classic','car','Auto laden met zonnestroom','Snelle DC-lader in de batterij'),('dyness','tool','Losse onderdelen','Omvormer en batterij apart'),('auto','q','Weet ik niet','Adviseer mij')]),
]
qs = ''
for k, chap, leg, sub, multi, opts in Q:
    qs += (f'<fieldset class="tbw-q" data-key="{k}" data-chap="{chap}"' + (' data-multi' if multi else '') + ' hidden>'
           f'<legend>{leg}</legend><p class="tbw-sub">{sub}</p><div class="tbw-os' + (' tbw-os5' if len(opts) == 5 else '') + '">'
           + ''.join(opt(*o) for o in opts) + '</div>' + ('<button type="button" class="btn btn-cta tbw-next" disabled>Volgende</button>' if multi else '') + '</fieldset>')
segs = ''.join('<i></i>' for _ in Q)
def w(txt, i0): return ' '.join(f'<span class="w" style="--i:{i0+i}">{x}</span>' for i, x in enumerate(txt.split()))
T = '{{T}}'
wiz = ('<section class="tbw" id="keuzehulp" data-tbw data-state="intro">'
 f'<div class="tbw-bar"><img src="{T}/img/logo.webp" alt="Van Asch Elektrotechniek" width="160" height="40"><div class="tbw-seg">{segs}</div><span class="tbw-cnt">1/{len(Q)}</span><button type="button" class="tbw-stop">Stoppen <span aria-hidden="true">&times;</span></button></div>'
 '<div class="c tbw-in"><div class="tbw-intro">'
 '<nav class="crumb" aria-label="Kruimelpad"><a href="{{U}}/">Home</a> / <a href="{{U}}/thuisbatterij/">Thuisbatterij</a> / <span>Keuzehulp</span></nav>'
 '<h1 class="tbw-eye">Keuzehulp thuisbatterij</h1>'
 f'<p class="tbw-big">{w("Welke thuisbatterij", 0)} <span class="tbw-dim">{w("past het beste bij u?", 2)}</span></p>'
 '<p class="tbw-lead">Beantwoord 6 korte vragen. U ziet direct welke batterij past, hoeveel kWh u nodig heeft en wat hij in uw huis doet. Daarna vraagt u met één klik een offerte aan.</p>'
 f'<button type="button" class="btn btn-cta tbw-start">Start de keuzehulp {ARW}</button>'
 f'<ul class="tbw-meta"><li>{I["soon"]}1 minuut</li><li>{I["stack"]}4 merken</li><li>{I["ok"]}Offerte met uw keuzes</li></ul>'
 '</div>'
 '<div class="tbw-card" role="region" aria-label="Keuzehulp thuisbatterij" aria-live="polite" hidden>'
 '<button type="button" class="tbw-back" aria-label="Vorige vraag">' + ARW + ' <span>Terug</span></button>'
 '<p class="tbw-chap"></p>' + qs +
 '<div class="tbw-res" hidden><span class="tbw-pill">Ons advies voor u</span><h2 class="tbw-rh"></h2><p class="tbw-rp"></p><ul class="tbw-rl"></ul>'
 '<div class="tbw-cov"><p>Avond en nacht gedekt <small>(17.00 tot 07.00 uur)</small></p><div class="tbw-bar2"><span>Zomer</span><i><em data-r="z"></em></i><b data-r="zt"></b></div><div class="tbw-bar2"><span>Winter</span><i><em data-r="w"></em></i><b data-r="wt"></b></div></div>'
 '<div class="tbw-btns"><a class="btn btn-cta tbw-cta" href="{{U}}/offerte/?dienst=duurzaam&amp;bron=keuzehulp">Vraag offerte aan voor deze batterij</a></div>'
 '<p class="tbw-links"><button type="button" class="tbw-see">Zie hoe hij werkt</button><button type="button" class="tbw-own">Zelf aanpassen</button><button type="button" class="tbw-again">Opnieuw</button></p>'
 '<p class="tbw-note">Advies op basis van gemiddeld verbruik. Wij bekijken bij u thuis de meterkast en de plek; de exacte prijs staat in onze vrijblijvende offerte. U betaalt pas na de installatie.</p></div>'
 '</div>'
 '<div class="tbw-vis" aria-hidden="true"><div class="tbw-glow"></div><div class="tbw-tws"></div><div class="tbw-floor"></div><p class="tbw-kwh"><b>0</b><span>kWh</span><small></small></p></div>'
 '</div><a class="tbw-more" href="#samenstellen"><span>Of stel hem zelf samen</span><i></i></a></section>')

s = open(KP, encoding='utf-8').read()
s = re.sub(r'<section class="(?:tb2-hero tbk-hero[^"]*|tbw)"[^>]*>.*?</section>', lambda m: '@@HERO@@', s, count=1, flags=re.S)
assert '@@HERO@@' in s
s = s.replace('@@HERO@@', wiz)
s = re.sub(r'<section class="x-sec tbj tbj1"[^>]*>.*?</section>', '', s, flags=re.S)  # merkkaarten: zit nu in de vragen
s = re.sub(r'<section class="x-sec tbj tbj4"[^>]*>.*?</section>', '', s, flags=re.S)  # offerteblok: zit nu in het advies
s = s.replace('<p class="eyebrow">Stap 2 van 4 · Stel uw batterij samen</p><h2>Stel uw thuisbatterij samen</h2>', '<p class="eyebrow">Zelf samenstellen</p><h2>Liever zelf samenstellen?</h2>')
s = s.replace('<p class="eyebrow">Stap 3 van 4 · Zie hoe hij werkt</p>', '<p class="eyebrow">Zo werkt hij</p>')
s = s.replace('hierboven heeft samengesteld', 'heeft gekozen of samengesteld')
open(KP, 'w', encoding='utf-8').write(s)

m = json.load(open(MF, encoding='utf-8'))
e = m['thuisbatterij-keuzehulp']
e['bodycls'] = 'page-ds2 tb2 tbk'
e['scripts'] = ['sgc.js', 'tbj.js', 'tbw.js']
e['desc'] = 'Welke thuisbatterij past bij u? Beantwoord 6 korte vragen en zie direct het merk, het aantal kWh en wat de batterij in uw huis doet. Offerte met één klik.'
json.dump(m, open(MF, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# sgc.js: setter voor de keuzehulp
g = open(SG, encoding='utf-8').read()
SET = ("window.vaSgcSet=function(c,auto){for(var k in c)S[k]=c[k];if(S.xtra.wpx)S.ap.wp=1;if(S.xtra.ev)S.ap.lp=1;var m=md();"
 "if(auto){var p=need(),tgt=Math.max(p[0],p[1]*.8),best=null;m.mods.forEach(function(x){var n=Math.max(m.min,Math.min(m.max,Math.ceil(tgt/(x[1]*m.u))));var over=n*x[1]*m.u-tgt;if(!best||over<best.o)best={k:x[0],n:n,o:over}});S.mod=best.k;S.n=best.n;"
 "var dem=0;w.querySelectorAll('[data-k=ap] button').forEach(function(b){if(S.ap[b.dataset.v])dem+=(b.dataset.v==='lp'&&S.fase==='1')?3.7:+b.dataset.kw});"
 "var L=m.kw[S.fase].map(function(x){return parseFloat(x.replace(',','.'))}),pick=L.filter(function(x){return x>=Math.min(dem,L[L.length-1])})[0]||L[L.length-1];S.kw=m.kw[S.fase][L.indexOf(pick)]}"
 "else mo();syncUI();render();syncUI();return window.vaSgc};window.vaSgcMd=MD;")
if 'window.vaSgcSet' not in g:
    k = g.rfind('syncUI();render();syncUI();')
    assert k > 0
    g = g[:k] + SET + g[k:]
    open(SG, 'w', encoding='utf-8').write(g)

# oude openingstekst (tbk_intro) weg
j = open(TJ, encoding='utf-8').read()
j = re.sub(r'\n?/\* tbki \*/.*\Z', '', j, flags=re.S)
open(TJ, 'w', encoding='utf-8').write(j.rstrip('\n') + '\n')

JS = r'''/* Keuzehulp thuisbatterij: vraag voor vraag (tbw) */
(function(){
var root=document.querySelector('[data-tbw]');if(!root)return;
var B=document.body,H=document.documentElement,card=root.querySelector('.tbw-card'),qs=[].slice.call(root.querySelectorAll('.tbw-q')),
segs=root.querySelectorAll('.tbw-seg i'),cnt=root.querySelector('.tbw-cnt'),chap=root.querySelector('.tbw-chap'),res=root.querySelector('.tbw-res'),
back=root.querySelector('.tbw-back'),tws=root.querySelector('.tbw-tws'),kwh=root.querySelector('.tbw-kwh b'),kwl=root.querySelector('.tbw-kwh small'),
RM=matchMedia('(prefers-reduced-motion:reduce)').matches,A={pers:'',zon:'',xtra:[],fase:'',nood:'',prio:''},cur=-1,lastK='',lastN=0,shown=0,raf=0,
PER={classic:4,neo:4,kstar:4,dyness:6},WHY={neo:'Compact en alles in één: omvormer, batterij en noodstroom in één strakke toren.',kstar:'Veel opslag voor uw geld en later makkelijk uit te breiden met extra accu\'s.',
classic:'Laadt uw auto direct met zonnestroom via de DC-lader in de batterij.',dyness:'Bewezen combinatie met losse onderdelen: omvormer aan de muur, batterijtoren ernaast.'},
nl=function(x,d){return (+x).toFixed(d==null?1:d).replace('.',',')};
function sgcSet(auto){if(!window.vaSgcSet)return window.vaSgc;var ev=A.xtra.indexOf('ev')>-1,wp=A.xtra.indexOf('wp')>-1,
 model=A.prio&&A.prio!=='auto'?A.prio:(ev&&A.prio==='auto'?'classic':'neo'),f=A.fase==='1'||A.fase==='3'?A.fase:(ev||wp?'3':'1');
 return window.vaSgcSet({model:model,pers:A.pers||'3',xtra:{ev:ev?1:0,wpx:wp?1:0},fase:f,gw:A.nood==='ja'?1:0,dc:model==='classic'&&ev?1:0},true)}
function H_(key){var m=window.vaSgcMd&&window.vaSgcMd[key];return m?m.h:{top:177,mod:149,bot:177,cap:14}}
function piece(src,r,cls){var d=document.createElement('div');d.className='tbw-p '+(cls||'');d.style.setProperty('--r',r.toFixed(4));d.innerHTML='<img src="'+src+'" alt="" draggable="false">';return d}
function draw(){var c=window.vaSgc;if(!c)return;var key=c.key,n=c.n,per=PER[key]||4,h=H_(key),img=c.img,c1=Math.min(per,n),c2=n-c1,re=key!==lastK;
 tws.innerHTML='';tws.dataset.t=c2?2:1;root.classList.toggle('neo',key==='neo');
 [c1,c2].forEach(function(cn,t){if(!cn)return;var tw=document.createElement('div');tw.className='tbw-tw';
  if(t)tw.appendChild(h.cap?piece(img+'cap.webp',h.cap/400,'cap'):document.createElement('span'));else tw.appendChild(piece(img+'top.webp',h.top/400,'top'));
  for(var i=0;i<cn;i++){var last=i===cn-1,p=piece(img+(last?'bot':'mod')+'.webp',(last?h.bot:h.mod)/400,'m');var idx=t?c1+i:i;
   if(!RM&&(re||idx>=lastN))p.classList.add('drop'),p.style.setProperty('--d',(re?(cn-i)*70:(idx-lastN)*90)+'ms');tw.appendChild(p)}
  tws.appendChild(tw)});
 fit();lastK=key;lastN=n;count(c.tot);kwl.textContent=c.name}
function fit(){var c=window.vaSgc;if(!c)return;var per=PER[c.key]||4,h=H_(c.key),mx=Math.min(per,c.n),units=h.top+h.bot+h.mod*(mx-1),T=+tws.dataset.t||1,
 av=tws.clientHeight-10,aw=tws.clientWidth-20*(T-1),wd=Math.floor(Math.min(innerWidth<900?150:220,av*400/units,aw/T));tws.style.setProperty('--w',Math.max(60,wd)+'px')}
addEventListener('resize',fit);
function count(to){cancelAnimationFrame(raf);var from=shown,t0=performance.now();shown=to;(function st(t){var k=Math.min(1,(t-t0)/600);kwh.textContent=nl(from+(to-from)*(1-Math.pow(1-k,3)));if(k<1)raf=requestAnimationFrame(st)})(t0)}
function full(on){H.classList.toggle('kh-lock',on);root.classList.toggle('full',on);if(on)setTimeout(fit,30)}
function show(i){cur=i;root.dataset.state='q';res.hidden=true;qs.forEach(function(q,j){q.hidden=j!==i});card.scrollTop=0;
 segs.forEach(function(s,j){s.className=j<i?'done':(j===i?'on':'')});cnt.textContent=(i+1)+'/'+qs.length;
 var q=qs[i],k=q.dataset.key;chap.textContent='Vraag '+(i+1)+' van '+qs.length+' · '+q.dataset.chap;
 q.querySelectorAll('.tbw-o').forEach(function(b){b.classList.toggle('sel',q.hasAttribute('data-multi')?A.xtra.indexOf(b.dataset.v)>-1:b.dataset.v===A[k])});
 var nx=q.querySelector('.tbw-next');if(nx)nx.disabled=!A.xtra.length;
 q.classList.remove('in');void q.offsetWidth;q.classList.add('in')}
qs.forEach(function(q,i){var k=q.dataset.key,multi=q.hasAttribute('data-multi'),nx=q.querySelector('.tbw-next');
 q.querySelectorAll('.tbw-o').forEach(function(b){b.addEventListener('click',function(){var v=b.dataset.v;
  if(multi){var a=A.xtra.filter(function(x){return x!=='geen'});if(v==='geen')a=A.xtra.indexOf('geen')>-1?[]:['geen'];else{var p=a.indexOf(v);p>-1?a.splice(p,1):a.push(v)}A.xtra=a;
   q.querySelectorAll('.tbw-o').forEach(function(x){x.classList.toggle('sel',A.xtra.indexOf(x.dataset.v)>-1)});nx.disabled=!A.xtra.length;sgcSet();draw();return}
  A[k]=v;q.querySelectorAll('.tbw-o').forEach(function(x){x.classList.toggle('sel',x===b)});sgcSet();draw();
  setTimeout(function(){i+1<qs.length?show(i+1):result()},RM?0:380)})});
 if(nx)nx.addEventListener('click',function(){i+1<qs.length?show(i+1):result()})});
back.addEventListener('click',function(){if(!res.hidden){show(qs.length-1);return}if(cur>0)show(cur-1);else intro()});
function intro(){full(false);root.dataset.state='intro';card.hidden=true}
function start(){full(true);card.hidden=false;sgcSet();draw();show(0);if(window.gtag)gtag('event','check_start',{check_name:'thuisbatterij'})}
root.querySelector('.tbw-start').addEventListener('click',start);
root.querySelector('.tbw-stop').addEventListener('click',intro);
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&root.classList.contains('full'))intro()});
function result(){var c=sgcSet();draw();if(!c)return;if(window.gtag)gtag('event','check_result',{check_name:'thuisbatterij',advies:c.name+' '+c.tot+' kWh'});root.dataset.state='res';qs.forEach(function(q){q.hidden=true});res.hidden=false;card.scrollTop=0;
 segs.forEach(function(s){s.className='done'});cnt.textContent='Advies';chap.textContent='Uw advies';
 var ev=A.xtra.indexOf('ev')>-1,wp=A.xtra.indexOf('wp')>-1,mods=c.n+(c.n===1?' module':' modules')+' van '+c.per;
 root.querySelector('.tbw-rh').textContent=c.name+', '+nl(c.tot)+' kWh';
 root.querySelector('.tbw-rp').textContent=WHY[c.key]||'';
 var L=[mods+': '+nl(c.use)+' kWh bruikbaar',(c.kwt||c.kw)+' kW vermogen, '+c.fase+'-fase'+(A.fase==='?'?' (wij controleren uw aansluiting)':''),
  'Past bij '+c.who+(ev?' met elektrische auto':'')+(wp?(ev?' en warmtepomp':' met warmtepomp'):'')];
 if(c.gw){var g=document.querySelector('[data-o=gwt]');L.push('Noodstroom: '+(g?g.textContent.replace(/^Sigen Gateway: /,'via de Sigen Gateway, '):'ja'))}
 if(c.dc)L.push('DC-lader voor uw auto in de toren');
 if(A.zon==='nee')L.push('Zonder zonnepanelen laadt hij met een dynamisch contract op de goedkope uren');
 if(A.zon==='komt')L.push('Wij kunnen de panelen en de batterij in één keer aansluiten');
 var ul=root.querySelector('.tbw-rl');ul.innerHTML='';L.forEach(function(t){var li=document.createElement('li');li.textContent=t;ul.appendChild(li)});
 var pz=document.querySelector('[data-o=pz]'),pw=document.querySelector('[data-o=pw]'),z=parseInt(pz?pz.textContent:'0',10)||0,wi=parseInt(pw?pw.textContent:'0',10)||0;
 root.querySelector('[data-r=z]').style.width=z+'%';root.querySelector('[data-r=w]').style.width=wi+'%';root.querySelector('[data-r=zt]').textContent=z+'%';root.querySelector('[data-r=wt]').textContent=wi+'%';
 var a=root.querySelector('.tbw-cta'),u='Keuzehulp thuisbatterij: '+c.u+'; zonnepanelen: '+({ja:'ja',komt:'komen er',nee:'nee'}[A.zon]||'?')+(A.fase==='?'?'; aansluiting onbekend':'');
 a.href=(c.cta||a.href).replace('bron=samensteller','bron=keuzehulp').split('&uitslag=')[0]+'&uitslag='+encodeURIComponent(u)}
function leave(sel){intro();var t=document.querySelector(sel);if(t)setTimeout(function(){t.scrollIntoView({behavior:RM?'auto':'smooth',block:'start'})},60)}
root.querySelector('.tbw-see').addEventListener('click',function(){leave('#stap-3')});
root.querySelector('.tbw-own').addEventListener('click',function(){leave('#samenstellen')});
root.querySelector('.tbw-again').addEventListener('click',function(){A={pers:'',zon:'',xtra:[],fase:'',nood:'',prio:''};sgcSet();draw();show(0)});
/* start: eerst alleen de tekst, dan de batterij en de rest */
var U=new URLSearchParams(location.search),merk=U.get('merk');
if(window.vaSgcSet){window.vaSgcSet({model:/^(classic|neo|kstar|dyness)$/.test(merk||'')?merk:'neo',pers:'3'},true);draw()}
if(merk||location.hash||RM){B.classList.remove('tbk-pre');return}
if(U.has('start')){B.classList.remove('tbk-pre');start();return}
B.classList.remove('tbk-pre');return;var on=true;if('scrollRestoration' in history)history.scrollRestoration='manual';scrollTo(0,0);H.classList.add('kh-lock');
function block(e){if(on)e.preventDefault()}
addEventListener('wheel',block,{passive:false});addEventListener('touchmove',block,{passive:false});
addEventListener('keydown',function(e){if(on&&[32,33,34,35,36,38,40].indexOf(e.keyCode)>-1)e.preventDefault()});
function done(){if(!on)return;on=false;B.classList.remove('tbk-pre');if(!root.classList.contains('full'))H.classList.remove('kh-lock')}
setTimeout(done,2700);root.querySelector('.tbw-start').addEventListener('click',function(){on=false;B.classList.remove('tbk-pre')});
})();
'''
open(WJ, 'w', encoding='utf-8').write(JS)

CSS = r'''/* tbw */.tbw{position:relative;min-height:calc(100svh - 126px);display:flex;flex-direction:column;justify-content:center;overflow:hidden;color:#e9f1ee;
background:radial-gradient(60% 55% at 72% 50%,rgba(29,107,85,.5) 0,rgba(6,20,15,0) 70%),radial-gradient(40% 30% at 85% 85%,rgba(242,178,0,.1) 0,rgba(6,20,15,0) 70%),#06140f;padding:20px 0 64px}
.tbw-in{position:relative;width:100%;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:40px;align-items:center}
.tbw .crumb,.tbw .crumb a{color:rgba(233,241,238,.55)}
.tbw-eye{margin:22px 0 10px!important;font-size:13px!important;line-height:1.5!important;font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:#7fd3b0;max-width:none}
.tbw-big{margin:0;font-size:clamp(40px,5.2vw,68px);line-height:1.02;font-weight:800;letter-spacing:-.04em;color:#fff}.tbw-big .w{display:inline-block;color:#fff}.tbw-big .tbw-dim .w{color:rgba(233,241,238,.45)}
.tbw-lead{max-width:560px;margin:20px 0 26px;font-size:18px;line-height:1.6;color:rgba(233,241,238,.8)}
.tbw-meta{list-style:none;padding:0;margin:20px 0 0;display:flex;gap:20px;flex-wrap:wrap;font-size:15px;color:rgba(233,241,238,.75)}.tbw-meta li{display:flex;align-items:center;gap:7px}.tbw-meta .ic{width:17px;height:17px;color:#3fdc9a}
.tbw-big .w{animation:khrise .75s cubic-bezier(.2,.7,.2,1) both;animation-delay:calc(.3s + var(--i)*.12s)}
.tbw-eye{animation:khrise .7s cubic-bezier(.2,.7,.2,1) .1s both}.tbw-lead{animation:khrise .7s cubic-bezier(.2,.7,.2,1) 1.3s both}
.tbw-start{animation:khrise .7s cubic-bezier(.2,.7,.2,1) 1.6s both,khglow 2.4s ease-in-out 3.2s infinite}.tbw-meta{animation:khrise .7s cubic-bezier(.2,.7,.2,1) 1.85s both}
.tbw .crumb{animation:khrise .6s ease both}
/* batterij komt pas na de tekst */
.tbw[data-state=intro] .tbw-vis{animation:tbwIn 1s cubic-bezier(.2,.7,.2,1) 2.1s both}
@keyframes tbwIn{from{opacity:0;transform:translateY(30px)}to{opacity:1;transform:none}}
.tbw-vis{position:relative;height:clamp(380px,46vw,560px)}
.tbw-glow{position:absolute;left:50%;top:50%;width:480px;height:480px;max-width:90%;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle,rgba(63,220,154,.2),rgba(63,220,154,0) 65%)}
.tbw-tws{position:absolute;left:0;right:0;top:4%;bottom:92px;display:flex;justify-content:center;align-items:flex-end;gap:20px}
.tbw-tw{width:var(--w,180px);display:flex;flex-direction:column;filter:drop-shadow(0 30px 30px rgba(0,0,0,.5));-webkit-box-reflect:below 2px linear-gradient(transparent 82%,rgba(255,255,255,.12))}
.tbw-tw>span{display:block;height:0}
.tbw-p{height:calc(var(--w,180px)*var(--r));overflow:hidden;position:relative}.tbw-p img{display:block;width:100%;height:100%}
.tbw-p.drop{animation:tbwDrop .6s cubic-bezier(.2,.8,.2,1) both;animation-delay:var(--d,0ms)}
@keyframes tbwDrop{from{opacity:0;transform:translateY(-50px)}to{opacity:1;transform:none}}
.tbw.neo .tbw-tw .top::after{content:"";position:absolute;left:3%;top:20%;width:3px;height:60%;border-radius:3px;background:#7ff0c4;box-shadow:0 0 12px #3fdc9a;animation:tb2Pulse 3s ease-in-out infinite}
.tbw-floor{position:absolute;left:10%;right:10%;bottom:84px;height:20px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.55),rgba(0,0,0,0))}
.tbw-kwh{position:absolute;left:0;right:0;bottom:0;margin:0;text-align:center;line-height:1}.tbw-kwh b{font-size:52px;font-weight:800;letter-spacing:-.04em;color:#fff}.tbw-kwh span{margin-left:6px;font-size:18px;font-weight:700;color:#7fd3b0}
.tbw-kwh small{display:block;margin-top:8px;font-size:14px;color:rgba(233,241,238,.65)}
.tbw-more{position:absolute;left:50%;bottom:14px;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;gap:6px;color:rgba(233,241,238,.75);font-weight:700;font-size:13.5px;text-decoration:none;opacity:0;transition:opacity .6s}
.tbw-more i{width:22px;height:34px;border:2px solid rgba(233,241,238,.7);border-radius:12px;position:relative}.tbw-more i::after{content:"";position:absolute;left:50%;top:6px;width:4px;height:7px;margin-left:-2px;border-radius:2px;background:#3fdc9a;animation:khwheel 1.6s infinite}
body:not(.tbk-pre) .tbw[data-state=intro] .tbw-more{opacity:1}
/* eerst alleen de tekst: rest van de pagina verborgen */
body.tbk-pre main>section:not(.tbw),body.tbk-pre .f2,body.tbk-pre .wa,body.tbk-pre .stick{opacity:0;visibility:hidden;animation:tbkiShow 0s 3.4s forwards}
@keyframes tbkiShow{to{opacity:1;visibility:visible}}
main>section{transition:opacity .7s}
/* schermvullende keuzehulp */
.tbw-bar{display:none}
.tbw.full{position:fixed;inset:0;z-index:1000;min-height:0;padding:0;justify-content:flex-start}
.tbw.full .tbw-bar{display:flex;align-items:center;gap:18px;padding:14px 24px;border-bottom:1px solid rgba(255,255,255,.08);background:rgba(6,20,15,.85)}
.tbw-bar img{height:34px;width:auto;filter:brightness(0) invert(1)}
.tbw-seg{flex:1;display:flex;gap:6px;max-width:420px;margin:0 auto}.tbw-seg i{flex:1;height:5px;border-radius:3px;background:rgba(255,255,255,.14);transition:background .3s}.tbw-seg i.done{background:#3fdc9a}.tbw-seg i.on{background:#f2b200}
.tbw-cnt{font-weight:700;font-size:14px;color:rgba(233,241,238,.7);min-width:46px}
.tbw-stop{border:1px solid rgba(255,255,255,.2);background:none;color:#e9f1ee;border-radius:999px;padding:8px 14px;font:inherit;font-weight:700;font-size:14px;cursor:pointer}
.tbw.full .tbw-intro,.tbw.full .tbw-more{display:none}
.tbw.full .tbw-in{flex:1;min-height:0;align-items:stretch;padding-top:20px;padding-bottom:20px}
.tbw.full .tbw-vis{height:auto;min-height:0;animation:none}
.tbw-card{align-self:center;max-height:100%;overflow:auto;padding:4px 4px 10px}
.tbw-back{display:inline-flex;align-items:center;gap:6px;border:0;background:none;color:rgba(233,241,238,.7);font:inherit;font-weight:700;font-size:14px;cursor:pointer;padding:0;margin-bottom:14px}.tbw-back .ic{width:16px;height:16px;transform:rotate(180deg)}
.tbw-chap{margin:0 0 8px;font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#7fd3b0}
.tbw-q{border:0;margin:0;padding:0;min-width:0}.tbw-q legend{padding:0;font-size:clamp(28px,3vw,40px);line-height:1.1;font-weight:800;letter-spacing:-.03em;color:#fff}
.tbw-q.in legend,.tbw-q.in .tbw-sub{animation:khrise .5s cubic-bezier(.2,.7,.2,1) both}.tbw-q.in .tbw-o{animation:khrise .5s cubic-bezier(.2,.7,.2,1) both}
.tbw-q.in .tbw-o:nth-child(2){animation-delay:.05s}.tbw-q.in .tbw-o:nth-child(3){animation-delay:.1s}.tbw-q.in .tbw-o:nth-child(4){animation-delay:.15s}.tbw-q.in .tbw-o:nth-child(5){animation-delay:.2s}
.tbw-sub{margin:10px 0 22px;font-size:16.5px;color:rgba(233,241,238,.72)}
.tbw-os{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.tbw-o{display:grid;grid-template-columns:auto 1fr;grid-template-rows:auto auto;column-gap:12px;align-items:center;text-align:left;padding:16px;border-radius:16px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04);color:#fff;font:inherit;cursor:pointer;transition:border-color .2s,background .2s,transform .2s}
.tbw-o:hover{border-color:#3fdc9a;transform:translateY(-2px)}.tbw-o.sel{border-color:#f2b200;background:rgba(242,178,0,.1)}
.tbw-oi{grid-row:1/3;display:grid;place-items:center;width:42px;height:42px;border-radius:12px;background:rgba(63,220,154,.14);color:#3fdc9a}.tbw-oi .ic{width:22px;height:22px}.tbw-o.sel .tbw-oi{background:#f2b200;color:#0b3d2c}
.tbw-o b{font-size:17px}.tbw-o small{font-size:13.5px;color:rgba(233,241,238,.62)}
.tbw-next{margin-top:18px}
.tbw-pill{display:inline-block;padding:6px 12px;border-radius:999px;background:rgba(63,220,154,.15);color:#7fd3b0;font-weight:700;font-size:13px}
.tbw-rh{margin:12px 0 8px;font-size:clamp(28px,3vw,40px);line-height:1.1;color:#fff;letter-spacing:-.03em}.tbw-rp{margin:0 0 14px;color:rgba(233,241,238,.8);font-size:16.5px}
.tbw-rl{list-style:none;padding:0;margin:0 0 16px;display:grid;gap:8px}.tbw-rl li{position:relative;padding-left:26px;font-size:15.5px;color:#e9f1ee}.tbw-rl li::before{content:"";position:absolute;left:0;top:4px;width:16px;height:16px;border-radius:50%;background:#3fdc9a url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2306140f' stroke-width='3.5'%3E%3Cpath d='M20 6 9 17l-5-5'/%3E%3C/svg%3E") center/11px no-repeat}
.tbw-cov{padding:14px 16px;border-radius:14px;background:rgba(255,255,255,.05);margin-bottom:18px}.tbw-cov p{margin:0 0 8px;font-weight:700;font-size:14.5px}.tbw-cov small{font-weight:400;color:rgba(233,241,238,.6)}
.tbw-bar2{display:grid;grid-template-columns:60px 1fr 44px;align-items:center;gap:10px;font-size:14px;margin-top:6px}.tbw-bar2 i{height:8px;border-radius:4px;background:rgba(255,255,255,.1);overflow:hidden}.tbw-bar2 em{display:block;height:100%;width:0;background:linear-gradient(90deg,#3fdc9a,#f2b200);transition:width .8s}.tbw-bar2 b{text-align:right}
.tbw-links{display:flex;gap:18px;flex-wrap:wrap;margin:14px 0 0}.tbw-links button{border:0;background:none;padding:0;color:#7fd3b0;font:inherit;font-weight:700;font-size:15px;text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.tbw-note{margin:14px 0 0;font-size:13px;color:rgba(233,241,238,.55)}
.tbk-more{background:#fff}
@media(max-width:900px){.tbw{min-height:0;padding:12px 0 40px}.tbw-in{grid-template-columns:minmax(0,1fr);gap:8px}.tbw-vis{height:300px}.tbw-big{font-size:40px}.tbw-more{display:none}.tbw-kwh b{font-size:38px}
.tbw.full .tbw-in{display:flex;flex-direction:column;padding-top:0;gap:0}.tbw.full .tbw-vis{order:-1;flex:0 0 31vh;height:31vh}.tbw.full .tbw-tws{bottom:56px;top:6px}.tbw.full .tbw-floor{bottom:50px}.tbw.full .tbw-kwh b{font-size:30px}.tbw.full .tbw-kwh small{margin-top:4px;font-size:12.5px}
.tbw.full .tbw-card{flex:1;align-self:stretch;padding-top:6px}.tbw.full .tbw-bar{padding:10px 14px;gap:10px}.tbw-bar img{height:26px}.tbw-os{grid-template-columns:minmax(0,1fr)}.tbw-o{padding:12px 14px}.tbw-oi{width:36px;height:36px}
.tbw-q legend{font-size:26px}.tbw-sub{margin:6px 0 14px;font-size:15px}.tbw-tw{-webkit-box-reflect:unset}}
@media(prefers-reduced-motion:reduce){.tbw *{animation:none!important}}
'''
t = open(CS, encoding='utf-8').read()
for tag in ('tbki', 'tbw'):
    t = re.sub(r'\n/\* ' + tag + r' \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', t, flags=re.S)
open(CS, 'w', encoding='utf-8').write(t.rstrip('\n') + '\n' + CSS)
print('ok')
