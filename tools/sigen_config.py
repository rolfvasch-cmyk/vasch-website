# Sigenergy-samensteller + keuzehulp (wens Rolf 13 dec: "echt de batterij samenstellen, maar mooier", "keuzehulp").
# Getekende SigenStor-achtige toren (CSS), modules stapelen met beweging, noodstroom-Gateway en DC-lader als extra.
# Geen prijzen: CTA vraagt vaste prijs voor deze samenstelling (uitslag gaat mee naar offerte). Idempotent.
import json,os,re
C=os.path.join(os.path.dirname(__file__),'..','vasch-site','content');A=os.path.join(C,'..','assets')

def seg(name,opts,label):
    b=''.join(f'<button type="button" data-v="{v}"{" class=on" if i==0 else ""}>{t}</button>' for i,(v,t) in enumerate(opts))
    return f'<div class="sgc-f"><p class="sgc-l">{label}</p><div class="sgc-seg" data-k="{name}">{b}</div></div>'

HTML=('<section class="x-sec sgc" id="samenstellen" data-sgc><div class="c">'
 '<div class="sgc-head"><p class="eyebrow">Samensteller</p><h2>Stel uw Sigenergy-thuisbatterij samen</h2>'
 '<p class="x-lead">Stapel modules, kies extra\'s en zie direct hoeveel van uw avond en nacht de batterij dekt. Of laat ons kiezen met drie vragen.</p></div>'
 '<div class="sgc-g">'
 # podium
 '<div class="sgc-stage" aria-hidden="true"><div class="sgc-wall"></div>'
 '<div class="sgc-gw"><i></i><b></b></div>'
'<div class="sgc-towers" data-top="{{T}}/img/sigen/top.webp" data-mod="{{T}}/img/sigen/mod.webp" data-bot="{{T}}/img/sigen/bot.webp"></div>'
 '<div class="sgc-badge"><b data-o="kwh">16,1</b><span>kWh</span></div>'
 '<div class="sgc-floor"></div><p class="sgc-tn"></p></div>'
 # bediening
 '<div class="sgc-ui">'
 '<div class="sgc-mode"><button type="button" class="on" data-mode="zelf">Zelf samenstellen</button><button type="button" data-mode="hulp">Help mij kiezen</button></div>'
 '<div class="sgc-pane" data-pane="zelf">'
 + seg('hh',[('klein','1–2 personen'),('gezin','Gezin'),('ev','Gezin + auto'),('all','All-electric')],'Huishouden')
 + seg('mod',[('8','Modules van 8 kWh'),('5','Modules van 5 kWh')],'Soort module')
 +'<div class="sgc-f"><p class="sgc-l">Aantal modules <small>(1 tot 10, elk blok is 1 module)</small></p><div class="sgc-cnt"><button type="button" data-d="-1" aria-label="Module minder">−</button><output data-o="n">2 modules</output><button type="button" data-d="1" aria-label="Module erbij">+</button></div></div>'
 + seg('fase',[('3','3-fase'),('1','1-fase')],'Aansluiting')
 +'<div class="sgc-f"><p class="sgc-l">Extra</p><div class="sgc-x">'
 '<label><input type="checkbox" data-x="gw"><span><b>Noodstroom</b><small>Sigen Gateway: stroom bij een storing</small></span></label>'
 '<label><input type="checkbox" data-x="ev"><span><b>DC-lader voor de auto</b><small>Laadt de auto direct met zonnestroom</small></span></label></div></div>'
 '</div>'
 '<div class="sgc-pane" data-pane="hulp" hidden><ol class="sgc-q">'
 '<li data-q="hh"><p>Wie wonen er?</p><div><button type="button" data-v="klein">1–2 personen</button><button type="button" data-v="gezin">Gezin</button><button type="button" data-v="ev">Gezin met elektrische auto</button><button type="button" data-v="all">Met warmtepomp (all-electric)</button></div></li>'
 '<li data-q="pv"><p>Hoeveel zonnepanelen heeft u?</p><div><button type="button" data-v="0">Geen</button><button type="button" data-v="8">Tot 10</button><button type="button" data-v="14">10 tot 18</button><button type="button" data-v="20">Meer dan 18</button></div></li>'
 '<li data-q="gw"><p>Wilt u stroom houden bij een storing?</p><div><button type="button" data-v="1">Ja, graag</button><button type="button" data-v="0">Niet nodig</button></div></li>'
 '</ol><p class="sgc-hint">Op basis van uw antwoorden stellen wij een batterij samen. U kunt die daarna zelf aanpassen.</p></div>'
 # uitkomst
 '<div class="sgc-out">'
 '<div class="sgc-sum"><div><b data-o="tot">16,1 kWh</b><span data-o="use">ca. 15,6 kWh bruikbaar</span></div><p data-o="cfg">2 × 8 kWh · 3-fase</p></div>'
 '<p class="sgc-l">Avond en nacht gedekt <small>(17.00 tot 07.00 uur)</small></p>'
 '<div class="sgc-bar"><span>Zomer</span><i><em data-o="bz"></em></i><b data-o="pz">100%</b></div>'
 '<div class="sgc-bar"><span>Winter</span><i><em data-o="bw"></em></i><b data-o="pw">100%</b></div>'
 '<p class="sgc-txt" data-o="txt"></p>'
 '<a class="btn btn-cta sgc-cta" data-o="cta" href="{{U}}/offerte/?dienst=duurzaam&amp;bron=samensteller">Vraag een vaste prijs voor deze batterij</a>'
 '<p class="sgc-note">Indicatie op basis van gemiddeld verbruik. Wij kijken bij u thuis wat past; de exacte prijs staat in onze vrijblijvende offerte. Afbeelding: Sigenergy SigenStor; de opstelling bij u hangt af van model en ruimte.</p>'
 '</div></div></div></div></section>')

CSS=r'''
/* sgc */.sgc{background:linear-gradient(180deg,#fff 0,#f4f8f6 100%)}.sgc-head{max-width:720px;margin-bottom:24px}.sgc-head h2{margin:4px 0 8px}
.sgc-g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(20px,4vw,48px);align-items:start}
.sgc-stage{position:sticky;top:96px;height:560px;border-radius:22px;overflow:hidden;background:#eef1f0;border:1px solid var(--line)}
.sgc-wall{position:absolute;inset:0 0 70px;background:radial-gradient(120% 90% at 50% 20%,#fbfcfc 0,#e9eeec 70%)}
.sgc-floor{position:absolute;left:0;right:0;bottom:0;height:70px;background:linear-gradient(180deg,#d9dfdc,#cfd6d3)}
.sgc-towers{position:absolute;left:6%;right:6%;bottom:44px;display:flex;justify-content:center;align-items:flex-end;gap:18px;z-index:2}.sgc.gw .sgc-towers{left:calc(4% + 80px)}
.sgc-tw{width:var(--w,220px);flex:none;filter:drop-shadow(0 22px 24px rgba(20,40,32,.22));transition:width .45s cubic-bezier(.3,.8,.2,1)}.sgc-tw.in{animation:sgcTw .6s cubic-bezier(.2,1.2,.4,1) both}
@keyframes sgcTw{0%{opacity:0;transform:translateX(30px)}100%{opacity:1;transform:none}}
.sgc-tw img{display:block;width:100%;height:auto}.sgc-tw>img{position:relative;z-index:3}
.sgc-m{position:relative}.sgc-m.in{animation:sgcIn .6s cubic-bezier(.2,1.3,.4,1) both}
@keyframes sgcIn{0%{opacity:0;transform:translateY(-70px)}100%{opacity:1;transform:none}}
.sgc-m b{position:absolute;right:9%;top:50%;transform:translateY(-50%);font-size:clamp(8px,calc(var(--w,220px)*.05),13px);font-weight:800;color:#0b3d2c;background:rgba(237,247,243,.92);border:1px solid #cfe6dc;border-radius:999px;padding:.25em .7em;white-space:nowrap}
.sgc-m.bot b{top:38%}.sgc-m.ev b{background:#fff7d6;border-color:#f2d36b}
.sgc-m.ev i{position:absolute;left:30%;top:50%;width:13%;aspect-ratio:1;transform:translateY(-50%);border-radius:50%;background:#1d2522;box-shadow:inset 0 0 0 4px #4b5652,0 0 0 2px #fff}
.sgc-m.ev i::after{content:"";position:absolute;inset:32%;border-radius:50%;background:#ffb800;animation:sgcLed 1.6s ease-in-out infinite}@keyframes sgcLed{50%{opacity:.35}}
.sgc-tn{position:absolute;left:50%;bottom:14px;transform:translateX(-50%);z-index:3;font-size:13px;font-weight:700;color:var(--muted);white-space:nowrap}
.sgc-gw{position:absolute;left:4%;top:34%;width:62px;height:84px;border-radius:9px;z-index:1;background:linear-gradient(90deg,#e6e9e8,#fff 50%,#eceeed);box-shadow:0 10px 18px rgba(20,40,32,.12),inset 0 0 0 1px rgba(0,0,0,.06);opacity:0;transform:translateX(-24px);transition:opacity .4s,transform .5s cubic-bezier(.3,.8,.2,1)}
.sgc-gw i{position:absolute;left:10px;right:10px;top:12px;height:20px;border-radius:5px;background:#1d2522}
.sgc-gw b{position:absolute;left:50%;top:44px;width:18px;height:26px;margin-left:-9px;background:#ffb800;clip-path:polygon(60% 0,0 58%,42% 58%,30% 100%,100% 38%,56% 38%);animation:sgcBolt 1.4s ease-in-out infinite}
@keyframes sgcBolt{50%{opacity:.3}}
.sgc.gw .sgc-gw{opacity:1;transform:none}
.sgc-badge{position:absolute;right:16px;top:16px;z-index:3;background:#0b3d2c;color:#fff;border-radius:14px;padding:10px 14px;display:flex;align-items:baseline;gap:4px;box-shadow:0 10px 20px rgba(11,61,44,.25)}
.sgc-badge b{font-size:28px;line-height:1;font-variant-numeric:tabular-nums}.sgc-badge span{font-weight:700;color:#ffd98a}
.sgc-mode{display:inline-flex;padding:4px;border-radius:999px;background:#e8eeeb;margin-bottom:18px}
.sgc-mode button{border:0;background:transparent;border-radius:999px;padding:9px 16px;font:inherit;font-weight:700;color:var(--muted);cursor:pointer}.sgc-mode button.on{background:#fff;color:var(--ink);box-shadow:0 2px 6px rgba(0,0,0,.08)}
.sgc-f{margin-bottom:16px}.sgc-l{font-size:13px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--leaf);margin:0 0 8px}.sgc-l small{text-transform:none;letter-spacing:0;font-weight:600;color:var(--muted)}
.sgc-seg{display:flex;flex-wrap:wrap;gap:8px}.sgc-seg button,.sgc-q button{border:1px solid var(--line);background:#fff;border-radius:12px;padding:10px 14px;font:inherit;font-weight:700;font-size:14.5px;color:var(--ink);cursor:pointer;transition:border-color .2s,background .2s,color .2s}
.sgc-seg button:hover,.sgc-q button:hover{border-color:var(--va)}.sgc-seg button.on,.sgc-q button.on{background:var(--va);border-color:var(--va);color:#fff}
.sgc-cnt{display:inline-flex;align-items:center;border:1px solid var(--line);border-radius:12px;background:#fff;overflow:hidden}
.sgc-cnt button{width:46px;height:46px;border:0;background:#fff;font-size:22px;font-weight:700;color:var(--va);cursor:pointer}.sgc-cnt button:hover{background:#edf7f3}.sgc-cnt button:disabled{color:#c3ccc8;cursor:default;background:#fff}
.sgc-cnt output{min-width:120px;text-align:center;font-weight:800}
.sgc-x{display:grid;gap:8px}.sgc-x label{display:flex;gap:12px;align-items:flex-start;padding:12px 14px;border:1px solid var(--line);border-radius:12px;background:#fff;cursor:pointer}
.sgc-x input{width:20px;height:20px;margin:2px 0 0;accent-color:#0b3d2c}.sgc-x small{display:block;color:var(--muted);font-size:13.5px}
.sgc-q{list-style:none;padding:0;margin:0;display:grid;gap:16px}.sgc-q p{font-weight:800;margin:0 0 8px}.sgc-q div{display:flex;flex-wrap:wrap;gap:8px}.sgc-q li{transition:opacity .3s}.sgc-q li.wait{opacity:.35;pointer-events:none}
.sgc-hint{color:var(--muted);font-size:14px;margin:14px 0 0}
.sgc-out{margin-top:8px;padding:20px;border-radius:18px;background:#fff;border:1px solid var(--line);box-shadow:0 10px 30px rgba(11,61,44,.06)}
.sgc-sum{display:flex;justify-content:space-between;align-items:flex-end;gap:12px;flex-wrap:wrap;margin-bottom:16px}.sgc-sum b{display:block;font-size:30px;line-height:1.1}.sgc-sum span{color:var(--muted);font-size:14px}.sgc-sum p{margin:0;font-weight:700;color:var(--leaf)}
.sgc-bar{display:grid;grid-template-columns:64px 1fr 48px;align-items:center;gap:10px;margin-bottom:8px;font-weight:700;font-size:14.5px}
.sgc-bar i{height:12px;border-radius:6px;background:#e8eeeb;overflow:hidden}.sgc-bar em{display:block;height:100%;width:0;border-radius:6px;background:linear-gradient(90deg,#1d6b55,#3fdc9a);transition:width .6s cubic-bezier(.3,.8,.2,1)}
.sgc-bar:last-of-type em{background:linear-gradient(90deg,#0b3d2c,#5fa8c9)}.sgc-bar b{text-align:right}
.sgc-txt{margin:12px 0 16px;font-size:15px}.sgc-cta{width:100%;justify-content:center}.sgc-note{margin:12px 0 0;font-size:12.5px;color:var(--muted)}
@media(max-width:900px){.sgc-g{grid-template-columns:minmax(0,1fr)}.sgc-stage{position:relative;top:0;height:440px}}
@media(prefers-reduced-motion:reduce){.sgc *{animation:none!important;transition:none!important}}
'''

JS=r'''(function(){var w=document.querySelector('[data-sgc]');if(!w)return;
var P={klein:[3.5,4.5],gezin:[6,8],ev:[8,11],all:[9,16]},S={hh:'gezin',mod:'8',fase:'3',n:2,gw:0,ev:0},
q=function(s){return w.querySelector(s)},o=function(k){return w.querySelector('[data-o='+k+']')},tw=q('.sgc-towers'),prevN=0,prevT=0,
nl=function(x,d){return x.toFixed(d==null?1:d).replace('.',',')},lastKwh=0,raf=0;
function build(){var n=S.n,T=Math.ceil(n/4),base=Math.floor(n/T),extra=n%T,per=S.mod==='8'?'8 kWh':'5 kWh',idx=0,h='';
for(var t=0;t<T;t++){var c=base+(t<extra?1:0),ev=S.ev&&t===0;h+='<div class="sgc-tw'+(t>=prevT&&prevT?' in':'')+'"><img src="'+tw.dataset.top+'" alt="" width="400" height="199">';
if(ev)h+='<div class="sgc-m ev"><img src="'+tw.dataset.mod+'" alt="" width="400" height="155"><i></i><b>DC-lader</b></div>';
for(var i=0;i<c;i++){var last=i===c-1;idx++;h+='<div class="sgc-m'+(last?' bot':'')+(idx>prevN&&prevN?' in':'')+'"><img src="'+(last?tw.dataset.bot:tw.dataset.mod)+'" alt="" width="400" height="'+(last?222:155)+'"><b>'+per+'</b></div>'}
h+='</div>'}
tw.innerHTML=h;prevN=n;prevT=T;
var st=q('.sgc-stage'),av=st.clientHeight-44-34,mx=base+(extra?1:0),units=199+222+155*(mx-1+(S.ev?1:0)),aw=tw.clientWidth-18*(T-1),
wd=Math.floor(Math.min(innerWidth<900?190:260,av*400/units,aw/T));tw.style.setProperty('--w',wd+'px');
var tn=q('.sgc-tn');tn.textContent=T>1?T+' torens · '+n+' modules':n+(n>1?' modules':' module')}
function count(to){cancelAnimationFrame(raf);var from=lastKwh,t0=performance.now();lastKwh=to;
(function step(t){var k=Math.min(1,(t-t0)/500);o('kwh').textContent=nl(from+(to-from)*(1-Math.pow(1-k,3)));if(k<1)raf=requestAnimationFrame(step)})(t0)}
function render(){var per=S.mod==='8'?8.06:5,tot=per*S.n,use=tot*.968,p=P[S.hh],z=Math.min(1,use/p[0]),wi=Math.min(1,use/p[1]);
w.classList.toggle('gw',!!S.gw);w.classList.toggle('ev',!!S.ev);build();count(tot);
o('n').textContent=S.n+(S.n>1?' modules':' module');w.querySelector('[data-d="-1"]').disabled=S.n<=1;w.querySelector('[data-d="1"]').disabled=S.n>=10;
o('tot').textContent=nl(tot)+' kWh';o('use').textContent='ca. '+nl(use)+' kWh bruikbaar';
o('cfg').textContent=S.n+' × '+S.mod+' kWh'+(S.n>4?' in '+Math.ceil(S.n/4)+' torens':'')+' · '+S.fase+'-fase'+(S.gw?' · noodstroom':'')+(S.ev?' · DC-lader':'');
o('bz').style.width=z*100+'%';o('bw').style.width=wi*100+'%';o('pz').textContent=Math.round(z*100)+'%';o('pw').textContent=Math.round(wi*100)+'%';
var t=z>=1&&wi>=1?'Ook in de winter draait uw huis \'s avonds en \'s nachts volledig op de batterij.':z>=1?'In de zomer draait uw huis \'s avonds en \'s nachts helemaal op de batterij. In de winter dekt hij een deel; met een dynamisch contract laadt hij slim op goedkope uren bij.':'Deze batterij dekt een deel van uw avond en nacht. Een module extra geeft meer dekking.';
if(S.n>1&&z>=1&&wi>=1&&use-per*.968>=p[1])t+=' Dit is ruim voor uw huishouden; een module minder kan ook.';
if(S.gw)t+=' Bij een storing levert hij ca. '+Math.round(use/.5)+' uur stroom voor koelkast, verlichting en internet (500 W).';
o('txt').textContent=t;
var u=S.n+'x'+S.mod+' kWh ('+nl(tot)+' kWh), '+S.fase+'-fase, '+(S.gw?'met':'zonder')+' noodstroom, '+(S.ev?'met':'zonder')+' DC-lader, huishouden: '+S.hh;
o('cta').href=o('cta').href.split('&uitslag=')[0]+'&uitslag='+encodeURIComponent('Sigenergy samensteller: '+u)}
function syncUI(){w.querySelectorAll('.sgc-seg').forEach(function(g){g.querySelectorAll('button').forEach(function(b){b.classList.toggle('on',b.dataset.v===String(S[g.dataset.k]))})});
w.querySelectorAll('[data-x]').forEach(function(c){c.checked=!!S[c.dataset.x]})}
w.querySelectorAll('.sgc-seg').forEach(function(g){g.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;S[g.dataset.k]=b.dataset.v;syncUI();render()})});
w.querySelectorAll('[data-d]').forEach(function(b){b.addEventListener('click',function(){S.n=Math.max(1,Math.min(10,S.n+ +b.dataset.d));render()})});
w.querySelectorAll('[data-x]').forEach(function(c){c.addEventListener('change',function(){S[c.dataset.x]=c.checked?1:0;render()})});
// keuzehulp
var A={},qs=[].slice.call(w.querySelectorAll('.sgc-q li'));
function mode(m){w.querySelectorAll('.sgc-mode button').forEach(function(b){b.classList.toggle('on',b.dataset.mode===m)});w.querySelectorAll('.sgc-pane').forEach(function(p){p.hidden=p.dataset.pane!==m});
if(m==='hulp'){A={};qs.forEach(function(l,i){l.classList.toggle('wait',i>0);l.querySelectorAll('button').forEach(function(b){b.classList.remove('on')})})}}
w.querySelectorAll('.sgc-mode button').forEach(function(b){b.addEventListener('click',function(){mode(b.dataset.mode)})});
qs.forEach(function(l,i){l.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;A[l.dataset.q]=b.dataset.v;
l.querySelectorAll('button').forEach(function(x){x.classList.toggle('on',x===b)});if(qs[i+1]){qs[i+1].classList.remove('wait')}else{advies()}})});
function advies(){var p=P[A.hh],pv=+A.pv,need=pv?Math.min(p[0]*1.25,pv*360*.7*.9/230+1):p[0]*1.25;need=Math.max(need,p[0]);
S.hh=A.hh;S.gw=+A.gw;S.ev=A.hh==='ev'&&pv>=14?1:0;S.fase=A.hh==='all'||A.hh==='ev'?'3':S.fase;
if(need<=4.9){S.mod='5';S.n=1}else{S.mod='8';S.n=Math.max(1,Math.min(10,Math.ceil(need/7.8)))}
setTimeout(function(){mode('zelf');syncUI();render();w.querySelector('.sgc-out').classList.add('pop');setTimeout(function(){w.querySelector('.sgc-out').classList.remove('pop')},900);
if(innerWidth<900)w.querySelector('.sgc-stage').scrollIntoView({behavior:'smooth',block:'start'})},250)}
syncUI();render();
})();'''

open(os.path.join(A,'sgc.js'),'w',encoding='utf-8').write(JS)
css=os.path.join(A,'style.css');t=open(css,encoding='utf-8').read()
t=re.sub(r'\n/\* sgc \*/.*?(?=\n/\* |\Z)','',t,flags=re.S)
t=t.rstrip('\n')+'\n'+CSS+'.sgc-out.pop{animation:sgcPop .8s ease}@keyframes sgcPop{30%{box-shadow:0 0 0 4px #ffd98a,0 10px 30px rgba(11,61,44,.1)}}\n'
open(css,'w',encoding='utf-8').write(t)
M=os.path.join(C,'manifest.json');m=json.load(open(M,encoding='utf-8'))
for k,anchor in [('thuisbatterij','<section class="x-sec tbx-sizes"'),('kennisbank-sigenergy-thuisbatterij','<section class="x-sec x-sec--tight lf"')]:
    f=os.path.join(C,k+'.html');s=open(f,encoding='utf-8').read()
    s=re.sub(r'<section class="x-sec sgc" id="samenstellen" data-sgc>.*?</section>','',s,flags=re.S)
    if k=='thuisbatterij':   # samensteller vervangt de klikbare uitleg op de hub
        s=re.sub(r'<section class="x-sec sgx" data-sgx-wrap>.*?</section>','',s,flags=re.S)
        m[k]['scripts']=[x for x in (m[k].get('scripts') or []) if x!='sgx.js']
    assert anchor in s,(k,anchor);s=s.replace(anchor,HTML+anchor,1);open(f,'w',encoding='utf-8').write(s)
    if 'sgc.js' not in (m[k].get('scripts') or []):m[k]['scripts']=(m[k].get('scripts') or [])+['sgc.js']
json.dump(m,open(M,'w',encoding='utf-8'),ensure_ascii=False,indent=1);print('sgc ok')
# menu: 'Batterij samenstellen' boven de rekentools
H=os.path.join(C,'_header.html');h=open(H,encoding='utf-8').read()
if 'thuisbatterij/#samenstellen' not in h:
    a='<li><a href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">Rekentool: terugverdientijd</a></li>'
    b='<a href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">Rekentool: terugverdientijd</a>'
    assert a in h and b in h
    h=h.replace(a,'<li><a href="{{U}}/thuisbatterij/#samenstellen">Batterij samenstellen</a></li>'+a,1)
    m2='tterij installeren</a>'+b;assert m2 in h;h=h.replace(m2,'tterij installeren</a><a href="{{U}}/thuisbatterij/#samenstellen">Batterij samenstellen</a>'+b,1)  # mobiel menu
    open(H,'w',encoding='utf-8').write(h);print('menu +samenstellen')
