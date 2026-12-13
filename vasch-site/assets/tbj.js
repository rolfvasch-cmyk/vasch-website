(function(){
// stap 1: merk kiezen
var s1=document.querySelector('[data-tbj1]');
function pick(k,scroll){var b=document.querySelector('[data-k=model] [data-v="'+k+'"]');if(b&&!b.classList.contains('on'))b.click();
if(s1){s1.querySelectorAll('.tbj-b').forEach(function(x){x.setAttribute('aria-pressed',x.dataset.merk===k)});s1.querySelectorAll('.tbj-p').forEach(function(p){p.hidden=p.dataset.p!==k})}}
var merkUrl=(new URLSearchParams(location.search)).get('merk');if(s1){s1.querySelectorAll('.tbj-b').forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.merk)})});pick(/^(classic|neo|kstar|dyness)$/.test(merkUrl||'')?merkUrl:'classic')}
document.addEventListener('vasgc',function(){var c=window.vaSgc;if(c&&s1){s1.querySelectorAll('.tbj-b').forEach(function(x){x.setAttribute('aria-pressed',x.dataset.merk===c.key)});s1.querySelectorAll('.tbj-p').forEach(function(p){p.hidden=p.dataset.p!==c.key})}});
// stap 3: dag-simulatie
var w=document.querySelector('[data-tbj3]');if(!w)return;
var q=function(k){return w.querySelector('[data-s='+k+']')},rng=w.querySelector('input[type=range]'),play=w.querySelector('.tbs-play'),day='zomer',sim=null,t=0,timer=0,
nl=function(x,d){return (Math.abs(x)<.05?0:x).toFixed(d==null?1:d).replace('.',',')},hh=function(i){var h=Math.floor(i/4),m=i%4*15;return (h<10?'0':'')+h+':'+(m?m:'00')};
function sunAt(h,d){if(d==='zomer'){return h<5.5||h>21.5?0:3.4*Math.pow(Math.sin(Math.PI*(h-5.5)/16),1.6)}return h<8.75||h>16.5?0:.95*Math.pow(Math.sin(Math.PI*(h-8.75)/7.75),1.4)}
function useAt(h,d,c){var p=c.pers||3,b=.18+.05*p,v=b;if(h>=6.5&&h<8.5)v+=.35+.12*p;if(h>=12&&h<13)v+=.25;if(h>=17&&h<21.5)v+=.55+.25*p;if(h>=18&&h<19)v+=1.4;if(h>=21.5&&h<23.5)v+=.25+.05*p;
if(c.wp&&d==='winter')v+=h>=6&&h<22?1.1:.6;if(c.wp&&d==='zomer'&&h>=6&&h<8)v+=.4;if(c.ev&&(h>=22.5||h<1.5))v+=3.2;return v}
function priceAt(h,d){if(d==='zomer'){if(h>=10&&h<16)return .06;if(h>=17&&h<22)return .38;if(h>=6&&h<10)return .22;return .2}if(h>=1&&h<5)return .17;if(h>=7&&h<10)return .36;if(h>=17&&h<21)return .42;return .27}
function run(){var c=window.vaSgc||{use:15.6,kw:10,pers:4,name:'Sigenergy SigenStor',img:'',tot:16.1};var cap=c.use,pmax=c.kw,soc=day==='zomer'?.3*cap:.25*cap,R=[],imp=0,imp0=0,sunT=0,selfU=0,selfU0=0,dt=.25;
for(var i=0;i<96;i++){var h=i/4+.125,su=sunAt(h,day),us=useAt(h,day,c),pr=priceAt(h,day),bat=0,net=0,mode='';
var surplus=su-us;
if(surplus>0){var ch=Math.min(surplus,pmax,(cap-soc)/dt/.95);bat=ch;soc+=ch*dt*.95;net=-(surplus-ch);mode=ch>.05?'laad':'vol'}
else{var need=-surplus,dis=Math.min(need,pmax,soc/dt);
 if(day==='winter'&&pr<.2&&soc<cap*.9){var gc=Math.min(pmax*.5,(cap*.9-soc)/dt/.95);bat=gc;soc+=gc*dt*.95;net=need+gc;mode='goedkoop'}
 else{bat=-dis;soc-=dis*dt;net=need-dis;mode=dis>.05?'lever':'leeg'}}
if(net>0)imp+=net*dt;imp0+=Math.max(0,us-su)*dt;sunT+=su*dt;selfU+=Math.min(su,us+Math.max(0,bat))*dt;selfU0+=Math.min(su,us)*dt;
R.push({h:h,i:i,su:su,us:us,pr:pr,bat:bat,net:net,soc:soc/cap,mode:mode})}
return {R:R,imp:imp,imp0:imp0,self:sunT?selfU/sunT:0,self0:sunT?selfU0/sunT:0,c:c}}
function curves(){var R=sim.R,mx=Math.max(4,Math.max.apply(null,R.map(function(r){return Math.max(r.su,r.us)})));
function path(k){return R.map(function(r,i){return (i?'L':'M')+(i*960/95).toFixed(1)+' '+(78-r[k]/mx*70).toFixed(1)}).join(' ')}
q('sunc').setAttribute('d',path('su')+' L960 80 L0 80Z');q('usec').setAttribute('d',path('us'))}
function txt(r){var h=r.h;if(r.mode==='laad')return 'De zon levert meer dan uw huis gebruikt. Het overschot gaat de batterij in.';if(r.mode==='vol'&&r.su>.1)return 'De batterij is vol. Wat over is, gaat naar het net.';
if(r.mode==='goedkoop')return 'Stroom is nu goedkoop. Met een dynamisch contract laadt de batterij slim bij voor de dure uren.';if(r.mode==='lever')return h>=17||h<6?(day==='winter'?'Uw huis draait op de batterij, die eerder met zon of goedkope stroom is geladen. U koopt nu niets duur in.':'Uw huis draait op opgeslagen zonnestroom. U koopt nu niets duur in.'):'De batterij vult aan wat de zon nog niet levert.';
if(r.mode==='leeg')return 'De batterij is leeg. Uw huis gebruikt nu stroom van het net.';return 'Uw huis gebruikt weinig. De batterij wacht.'}
function show(i){t=i;rng.value=i;var r=sim.R[i],c=sim.c;q('time').textContent=hh(i);q('sun').textContent=nl(r.su)+' kW';q('home').textContent=nl(r.us)+' kW';
q('grid').textContent=(r.net<-.05?'↑ ':r.net>.05?'↓ ':'')+nl(Math.abs(r.net))+' kW';q('price').textContent='€ '+r.pr.toFixed(2).replace('.',',')+'/kWh';
q('soc').textContent=Math.round(r.soc*100)+'%';q('socbar').style.height=Math.max(3,r.soc*100)+'%';q('bat').textContent=r.bat>.05?'Laadt '+nl(r.bat)+' kW':r.bat<-.05?'Levert '+nl(-r.bat)+' kW':'Rust';
q('txt').textContent=txt(r);var sw=w.querySelector('.tbs-dia');sw.style.setProperty('--sun',Math.min(1,r.su/3));sw.classList.toggle('night',r.su<.05);
sw.classList.toggle('f1',r.su>.05);sw.classList.toggle('f2',r.us>.05);sw.classList.toggle('chg',r.bat>.05);sw.classList.toggle('dis',r.bat<-.05);sw.classList.toggle('imp',r.net>.05);sw.classList.toggle('exp',r.net<-.05);
w.querySelector('.tbs-track').style.setProperty('--p',(i/95*100)+'%')}
function refresh(){sim=run();var c=sim.c;q('cfg').textContent=c.name+' · '+nl(c.tot)+' kWh ('+nl(c.use)+' bruikbaar) · '+(c.kwt||c.kw)+' kW';if(c.img){q('img').src=c.img+'top.webp';q('img2').src=c.img+'mod.webp';q('img3').src=c.img+'bot.webp'}
q('imp').textContent=nl(sim.imp)+' kWh';q('imp0').textContent='zonder batterij '+nl(sim.imp0)+' kWh';q('self').textContent=Math.round(sim.self*100)+'%';q('self0').textContent='zonder batterij '+Math.round(sim.self0*100)+'%';curves();show(t)}
function stop(){clearInterval(timer);timer=0;play.classList.remove('on');play.setAttribute('aria-label','Afspelen')}
function start(){if(timer)return stop();if(t>=95)t=0;play.classList.add('on');play.setAttribute('aria-label','Pauzeren');timer=setInterval(function(){if(t>=95)return stop();show(t+1)},140)}
play.addEventListener('click',start);rng.addEventListener('input',function(){stop();show(+rng.value)});
w.querySelectorAll('[data-day]').forEach(function(b){b.addEventListener('click',function(){day=b.dataset.day;w.querySelectorAll('[data-day]').forEach(function(x){x.classList.toggle('on',x===b)});refresh()})});
document.addEventListener('vasgc',refresh);refresh();show(32);
if('IntersectionObserver'in window&&!matchMedia('(prefers-reduced-motion:reduce)').matches){var done=0;new IntersectionObserver(function(es){if(es[0].isIntersecting&&!done){done=1;t=0;start()}},{threshold:.45}).observe(w)}
// stap 4: offerte
var o4=document.querySelector('[data-tbj4]');function fill(){var c=window.vaSgc;if(!o4||!c)return;var f=function(k,v){o4.querySelector('[data-q='+k+']').textContent=v};
f('name',c.name);f('cap',nl(c.tot)+' kWh ('+nl(c.use)+' bruikbaar)');f('kw',(c.kwt||c.kw)+' kW');f('fase',c.fase+'-fase');f('mods',c.n+' × '+c.per);f('who',c.who+(c.ev?', elektrische auto':'')+(c.wp?', warmtepomp':''));
f('extra',[c.gw?'noodstroom':'',c.dc?'DC-lader':''].filter(Boolean).join(', ')||'geen');var a=o4.querySelector('[data-q=cta]');a.href=a.href.split('&uitslag=')[0].replace(/&fase=\w/,'')+'&fase='+c.fase+'&uitslag='+encodeURIComponent('Keuzehulp thuisbatterij: '+c.u)}
document.addEventListener('vasgc',fill);fill();
})();
/* tbki */
(function(){var B=document.body,H=document.documentElement;if(!B.classList.contains('tbk-pre'))return;
if(location.hash||/[?&]merk=/.test(location.search)||matchMedia('(prefers-reduced-motion:reduce)').matches){B.classList.remove('tbk-pre');return}
var on=true;if('scrollRestoration' in history)history.scrollRestoration='manual';scrollTo(0,0);H.classList.add('kh-lock');
function block(e){if(on)e.preventDefault()}
addEventListener('wheel',block,{passive:false});addEventListener('touchmove',block,{passive:false});
addEventListener('keydown',function(e){if(on&&[32,33,34,35,36,38,40].indexOf(e.keyCode)>-1)e.preventDefault()});
function done(){if(!on)return;on=false;B.classList.remove('tbk-pre');H.classList.remove('kh-lock')}
setTimeout(done,2500);
[].forEach.call(document.querySelectorAll('.tbki a[href^="#"]'),function(a){a.addEventListener('click',done)});
})();
