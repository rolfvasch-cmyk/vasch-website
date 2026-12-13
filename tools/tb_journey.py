# Keuzehulp in 4 stappen op /thuisbatterij/ (wens Rolf 13 dec: "net zoals Bohm die keuzehulp, alles van die batterij beweegt").
# Stap 1 merk kiezen, stap 2 = samensteller (sigen_config.py), stap 3 dag-simulatie kwartier voor kwartier, stap 4 uw offerte.
# Draai NA sigen_config.py en tb_bohmstyle.py. Idempotent. Eigen teksten en eigen vormgeving.
import json,os,re
C=os.path.join(os.path.dirname(__file__),'..','vasch-site','content');A=os.path.join(C,'..','assets')
F=os.path.join(C,'thuisbatterij.html');M=os.path.join(C,'manifest.json')

BR=[('classic','Sigenergy SigenStor','Groot en compleet','Omvormer, energiebeheer en batterij in één toren. Modules van 5 of 8 kWh, en als enige met een DC-laadmodule voor de auto in de toren.',['5 of 8 kWh per module','Tot 6 modules','DC-lader voor de auto','Noodstroom met Gateway'],'u een groot systeem wilt of uw auto met zonnestroom wilt laden.'),
    ('neo','Sigenergy SigenStor Neo','Compact en compleet','De nieuwste Sigenergy. Kleiner, met de back-upmodule al ingebouwd en een slimme poort voor bijvoorbeeld een warmtepomp.',['6 of 7,5 kWh per module','Noodstroom ingebouwd','1-fase en 3-fase','Nieuw in 2026'],'u noodstroom wilt zonder extra kastje aan de muur.'),
    ('kstar','KSTAR BlueSpark','Veel opslag, stapelbaar','Omvormer en accu\'s stapelen zonder losse bekabeling. Tot 8 accu\'s van 5,1 kWh op één omvormer.',['5,1 kWh per accu','Tot 8 accu\'s','1-fase en 3-fase','Stapelen zonder kabels'],'u veel opslag wilt en later makkelijk wilt uitbreiden.'),
    ('dyness','Solis + Dyness','Losse omvormer en toren','Een Solis-omvormer aan de muur met een Dyness-batterijtoren ernaast. Bewezen combinatie, onderdelen los te vervangen.',['Solis hybride omvormer','Dyness-toren 2 tot 6 modules','Onderdelen los vervangbaar','3-fase 5 tot 10 kW'],'u al Solis kent of liever losse onderdelen heeft.')]
cards=''.join(f'<button type="button" class="tbj-b" data-merk="{k}" aria-pressed="false"><span class="tbj-bn">{n}</span><span class="tbj-bt">{t}</span></button>' for k,n,t,*_ in BR)
panels=''.join(f'<div class="tbj-p" data-p="{k}" hidden><p class="tbj-k">{t}</p><h3>{n}</h3><p>{d}</p><ul>'+''.join(f'<li>{x}</li>' for x in fs)+f'</ul><p class="tbj-fit"><b>Past bij u als</b> {fit}</p><a class="btn btn-cta tbj-go" href="#samenstellen" data-merk="{k}">Stel uw {n.split(" ")[-1] if k!="dyness" else "Solis + Dyness"} samen</a></div>' for k,n,t,d,fs,fit in BR)
STAP1=('<section class="x-sec tbj tbj1" data-tbj1><div class="c"><div class="tbj-head"><p class="eyebrow">Stap 1 van 4 · Kies uw merk</p><h2>Vier batterijen. <span>Elk sterk in iets anders.</span></h2>'
 '<p class="x-lead">Allemaal met LFP-cellen en door ons geplaatst. Kies een merk; de samensteller en de dag-simulatie rekenen er direct mee verder.</p></div>'
 f'<div class="tbj-g"><div class="tbj-bs">{cards}</div><div class="tbj-ps">{panels}</div></div></div></section>')

STAP3=('<section class="x-sec tbj tbj3" data-tbj3><div class="c"><div class="tbj-head"><p class="eyebrow">Stap 3 van 4 · Zie hoe hij werkt</p><h2>Zo werkt uw batterij. <span>Kwartier voor kwartier.</span></h2>'
 '<p class="x-lead">Druk op afspelen of sleep door de dag. U ziet wat de zon levert, wat uw huis gebruikt en wat de batterij doet, met de batterij die u hierboven heeft samengesteld.</p></div>'
 '<div class="tbs"><div class="tbs-top"><p class="tbs-cfg" data-s="cfg"></p><div class="tbs-seg"><button type="button" class="on" data-day="zomer">Zomerdag</button><button type="button" data-day="winter">Winterdag</button></div></div>'
 '<div class="tbs-g"><div class="tbs-dia" aria-hidden="true">'
 '<svg class="tbs-lines" viewBox="0 0 600 420" preserveAspectRatio="none"><path id="tbsL1" d="M120 95 C 230 95 250 210 300 210"/><path id="tbsL2" d="M300 210 C 360 210 380 120 480 120"/><path id="tbsL3" d="M300 210 C 300 250 300 260 300 272"/><path id="tbsL4" d="M120 330 C 230 330 250 210 300 210"/></svg>'
 '<div class="tbs-n tbs-sun"><i class="tbs-sunic"></i><small>Zon</small><b data-s="sun">0,0 kW</b></div>'
 '<div class="tbs-n tbs-inv"><small>Omvormer</small></div>'
 '<div class="tbs-n tbs-home"><i class="tbs-homeic"></i><small>Huis</small><b data-s="home">0,0 kW</b></div>'
 '<div class="tbs-n tbs-grid"><i class="tbs-gridic"></i><small>Net</small><b data-s="grid">0,0 kW</b><em data-s="price"></em></div>'
 '<div class="tbs-n tbs-bat"><div class="tbs-cell"><img alt="" data-s="img" width="400" height="199"><img alt="" data-s="img2" width="400" height="155"><img alt="" data-s="img3" width="400" height="222"><span class="tbs-soc"><i data-s="socbar"></i></span></div><small>Batterij</small><b data-s="soc">50%</b><em data-s="bat"></em></div>'
 '</div><div class="tbs-side"><p class="tbs-time" data-s="time">00:00</p><p class="tbs-txt" data-s="txt"></p>'
 '<div class="tbs-sum"><div><small>Uit het net vandaag</small><b data-s="imp">0 kWh</b><span data-s="imp0"></span></div><div><small>Eigen zonnestroom gebruikt</small><b data-s="self">0%</b><span data-s="self0"></span></div></div></div></div>'
 '<div class="tbs-tl"><button type="button" class="tbs-play" aria-label="Afspelen"><i></i></button><div class="tbs-track"><svg class="tbs-curve" viewBox="0 0 960 80" preserveAspectRatio="none"><path data-s="sunc"/><path data-s="usec"/></svg><input type="range" min="0" max="95" value="0" aria-label="Tijdstip van de dag"><div class="tbs-hrs"><span>00</span><span>06</span><span>12</span><span>18</span><span>24</span></div></div></div>'
 '<p class="sgc-note">Voorbeelddag op basis van gemiddeld verbruik en zonnepanelen van ca. 4 kWp. Geen garantie op opbrengst; bij u thuis rekenen wij het precies uit.</p></div></div></section>')

STAP4=('<section class="x-sec tbj tbj4" data-tbj4><div class="c"><div class="tbj-head"><p class="eyebrow">Stap 4 van 4 · Uw offerte</p><h2>Dit is uw batterij. <span>Nu de offerte.</span></h2>'
 '<p class="x-lead">Uw keuzes staan klaar. Nog niets gekozen? Geen probleem, dan bepalen wij de opstelling samen bij u thuis.</p></div>'
 '<div class="tbo"><div class="tbo-l"><p class="sgc-l">Uw opstelling</p><dl>'
 '<div><dt>Merk</dt><dd data-q="name"></dd></div><div><dt>Capaciteit</dt><dd data-q="cap"></dd></div><div><dt>Vermogen</dt><dd data-q="kw"></dd></div><div><dt>Aansluiting</dt><dd data-q="fase"></dd></div><div><dt>Modules</dt><dd data-q="mods"></dd></div><div><dt>Huishouden</dt><dd data-q="who"></dd></div><div><dt>Extra</dt><dd data-q="extra"></dd></div></dl>'
 '<ul class="tbo-inc"><li>Installatie door ons eigen team</li><li>Eigen groep en aansluiting volgens NEN 1010</li><li>Aanmelden bij uw netbeheerder</li><li>App ingesteld en uitleg bij oplevering</li><li>U betaalt pas na de installatie</li></ul>'
 '<a class="tbo-edit" href="#samenstellen">Opstelling aanpassen</a></div>'
 '<div class="tbo-r"><p class="tbo-price">Vaste prijs vooraf</p><p>Wij bekijken uw meterkast, de plek en uw zonnepanelen en sturen een offerte met een vaste prijs inclusief installatie. Meestal binnen 1 werkdag.</p>'
 '<a class="btn btn-cta tbo-cta" data-q="cta" href="{{U}}/offerte/?dienst=duurzaam&amp;bron=keuzehulp">Vraag offerte aan voor deze batterij</a>'
 '<a class="tbo-tel" href="tel:+31853039293">Of bel 085 303 92 93</a></div></div></div></section>')

s=open(F,encoding='utf-8').read()
for k in ['data-tbj1','data-tbj3','data-tbj4']:
    s=re.sub(r'<section class="x-sec tbj [^"]*" '+k+r'>.*?</section>','',s,flags=re.S)
s=s.replace('<section class="x-sec sgc" id="samenstellen" data-sgc>',STAP1+'<section class="x-sec sgc" id="samenstellen" data-sgc>',1)
i=s.find('<section class="x-sec sgc" id="samenstellen" data-sgc>');j=s.find('</div></section>',s.find('class="sgc-cmp"',i))+16
s=s[:j]+STAP3+STAP4+s[j:]
open(F,'w',encoding='utf-8').write(s)
m=json.load(open(M,encoding='utf-8'));sc=m['thuisbatterij'].get('scripts') or []
if 'tbj.js' not in sc:m['thuisbatterij']['scripts']=sc+['tbj.js']
json.dump(m,open(M,'w',encoding='utf-8'),ensure_ascii=False,indent=1)

JS=r'''(function(){
// stap 1: merk kiezen
var s1=document.querySelector('[data-tbj1]');
function pick(k,scroll){var b=document.querySelector('[data-k=model] [data-v="'+k+'"]');if(b&&!b.classList.contains('on'))b.click();
if(s1){s1.querySelectorAll('.tbj-b').forEach(function(x){x.setAttribute('aria-pressed',x.dataset.merk===k)});s1.querySelectorAll('.tbj-p').forEach(function(p){p.hidden=p.dataset.p!==k})}}
if(s1){s1.querySelectorAll('.tbj-b').forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.merk)})});pick('classic')}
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
})();'''
open(os.path.join(A,'tbj.js'),'w',encoding='utf-8').write(JS)

CSS=r'''
/* tbj */.tbj-head{max-width:760px;margin-bottom:28px}.tbj-head h2 span{color:#8a9a94}
.tbj1{background:#06140f;color:#e9f1ee}.tbj1 .tbj-head h2{color:#fff}.tbj1 .tbj-head h2 span{color:rgba(233,241,238,.45)}.tbj1 .x-lead{color:rgba(233,241,238,.75)}.tbj1 .eyebrow{color:#7fd3b0}
.tbj-g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.4fr);gap:24px;align-items:start}
.tbj-bs{display:grid;gap:10px}
.tbj-b{display:flex;flex-direction:column;align-items:flex-start;gap:2px;text-align:left;padding:18px 20px;border-radius:18px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);color:#fff;font:inherit;cursor:pointer;transition:background .2s,border-color .2s,transform .2s}
.tbj-b:hover{transform:translateX(4px)}.tbj-b[aria-pressed=true]{background:rgba(63,220,154,.12);border-color:#3fdc9a}
.tbj-bn{font-weight:800;font-size:17px}.tbj-bt{font-size:14px;color:rgba(233,241,238,.6)}
.tbj-p{padding:28px;border-radius:22px;background:#fff;color:var(--ink);animation:tbjIn .45s ease}@keyframes tbjIn{from{opacity:0;transform:translateY(10px)}}
.tbj-k{margin:0;font-size:12.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--leaf)}.tbj-p h3{font-size:28px;margin:4px 0 10px;letter-spacing:-.02em}
.tbj-p ul{list-style:none;padding:0;margin:16px 0;display:flex;flex-wrap:wrap;gap:8px}.tbj-p li{padding:7px 12px;border-radius:999px;background:#edf7f3;font-size:14px;font-weight:700;color:#0b3d2c}
.tbj-fit{margin:0 0 18px;color:var(--muted)}.tbj-fit b{color:var(--ink)}
.tbj3{background:#fff}
.tbs{background:#f5f5f7;border-radius:26px;padding:clamp(16px,3vw,28px)}
.tbs-top{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:12px}.tbs-cfg{margin:0;font-weight:700;color:var(--muted)}
.tbs-seg{display:inline-flex;padding:4px;border-radius:999px;background:#e6ebe9}.tbs-seg button{border:0;background:transparent;border-radius:999px;padding:8px 16px;font:inherit;font-weight:700;color:var(--muted);cursor:pointer}.tbs-seg button.on{background:#fff;color:var(--ink);box-shadow:0 2px 6px rgba(0,0,0,.08)}
.tbs-g{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:20px;align-items:center}
.tbs-dia{position:relative;aspect-ratio:600/420;border-radius:20px;background:linear-gradient(180deg,rgba(255,214,120,calc(var(--sun,0)*.45)),rgba(255,255,255,0) 60%),#fff;overflow:hidden;transition:background .4s}
.tbs-dia.night{background:linear-gradient(180deg,#0e2a22,#163a30)}.tbs-dia.night .tbs-n small{color:rgba(255,255,255,.6)}.tbs-dia.night .tbs-n b{color:#fff}
.tbs-lines{position:absolute;inset:0;width:100%;height:100%}.tbs-lines path{fill:none;stroke:#dfe6e3;stroke-width:5;stroke-linecap:round;stroke-dasharray:2 14;transition:stroke .3s}
.tbs-dia.night .tbs-lines path{stroke:rgba(255,255,255,.12)}
.tbs-dia.f1 #tbsL1,.tbs-dia.f2 #tbsL2,.tbs-dia.chg #tbsL3,.tbs-dia.dis #tbsL3,.tbs-dia.imp #tbsL4,.tbs-dia.exp #tbsL4{stroke:#f2b200;animation:tbsDash .6s linear infinite}
.tbs-dia.f2 #tbsL2{stroke:#1d6b55}.tbs-dia.dis #tbsL3{stroke:#3fdc9a;animation-direction:reverse}.tbs-dia.imp #tbsL4{stroke:#7b8b86}.tbs-dia.exp #tbsL4{animation-direction:reverse}
@keyframes tbsDash{to{stroke-dashoffset:-16}}
.tbs-n{position:absolute;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;text-align:center;gap:1px}.tbs-n small{font-size:12px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.06em}.tbs-n b{font-size:clamp(13px,1.6vw,17px);color:var(--ink)}.tbs-n em{font-style:normal;font-size:12px;color:var(--muted)}
.tbs-sun{left:20%;top:22%}.tbs-home{left:80%;top:28%}.tbs-grid{left:20%;top:79%}.tbs-inv{left:50%;top:50%;width:64px;height:64px;border-radius:50%;background:#0b3d2c;justify-content:center;box-shadow:0 0 0 8px rgba(29,107,85,.12)}.tbs-inv small{color:#fff!important;font-size:9.5px}
.tbs-bat{left:50%;top:84%;flex-direction:row;gap:10px}.tbs-bat small{display:none}
.tbs-cell{position:relative;width:clamp(38px,5vw,54px)}.tbs-cell img{display:block;width:100%;height:auto}
.tbs-soc{position:absolute;right:-12px;top:0;bottom:0;width:7px;border-radius:4px;background:#e1e8e5;overflow:hidden;display:flex;align-items:flex-end}.tbs-soc i{display:block;width:100%;background:linear-gradient(0deg,#1d6b55,#3fdc9a);transition:height .25s}
.tbs-bat b{font-size:clamp(16px,2vw,22px)}.tbs-bat{align-items:center}.tbs-bat em{display:block}
.tbs-sunic{width:34px;height:34px;border-radius:50%;background:radial-gradient(circle,#ffd04d 40%,rgba(255,208,77,0) 70%);transform:scale(calc(.6 + var(--sun,0)*.6));transition:transform .3s;margin-bottom:2px}
.tbs-dia.night .tbs-sunic{background:radial-gradient(circle at 60% 40%,#0e2a22 30%,#e8eef7 32%,#e8eef7 45%,rgba(232,238,247,0) 60%);transform:scale(.7)}
.tbs-homeic{width:30px;height:28px;margin-bottom:2px;background:#0b3d2c;clip-path:polygon(50% 0,100% 45%,88% 45%,88% 100%,12% 100%,12% 45%,0 45%)}.tbs-dia.night .tbs-homeic{background:#ffd98a}
.tbs-gridic{width:26px;height:32px;margin-bottom:2px;background:#7b8b86;clip-path:polygon(50% 0,62% 30%,90% 30%,90% 38%,66% 38%,80% 100%,68% 100%,50% 45%,32% 100%,20% 100%,34% 38%,10% 38%,10% 30%,38% 30%)}
.tbs-side{display:flex;flex-direction:column;gap:12px}.tbs-time{margin:0;font-size:clamp(40px,5vw,56px);font-weight:800;letter-spacing:-.04em;line-height:1;font-variant-numeric:tabular-nums}
.tbs-txt{margin:0;font-size:16px;min-height:3.2em}
.tbs-sum{display:grid;grid-template-columns:1fr 1fr;gap:10px}.tbs-sum>div{background:#fff;border-radius:16px;padding:12px 14px}.tbs-sum small{display:block;font-size:12px;color:var(--muted);font-weight:700}.tbs-sum b{display:block;font-size:22px;letter-spacing:-.02em}.tbs-sum span{font-size:12.5px;color:var(--muted)}
.tbs-tl{display:flex;align-items:center;gap:14px;margin-top:18px}
.tbs-play{flex:none;width:52px;height:52px;border-radius:50%;border:0;background:#0b3d2c;cursor:pointer;display:grid;place-items:center}.tbs-play i{width:0;height:0;border-left:15px solid #fff;border-top:9px solid transparent;border-bottom:9px solid transparent;margin-left:4px}.tbs-play.on i{width:14px;height:16px;border:0;margin:0;background:linear-gradient(90deg,#fff 35%,transparent 35% 65%,#fff 65%)}
.tbs-track{position:relative;flex:1}.tbs-curve{display:block;width:100%;height:64px}.tbs-curve path:first-child{fill:rgba(242,178,0,.25);stroke:#f2b200;stroke-width:2}.tbs-curve path:last-child{fill:none;stroke:#0b3d2c;stroke-width:2;stroke-dasharray:4 4}
.tbs-track::after{content:"";position:absolute;left:var(--p,0);top:0;height:64px;width:2px;background:var(--ink);pointer-events:none}
.tbs-track input{position:absolute;left:0;right:0;top:0;width:100%;height:64px;opacity:0;cursor:pointer;margin:0}
.tbs-hrs{display:flex;justify-content:space-between;font-size:12px;font-weight:700;color:var(--muted)}
.tbj4{background:#f5f5f7}.tbo{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:16px}
.tbo-l,.tbo-r{background:#fff;border-radius:22px;padding:24px;box-shadow:0 10px 30px rgba(11,61,44,.06)}
.tbo dl{margin:10px 0 0;display:grid;gap:0}.tbo dl div{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-bottom:1px solid #eef2f0}.tbo dt{color:var(--muted)}.tbo dd{margin:0;font-weight:700;text-align:right}
.tbo-inc{list-style:none;padding:0;margin:16px 0;display:grid;gap:6px;font-size:14.5px}.tbo-inc li::before{content:"✓";color:#1d6b55;font-weight:800;margin-right:8px}
.tbo-edit{font-weight:700;color:var(--va)}
.tbo-r{background:#0b3d2c;color:#e9f1ee;display:flex;flex-direction:column;gap:12px}.tbo-price{margin:0;font-size:30px;font-weight:800;color:#fff;letter-spacing:-.02em}.tbo-cta{justify-content:center}.tbo-tel{color:#ffd98a;font-weight:700}
@media(max-width:900px){.tbj-g,.tbs-g,.tbo{grid-template-columns:minmax(0,1fr)}.tbj-bs{grid-template-columns:1fr 1fr}.tbj-b:hover{transform:none}}
@media(max-width:520px){.tbs-n small{font-size:10px}.tbs-inv{width:48px;height:48px}.tbs-sum b{font-size:18px}.tbj-p{padding:20px}}
@media(prefers-reduced-motion:reduce){.tbj *,.tbs *{animation:none!important}}
'''
css=os.path.join(A,'style.css');t=open(css,encoding='utf-8').read()
t=re.sub(r'\n/\* tbj \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)','',t,flags=re.S);open(css,'w',encoding='utf-8').write(t.rstrip('\n')+'\n'+CSS)
print('tbj ok')
