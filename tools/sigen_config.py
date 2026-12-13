# Thuisbatterij-samensteller (Sigenergy SigenStor/Neo, KSTAR BlueSpark, Solis + Dyness) + keuzehulp (wens Rolf 13 dec: "echt de batterij samenstellen, maar mooier", "keuzehulp").
# Echte Sigenergy-foto's (SigenStor; Neo-beelden in img/sigen-neo/ zodra Rolf ze stuurt), modules stapelen met beweging, noodstroom-Gateway en DC-lader als extra.
# Geen prijzen: CTA vraagt vaste prijs voor deze samenstelling (uitslag gaat mee naar offerte). Idempotent.
import json,os,re
C=os.path.join(os.path.dirname(__file__),'..','vasch-site','content');A=os.path.join(C,'..','assets')

def seg(name,opts,label=None,multi=False):
    b=''.join(f'<button type="button" data-v="{v}">{t}</button>' for v,t in opts)
    lab=f'<p class="sgc-l">{label}</p>' if label else ''
    return f'{lab}<div class="sgc-seg{" multi" if multi else ""}" data-k="{name}">{b}</div>'

TOEST=[('kook','Kookplaat',3.7),('oven','Oven',2.4),('vaat','Vaatwasser',1.8),('was','Wasmachine',2.0),('droog','Droger',2.5),('wp','Warmtepomp',2.5),('lp','Laadpaal',11.0)]

HTML=('<section class="x-sec sgc" id="samenstellen" data-sgc><div class="c">'
 '<div class="sgc-head"><p class="eyebrow">Stap 2 van 4 · Stel uw batterij samen</p><h2>Stel uw thuisbatterij samen</h2>'
 '<p class="x-lead">Kies het merk, hoeveel personen u bent, stapel modules en zie direct hoeveel van uw avond en nacht de batterij dekt en wat hij tegelijk kan leveren.</p></div>'
 '<div class="sgc-g">'
 '<div class="sgc-left"><div class="sgc-stage"><div class="sgc-wall"></div>'
 '<div class="sgc-gw" aria-hidden="true"><i></i><b></b><em>Gateway</em></div>'
 '<div class="sgc-inv" aria-hidden="true"><i></i><span>SOLIS</span><em>Solis-omvormer</em></div>'
 '<div class="sgc-3d"><div class="sgc-towers" aria-hidden="true" data-classic="{{T}}/img/sigen/" data-neo="{{T}}/img/sigen-neo/" data-kstar="{{T}}/img/kstar/" data-dyness="{{T}}/img/dyness/"></div></div>'
 '<div class="sgc-tools"><button type="button" class="sgc-exp" aria-pressed="false">Uit elkaar</button><span class="sgc-chip sgc-chip--gw">+ Sigen Gateway voor noodstroom</span><span class="sgc-chip sgc-chip--inv">+ Solis-omvormer aan de muur</span></div>'
 '<div class="sgc-floor"></div>'
 '<div class="sgc-res"><p class="sgc-big"><b data-o="kwh">15,0</b><span>kWh</span></p><div><p class="sgc-use" data-o="use">14,6 kWh bruikbaar</p><p class="sgc-cfg" data-o="cfg"></p></div></div>'
 '</div></div>'
 '<div class="sgc-ui">'
 # kaart 2 (eerst: modules, dan ziet u direct de toren veranderen)
 '<div class="sgc-card"><div class="sgc-row"><div><p class="sgc-l">Modules</p><p class="sgc-sub" data-o="modsub"></p></div>'
 '<div class="sgc-cnt"><button type="button" data-d="-1" aria-label="Module minder">−</button><output data-o="n">2 modules</output><button type="button" data-d="1" aria-label="Module erbij">+</button></div></div>'
 +'<div class="sgc-seg" data-k="mod"></div>'
 +'<div class="sgc-row sgc-row--t"><p class="sgc-l">Aansluiting en vermogen</p>'+seg('fase',[('1','1-fase'),('3','3-fase')])+'</div>'
 '<div class="sgc-seg" data-k="kw"></div></div>'
 # kaart 1
 '<div class="sgc-card">'+seg('model',[('classic','Sigenergy SigenStor'),('neo','Sigenergy SigenStor Neo <small>nieuw</small>'),('kstar','KSTAR BlueSpark'),('dyness','Solis + Dyness')],'Merk')
 +seg('pers',[('1','1 persoon'),('2','2'),('3','3'),('4','4'),('5','5 of meer')],'Hoeveel personen bent u?')
 +seg('xtra',[('ev','Elektrische auto'),('wpx','Warmtepomp')],'Heeft u ook',True)+'</div>'
 # kaart 3
 '<div class="sgc-card"><p class="sgc-l">Avond en nacht gedekt <small>(17.00 tot 07.00 uur)</small></p>'
 '<div class="sgc-bar"><span>Zomer</span><i><em data-o="bz"></em></i><b data-o="pz">100%</b></div>'
 '<div class="sgc-bar"><span>Winter</span><i><em data-o="bw"></em></i><b data-o="pw">100%</b></div>'
 '<p class="sgc-txt" data-o="txt"></p></div>'
 # kaart 4
 '<div class="sgc-card"><p class="sgc-l">Wat staat er tegelijk aan?</p><div class="sgc-seg multi sgc-ap" data-k="ap">'
 +''.join(f'<button type="button" data-v="{k}" data-kw="{kw}">{n} <small data-kwl="{k}">{str(kw).replace(".",",")} kW</small></button>' for k,n,kw in TOEST)+'</div>'
 '<div class="sgc-pw"><i><em data-o="pwb"></em><u data-o="pwm"></u></i></div><p class="sgc-txt" data-o="pwt"></p></div>'
 # kaart 5
 '<div class="sgc-card"><p class="sgc-l">Extra</p><div class="sgc-x">'
 '<label data-gwl><input type="checkbox" data-x="gw"><span><b>Noodstroom</b><small data-o="gwt">Sigen Gateway: stroom bij een storing</small></span></label>'
 '<label data-evl><input type="checkbox" data-x="dc"><span><b>DC-lader voor de auto</b><small data-o="evt">Laadt de auto direct met zonnestroom</small></span></label></div></div>'
 # kaart 6
 '<div class="sgc-card sgc-out"><p class="sgc-l">Uw prijs</p><p class="sgc-price">Vaste prijs vooraf</p><p class="sgc-sub" data-o="sum"></p>'
 '<div class="sgc-btns"><a class="btn btn-cta" data-o="cta" href="{{U}}/offerte/?dienst=duurzaam&amp;bron=samensteller">Naar mijn offerte</a><button type="button" class="btn sgc-kies">Kies voor mij</button></div>'
 '<p class="sgc-note">Indicatie op basis van gemiddeld verbruik. Wij bekijken uw meterkast en de plek; de exacte prijs staat in onze vrijblijvende offerte. U betaalt pas na de installatie. Afbeeldingen: fabrikanten.</p></div>'
 '</div></div>'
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
var MD={
classic:{n:'Sigenergy SigenStor',sn:'SigenStor',mods:[['L',8.06,'8 kWh','SigenStor-module, 8,06 kWh per module'],['S',5.38,'5 kWh','SigenStor-module, 5,38 kWh per module']],u:.97,min:1,max:6,per:4,ev:1,img:'classic',h:{top:199,mod:155,bot:222,cap:44},kw:{'1':['3,6','5','6'],'3':['6','8','10','12']},gwt:'Sigen Gateway: stroom bij een storing',gwShow:1},
neo:{n:'Sigenergy SigenStor Neo',sn:'SigenStor Neo',mods:[['L',7.52,'7,5 kWh','Neo-module, 7,52 kWh per module'],['S',6.02,'6 kWh','Neo-module, 6,02 kWh per module']],u:.97,min:1,max:6,per:4,ev:0,img:'neo',h:{top:177,mod:149,bot:177,cap:14},kw:{'1':['3,6','5','6','8'],'3':['6','8','10','12','15']},gwt:'Back-upmodule zit in de Neo: geen los kastje nodig'},
kstar:{n:'KSTAR BlueSpark',sn:'KSTAR',mods:[['L',5.12,'5,1 kWh','BlueSpark-accu, 5,12 kWh per module (4,6 kWh bruikbaar)']],u:.898,min:1,max:8,per:4,ev:0,img:'kstar',h:{top:281,mod:228,bot:243,cap:58},kw:{'1':['3,68','5','6'],'3':['6','8','10','12']},gwt:'Back-up-uitgang van de KSTAR-omvormer'},
dyness:{n:'Solis + Dyness',sn:'Solis + Dyness',mods:[['L',3.84,'3,8 kWh','Dyness Tower Pro-module, 3,84 kWh per module']],u:.95,min:2,max:6,per:6,ev:0,img:'dyness',h:{top:152,mod:139,bot:273,cap:0},kw:{'1':['3,6','5','6'],'3':['5','8','10']},gwt:'Back-up-poort van de Solis-omvormer',inv:1}},
S={model:'classic',pers:'4',xtra:{},mod:'L',fase:'3',kw:'10',n:2,gw:0,dc:0,ap:{kook:1,oven:1,vaat:1}},
q=function(s){return w.querySelector(s)},o=function(k){return w.querySelector('[data-o='+k+']')},tw=q('.sgc-towers'),stage=q('.sgc-stage'),prevN=0,prevT=0,prevM='',
nl=function(x,d){return x.toFixed(d==null?1:d).replace('.',',')},lastKwh=0,raf=0,ok={classic:1,neo:1,kstar:1,dyness:1};
(function(){var i=new Image();i.onerror=function(){ok.neo=0;prevM='';render()};i.src=tw.dataset.neo+'top.webp'})();
function md(){return MD[S.model]}function mo(){var m=md();for(var i=0;i<m.mods.length;i++)if(m.mods[i][0]===S.mod)return m.mods[i];S.mod=m.mods[0][0];return m.mods[0]}
function src(p){var m=md().img;if(m==='neo'&&!ok.neo)m='classic';return tw.dataset[m]+p+'.webp'}
function need(){var p=+S.pers,zb=[0,3,4.2,5.2,6,6.8][Math.min(5,p)],z=zb+(S.xtra.ev?2:0)+(S.xtra.wpx?.5:0),wi=zb*1.3+(S.xtra.ev?2.5:0)+(S.xtra.wpx?6:0);return [z,wi]}
function piece(p,cls,label){var d=document.createElement('div');d.className='sgc-p '+(cls||'');d.style.setProperty('--r',(md().h[p]/400).toFixed(4));d.innerHTML='<img src="'+src(p)+'" alt="" draggable="false">'+(label?'<b>'+label+'</b>':'');return d}
function tower(c,t){var m=md(),per=mo()[2],el=document.createElement('div');el.className='sgc-tw'+(t?' t2':'');
el.appendChild(t?(m.h.cap?piece('cap','cap'):document.createElement('span')):piece('top','top'));
if(!t&&S.dc&&m.ev){var e=piece('mod','sgc-m ev','DC-lader');e.insertAdjacentHTML('beforeend','<i></i>');el.appendChild(e)}
for(var i=0;i<c;i++)el.appendChild(piece(i===c-1?'bot':'mod','sgc-m'+(i===c-1?' bot':''),per));return el}
function grow(d){d.classList.add('g');requestAnimationFrame(function(){requestAnimationFrame(function(){d.classList.remove('g')})})}
function shrink(d){d.classList.add('g','x');setTimeout(function(){d.remove()},480)}
function build(){var m=md(),n=S.n,c1=Math.min(m.per,n),c2=n-c1,key=S.model+S.mod+(S.dc&&m.ev?1:0),T=c2?2:1;
if(key!==prevM){tw.innerHTML='';[c1,c2].forEach(function(c,t){if(c){var e=tower(c,t);e.classList.add('in');e.style.setProperty('--d',t*90+'ms');tw.appendChild(e)}});prevM=key}
else{var tws=[].slice.call(tw.querySelectorAll(':scope>.sgc-tw:not(.x)'));[c1,c2].forEach(function(c,t){var el=tws[t];
 if(c&&!el){var e=tower(c,t);e.classList.add('in');tw.appendChild(e);return}
 if(!c&&el){el.classList.add('x','out');setTimeout(function(){el.remove()},400);return}
 if(!el)return;var mods=[].slice.call(el.querySelectorAll(':scope>.sgc-m:not(.ev):not(.x)')),k=mods.length,per=mo()[2];
 while(k<c){var p=piece('mod','sgc-m',per),first=mods[0];el.insertBefore(p,first);mods.unshift(p);grow(p);k++}
 while(k>c){var r=mods.shift();if(r.classList.contains('bot'))break;shrink(r);k--}})}
prevN=n;prevT=T;fit()}
function fit(){var m=md(),T=prevT,mx=Math.min(m.per,S.n),ex=stage.classList.contains('exp')?1:0,av=stage.clientHeight-(parseFloat(getComputedStyle(tw).bottom)||118)-46,units=m.h.top+m.h.bot+m.h.mod*(mx-1+(S.dc&&m.ev?1:0))+ex*14*(mx+1)*400/220,aw=tw.clientWidth-18*(T-1),
wd=Math.floor(Math.min(innerWidth<900?180:240,av*400/units,aw/T));tw.style.setProperty('--w',wd+'px')}
function count(to){cancelAnimationFrame(raf);var from=lastKwh,t0=performance.now();lastKwh=to;
(function step(t){var k=Math.min(1,(t-t0)/500);o('kwh').textContent=nl(from+(to-from)*(1-Math.pow(1-k,3)));if(k<1)raf=requestAnimationFrame(step)})(t0)}
function kwChips(){var g=q('[data-k=kw]'),L=md().kw[S.fase];if(L.indexOf(S.kw)<0)S.kw=L[Math.min(L.length-1,S.fase==='3'?2:1)];g.innerHTML=L.map(function(v){return '<button type="button" data-v="'+v+'"'+(v===S.kw?' class="on"':'')+'>'+v+' kW</button>'}).join('')}
function modChips(){var m=md(),g=q('[data-k=mod]');mo();g.innerHTML=m.mods.map(function(x){return '<button type="button" data-v="'+x[0]+'"'+(x[0]===S.mod?' class="on"':'')+'>'+x[2]+'</button>'}).join('');g.hidden=m.mods.length<2}
function render(){var m=md(),M=mo(),per=M[1],tot=per*S.n,use=tot*m.u,p=need(),z=Math.min(1,use/p[0]),wi=Math.min(1,use/p[1]),dcOn=S.dc&&m.ev,kw=parseFloat(S.kw.replace(',','.'));
S.n=Math.max(m.min,Math.min(m.max,S.n));tot=per*S.n;use=tot*m.u;z=Math.min(1,use/p[0]);wi=Math.min(1,use/p[1]);
w.classList.toggle('gw',!!S.gw&&!!m.gwShow);w.classList.toggle('inv',!!m.inv);w.classList.toggle('neo',S.model==='neo');w.classList.toggle('sig',S.model==='classic'||S.model==='neo');
modChips();kwChips();build();count(tot);
o('modsub').textContent=M[3]+', '+m.min+' tot '+m.max;
o('gwt').textContent=m.gwt;q('[data-evl]').classList.toggle('off',!m.ev);q('[data-x=dc]').disabled=!m.ev;o('evt').textContent=m.ev?'Laadt de auto direct met zonnestroom':'Bij '+m.sn+' laadt u de auto via een aparte laadpaal';
o('n').textContent=S.n+(S.n>1?' modules':' module');q('[data-d="-1"]').disabled=S.n<=m.min;q('[data-d="1"]').disabled=S.n>=m.max;
o('use').textContent=nl(use)+' kWh bruikbaar';
o('cfg').textContent=S.n+' × '+M[2]+' · '+m.n+' · '+S.kw+' kW · '+S.fase+'-fase'+(S.n>m.per?' · 2 torens':'');
o('bz').style.width=z*100+'%';o('bw').style.width=wi*100+'%';o('pz').textContent=Math.round(z*100)+'%';o('pw').textContent=Math.round(wi*100)+'%';
var who=S.pers==='1'?'1 persoon':S.pers==='5'?'5 of meer personen':S.pers+' personen',t=z>=1&&wi>=1?'Bij '+who+' draait uw huis ook in de winter \'s avonds en \'s nachts volledig op de batterij.':z>=1?'Bij '+who+' draait uw huis in de zomer \'s avonds en \'s nachts helemaal op de batterij. In de winter dekt hij een deel; met een dynamisch contract laadt hij slim bij op goedkope uren.':'Bij '+who+' dekt deze batterij een deel van uw avond en nacht. Een module extra geeft meer dekking.';
if(S.n>m.min&&z>=1&&wi>=1&&use-per*m.u>=p[1]*1.15)t+=' Dit is ruim; een module minder kan ook.';
if(S.gw)t+=' Bij een storing houdt hij koelkast, verlichting en internet (500 W) ca. '+Math.round(use/.5)+' uur draaiende.';o('txt').textContent=t;
var dem=0;w.querySelectorAll('[data-k=ap] button').forEach(function(b){var v=b.dataset.v,k=+b.dataset.kw;if(v==='lp'&&S.fase==='1')k=3.7;b.querySelector('small').textContent=nl(k)+' kW';if(S.ap[v])dem+=k});
var sc=Math.max(kw*1.25,dem,1);o('pwb').style.width=Math.min(100,dem/sc*100)+'%';o('pwm').style.left=(kw/sc*100)+'%';q('.sgc-pw').classList.toggle('over',dem>kw);
o('pwt').innerHTML=dem?'U vraagt <b>'+nl(dem)+' kW</b>. De batterij levert tot <b>'+S.kw+' kW</b>, '+(dem<=kw?'dus dit draait allemaal op de batterij.':'dus het deel boven '+S.kw+' kW komt van het net. Kies een hoger vermogen of zet minder tegelijk aan.'):'Klik aan wat er tegelijk aanstaat.';
o('sum').textContent=nl(tot)+' kWh '+m.n+(S.gw?' met noodstroom':'')+(dcOn?' en DC-lader':'')+'.';
var u=m.n+', '+S.n+'x'+M[2]+' ('+nl(tot)+' kWh), '+S.kw+' kW '+S.fase+'-fase, '+(S.gw?'met':'zonder')+' noodstroom, '+(dcOn?'met':'zonder')+' DC-lader, '+who+(S.xtra.ev?', elektrische auto':'')+(S.xtra.wpx?', warmtepomp':'');
o('cta').href=o('cta').href.split('&uitslag=')[0].replace(/&fase=\w/,'')+'&fase='+S.fase+'&uitslag='+encodeURIComponent('Samensteller thuisbatterij: '+u);
window.vaSgc={key:S.model,name:m.n,img:tw.dataset[m.img==='neo'&&!ok.neo?'classic':m.img],n:S.n,per:M[2],tot:tot,use:use,kw:kw,kwt:S.kw,fase:S.fase,pers:+S.pers,who:who,ev:!!S.xtra.ev,wp:!!S.xtra.wpx,gw:!!S.gw,dc:!!dcOn,cta:o('cta').href,u:u};try{document.dispatchEvent(new CustomEvent('vasgc'))}catch(_){}}
function syncUI(){w.querySelectorAll('.sgc-seg[data-k]').forEach(function(g){var k=g.dataset.k,v=S[k];g.querySelectorAll('button').forEach(function(b){b.classList.toggle('on',typeof v==='object'?!!v[b.dataset.v]:b.dataset.v===String(v))})});
w.querySelectorAll('[data-x]').forEach(function(c){c.checked=!!S[c.dataset.x]})}
w.addEventListener('click',function(e){var b=e.target.closest('.sgc-seg[data-k] button');if(!b)return;var k=b.parentNode.dataset.k;
if(typeof S[k]==='object')S[k][b.dataset.v]=S[k][b.dataset.v]?0:1;else S[k]=b.dataset.v;
if(k==='xtra'&&b.dataset.v==='wpx')S.ap.wp=S.xtra.wpx;if(k==='xtra'&&b.dataset.v==='ev')S.ap.lp=S.xtra.ev;if(k==='model'){S.mod=md().mods[0][0]}syncUI();render();syncUI()});
w.querySelectorAll('[data-d]').forEach(function(b){b.addEventListener('click',function(){S.n=Math.max(md().min,Math.min(md().max,S.n+ +b.dataset.d));render()})});
w.querySelectorAll('[data-x]').forEach(function(c){c.addEventListener('change',function(){S[c.dataset.x]=c.checked?1:0;render()})});
q('.sgc-kies').addEventListener('click',function(){var m=md(),p=need(),tgt=Math.max(p[0],p[1]*.8),best=null;
m.mods.forEach(function(x){var n=Math.max(m.min,Math.min(m.max,Math.ceil(tgt/(x[1]*m.u))));var over=n*x[1]*m.u-tgt;if(!best||over<best.o)best={k:x[0],n:n,o:over}});S.mod=best.k;S.n=best.n;
var dem=0;w.querySelectorAll('[data-k=ap] button').forEach(function(b){if(S.ap[b.dataset.v])dem+=(b.dataset.v==='lp'&&S.fase==='1')?3.7:+b.dataset.kw});
if(S.xtra.ev||S.xtra.wpx||dem>6)S.fase='3';var L=m.kw[S.fase].map(function(x){return parseFloat(x.replace(',','.'))}),pick=L.filter(function(x){return x>=Math.min(dem,L[L.length-1])})[0]||L[L.length-1];S.kw=m.kw[S.fase][L.indexOf(pick)];
syncUI();render();syncUI();var c=q('.sgc-out');c.classList.add('pop');setTimeout(function(){c.classList.remove('pop')},900);if(innerWidth<900)stage.scrollIntoView({behavior:'smooth',block:'start'})});
var eb=q('.sgc-exp');eb.addEventListener('click',function(){var on=!stage.classList.contains('exp');stage.classList.toggle('exp',on);eb.setAttribute('aria-pressed',on);eb.textContent=on?'In elkaar':'Uit elkaar';fit()});
addEventListener('resize',function(){fit()});
syncUI();render();syncUI();
})();
'''

CSS2=r'''.sgc-inv{position:absolute;left:4%;top:30%;width:66px;height:96px;border-radius:10px;z-index:1;background:linear-gradient(90deg,#d9dedc,#f7f8f8 45%,#e4e8e6);box-shadow:0 10px 18px rgba(20,40,32,.14),inset 0 0 0 1px rgba(0,0,0,.07);opacity:0;transform:translateX(-24px);transition:opacity .4s,transform .5s cubic-bezier(.3,.8,.2,1)}
.sgc-inv i{position:absolute;left:12px;right:12px;top:14px;height:16px;border-radius:4px;background:#1d2522}.sgc-inv span{position:absolute;left:0;right:0;top:44px;text-align:center;font:800 10px/1 system-ui,sans-serif;letter-spacing:.18em;color:#e2231a}
.sgc-inv em{position:absolute;left:-14px;right:-14px;bottom:-20px;font-style:normal;font-size:11px;font-weight:800;color:var(--leaf);text-align:center}
.sgc.inv .sgc-inv{opacity:1;transform:none}.sgc.inv .sgc-towers{left:calc(4% + 84px)}.sgc.inv .sgc-gw{display:none}
.sgc:not(.sig) .sgc-cmp{display:none}.sgc-seg[hidden]{display:none}
.sgc-seg small{font-size:11px;font-weight:800;text-transform:uppercase;letter-spacing:.06em;color:#ffb800;margin-left:4px}.sgc-seg .on small{color:#ffd98a}
.sgc-left{position:sticky;top:96px}
.sgc-stage{position:relative;top:auto;height:620px}
.sgc-3d{position:absolute;inset:0;z-index:2;transform-style:preserve-3d;will-change:transform}
.sgc-towers{bottom:118px!important}.sgc-floor{bottom:0;height:150px}.sgc-wall{inset:0 0 150px}
.sgc-res{position:absolute;left:0;right:0;bottom:0;z-index:3;display:flex;align-items:flex-end;justify-content:space-between;gap:12px;padding:18px 22px 20px;background:linear-gradient(180deg,rgba(242,245,244,0),rgba(242,245,244,.96) 40%)}
.sgc-big{margin:0;display:flex;align-items:baseline;gap:4px}.sgc-big b{font-size:clamp(40px,5vw,56px);line-height:1;letter-spacing:-.03em;font-variant-numeric:tabular-nums;color:var(--ink)}.sgc-big span{font-size:20px;font-weight:600;color:var(--muted)}
.sgc-res>div{text-align:right}.sgc-use{margin:0;font-weight:800;font-size:18px;color:#178a5a}.sgc-cfg{margin:2px 0 0;font-size:13px;color:var(--muted)}
.sgc-m b{transition:opacity .3s}.sgc-p.g b{opacity:0}
.sgc-stage.exp .sgc-m{margin-top:14px}.sgc-stage.exp .sgc-m b{box-shadow:0 4px 12px rgba(0,0,0,.12)}
.sgc-tw.in{animation-delay:var(--d,0ms)}.sgc.neo .sgc-tw{position:relative}.sgc.neo .sgc-tw::after{content:"";position:absolute;left:.6%;top:1.5%;bottom:4%;width:1.4%;border-radius:4px;background:#45d8ff;box-shadow:0 0 10px 2px rgba(69,216,255,.75),0 0 26px 6px rgba(69,216,255,.3);animation:sgcNeo 3.2s ease-in-out infinite;pointer-events:none;z-index:4}@keyframes sgcNeo{50%{opacity:.45}}.sgc-tw.t2{margin-left:-4px}
.sgc-tools{position:absolute;left:14px;top:14px;z-index:4;display:flex;align-items:center;gap:10px}
.sgc-exp{border:1px solid var(--line);background:#fff;border-radius:999px;padding:8px 14px;font:inherit;font-weight:700;font-size:13.5px;color:var(--ink);cursor:pointer;box-shadow:0 4px 12px rgba(0,0,0,.06)}.sgc-exp[aria-pressed=true]{background:#0b3d2c;border-color:#0b3d2c;color:#fff}
.sgc-drag{font-size:12.5px;font-weight:700;color:var(--muted);display:flex;align-items:center;gap:6px}.sgc-drag::before{content:"↔";font-size:15px;color:var(--leaf)}
.sgc-gw em{position:absolute;left:0;right:0;bottom:-20px;font-style:normal;font-size:11px;font-weight:800;color:var(--leaf);text-align:center}
.sgc-ui{display:grid;gap:12px}
.sgc-card{background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px 20px;box-shadow:0 6px 18px rgba(11,61,44,.04)}
.sgc-card .sgc-l{margin-top:14px}.sgc-card>.sgc-l:first-child,.sgc-card .sgc-row .sgc-l{margin-top:0}
.sgc-row{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:12px;flex-wrap:wrap}.sgc-row .sgc-seg{flex-wrap:nowrap}.sgc-row--t{margin:16px 0 10px}
.sgc-sub{margin:2px 0 0;font-size:13px;color:var(--muted)}
.sgc-seg button{padding:8px 13px;font-size:14px;border-radius:999px}
.sgc-ap button small{font-size:11.5px;text-transform:none;letter-spacing:0;font-weight:600;color:var(--muted);margin-left:4px}.sgc-ap button.on{background:#edf7f3;border-color:#1d6b55;color:var(--ink)}.sgc-ap button.on small{color:#1d6b55}
.sgc-seg.multi button.on{background:#edf7f3;border-color:#1d6b55;color:var(--ink)}
.sgc-pw{margin:16px 0 0}.sgc-pw i{position:relative;display:block;height:12px;border-radius:6px;background:#e8eeeb;overflow:visible}
.sgc-pw em{display:block;height:100%;width:0;border-radius:6px;background:linear-gradient(90deg,#1d6b55,#3fdc9a);transition:width .5s cubic-bezier(.3,.8,.2,1)}.sgc-pw.over em{background:linear-gradient(90deg,#1d6b55,#3fdc9a 70%,#e8a400)}
.sgc-pw u{position:absolute;top:-5px;width:2px;height:22px;margin-left:-1px;background:var(--ink);transition:left .5s}
.sgc-price{margin:2px 0 0;font-size:28px;font-weight:800;letter-spacing:-.02em;color:var(--ink)}
.sgc-btns{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}.sgc-btns .btn{flex:1 1 180px;justify-content:center}
.sgc-kies{background:#0b3d2c;color:#fff;border:0;border-radius:12px;font:inherit;font-weight:700;cursor:pointer}.sgc-kies:hover{background:#1d6b55}
.sgc-x label.off{opacity:.5;cursor:default}
.sgc-cmp{margin-top:36px}.sgc-cmp h3{font-size:22px;margin:0 0 14px}
.sgc-cmp-t{border:1px solid var(--line);border-radius:16px;overflow:hidden;background:#fff}
.sgc-cmp-t>div{display:grid;grid-template-columns:150px 1fr 1fr;border-top:1px solid var(--line)}.sgc-cmp-t>div:first-child{border-top:0}
.sgc-cmp-t span{padding:12px 16px;font-size:14.5px}.sgc-cmp-t [role=rowheader]{font-weight:800;color:var(--ink);background:#f6f9f8}
.sgc-cmp-t .h span{font-weight:800;background:#0b3d2c;color:#fff}.sgc-cmp-t .h small{font-size:10.5px;text-transform:uppercase;letter-spacing:.06em;color:#ffd98a;margin-left:4px}
.sgc.neo .sgc-cmp-t span:nth-child(3),.sgc:not(.neo) .sgc-cmp-t span:nth-child(2){background:#edf7f3}.sgc-cmp-t .h span{background:#0b3d2c!important}
@media(max-width:900px){.sgc-left{position:relative;top:0}.sgc-stage{height:480px}.sgc-floor{height:130px}.sgc-wall{inset:0 0 130px}.sgc-towers{bottom:132px!important}.sgc-cfg{font-size:12px}}
@media(max-width:700px){.sgc-cnt output{min-width:96px}.sgc-row>div:first-child{flex:1 1 100%}.sgc-row .sgc-cnt{margin-left:0}.sgc-cmp-t>div{grid-template-columns:1fr 1fr}.sgc-cmp-t [role=rowheader]{grid-column:1/-1;padding-bottom:4px}.sgc-cmp-t .h span:first-child{display:none}.sgc-tools{left:10px;top:10px}.sgc-drag{display:none}.sgc-res{padding:14px 16px}.sgc-use{font-size:15px}}
.sgc-wall{inset:0!important;background:radial-gradient(90% 70% at 50% 42%,#ffffff 0,#f3f5f4 55%,#e7ebe9 100%)!important}
.sgc-floor{height:150px!important;background:linear-gradient(180deg,rgba(20,40,32,.06) 0,rgba(20,40,32,0) 26px),linear-gradient(180deg,#eef1f0,#e6eae8)!important}
.sgc-tw{position:relative;filter:drop-shadow(0 10px 14px rgba(20,40,32,.10))!important;-webkit-box-reflect:below 2px linear-gradient(transparent 78%,rgba(255,255,255,.16))}
.sgc-tw::before{content:"";position:absolute;left:4%;right:4%;bottom:-10px;height:20px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.28),rgba(0,0,0,0));filter:blur(3px);z-index:-1}
.sgc-m b{opacity:0;transform:translateY(-50%) scale(.9);transition:opacity .3s,transform .3s;background:rgba(255,255,255,.85)!important;border:0!important;box-shadow:0 2px 8px rgba(0,0,0,.08);color:#0b3d2c}
.sgc-stage.exp .sgc-m b{opacity:1;transform:translateY(-50%)}.sgc-m.ev b{opacity:1}
.sgc.neo .sgc-tw::after{width:1%!important;box-shadow:0 0 6px 1px rgba(69,216,255,.55),0 0 16px 3px rgba(69,216,255,.18)!important;animation-duration:4.5s!important}
.sgc-gw,.sgc-inv{display:none!important}.sgc.gw .sgc-towers,.sgc.inv .sgc-towers{left:6%!important}
.sgc-chip{display:none;padding:7px 12px;border-radius:999px;background:#fff;box-shadow:0 4px 12px rgba(0,0,0,.06);font-size:12.5px;font-weight:700;color:#0b3d2c}.sgc.gw .sgc-chip--gw,.sgc.inv .sgc-chip--inv{display:inline-block;animation:tbjIn .4s ease}
.sgc-tools{flex-wrap:wrap;right:14px}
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
.sgc-p{position:relative;height:calc(var(--w,220px)*var(--r,.4));transition:height .45s cubic-bezier(.3,.8,.2,1),opacity .35s,margin .5s cubic-bezier(.3,.8,.2,1)}.sgc-p img{position:absolute;left:0;bottom:0;display:block;width:100%;height:auto}.sgc-p.top{z-index:3}.sgc-p.g{height:0;opacity:0}.sgc-tw.out{opacity:0;transform:translateX(30px);transition:opacity .35s,transform .35s}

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
if 'thuisbatterij/#samenstellen' not in h and 'thuisbatterij-keuzehulp' not in h:
    a='<li><a href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">Rekentool: terugverdientijd</a></li>'
    b='<a href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">Rekentool: terugverdientijd</a>'
    assert a in h and b in h
    h=h.replace(a,'<li><a href="{{U}}/thuisbatterij/#samenstellen">Batterij samenstellen</a></li>'+a,1)
    m2='tterij installeren</a>'+b;assert m2 in h;h=h.replace(m2,'tterij installeren</a><a href="{{U}}/thuisbatterij/#samenstellen">Batterij samenstellen</a>'+b,1)  # mobiel menu
    open(H,'w',encoding='utf-8').write(h);print('menu +samenstellen')
