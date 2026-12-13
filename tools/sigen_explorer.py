# Klikbare Sigenergy-batterij (wens Rolf 13 dec): tekening met knoppen; elke knop toont iets over de batterij,
# met beweging (laadniveau, pulserende punten, module die erbij komt, noodstroom, app). Idempotent.
# Staat op /thuisbatterij/ (na rekentools) en /kennisbank-sigenergy-thuisbatterij/ (na de inleiding).
import json,os,re
C=os.path.join(os.path.dirname(__file__),'..','vasch-site','content');A=os.path.join(C,'..','assets')

T=[ # id, knop, titel, tekst, feiten, hotspot x%,y%
 ('hart','Het hart','Alles in één toestel',
  'Bovenin zit de energiecontroller: de omvormer voor uw zonnepanelen én de batterij, plus het energiebeheer. Daardoor hangen er minder losse kastjes aan de muur.',
  ['Omvormer zonnepanelen en batterij in één','Uitvoeringen voor 1-fase en 3-fase','Optioneel een DC-lader voor de auto'],64.5,22.3),
 ('modules','Modules','Stapelbare batterijblokken',
  'Daaronder staan de batterijmodules. Er zijn modules van ongeveer 5 en 8 kWh. Een module van 8 kWh heeft 8,06 kWh capaciteit, waarvan ongeveer 7,8 kWh bruikbaar.',
  ['Cellen van lithium-ijzerfosfaat (LFP)','Lang meegaand','Stabiele, veilige celchemie'],58.0,44.3),
 ('uitbreiden','Uitbreiden','Later gewoon bijplaatsen',
  'Begin met wat u nu nodig heeft. Komt er een warmtepomp of auto bij, dan zetten wij er later een module bovenop. Tot zes modules per stapel.',
  ['Tot 6 modules per stapel','Geen nieuwe omvormer nodig','Wij rekenen vooraf uit wat past'],68.0,4.5),
 ('noodstroom','Noodstroom','Stroom bij een storing',
  'Met de Sigen Gateway naast uw meterkast schakelt het systeem over op de batterij als het net uitvalt. Zo blijven de belangrijkste groepen werken.',
  ['Sigen Gateway als extra kastje','Schakelt automatisch over','Wij leggen het aan volgens NEN 1010'],20.5,36.4),
 ('app','App','Alles in de app',
  'In de app ziet u opwek, verbruik en hoe vol de batterij is. Met een dynamisch contract laadt hij slim op als stroom goedkoop is.',
  ['Opwek, verbruik en batterij live','Slim laden op goedkope uren','Wij stellen de app voor u in'],86.8,58.2),
 ('installatie','Installatie','Geplaatst door Van Asch',
  'Wij kiezen met u een goede plek, leggen een eigen groep aan in de groepenkast en sluiten alles aan. Daarna stellen wij de app in en leggen wij uit hoe het werkt.',
  ['Meestal binnen één dag geplaatst','Eigen groep in de groepenkast','U betaalt pas na de installatie'],50.0,90.2),
]

SVG='''<svg class="sgx-svg" viewBox="0 0 400 440" aria-hidden="true">
<defs><linearGradient id="sgxB" x1="0" x2="1"><stop offset="0" stop-color="#f4f6f5"/><stop offset=".55" stop-color="#ffffff"/><stop offset="1" stop-color="#e3e8e6"/></linearGradient>
<linearGradient id="sgxF" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#1d6b55"/><stop offset="1" stop-color="#3fbf8f"/></linearGradient></defs>
<ellipse cx="200" cy="414" rx="120" ry="10" fill="#0b3d2c" opacity=".12"/>
<g class="sgx-p sgx-p--gw"><rect x="24" y="150" width="70" height="92" rx="8" fill="url(#sgxB)" stroke="#c9d3cf"/><rect x="36" y="164" width="46" height="8" rx="4" fill="#dbe4e0"/>
<path class="sgx-bolt" d="M62 186l-12 22h10l-6 18 16-26h-10l6-14z" fill="#ffb800"/><path d="M94 196h34" stroke="#c9d3cf" stroke-width="3" stroke-dasharray="4 5" class="sgx-flow"/></g>
<g class="sgx-p sgx-p--ghost"><rect x="128" y="20" width="144" height="58" rx="10" fill="none" stroke="#1d6b55" stroke-width="2" stroke-dasharray="6 6"/><text x="200" y="54" text-anchor="middle" font-size="13" font-weight="700" fill="#1d6b55">+ module</text></g>
<g class="sgx-p sgx-p--ctrl"><rect x="128" y="84" width="144" height="70" rx="12" fill="url(#sgxB)" stroke="#c9d3cf"/><rect x="146" y="104" width="108" height="6" rx="3" fill="#0b3d2c"/>
<circle class="sgx-led" cx="200" cy="132" r="5" fill="#3fbf8f"/><rect x="150" y="128" width="36" height="8" rx="4" fill="#e3e8e6"/><rect x="214" y="128" width="36" height="8" rx="4" fill="#e3e8e6"/></g>
<g class="sgx-p sgx-p--mod">
<g><rect x="128" y="160" width="144" height="70" rx="12" fill="url(#sgxB)" stroke="#c9d3cf"/><rect x="146" y="176" width="8" height="38" rx="4" fill="#e3e8e6"/><rect class="sgx-lvl" x="146" y="176" width="8" height="38" rx="4" fill="url(#sgxF)"/><path d="M172 186h80M172 196h80M172 206h56" stroke="#dbe4e0" stroke-width="3" stroke-linecap="round"/></g>
<g><rect x="128" y="236" width="144" height="70" rx="12" fill="url(#sgxB)" stroke="#c9d3cf"/><rect x="146" y="252" width="8" height="38" rx="4" fill="#e3e8e6"/><rect class="sgx-lvl sgx-lvl2" x="146" y="252" width="8" height="38" rx="4" fill="url(#sgxF)"/><path d="M172 262h80M172 272h80M172 282h56" stroke="#dbe4e0" stroke-width="3" stroke-linecap="round"/></g>
<g><rect x="128" y="312" width="144" height="70" rx="12" fill="url(#sgxB)" stroke="#c9d3cf"/><rect x="146" y="328" width="8" height="38" rx="4" fill="#e3e8e6"/><rect class="sgx-lvl sgx-lvl3" x="146" y="328" width="8" height="38" rx="4" fill="url(#sgxF)"/><path d="M172 338h80M172 348h80M172 358h56" stroke="#dbe4e0" stroke-width="3" stroke-linecap="round"/></g></g>
<g class="sgx-p sgx-p--base"><rect x="122" y="386" width="156" height="22" rx="8" fill="#0b3d2c"/><rect x="140" y="394" width="120" height="5" rx="2.5" fill="#1d6b55"/></g>
<g class="sgx-p sgx-p--app"><rect x="318" y="250" width="58" height="104" rx="12" fill="#0b3d2c"/><rect x="324" y="262" width="46" height="80" rx="6" fill="#fff"/>
<rect x="330" y="270" width="34" height="6" rx="3" fill="#dbe4e0"/><rect class="sgx-bar" x="331" y="300" width="7" height="34" rx="2" fill="#ffb800"/><rect class="sgx-bar sgx-bar2" x="343" y="300" width="7" height="34" rx="2" fill="#3fbf8f"/><rect class="sgx-bar sgx-bar3" x="355" y="300" width="7" height="34" rx="2" fill="#1d6b55"/>
<path d="M276 196h22v84h20" fill="none" stroke="#c9d3cf" stroke-width="3" stroke-dasharray="4 5" class="sgx-flow"/></g>
</svg>'''

def block(h='h2'):
    hs=''.join(f'<button type="button" class="sgx-hs" data-sgx="{i}" style="left:{x}%;top:{y}%" aria-label="{b}"><span></span></button>' for i,b,_,_,_,x,y in T)
    tabs=''.join(f'<button type="button" class="sgx-tab" data-sgx="{i}" aria-pressed="false">{b}</button>' for i,b,*_ in T)
    cards=''.join(f'<div class="sgx-card" aria-live="polite" data-sgx="{i}" hidden><p class="sgx-k">{n:02d} / {len(T):02d}</p><h3>{t}</h3><p>{d}</p><ul>'
                  +''.join(f'<li>{f}</li>' for f in fs)+'</ul></div>' for n,(i,b,t,d,fs,x,y) in enumerate(T,1))
    return ('<section class="x-sec sgx" data-sgx-wrap><div class="c"><div class="sgx-head"><p class="eyebrow">Ontdek de batterij</p>'
     f'<{h}>Zo zit een Sigenergy-thuisbatterij in elkaar</{h}><p class="x-lead">Klik op de punten of de knoppen en ontdek per onderdeel wat de batterij doet.</p></div>'
     f'<div class="sgx-g"><div class="sgx-fig" data-state="hart"><div class="sgx-stage">{SVG}{hs}</div></div>'
     f'<div class="sgx-side"><div class="sgx-tabs" aria-label="Onderdelen van de batterij">{tabs}</div><div class="sgx-prog"><span></span></div>{cards}'
     '<div class="sgx-cta"><a class="btn btn-cta" href="{{U}}/offerte/?dienst=duurzaam">Advies over Sigenergy</a><a class="sgx-more" href="{{U}}/kennisbank-sigenergy-thuisbatterij/">Meer over Sigenergy</a></div>'
     '</div></div></div></section>')

CSS='''
/* sgx */.sgx-head{max-width:720px;margin-bottom:22px}.sgx-head h2,.sgx-head h3{margin:4px 0 8px}
.sgx-g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(20px,4vw,48px);align-items:center}
.sgx-fig{position:relative;background:radial-gradient(circle at 50% 45%,#edf7f3 0,#fff 70%);border:1px solid var(--line);border-radius:20px;padding:18px}
.sgx-stage{position:relative;max-width:420px;margin:0 auto}.sgx-svg{display:block;width:100%;height:auto}
.sgx-p{transition:opacity .4s,transform .5s cubic-bezier(.3,.7,.2,1),filter .4s;transform-box:fill-box;transform-origin:center}
.sgx-fig[data-state] .sgx-p{opacity:.45}
.sgx-fig[data-state=hart] .sgx-p--ctrl,.sgx-fig[data-state=modules] .sgx-p--mod,.sgx-fig[data-state=uitbreiden] .sgx-p--ghost,.sgx-fig[data-state=uitbreiden] .sgx-p--mod,.sgx-fig[data-state=uitbreiden] .sgx-p--ctrl,
.sgx-fig[data-state=noodstroom] .sgx-p--gw,.sgx-fig[data-state=app] .sgx-p--app,.sgx-fig[data-state=installatie] .sgx-p{opacity:1}
.sgx-fig[data-state=hart] .sgx-p--ctrl,.sgx-fig[data-state=noodstroom] .sgx-p--gw,.sgx-fig[data-state=app] .sgx-p--app{filter:drop-shadow(0 8px 18px rgba(11,61,44,.28));transform:scale(1.04)}
.sgx-p--ghost{opacity:0!important;transform:translateY(-30px)}
.sgx-fig[data-state=uitbreiden] .sgx-p--ghost{opacity:1!important;animation:sgxDrop 2.4s cubic-bezier(.3,.7,.2,1) infinite}
@keyframes sgxDrop{0%{transform:translateY(-40px);opacity:0}35%,80%{transform:translateY(0);opacity:1}100%{transform:translateY(0);opacity:0}}
.sgx-lvl{transform-box:fill-box;transform-origin:bottom;animation:sgxLvl 5s ease-in-out infinite}.sgx-lvl2{animation-delay:-1.6s}.sgx-lvl3{animation-delay:-3.2s}
@keyframes sgxLvl{0%,100%{transform:scaleY(.25)}50%{transform:scaleY(1)}}
.sgx-led{animation:sgxLed 1.6s ease-in-out infinite}@keyframes sgxLed{50%{opacity:.25}}
.sgx-flow{animation:sgxFlow 1s linear infinite}@keyframes sgxFlow{to{stroke-dashoffset:-18}}
.sgx-fig[data-state=noodstroom] .sgx-bolt{animation:sgxBolt 1.2s ease-in-out infinite}@keyframes sgxBolt{50%{opacity:.2}}
.sgx-bar{transform-box:fill-box;transform-origin:bottom;animation:sgxBar 2.2s ease-in-out infinite}.sgx-bar2{animation-delay:-.7s}.sgx-bar3{animation-delay:-1.4s}
@keyframes sgxBar{0%,100%{transform:scaleY(.35)}50%{transform:scaleY(1)}}
.sgx-hs{position:absolute;width:34px;height:34px;margin:-17px 0 0 -17px;border:0;padding:0;border-radius:50%;background:transparent;cursor:pointer;z-index:2}
.sgx-hs span{position:absolute;inset:8px;border-radius:50%;background:#ffb800;box-shadow:0 0 0 3px #fff,0 2px 8px rgba(0,0,0,.25);transition:transform .2s}
.sgx-hs::before{content:"";position:absolute;inset:0;border-radius:50%;background:rgba(255,184,0,.45);animation:sgxPing 2s ease-out infinite}
.sgx-hs:hover span,.sgx-hs.on span{transform:scale(1.25)}.sgx-hs.on span{background:#0b3d2c;box-shadow:0 0 0 3px #ffb800,0 2px 8px rgba(0,0,0,.25)}
@keyframes sgxPing{0%{transform:scale(.6);opacity:1}100%{transform:scale(1.6);opacity:0}}
.sgx-tabs{display:flex;flex-wrap:wrap;gap:8px}
.sgx-tab{border:1px solid var(--line);background:#fff;border-radius:999px;padding:9px 15px;font:inherit;font-weight:700;font-size:14.5px;color:var(--ink);cursor:pointer;transition:background .2s,border-color .2s,color .2s}
.sgx-tab:hover{border-color:var(--va)}.sgx-tab[aria-pressed=true]{background:var(--va);border-color:var(--va);color:#fff}
.sgx-prog{height:3px;border-radius:3px;background:var(--line);margin:16px 0 0;overflow:hidden}.sgx-prog span{display:block;height:100%;width:0;background:var(--y)}
.sgx-prog.run span{animation:sgxProg 6s linear forwards}@keyframes sgxProg{to{width:100%}}
.sgx-card{padding:20px 0 6px;animation:sgxIn .45s ease}.sgx-card h3{font-size:24px;margin:2px 0 8px}.sgx-k{font-size:12.5px;font-weight:800;letter-spacing:.08em;color:var(--leaf);margin:0}
.sgx-card ul{list-style:none;padding:0;margin:14px 0 0;display:grid;gap:8px}.sgx-card li{position:relative;padding-left:28px}
.sgx-card li::before{content:"";position:absolute;left:0;top:3px;width:18px;height:18px;border-radius:50%;background:#edf7f3 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%231d6b55' stroke-width='3'%3E%3Cpath d='M6 12l4 4 8-8'/%3E%3C/svg%3E") center/12px no-repeat}
@keyframes sgxIn{from{opacity:0;transform:translateY(8px)}}
.sgx-cta{display:flex;flex-wrap:wrap;align-items:center;gap:16px;margin-top:20px}.sgx-more{font-weight:700;color:var(--va)}
@media(max-width:900px){.sgx-g{grid-template-columns:minmax(0,1fr)}.sgx-fig{max-width:460px;margin:0 auto;width:100%}.sgx-tabs{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin:0 calc(var(--gut)*-1);padding:0 var(--gut)}.sgx-tab{flex:none}}
@media(prefers-reduced-motion:reduce){.sgx *{animation:none!important}.sgx-p--ghost{transform:none}}
'''

JS=r'''(function(){document.querySelectorAll('[data-sgx-wrap]').forEach(function(w){
var fig=w.querySelector('.sgx-fig'),tabs=[].slice.call(w.querySelectorAll('.sgx-tab')),hs=[].slice.call(w.querySelectorAll('.sgx-hs')),
cards=[].slice.call(w.querySelectorAll('.sgx-card')),prog=w.querySelector('.sgx-prog'),ids=tabs.map(function(t){return t.dataset.sgx}),cur=0,timer=0,auto=!matchMedia('(prefers-reduced-motion:reduce)').matches,seen=0;
function show(i,user){cur=(i+ids.length)%ids.length;var id=ids[cur];fig.dataset.state=id;
tabs.forEach(function(t){t.setAttribute('aria-pressed',t.dataset.sgx===id)});hs.forEach(function(h){h.classList.toggle('on',h.dataset.sgx===id)});
cards.forEach(function(c){c.hidden=c.dataset.sgx!==id});
if(user){auto=false;clearTimeout(timer);prog.classList.remove('run');var t=tabs[cur];if(t&&t.scrollIntoView&&innerWidth<900)t.scrollIntoView({block:'nearest',inline:'center',behavior:'smooth'})}
else if(auto&&seen){prog.classList.remove('run');void prog.offsetWidth;prog.classList.add('run');clearTimeout(timer);timer=setTimeout(function(){show(cur+1)},6000)}}
tabs.concat(hs).forEach(function(b){b.addEventListener('click',function(){show(ids.indexOf(b.dataset.sgx),1)})});
w.querySelector('.sgx-tabs').addEventListener('keydown',function(e){if(e.key==='ArrowRight'||e.key==='ArrowLeft'){show(cur+(e.key==='ArrowRight'?1:-1),1);tabs[cur].focus()}});
show(0);if('IntersectionObserver'in window){new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&!seen){seen=1;show(cur)}})},{threshold:.35}).observe(w)}else{seen=1;show(0)}
})})();'''

open(os.path.join(A,'sgx.js'),'w',encoding='utf-8').write(JS)
css=os.path.join(A,'style.css');t=open(css,encoding='utf-8').read()
t=re.sub(r'\n/\* sgx \*/.*?(?=\n/\* |\Z)','',t,flags=re.S);open(css,'w',encoding='utf-8').write(t.rstrip('\n')+'\n'+CSS)
M=os.path.join(C,'manifest.json');m=json.load(open(M,encoding='utf-8'))
for k,anchor,h in [('thuisbatterij','<section class="x-sec tbx-sizes"','h2'),('kennisbank-sigenergy-thuisbatterij','<section class="x-sec x-sec--tight lf"','h2')]:
    f=os.path.join(C,k+'.html');s=open(f,encoding='utf-8').read()
    s=re.sub(r'<section class="x-sec sgx" data-sgx-wrap>.*?</section>','',s,flags=re.S)
    assert anchor in s,(k,anchor);s=s.replace(anchor,block(h)+anchor,1);open(f,'w',encoding='utf-8').write(s)
    sc=m[k].get('scripts') or []
    if 'sgx.js' not in sc: m[k]['scripts']=sc+['sgx.js']
json.dump(m,open(M,'w',encoding='utf-8'),ensure_ascii=False,indent=1);print('sgx ok')
