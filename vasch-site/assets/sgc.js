(function(){var w=document.querySelector('[data-sgc]');if(!w)return;
var MD={classic:{n:'SigenStor',L:8.06,S:5.38,Ll:'8 kWh',Sl:'5 kWh',Lm:'SigenStor-module, 8,06 kWh per module, 1 tot 6',Sm:'SigenStor-module, 5,38 kWh per module, 1 tot 6',ev:1,gwt:'Sigen Gateway: stroom bij een storing'},
neo:{n:'SigenStor Neo',L:7.52,S:6.02,Ll:'7,5 kWh',Sl:'6 kWh',Lm:'Neo-module, 7,52 kWh per module, 1 tot 6',Sm:'Neo-module, 6,02 kWh per module, 1 tot 6',ev:0,gwt:'Back-upmodule zit in de Neo: geen los kastje nodig'}},
KW={'1':['3,6','5','6'],'3':['6','8','10','12']},
S={model:'classic',pers:'4',xtra:{},mod:'L',fase:'3',kw:'10',n:2,gw:0,dc:0,ap:{kook:1,oven:1,vaat:1}},
q=function(s){return w.querySelector(s)},o=function(k){return w.querySelector('[data-o='+k+']')},tw=q('.sgc-towers'),stage=q('.sgc-stage'),prevN=0,prevT=0,prevM='',
nl=function(x,d){return x.toFixed(d==null?1:d).replace('.',',')},lastKwh=0,raf=0,ok={classic:1,neo:0};
(function(){var i=new Image();i.onload=function(){ok.neo=1;render()};i.src=tw.dataset.neo+'top.webp'})();
function src(p){var m=S.model==='neo'&&ok.neo?'neo':'classic';return tw.dataset[m]+p+'.webp'}
function need(){var p=+S.pers,zb=[0,3,4.2,5.2,6,6.8][Math.min(5,p)],z=zb+(S.xtra.ev?2:0)+(S.xtra.wpx?.5:0),wi=zb*1.3+(S.xtra.ev?2.5:0)+(S.xtra.wpx?6:0);return [z,wi]}
function build(){var md=MD[S.model],n=S.n,c1=Math.min(4,n),c2=n-c1,T=c2?2:1,per=S.mod==='L'?md.Ll:md.Sl,idx=0,h='',fresh=prevM!==S.model+S.mod;
for(var t=0;t<T;t++){var c=t?c2:c1,ev=S.dc&&md.ev&&t===0;h+='<div class="sgc-tw'+(t?' t2':'')+((t>=prevT&&prevT)||fresh?' in':'')+'" style="--d:'+t*90+'ms">'+(t?'<img class="cap" src="'+src('cap')+'" alt="" width="400" height="44" draggable="false">':'<img src="'+src('top')+'" alt="" width="400" height="199" draggable="false">');
if(ev)h+='<div class="sgc-m ev"><img src="'+src('mod')+'" alt="" width="400" height="155" draggable="false"><i></i><b>DC-lader</b></div>';
for(var i=0;i<c;i++){var last=i===c-1;idx++;h+='<div class="sgc-m'+(last?' bot':'')+(idx>prevN&&prevN&&!fresh?' in':'')+'"><img src="'+src(last?'bot':'mod')+'" alt="" width="400" height="'+(last?222:155)+'" draggable="false"><b>'+per+'</b></div>'}
h+='</div>'}
tw.innerHTML=h;prevN=n;prevT=T;prevM=S.model+S.mod;fit()}
function fit(){var T=prevT,mx=Math.min(4,S.n),ex=stage.classList.contains('exp')?1:0,av=stage.clientHeight-118-46,units=199+222+155*(mx-1+(S.dc&&MD[S.model].ev?1:0))+ex*14*(mx+1)*400/220,aw=tw.clientWidth-18*(T-1),
wd=Math.floor(Math.min(innerWidth<900?180:240,av*400/units,aw/T));tw.style.setProperty('--w',wd+'px')}
function count(to){cancelAnimationFrame(raf);var from=lastKwh,t0=performance.now();lastKwh=to;
(function step(t){var k=Math.min(1,(t-t0)/500);o('kwh').textContent=nl(from+(to-from)*(1-Math.pow(1-k,3)));if(k<1)raf=requestAnimationFrame(step)})(t0)}
function kwChips(){var g=q('[data-k=kw]'),L=KW[S.fase];if(L.indexOf(S.kw)<0)S.kw=S.fase==='3'?'10':'5';g.innerHTML=L.map(function(v){return '<button type="button" data-v="'+v+'"'+(v===S.kw?' class="on"':'')+'>'+v+' kW</button>'}).join('')}
function render(){var md=MD[S.model],per=S.mod==='L'?md.L:md.S,tot=per*S.n,use=tot*.97,p=need(),z=Math.min(1,use/p[0]),wi=Math.min(1,use/p[1]),dcOn=S.dc&&md.ev,kw=parseFloat(S.kw.replace(',','.'));
w.classList.toggle('gw',!!S.gw&&S.model==='classic');w.classList.toggle('neo',S.model==='neo');kwChips();build();count(tot);
w.querySelectorAll('[data-k=mod] button').forEach(function(b){b.textContent=b.dataset.v==='L'?md.Ll:md.Sl});o('modsub').textContent=S.mod==='L'?md.Lm:md.Sm;
o('gwt').textContent=md.gwt;q('[data-evl]').classList.toggle('off',!md.ev);q('[data-x=dc]').disabled=!md.ev;o('evt').textContent=md.ev?'Laadt de auto direct met zonnestroom':'Bij de Neo laadt u via de Sigen-laadpaal';
o('n').textContent=S.n+(S.n>1?' modules':' module');q('[data-d="-1"]').disabled=S.n<=1;q('[data-d="1"]').disabled=S.n>=6;
o('use').textContent=nl(use)+' kWh bruikbaar';
var cfg=S.n+' × '+(S.mod==='L'?md.Ll:md.Sl)+' · '+md.n+' · '+S.kw+' kW · '+S.fase+'-fase'+(S.n>4?' · 2 torens':'');o('cfg').textContent=cfg;
o('bz').style.width=z*100+'%';o('bw').style.width=wi*100+'%';o('pz').textContent=Math.round(z*100)+'%';o('pw').textContent=Math.round(wi*100)+'%';
var who=S.pers==='1'?'1 persoon':S.pers==='5'?'5 of meer personen':S.pers+' personen',t=z>=1&&wi>=1?'Bij '+who+' draait uw huis ook in de winter \'s avonds en \'s nachts volledig op de batterij.':z>=1?'Bij '+who+' draait uw huis in de zomer \'s avonds en \'s nachts helemaal op de batterij. In de winter dekt hij een deel; met een dynamisch contract laadt hij slim bij op goedkope uren.':'Bij '+who+' dekt deze batterij een deel van uw avond en nacht. Een module extra geeft meer dekking.';
if(S.n>1&&z>=1&&wi>=1&&use-per*.97>=p[1]*1.15)t+=' Dit is ruim; een module minder kan ook.';
if(S.gw)t+=' Bij een storing houdt hij koelkast, verlichting en internet (500 W) ca. '+Math.round(use/.5)+' uur draaiende.';o('txt').textContent=t;
// tegelijk aan
var dem=0;w.querySelectorAll('[data-k=ap] button').forEach(function(b){var v=b.dataset.v,k=+b.dataset.kw;if(v==='lp'&&S.fase==='1')k=3.7;b.querySelector('small').textContent=nl(k)+' kW';if(S.ap[v])dem+=k});
var sc=Math.max(kw*1.25,dem,1);o('pwb').style.width=Math.min(100,dem/sc*100)+'%';o('pwm').style.left=(kw/sc*100)+'%';q('.sgc-pw').classList.toggle('over',dem>kw);
o('pwt').innerHTML=dem?'U vraagt <b>'+nl(dem)+' kW</b>. De batterij levert tot <b>'+S.kw+' kW</b>, '+(dem<=kw?'dus dit draait allemaal op de batterij.':'dus het deel boven '+S.kw+' kW komt van het net. Kies een hoger vermogen of zet minder tegelijk aan.'):'Klik aan wat er tegelijk aanstaat.';
o('sum').textContent=nl(tot)+' kWh '+md.n+(S.gw?' met noodstroom':'')+(dcOn?' en DC-lader':'')+'.';
var u=md.n+', '+S.n+'x'+(S.mod==='L'?md.Ll:md.Sl)+' ('+nl(tot)+' kWh), '+S.kw+' kW '+S.fase+'-fase, '+(S.gw?'met':'zonder')+' noodstroom, '+(dcOn?'met':'zonder')+' DC-lader, '+who+(S.xtra.ev?', elektrische auto':'')+(S.xtra.wpx?', warmtepomp':'');
o('cta').href=o('cta').href.split('&uitslag=')[0]+'&uitslag='+encodeURIComponent('Sigenergy samensteller: '+u)}
function syncUI(){w.querySelectorAll('.sgc-seg[data-k]').forEach(function(g){var k=g.dataset.k,v=S[k];g.querySelectorAll('button').forEach(function(b){b.classList.toggle('on',typeof v==='object'?!!v[b.dataset.v]:b.dataset.v===String(v))})});
w.querySelectorAll('[data-x]').forEach(function(c){c.checked=!!S[c.dataset.x]})}
w.addEventListener('click',function(e){var b=e.target.closest('.sgc-seg[data-k] button');if(!b)return;var k=b.parentNode.dataset.k;
if(typeof S[k]==='object')S[k][b.dataset.v]=S[k][b.dataset.v]?0:1;else S[k]=b.dataset.v;
if(k==='xtra'&&b.dataset.v==='wpx')S.ap.wp=S.xtra.wpx;if(k==='xtra'&&b.dataset.v==='ev')S.ap.lp=S.xtra.ev;syncUI();render();syncUI()});
w.querySelectorAll('[data-d]').forEach(function(b){b.addEventListener('click',function(){S.n=Math.max(1,Math.min(6,S.n+ +b.dataset.d));render()})});
w.querySelectorAll('[data-x]').forEach(function(c){c.addEventListener('change',function(){S[c.dataset.x]=c.checked?1:0;render()})});
// kies voor mij
q('.sgc-kies').addEventListener('click',function(){var md=MD[S.model],p=need(),tgt=Math.max(p[0],p[1]*.8);
if(tgt<=md.S*.97){S.mod='S';S.n=1}else{S.mod='L';S.n=Math.max(1,Math.min(6,Math.ceil(tgt/(md.L*.97))))}
var dem=0;w.querySelectorAll('[data-k=ap] button').forEach(function(b){if(S.ap[b.dataset.v])dem+=(b.dataset.v==='lp'&&S.fase==='1')?3.7:+b.dataset.kw});
if(S.xtra.ev||S.xtra.wpx||dem>6)S.fase='3';var L=KW[S.fase].map(function(x){return parseFloat(x.replace(',','.'))}),pick=L.filter(function(x){return x>=Math.min(dem,L[L.length-1])})[0]||L[L.length-1];S.kw=String(pick).replace('.',',');
syncUI();render();syncUI();var c=q('.sgc-out');c.classList.add('pop');setTimeout(function(){c.classList.remove('pop')},900);if(innerWidth<900)stage.scrollIntoView({behavior:'smooth',block:'start'})});
// uit elkaar
var eb=q('.sgc-exp');eb.addEventListener('click',function(){var on=!stage.classList.contains('exp');stage.classList.toggle('exp',on);eb.setAttribute('aria-pressed',on);eb.textContent=on?'In elkaar':'Uit elkaar';fit()});
// draaien
var rot=q('.sgc-3d'),ry=-14,rx=3,drag=0,sx=0,base=0,idle=1,vis=1,t0=performance.now(),red=matchMedia('(prefers-reduced-motion:reduce)').matches;
function apply(){rot.style.transform='rotateX('+rx+'deg) rotateY('+ry+'deg)'}
stage.addEventListener('pointerdown',function(e){if(e.target.closest('button'))return;drag=1;idle=0;sx=e.clientX;base=ry;stage.classList.add('grab');try{stage.setPointerCapture(e.pointerId)}catch(_){}});
stage.addEventListener('pointermove',function(e){if(!drag)return;ry=Math.max(-38,Math.min(38,base+(e.clientX-sx)*.35));apply()});
['pointerup','pointercancel','lostpointercapture'].forEach(function(ev){stage.addEventListener(ev,function(){if(drag){drag=0;stage.classList.remove('grab');setTimeout(function(){idle=1;t0=performance.now()-((Math.asin(Math.max(-1,Math.min(1,ry/16)))/(2*Math.PI))*9000)},2500)}})});
if('IntersectionObserver'in window)new IntersectionObserver(function(es){vis=es[0].isIntersecting},{threshold:.1}).observe(stage);
(function loop(t){if(idle&&!red&&vis){ry=16*Math.sin((t-t0)/9000*2*Math.PI);apply()}requestAnimationFrame(loop)})(t0);apply();
addEventListener('resize',function(){fit()});
syncUI();render();syncUI();
})();