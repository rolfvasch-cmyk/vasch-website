/* Keuzehulp thuisbatterij: vraag voor vraag (tbw) */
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
var zv=U.get('zon');if(/^(ja|komt|nee)$/.test(zv||'')){B.classList.remove('tbk-pre');start();A.zon=zv;sgcSet();draw();show(0);return}
if(merk||location.hash||RM){B.classList.remove('tbk-pre');return}
if(U.has('start')){B.classList.remove('tbk-pre');start();return}
B.classList.remove('tbk-pre');return;var on=true;if('scrollRestoration' in history)history.scrollRestoration='manual';scrollTo(0,0);H.classList.add('kh-lock');
function block(e){if(on)e.preventDefault()}
addEventListener('wheel',block,{passive:false});addEventListener('touchmove',block,{passive:false});
addEventListener('keydown',function(e){if(on&&[32,33,34,35,36,38,40].indexOf(e.keyCode)>-1)e.preventDefault()});
function done(){if(!on)return;on=false;B.classList.remove('tbk-pre');if(!root.classList.contains('full'))H.classList.remove('kh-lock')}
setTimeout(done,2700);root.querySelector('.tbw-start').addEventListener('click',function(){on=false;B.classList.remove('tbk-pre')});
})();
