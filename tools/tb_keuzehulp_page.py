# Keuzehulp naar eigen pagina /thuisbatterij-keuzehulp/ (wens Rolf 13 dec 18:14) + in het menu Thuisbatterij.
# Draai als laatste van de thuisbatterij-reeks: sigen_config -> tb_bohmstyle -> tb_journey -> tb_keuzehulp_page. Idempotent.
import json,os,re
C=os.path.join(os.path.dirname(__file__),'..','vasch-site','content');A=os.path.join(C,'..','assets')
HUB=os.path.join(C,'thuisbatterij.html');KP=os.path.join(C,'thuisbatterij-keuzehulp.html');M=os.path.join(C,'manifest.json')
SLUG='thuisbatterij-keuzehulp';URL='{{U}}/'+SLUG+'/'
h=open(HUB,encoding='utf-8').read()

def grab(html,start_pat):
    i=html.find(start_pat)
    if i<0:return html,''
    # sectie loopt tot de bijbehorende </section> (secties zijn niet genest)
    j=html.find('</section>',i)+10
    return html[:i]+html[j:],html[i:j]
blocks=[]
for pat in ['<section class="x-sec tbj tbj1" data-tbj1>','<section class="x-sec sgc" id="samenstellen" data-sgc>','<section class="x-sec tbj tbj3" data-tbj3>','<section class="x-sec tbj tbj4" data-tbj4>']:
    h,b=grab(h,pat);blocks.append(b)
if all(blocks):
    h=re.sub(r'<section class="x-sec tbk-teaser" data-tbk>.*?</section>','',h,flags=re.S)
    teaser=('<section class="x-sec tbk-teaser" data-tbk><div class="c"><div class="tbk-t"><div><p class="eyebrow">Keuzehulp thuisbatterij</p>'
     '<h2>Stel uw batterij samen. <span>In 4 stappen.</span></h2><p class="x-lead">Kies het merk, stapel modules, zie kwartier voor kwartier wat de batterij in uw huis doet en vraag direct een offerte aan voor precies deze batterij.</p>'
     f'<div class="tbk-act"><a class="btn btn-cta" href="{URL}">Start de keuzehulp</a></div>'
     '<ol class="tbk-steps"><li><b>1</b>Kies uw merk</li><li><b>2</b>Stel samen</li><li><b>3</b>Zie hoe hij werkt</li><li><b>4</b>Uw offerte</li></ol></div>'
     '<a class="tbk-img" href="'+URL+'" aria-label="Start de keuzehulp"><img src="{{T}}/img/sigen-neo/top.webp" alt="" width="400" height="177" loading="lazy"><img src="{{T}}/img/sigen-neo/mod.webp" alt="" width="400" height="149" loading="lazy"><img src="{{T}}/img/sigen-neo/bot.webp" alt="" width="400" height="177" loading="lazy"></a></div></div></section>')
    k=h.find('<section class="x-sec tbx-sizes"')
    if k<0:k=h.find('<section class="x-sec pf">')
    h=h[:k]+teaser+h[k:]
    hero=('<section class="tb2-hero tbk-hero" data-tb2><div class="c"><nav class="crumb" aria-label="Kruimelpad"><a href="{{U}}/">Home</a> / <a href="{{U}}/thuisbatterij/">Thuisbatterij</a> / <span>Keuzehulp</span></nav>'
     '<h1 class="tb2-eye">Keuzehulp thuisbatterij</h1><p class="tb2-big">Kies. Stel samen. <span>Zie hoe hij werkt.</span></p>'
     '<p class="tb2-lead">In vier stappen naar de thuisbatterij die bij uw huis past: merk, modules en vermogen, een voorbeelddag kwartier voor kwartier en direct een offerte met uw keuzes erin.</p>'
     '<ol class="tbk-nav"><li><a href="#stap-1"><b>1</b>Merk</a></li><li><a href="#samenstellen"><b>2</b>Samenstellen</a></li><li><a href="#stap-3"><b>3</b>Zo werkt hij</a></li><li><a href="#stap-4"><b>4</b>Offerte</a></li></ol>'
     '</div></section>')
    b1=blocks[0].replace('data-tbj1>','data-tbj1 id="stap-1">',1);b3=blocks[2].replace('data-tbj3>','data-tbj3 id="stap-3">',1);b4=blocks[3].replace('data-tbj4>','data-tbj4 id="stap-4">',1)
    page=hero+b1+blocks[1]+b3+b4+('<section class="x-sec tbk-more"><div class="c"><p class="eyebrow">Meer weten</p><h2>Liever eerst lezen?</h2><div class="x-chips">'
     '<a href="{{U}}/thuisbatterij/">Thuisbatterij installeren</a><a href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">Terugverdientijd berekenen</a><a href="{{U}}/salderen-stopt-berekenen/">Salderen 2027 berekenen</a><a href="{{U}}/kennisbank-thuisbatterij-hoeveel-kwh/">Hoeveel kWh heb ik nodig?</a><a href="{{U}}/kennisbank-sigenergy-thuisbatterij/">Sigenergy uitgelegd</a><a href="{{U}}/kennisbank-thuisbatterij-subsidie/">Subsidie en btw</a></div></div></section>')
    open(KP,'w',encoding='utf-8').write(page)
# hub: knoppen naar de keuzehulp-pagina
h=re.sub(r'<a class="tb2-brand" href="#samenstellen" data-merk="(\w+)">',lambda m:f'<a class="tb2-brand" href="{URL}?merk={m[1]}#samenstellen">',h)
h=h.replace('<a class="btn btn-cta" href="#samenstellen">Stel uw batterij samen</a>',f'<a class="btn btn-cta" href="{URL}">Start de keuzehulp</a>')
open(HUB,'w',encoding='utf-8').write(h)
# Sigenergy-kennisbank: samensteller weg, verwijzing erbij
f=os.path.join(C,'kennisbank-sigenergy-thuisbatterij.html');s=open(f,encoding='utf-8').read()
s=re.sub(r'<section class="x-sec sgc" id="samenstellen" data-sgc>.*?</section>','',s,flags=re.S)
if 'data-tbk-link' not in s:
    s=s.replace('<section class="x-sec x-sec--tight lf"',f'<section class="x-sec tbk-teaser tbk-teaser--s" data-tbk-link><div class="c"><div class="tbk-mini"><div><b>Stel uw Sigenergy samen</b><span>SigenStor of Neo, modules stapelen en zien wat hij doet in uw huis.</span></div><a class="btn btn-cta" href="{URL}?merk=classic#samenstellen">Naar de keuzehulp</a></div></div></section><section class="x-sec x-sec--tight lf"',1)
open(f,'w',encoding='utf-8').write(s)
# manifest
m=json.load(open(M,encoding='utf-8'))
hub=m['thuisbatterij'];hub['scripts']=[x for x in hub.get('scripts',[]) if x!='tbj.js']
if 'sgc.js' not in hub['scripts']:hub['scripts'].append('sgc.js')
sk=m['kennisbank-sigenergy-thuisbatterij'];sk['scripts']=[x for x in sk.get('scripts',[]) if x!='sgc.js']
ld={"@context":"https://schema.org","@graph":[{"@type":"WebApplication","name":"Keuzehulp thuisbatterij","url":URL,"applicationCategory":"UtilitiesApplication","operatingSystem":"Web","inLanguage":"nl-NL","offers":{"@type":"Offer","price":"0","priceCurrency":"EUR"},"provider":{"@id":"{{U}}/#org"},
 "description":"Kies een thuisbatterij (Sigenergy SigenStor, SigenStor Neo, KSTAR BlueSpark of Solis met Dyness), stel modules en vermogen samen, bekijk een voorbeelddag en vraag een offerte aan."},
 {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"{{U}}/"},{"@type":"ListItem","position":2,"name":"Thuisbatterij","item":"{{U}}/thuisbatterij/"},{"@type":"ListItem","position":3,"name":"Keuzehulp","item":URL}]}]}
m[SLUG]={**m.get(SLUG,{}),'title':'Keuzehulp thuisbatterij: stel uw batterij samen | Van Asch','desc':'Stel uw thuisbatterij samen: kies Sigenergy, KSTAR of Solis met Dyness, stapel modules, zie wat hij per kwartier doet en vraag direct een offerte aan.',
 'ld':json.dumps(ld,ensure_ascii=False),'bodycls':'page-ds2 tb2 tbk','scripts':['sgc.js','tbj.js'],'focus':'keuzehulp thuisbatterij'}
json.dump(m,open(M,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
# menu: 'Batterij samenstellen' -> 'Keuzehulp thuisbatterij' (bovenaan in de dropdown)
H=os.path.join(C,'_header.html');x=open(H,encoding='utf-8').read()
x=x.replace('<a href="{{U}}/thuisbatterij/#samenstellen">Batterij samenstellen</a>',f'<a href="{URL}">Keuzehulp thuisbatterij</a>')
open(H,'w',encoding='utf-8').write(x)
FT=os.path.join(C,'_footer.html');y=open(FT,encoding='utf-8').read()
if URL not in y:
    y=y.replace('<li data-tbt><a href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">',f'<li data-tbk><a href="{URL}">Keuzehulp thuisbatterij</a></li><li data-tbt><a href="{{{{U}}}}/thuisbatterij-terugverdientijd-berekenen/">',1)
    open(FT,'w',encoding='utf-8').write(y)
# offerte 'Aanpassen' en eigen JS: merk uit de URL
o=os.path.join(A,'offerte.js');z=open(o,encoding='utf-8').read();z=z.replace("/thuisbatterij/#samenstellen","/thuisbatterij-keuzehulp/#samenstellen");open(o,'w',encoding='utf-8').write(z)
j=os.path.join(A,'tbj.js');z=open(j,encoding='utf-8').read()
if 'merkUrl' not in z:
    z=z.replace("if(s1){s1.querySelectorAll('.tbj-b').forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.merk)})});pick('classic')}",
      "var merkUrl=(new URLSearchParams(location.search)).get('merk');if(s1){s1.querySelectorAll('.tbj-b').forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.merk)})});pick(/^(classic|neo|kstar|dyness)$/.test(merkUrl||'')?merkUrl:'classic')}")
    open(j,'w',encoding='utf-8').write(z)
CSS=r'''
/* tbk */.tbk-hero{padding-bottom:56px}.tbk-hero .tb2-eye{margin-top:30px}
.tbk-nav{list-style:none;padding:0;margin:26px 0 0;display:flex;flex-wrap:wrap;gap:10px}.tbk-nav a{display:flex;align-items:center;gap:10px;padding:10px 16px 10px 10px;border-radius:999px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);color:#fff;text-decoration:none;font-weight:700}
.tbk-nav b{display:grid;place-items:center;width:28px;height:28px;border-radius:50%;background:#f2b200;color:#0b3d2c;font-size:14px}.tbk-nav a:hover{border-color:#3fdc9a}
.tbk-teaser{background:#06140f;color:#e9f1ee}.tbk-teaser h2{color:#fff}.tbk-teaser h2 span{color:rgba(233,241,238,.45)}.tbk-teaser .x-lead{color:rgba(233,241,238,.75)}.tbk-teaser .eyebrow{color:#7fd3b0}
.tbk-t{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:32px;align-items:center}.tbk-act{margin-top:22px}
.tbk-steps{list-style:none;padding:0;margin:22px 0 0;display:flex;flex-wrap:wrap;gap:8px 18px;font-weight:700;font-size:14.5px}.tbk-steps b{display:inline-grid;place-items:center;width:24px;height:24px;margin-right:8px;border-radius:50%;background:rgba(63,220,154,.18);color:#7fd3b0;font-size:12.5px}
.tbk-img{justify-self:center;width:min(220px,60%);filter:drop-shadow(0 30px 30px rgba(0,0,0,.5));animation:tb2Float2 7s ease-in-out infinite}.tbk-img img{display:block;width:100%;height:auto}@keyframes tb2Float2{50%{transform:translateY(-8px)}}
.tbk-teaser--s{background:#fff;padding-top:24px!important;padding-bottom:8px!important}.tbk-mini{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;padding:18px 22px;border-radius:18px;background:#0b3d2c;color:#e9f1ee}.tbk-mini b{display:block;color:#fff;font-size:18px}.tbk-mini span{font-size:14.5px;color:rgba(233,241,238,.75)}
@media(max-width:900px){.tbk-t{grid-template-columns:minmax(0,1fr)}.tbk-img{width:150px}}
'''
cs=os.path.join(A,'style.css');t=open(cs,encoding='utf-8').read()
t=re.sub(r'\n/\* tbk \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)','',t,flags=re.S);open(cs,'w',encoding='utf-8').write(t.rstrip('\n')+'\n'+CSS)
print('keuzehulp-pagina ok' if all(blocks) else 'keuzehulp-pagina: blokken stonden al op de eigen pagina (hub alleen bijgewerkt)')
