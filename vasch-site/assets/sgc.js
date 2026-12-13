(function(){var w=document.querySelector('[data-sgc]');if(!w)return;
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
})();