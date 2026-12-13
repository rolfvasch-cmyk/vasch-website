(function(){var w=document.querySelector('[data-sgc]');if(!w)return;
var P={klein:[3.5,4.5],gezin:[6,8],ev:[8,11],all:[9,16]},S={hh:'gezin',mod:'8',fase:'3',n:2,gw:0,ev:0},
q=function(s){return w.querySelector(s)},o=function(k){return w.querySelector('[data-o='+k+']')},mods=q('.sgc-mods'),
nl=function(x,d){return x.toFixed(d==null?1:d).replace('.',',')},lastKwh=0,raf=0;
function build(){var have=[].slice.call(mods.querySelectorAll('.sgc-mod:not(.out)')),h=S.mod==='8'?64:46;
while(have.length<S.n){var m=document.createElement('div');m.className='sgc-mod in';m.innerHTML='<i></i>';m.style.setProperty('--h',h+'px');m.querySelector('i').style.animationDelay=(-have.length*1.3)+'s';mods.insertBefore(m,mods.firstChild);have.unshift(m)}
while(have.length>S.n){var r=have.shift();r.classList.add('out');(function(r){setTimeout(function(){r.remove()},360)})(r)}
var st=q('.sgc-stage'),sc=innerWidth<900?.82:1,av=(st.clientHeight-52-36)/sc-117-(S.ev?63:0)-14;h=Math.max(30,Math.min(h,Math.floor(av/S.n)-5));have.forEach(function(m){m.style.setProperty('--h',h+'px')})}
function count(to){cancelAnimationFrame(raf);var from=lastKwh,t0=performance.now();lastKwh=to;
(function step(t){var k=Math.min(1,(t-t0)/500);o('kwh').textContent=nl(from+(to-from)*(1-Math.pow(1-k,3)));if(k<1)raf=requestAnimationFrame(step)})(t0)}
function render(){var per=S.mod==='8'?8.06:5,tot=per*S.n,use=tot*.968,p=P[S.hh],z=Math.min(1,use/p[0]),wi=Math.min(1,use/p[1]);
w.classList.toggle('gw',!!S.gw);w.classList.toggle('ev',!!S.ev);build();count(tot);
o('n').textContent=S.n+(S.n>1?' modules':' module');w.querySelector('[data-d="-1"]').disabled=S.n<=1;w.querySelector('[data-d="1"]').disabled=S.n>=6;
o('tot').textContent=nl(tot)+' kWh';o('use').textContent='ca. '+nl(use)+' kWh bruikbaar';
o('cfg').textContent=S.n+' × '+S.mod+' kWh · '+S.fase+'-fase'+(S.gw?' · noodstroom':'')+(S.ev?' · DC-lader':'');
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
w.querySelectorAll('[data-d]').forEach(function(b){b.addEventListener('click',function(){S.n=Math.max(1,Math.min(6,S.n+ +b.dataset.d));render()})});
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
if(need<=4.9){S.mod='5';S.n=1}else{S.mod='8';S.n=Math.max(1,Math.min(6,Math.ceil(need/7.8)))}
setTimeout(function(){mode('zelf');syncUI();render();w.querySelector('.sgc-out').classList.add('pop');setTimeout(function(){w.querySelector('.sgc-out').classList.remove('pop')},900);
if(innerWidth<900)w.querySelector('.sgc-stage').scrollIntoView({behavior:'smooth',block:'start'})},250)}
syncUI();render();
})();