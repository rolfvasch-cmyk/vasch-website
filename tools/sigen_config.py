# Sigenergy-samensteller + keuzehulp (wens Rolf 13 dec: "echt de batterij samenstellen, maar mooier", "keuzehulp").
# Echte Sigenergy-foto's (SigenStor; Neo-beelden in img/sigen-neo/ zodra Rolf ze stuurt), modules stapelen met beweging, noodstroom-Gateway en DC-lader als extra.
# Geen prijzen: CTA vraagt vaste prijs voor deze samenstelling (uitslag gaat mee naar offerte). Idempotent.
import json,os,re
C=os.path.join(os.path.dirname(__file__),'..','vasch-site','content');A=os.path.join(C,'..','assets')

def seg(name,opts,label):
    b=''.join(f'<button type="button" data-v="{v}"{" class=on" if i==0 else ""}>{t}</button>' for i,(v,t) in enumerate(opts))
    return f'<div class="sgc-f"><p class="sgc-l">{label}</p><div class="sgc-seg" data-k="{name}">{b}</div></div>'

HTML=('<section class="x-sec sgc" id="samenstellen" data-sgc><div class="c">'
 '<div class="sgc-head"><p class="eyebrow">Samensteller</p><h2>Stel uw Sigenergy-thuisbatterij samen</h2>'
 '<p class="x-lead">Kies SigenStor of de nieuwe SigenStor Neo, stapel modules en zie direct hoeveel van uw avond en nacht de batterij dekt. Sleep de batterij om hem te draaien.</p></div>'
 '<div class="sgc-g">'
 '<div class="sgc-stage"><div class="sgc-wall"></div>'
 '<div class="sgc-gw" aria-hidden="true"><i></i><b></b><em>Gateway</em></div>'
 '<div class="sgc-3d"><div class="sgc-towers" aria-hidden="true" data-classic="{{T}}/img/sigen/" data-neo="{{T}}/img/sigen-neo/"></div></div>'
 '<div class="sgc-badge" aria-hidden="true"><b data-o="kwh">16,1</b><span>kWh</span></div>'
 '<div class="sgc-tools"><button type="button" class="sgc-exp" aria-pressed="false">Uit elkaar</button><span class="sgc-drag">Sleep om te draaien</span></div>'
 '<div class="sgc-floor"></div><p class="sgc-tn" aria-hidden="true"></p></div>'
 '<div class="sgc-ui">'
 '<div class="sgc-mode"><button type="button" class="on" data-mode="zelf">Zelf samenstellen</button><button type="button" data-mode="hulp">Help mij kiezen</button></div>'
 '<div class="sgc-pane" data-pane="zelf">'
 + seg('model',[('classic','SigenStor'),('neo','SigenStor Neo <small>nieuw</small>')],'Model')
 + seg('hh',[('klein','1–2 personen'),('gezin','Gezin'),('ev','Gezin + auto'),('all','All-electric')],'Huishouden')
 + seg('mod',[('L','8 kWh'),('S','5 kWh')],'Soort module')
 +'<div class="sgc-f"><p class="sgc-l">Aantal modules <small>(1 tot 6 op één omvormer, elk blok is 1 module)</small></p><div class="sgc-cnt"><button type="button" data-d="-1" aria-label="Module minder">−</button><output data-o="n">2 modules</output><button type="button" data-d="1" aria-label="Module erbij">+</button></div></div>'
 + seg('fase',[('3','3-fase'),('1','1-fase')],'Aansluiting')
 +'<div class="sgc-f"><p class="sgc-l">Extra</p><div class="sgc-x">'
 '<label data-gwl><input type="checkbox" data-x="gw"><span><b>Noodstroom</b><small data-o="gwt">Sigen Gateway: stroom bij een storing</small></span></label>'
 '<label data-evl><input type="checkbox" data-x="ev"><span><b>DC-lader voor de auto</b><small data-o="evt">Laadt de auto direct met zonnestroom</small></span></label></div></div>'
 '</div>'
 '<div class="sgc-pane" data-pane="hulp" hidden><ol class="sgc-q">'
 '<li data-q="hh"><p>Wie wonen er?</p><div><button type="button" data-v="klein">1–2 personen</button><button type="button" data-v="gezin">Gezin</button><button type="button" data-v="ev">Gezin met elektrische auto</button><button type="button" data-v="all">Met warmtepomp (all-electric)</button></div></li>'
 '<li data-q="pv"><p>Hoeveel zonnepanelen heeft u?</p><div><button type="button" data-v="0">Geen</button><button type="button" data-v="8">Tot 10</button><button type="button" data-v="14">10 tot 18</button><button type="button" data-v="20">Meer dan 18</button></div></li>'
 '<li data-q="gw"><p>Wilt u stroom houden bij een storing?</p><div><button type="button" data-v="1">Ja, graag</button><button type="button" data-v="0">Niet nodig</button></div></li>'
 '</ol><p class="sgc-hint">Op basis van uw antwoorden stellen wij een batterij samen. U kunt die daarna zelf aanpassen.</p></div>'
 '<div class="sgc-out">'
 '<div class="sgc-sum"><div><b data-o="tot">16,1 kWh</b><span data-o="use">ca. 15,6 kWh bruikbaar</span></div><p data-o="cfg">2 × 8 kWh · 3-fase</p></div>'
 '<p class="sgc-l">Avond en nacht gedekt <small>(17.00 tot 07.00 uur)</small></p>'
 '<div class="sgc-bar"><span>Zomer</span><i><em data-o="bz"></em></i><b data-o="pz">100%</b></div>'
 '<div class="sgc-bar"><span>Winter</span><i><em data-o="bw"></em></i><b data-o="pw">100%</b></div>'
 '<p class="sgc-txt" data-o="txt"></p>'
 '<a class="btn btn-cta sgc-cta" data-o="cta" href="{{U}}/offerte/?dienst=duurzaam&amp;bron=samensteller">Vraag een vaste prijs voor deze batterij</a>'
 '<p class="sgc-note">Indicatie op basis van gemiddeld verbruik. Wij kijken bij u thuis wat past; de exacte prijs staat in onze vrijblijvende offerte. Afbeelding: Sigenergy; de opstelling bij u hangt af van model en ruimte.</p>'
 '</div></div></div>'
 # verschillen
 '<div class="sgc-cmp"><h3>Verschil tussen SigenStor en SigenStor Neo</h3><div class="sgc-cmp-t" role="table">'
 '<div role="row" class="h"><span role="columnheader"></span><span role="columnheader">SigenStor</span><span role="columnheader">SigenStor Neo <small>nieuw</small></span></div>'
 '<div role="row"><span role="rowheader">Modules</span><span role="cell">5 of 8 kWh (8,06 kWh per groot blok)</span><span role="cell">6 of 7,5 kWh (6,02 en 7,52 kWh)</span></div>'
 '<div role="row"><span role="rowheader">Per omvormer</span><span role="cell">1 tot 6 modules, tot ruim 48 kWh</span><span role="cell">Tot 6 modules op de vloer, tot 3 aan de wand</span></div>'
 '<div role="row"><span role="rowheader">Noodstroom</span><span role="cell">Met losse Sigen Gateway</span><span role="cell">Back-upmodule zit erin, geen losse Gateway nodig</span></div>'
 '<div role="row"><span role="rowheader">Auto laden</span><span role="cell">Optioneel DC-laadmodule in de toren</span><span role="cell">Via de Sigen-laadpaal; slimme poort voor warmtepomp of andere omvormer</span></div>'
 '<div role="row"><span role="rowheader">Vermogen</span><span role="cell">1-fase en 3-fase</span><span role="cell">1-fase 2,5 tot 12 kW, 3-fase 3 tot 15 kW</span></div>'
 '<div role="row"><span role="rowheader">Past bij</span><span role="cell">Grote systemen en wie de auto met DC wil laden</span><span role="cell">Compacter, alles-in-één; de opvolger, sinds december 2026 in Nederland</span></div>'
 '</div></div>'
 '</div></section>')
JS=r'''(function(){var w=document.querySelector('[data-sgc]');if(!w)return;
var P={klein:[3.5,4.5],gezin:[6,8],ev:[8,11],all:[9,16]},
MD={classic:{n:'SigenStor',L:8.06,S:5.38,Ll:'8 kWh',Sl:'5 kWh',ev:1,gwt:'Sigen Gateway: stroom bij een storing'},neo:{n:'SigenStor Neo',L:7.52,S:6.02,Ll:'7,5 kWh',Sl:'6 kWh',ev:0,gwt:'Back-upmodule zit in de Neo: geen los kastje nodig'}},
S={model:'classic',hh:'gezin',mod:'L',fase:'3',n:2,gw:0,ev:0},
q=function(s){return w.querySelector(s)},o=function(k){return w.querySelector('[data-o='+k+']')},tw=q('.sgc-towers'),stage=q('.sgc-stage'),prevN=0,prevT=0,prevM='',
nl=function(x,d){return x.toFixed(d==null?1:d).replace('.',',')},lastKwh=0,raf=0,ok={classic:1,neo:0};
// Neo-beelden gebruiken zodra ze er zijn, anders de SigenStor-foto
(function(){var i=new Image();i.onload=function(){ok.neo=1;render()};i.src=tw.dataset.neo+'top.webp'})();
function src(p){var m=S.model==='neo'&&ok.neo?'neo':'classic';return tw.dataset[m]+p+'.webp'}
function build(){var md=MD[S.model],n=S.n,c1=Math.min(4,n),c2=n-c1,T=c2?2:1,per=S.mod==='L'?md.Ll:md.Sl,idx=0,h='',fresh=prevM!==S.model+S.mod;
for(var t=0;t<T;t++){var c=t?c2:c1,ev=S.ev&&md.ev&&t===0;h+='<div class="sgc-tw'+(t?' t2':'')+((t>=prevT&&prevT)||fresh?' in':'')+'" style="--d:'+t*90+'ms">'+(t?'<img class="cap" src="'+src('cap')+'" alt="" width="400" height="44" draggable="false">':'<img src="'+src('top')+'" alt="" width="400" height="199" draggable="false">');
if(ev)h+='<div class="sgc-m ev"><img src="'+src('mod')+'" alt="" width="400" height="155" draggable="false"><i></i><b>DC-lader</b></div>';
for(var i=0;i<c;i++){var last=i===c-1;idx++;h+='<div class="sgc-m'+(last?' bot':'')+(idx>prevN&&prevN&&!fresh?' in':'')+'"><img src="'+src(last?'bot':'mod')+'" alt="" width="400" height="'+(last?222:155)+'" draggable="false"><b>'+per+'</b></div>'}
h+='</div>'}
tw.innerHTML=h;prevN=n;prevT=T;prevM=S.model+S.mod;fit()}
function fit(){var T=prevT,mx=Math.min(4,S.n),ex=stage.classList.contains('exp')?1:0,av=stage.clientHeight-44-40,units=199+222+155*(mx-1+(S.ev&&MD[S.model].ev?1:0))+ex*14*(mx+1)*400/220,aw=tw.clientWidth-18*(T-1),
wd=Math.floor(Math.min(innerWidth<900?190:250,av*400/units,aw/T));tw.style.setProperty('--w',wd+'px');
q('.sgc-tn').textContent=MD[S.model].n+' · 1 omvormer · '+S.n+(S.n>1?' modules':' module')+(T>1?' in 2 torens':'')}
function count(to){cancelAnimationFrame(raf);var from=lastKwh,t0=performance.now();lastKwh=to;
(function step(t){var k=Math.min(1,(t-t0)/500);o('kwh').textContent=nl(from+(to-from)*(1-Math.pow(1-k,3)));if(k<1)raf=requestAnimationFrame(step)})(t0)}
function render(){var md=MD[S.model],per=S.mod==='L'?md.L:md.S,tot=per*S.n,use=tot*.97,p=P[S.hh],z=Math.min(1,use/p[0]),wi=Math.min(1,use/p[1]),evOn=S.ev&&md.ev;
w.classList.toggle('gw',!!S.gw&&S.model==='classic');w.classList.toggle('neo',S.model==='neo');build();count(tot);
w.querySelectorAll('[data-k=mod] button').forEach(function(b){b.textContent=b.dataset.v==='L'?md.Ll:md.Sl});
o('gwt').textContent=md.gwt;q('[data-evl]').classList.toggle('off',!md.ev);q('[data-x=ev]').disabled=!md.ev;o('evt').textContent=md.ev?'Laadt de auto direct met zonnestroom':'Bij de Neo laadt u via de Sigen-laadpaal';
o('n').textContent=S.n+(S.n>1?' modules':' module');w.querySelector('[data-d="-1"]').disabled=S.n<=1;w.querySelector('[data-d="1"]').disabled=S.n>=6;
o('tot').textContent=nl(tot)+' kWh';o('use').textContent='ca. '+nl(use)+' kWh bruikbaar';
o('cfg').textContent=md.n+': '+S.n+' × '+(S.mod==='L'?md.Ll:md.Sl)+(S.n>4?' in 2 torens':'')+' · '+S.fase+'-fase'+(S.gw?' · noodstroom':'')+(evOn?' · DC-lader':'');
o('bz').style.width=z*100+'%';o('bw').style.width=wi*100+'%';o('pz').textContent=Math.round(z*100)+'%';o('pw').textContent=Math.round(wi*100)+'%';
var t=z>=1&&wi>=1?'Ook in de winter draait uw huis \'s avonds en \'s nachts volledig op de batterij.':z>=1?'In de zomer draait uw huis \'s avonds en \'s nachts helemaal op de batterij. In de winter dekt hij een deel; met een dynamisch contract laadt hij slim op goedkope uren bij.':'Deze batterij dekt een deel van uw avond en nacht. Een module extra geeft meer dekking.';
if(S.n>1&&z>=1&&wi>=1&&use-per*.97>=p[1])t+=' Dit is ruim voor uw huishouden; een module minder kan ook.';
if(S.gw)t+=' Bij een storing levert hij ca. '+Math.round(use/.5)+' uur stroom voor koelkast, verlichting en internet (500 W)'+(S.model==='neo'?', zonder los Gateway-kastje.':'.');
o('txt').textContent=t;
var u=md.n+', '+S.n+'x'+(S.mod==='L'?md.Ll:md.Sl)+' ('+nl(tot)+' kWh), '+S.fase+'-fase, '+(S.gw?'met':'zonder')+' noodstroom, '+(evOn?'met':'zonder')+' DC-lader, huishouden: '+S.hh;
o('cta').href=o('cta').href.split('&uitslag=')[0]+'&uitslag='+encodeURIComponent('Sigenergy samensteller: '+u)}
function syncUI(){w.querySelectorAll('.sgc-seg').forEach(function(g){g.querySelectorAll('button').forEach(function(b){b.classList.toggle('on',b.dataset.v===String(S[g.dataset.k]))})});
w.querySelectorAll('[data-x]').forEach(function(c){c.checked=!!S[c.dataset.x]})}
w.querySelectorAll('.sgc-seg').forEach(function(g){g.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;S[g.dataset.k]=b.dataset.v;syncUI();render()})});
w.querySelectorAll('[data-d]').forEach(function(b){b.addEventListener('click',function(){S.n=Math.max(1,Math.min(6,S.n+ +b.dataset.d));render()})});
w.querySelectorAll('[data-x]').forEach(function(c){c.addEventListener('change',function(){S[c.dataset.x]=c.checked?1:0;render()})});
// uit elkaar
var eb=q('.sgc-exp');eb.addEventListener('click',function(){var on=!stage.classList.contains('exp');stage.classList.toggle('exp',on);eb.setAttribute('aria-pressed',on);eb.textContent=on?'In elkaar':'Uit elkaar';fit()});
// draaien: slepen of muis, anders zacht heen en weer
var rot=q('.sgc-3d'),ry=-14,rx=3,drag=0,sx=0,base=0,idle=1,t0=performance.now(),red=matchMedia('(prefers-reduced-motion:reduce)').matches;
function apply(){rot.style.transform='rotateX('+rx+'deg) rotateY('+ry+'deg)'}
stage.addEventListener('pointerdown',function(e){if(e.target.closest('button'))return;drag=1;idle=0;sx=e.clientX;base=ry;stage.classList.add('grab');try{stage.setPointerCapture(e.pointerId)}catch(_){}});
stage.addEventListener('pointermove',function(e){if(!drag)return;ry=Math.max(-38,Math.min(38,base+(e.clientX-sx)*.35));apply()});
['pointerup','pointercancel','lostpointercapture'].forEach(function(ev){stage.addEventListener(ev,function(){if(drag){drag=0;stage.classList.remove('grab');setTimeout(function(){idle=1;t0=performance.now()-((Math.asin(Math.max(-1,Math.min(1,ry/16)))/(2*Math.PI))*9000)},2500)}})});
(function loop(t){if(idle&&!red&&vis){ry=16*Math.sin((t-t0)/9000*2*Math.PI);apply()}requestAnimationFrame(loop)})(t0);
var vis=1;if('IntersectionObserver'in window)new IntersectionObserver(function(es){vis=es[0].isIntersecting},{threshold:.1}).observe(stage);
apply();
// keuzehulp
var A={},qs=[].slice.call(w.querySelectorAll('.sgc-q li'));
function mode(m){w.querySelectorAll('.sgc-mode button').forEach(function(b){b.classList.toggle('on',b.dataset.mode===m)});w.querySelectorAll('.sgc-pane').forEach(function(p){p.hidden=p.dataset.pane!==m});
if(m==='hulp'){A={};qs.forEach(function(l,i){l.classList.toggle('wait',i>0);l.querySelectorAll('button').forEach(function(b){b.classList.remove('on')})})}}
w.querySelectorAll('.sgc-mode button').forEach(function(b){b.addEventListener('click',function(){mode(b.dataset.mode)})});
qs.forEach(function(l,i){l.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;A[l.dataset.q]=b.dataset.v;
l.querySelectorAll('button').forEach(function(x){x.classList.toggle('on',x===b)});if(qs[i+1]){qs[i+1].classList.remove('wait')}else{advies()}})});
function advies(){var p=P[A.hh],pv=+A.pv,md=MD[S.model],need=pv?Math.min(p[0]*1.25,pv*360*.7*.9/230+1):p[0]*1.25;need=Math.max(need,p[0]);
S.hh=A.hh;S.gw=+A.gw;S.ev=md.ev&&A.hh==='ev'&&pv>=14?1:0;S.fase=A.hh==='all'||A.hh==='ev'?'3':S.fase;
if(need<=md.S*.97){S.mod='S';S.n=1}else{S.mod='L';S.n=Math.max(1,Math.min(6,Math.ceil(need/(md.L*.97))))}
setTimeout(function(){mode('zelf');syncUI();render();q('.sgc-out').classList.add('pop');setTimeout(function(){q('.sgc-out').classList.remove('pop')},900);
if(innerWidth<900)stage.scrollIntoView({behavior:'smooth',block:'start'})},250)}
addEventListener('resize',function(){fit()});
syncUI();render();
})();'''
CSS2=r'''.sgc-seg small{font-size:11px;font-weight:800;text-transform:uppercase;letter-spacing:.06em;color:#ffb800;margin-left:4px}.sgc-seg .on small{color:#ffd98a}
.sgc-stage{perspective:1400px;cursor:grab;touch-action:pan-y;user-select:none;-webkit-user-select:none}.sgc-stage.grab{cursor:grabbing}
.sgc-3d{position:absolute;inset:0;z-index:2;transform-style:preserve-3d;will-change:transform}
.sgc-3d .sgc-towers{transform:translateZ(0)}
.sgc-m b{transition:opacity .3s}.sgc-m{transition:margin .5s cubic-bezier(.3,.8,.2,1)}
.sgc-stage.exp .sgc-m{margin-top:14px}.sgc-stage.exp .sgc-m b{box-shadow:0 4px 12px rgba(0,0,0,.12)}
.sgc-tw.in{animation-delay:var(--d,0ms)}.sgc-tw.t2{margin-left:-4px}.sgc-stage.exp .sgc-tw.t2 .sgc-m:first-of-type{margin-top:14px}
.sgc-tools{position:absolute;left:14px;top:14px;z-index:4;display:flex;align-items:center;gap:10px}
.sgc-exp{border:1px solid var(--line);background:#fff;border-radius:999px;padding:8px 14px;font:inherit;font-weight:700;font-size:13.5px;color:var(--ink);cursor:pointer;box-shadow:0 4px 12px rgba(0,0,0,.06)}.sgc-exp[aria-pressed=true]{background:#0b3d2c;border-color:#0b3d2c;color:#fff}
.sgc-drag{font-size:12.5px;font-weight:700;color:var(--muted);display:flex;align-items:center;gap:6px}.sgc-drag::before{content:"↔";font-size:15px;color:var(--leaf)}
.sgc-gw em{position:absolute;left:0;right:0;bottom:-20px;font-style:normal;font-size:11px;font-weight:800;color:var(--leaf);text-align:center}
.sgc-x label.off{opacity:.5;cursor:default}
.sgc-cmp{margin-top:36px}.sgc-cmp h3{font-size:22px;margin:0 0 14px}
.sgc-cmp-t{border:1px solid var(--line);border-radius:16px;overflow:hidden;background:#fff}
.sgc-cmp-t>div{display:grid;grid-template-columns:150px 1fr 1fr;border-top:1px solid var(--line)}.sgc-cmp-t>div:first-child{border-top:0}
.sgc-cmp-t span{padding:12px 16px;font-size:14.5px}.sgc-cmp-t [role=rowheader]{font-weight:800;color:var(--ink);background:#f6f9f8}
.sgc-cmp-t .h span{font-weight:800;background:#0b3d2c;color:#fff}.sgc-cmp-t .h small{font-size:10.5px;text-transform:uppercase;letter-spacing:.06em;color:#ffd98a;margin-left:4px}
.sgc.neo .sgc-cmp-t span:nth-child(3),.sgc:not(.neo) .sgc-cmp-t span:nth-child(2){background:#edf7f3}.sgc-cmp-t .h span{background:#0b3d2c!important}
@media(max-width:700px){.sgc-cmp-t>div{grid-template-columns:1fr 1fr}.sgc-cmp-t [role=rowheader]{grid-column:1/-1;padding-bottom:4px}.sgc-cmp-t .h span:first-child{display:none}.sgc-tools{left:10px;top:10px}.sgc-drag{display:none}}
'''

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


open(os.path.join(A,'sgc.js'),'w',encoding='utf-8').write(JS)
css=os.path.join(A,'style.css');t=open(css,encoding='utf-8').read()
t=re.sub(r'\n/\* sgc \*/.*?(?=\n/\* |\Z)','',t,flags=re.S)
t=t.rstrip('\n')+'\n'+CSS+CSS2+'.sgc-out.pop{animation:sgcPop .8s ease}@keyframes sgcPop{30%{box-shadow:0 0 0 4px #ffd98a,0 10px 30px rgba(11,61,44,.1)}}\n'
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
