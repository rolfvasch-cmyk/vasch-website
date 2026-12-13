(function(){var w=document.querySelector('[data-sgc]');if(!w)return;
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
window.vaSgcSet=function(c,auto){for(var k in c)S[k]=c[k];if(S.xtra.wpx)S.ap.wp=1;if(S.xtra.ev)S.ap.lp=1;var m=md();if(auto){var p=need(),tgt=Math.max(p[0],p[1]*.8),best=null;m.mods.forEach(function(x){var n=Math.max(m.min,Math.min(m.max,Math.ceil(tgt/(x[1]*m.u))));var over=n*x[1]*m.u-tgt;if(!best||over<best.o)best={k:x[0],n:n,o:over}});S.mod=best.k;S.n=best.n;var dem=0;w.querySelectorAll('[data-k=ap] button').forEach(function(b){if(S.ap[b.dataset.v])dem+=(b.dataset.v==='lp'&&S.fase==='1')?3.7:+b.dataset.kw});var L=m.kw[S.fase].map(function(x){return parseFloat(x.replace(',','.'))}),pick=L.filter(function(x){return x>=Math.min(dem,L[L.length-1])})[0]||L[L.length-1];S.kw=m.kw[S.fase][L.indexOf(pick)]}else mo();syncUI();render();syncUI();return window.vaSgc};window.vaSgcMd=MD;syncUI();render();syncUI();
})();

/* tb2 */(function(){var d=document.querySelector('[data-tb2-days]');if(d){var n=Math.ceil((new Date(2027,0,1)-new Date())/864e5);if(n>0)d.textContent=n;else{d.parentNode.querySelector('small').textContent='Salderen is';d.textContent='gestopt';d.parentNode.querySelector('span').textContent=''}}
document.addEventListener('click',function(e){var a=e.target.closest('[data-merk]');if(!a)return;var b=document.querySelector('[data-k=model] [data-v="'+a.dataset.merk+'"]');if(b)b.click()})})();
