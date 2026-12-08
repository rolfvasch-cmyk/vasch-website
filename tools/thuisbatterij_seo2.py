# Ronde 2: merkenslider, plaatspagina's thuisbatterij, interne links. Draai na thuisbatterij_seo.py. Idempotent.
import json,re,sys,html
sys.path.insert(0,'/home/claude/vasch-website/tools')
from thuisbatterij_kb2 import T
from thuisbatterij_kb import L, P, ul
C='/home/claude/vasch-website/vasch-site/content/'
ARROW='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CH='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg>'
man=json.load(open(C+'manifest.json'))
def nb_txt(N,b): return f'In {N} is {b} de netbeheerder.'
def rd(f): return open(C+f).read()
def wr(f,t): open(C+f,'w').write(t)

# ---------- merkenslider ----------
MERKEN=[('Sigenergy','Alles-in-één, stapelbaar','Omvormer, batterij en energiebeheer in één systeem. Modules van ongeveer 5 en 8 kWh, met noodstroom via de gateway.','kennisbank-sigenergy-thuisbatterij'),
 ('Enphase','AC-gekoppeld, 5 kWh per unit','Ideaal bij Enphase micro-omvormers. Uit te breiden met extra units, 15 jaar garantie.','kennisbank-enphase-thuisbatterij'),
 ('Dyness','LFP, laag- en hoogspanning','Modulaire batterijen die u naast elkaar schakelt of op elkaar stapelt, met een hybride omvormer.','kennisbank-dyness-thuisbatterij'),
 ('Solis','Hybride omvormers en batterijen','Batterij-klare omvormers voor 1-fase en 3-fase, en sinds 2026 eigen SolisStorage-batterijen.','kennisbank-solis-thuisbatterij'),
 ('Pylontech','US, Force en Force H3X','Van 48-volt-modules en stapelbare torens tot een alles-in-één-systeem tot 35 kWh.','kennisbank-pylontech-thuisbatterij')]
def slider(h='Merken waarmee wij werken',sub='Wij installeren thuisbatterijen en omvormers van deze merken. Welke past, hangt af van uw zonnepanelen, omvormer en aansluiting.'):
    cards=''.join(f'<a class="mrk-c" href="{{{{U}}}}/{u}/"><span class="mrk-n">{n}</span><span class="mrk-t">{t}</span><span class="mrk-d">{d}</span><span class="mrk-l">Meer over {n} {ARROW}</span></a>' for n,t,d,u in MERKEN)
    return (f'<section class="x-sec mrk" data-mrk><div class="c"><div class="mrk-h"><div><span class="eb2">Merken</span><h2>{h}</h2><p class="x-lead">{sub}</p></div>'
            f'<div class="mrk-nav"><button type="button" class="mrk-b" data-mrk-prev aria-label="Vorige merken">{CH}</button><button type="button" class="mrk-b mrk-b--n" data-mrk-next aria-label="Volgende merken">{CH}</button></div></div>'
            f'<div class="mrk-s" role="region" aria-label="Merken thuisbatterijen" tabindex="0">{cards}</div></div></section>')
SL=slider()
def put_slider(t,before):
    t=re.sub(r'<section class="x-sec mrk" data-mrk>.*?</section>\n?','',t,flags=re.S)
    t=re.sub(r'(</section>)\n{2,}(<section class="x-sec lf">)',r'\1\n\n\2',t)
    i=t.find(before); assert i>0, before
    return t[:i]+SL+'\n'+t[i:]

# hub: slider na 'Uit ons eigen werk', tekst merken bijwerken
t=rd('thuisbatterij.html')
t=put_slider(t,'<section class="x-sec lf">')
t=re.sub(r'(<h2 id="merken-waarmee-wij-werken">Merken waarmee wij werken</h2>)<p>.*?</p>',lambda m:m.group(1)+P('Wij installeren onder meer '+L('kennisbank-sigenergy-thuisbatterij','Sigenergy')+', '+L('kennisbank-enphase-thuisbatterij','Enphase')+', '+L('kennisbank-dyness-thuisbatterij','Dyness')+', '+L('kennisbank-solis-thuisbatterij','Solis')+' en '+L('kennisbank-pylontech-thuisbatterij','Pylontech')+', en ook Bliq. Sigenergy is modulair: de batterij bestaat uit modules die u kunt stapelen. Enphase past goed bij micro-omvormers. Dyness en Pylontech combineren wij met een hybride omvormer, bijvoorbeeld van Solis. Heeft u al een batterij of omvormer op het oog, dan kijken wij of die goed op uw installatie past.'),t,count=1,flags=re.S)
wr('thuisbatterij.html',t)
# Amersfoort
t=rd('thuisbatterij-amersfoort.html'); t=put_slider(t,'<section class="x-sec lf">'); wr('thuisbatterij-amersfoort.html',t)
# homepage: slider direct na het thuisbatterijblok + ticklist
t=rd('index.html')
t=re.sub(r'<section class="x-sec mrk" data-mrk>.*?</section>\n?','',t,flags=re.S)
i=t.find('<section class="x-sec tbh">'); j=t.find('</section>',i)+len('</section>')
t=t[:j]+'\n'+slider('Thuisbatterijen van topmerken','Sigenergy, Enphase, Dyness, Solis en Pylontech: wij adviseren welk systeem past bij uw zonnepanelen en aansluiting.')+t[j:]
t=t.replace('<li>Onder meer Sigenergy (modulair uit te breiden) en Bliq</li>','<li>Sigenergy, Enphase, Dyness, Solis en Pylontech</li>')
wr('index.html',t)

# ---------- plaatspagina's ----------
TPL=rd('thuisbatterij-amersfoort.html')
SLUGS={k:'thuisbatterij-'+k for k in T}
def chips_tb(cur):
    items=[('thuisbatterij-amersfoort','Amersfoort')]+[(SLUGS[k],T[k]['N']) for k in T]
    return '<div class="x-chips">'+''.join(f'<a href="{{{{U}}}}/{s}/">{n}</a>' for s,n in items if s!=cur)+'</div>'
for k,d in T.items():
    N=d['N']; slug=SLUGS[k]; t=TPL
    t=t.replace('<a href="{{U}}/elektricien-amersfoort/">Elektricien Amersfoort</a> / <span>Thuisbatterij</span>',f'<a href="{{{{U}}}}/thuisbatterij/">Thuisbatterij</a> / <span>{N}</span>')
    t=t.replace('<h1>Thuisbatterij in Amersfoort</h1>',f'<h1>Thuisbatterij in {N}</h1>')
    t=re.sub(r'(<h1>.*?</h1>\s*<p class="x-lead">).*?(</p>)',lambda m:m.group(1)+d['lead']+m.group(2),t,count=1,flags=re.S)
    t=t.replace('<li>Gevestigd in Amersfoort</li>','<li>Snel ter plaatse vanuit Amersfoort</li>')
    t=t.replace('alt="Thuisbatterij geïnstalleerd door Van Asch Elektrotechniek in Amersfoort"',f'alt="Thuisbatterij geïnstalleerd door Van Asch Elektrotechniek"')
    secs=[('thuisbatterij-in-'+k,f'Een thuisbatterij in {N}',P(d['extra'],f'Wij adviseren welk formaat bij u past, leveren de batterij en sluiten hem veilig aan op uw groepenkast en zonnepanelen. U krijgt een vaste prijs vooraf en betaalt pas na de installatie.')),
          ('per-wijk',f'Wat wij in {N} tegenkomen',''.join(f'<h3>{a}</h3><p>{b}</p>' for a,b in d['wijken'])),
          ('meterkast','Past uw meterkast bij een thuisbatterij?',P('Een thuisbatterij krijgt een eigen groep met de juiste beveiliging. Is de groepenkast vol of oud, dan '+L('groepenkast-uitbreiden','breiden wij hem uit')+' of '+L('groepenkast-vervangen','vervangen wij hem')+'. Voor een batterij met veel vermogen kan '+L('3-fase-aansluiting','een 3-fase aansluiting')+' nodig zijn. '+nb_txt(N,d['nb']))),
          ('merk-en-formaat','Welk merk en welk formaat?',P('Wij werken met onder meer Sigenergy, Enphase, Dyness, Solis en Pylontech. Het formaat stemmen wij af op uw verbruik en zonnepanelen, zonder te groot te kopen. Lees '+L('kennisbank-thuisbatterij-hoeveel-kwh','welke thuisbatterij u nodig heeft')+'.')),
          ('subsidie',f'Subsidie voor een thuisbatterij in {N}?',P(f'Er is geen landelijke subsidie voor een thuisbatterij. Of de gemeente {N} een regeling of duurzaamheidslening heeft, ziet u op de website van de gemeente. Wij kijken bij de offerte met u mee. Lees '+L('kennisbank-subsidie-thuisbatterij-amersfoort-utrecht','subsidie in Amersfoort en de provincie Utrecht')+' en '+L('kennisbank-thuisbatterij-subsidie','landelijke regels en btw')+'.'))]
    toc='<ol>'+''.join(f'<li><a href="#{i}">{h}</a></li>' for i,h,_ in secs)+'</ol>'
    t=re.sub(r'(<aside class="lf-toc"><p>[^<]*</p>)<ol>.*?</ol>',lambda m:m.group(1)+toc,t,count=1,flags=re.S)
    art='<article class="lf-a">'+''.join(f'<h2 id="{i}">{h}</h2>{x}' for i,h,x in secs)+'</article>'
    t=re.sub(r'<article class="lf-a">.*?</article>',lambda m:art,t,count=1,flags=re.S)
    faq=[('Wanneer betaal ik de thuisbatterij?','Pas na de installatie en oplevering, als alles naar wens werkt. U betaalt dus niets vooraf.'),
         (f'Installeren jullie thuisbatterijen in {N}?',f'Ja. Vanuit Amersfoort zijn wij snel in {N}. Wij adviseren, leveren en installeren de batterij.'),
         (f'Wie is de netbeheerder in {N}?',f'{nb_txt(N,d["nb"])} Wilt u verzwaren naar 3-fase, dan helpen wij met de aanvraag.'),
         (f'Is er subsidie voor een thuisbatterij in {N}?',f'Er is geen landelijke subsidie. Kijk bij de gemeente {N} of er een regeling of lening is; wij kijken bij de offerte met u mee.'),
         ('Hoe lang duurt de installatie?','Meestal is een thuisbatterij binnen één dag geplaatst en aangesloten.'),
         ('Werkt de batterij bij een stroomstoring?','Alleen als het systeem een noodstroomfunctie heeft. Wij vertellen vooraf wat uw batterij kan.')]
    fi=t.find('veelgestelde vragen</h2>'); st=t.find('<div class="x-faq">',fi); en=t.find('</div>',t.find('</details></div>',st)+10)
    en=t.find('</details></div>',st)+len('</details></div>')
    t=t[:st]+'<div class="x-faq">'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faq)+'</div>'+t[en:]
    t=t.replace('<h2>Thuisbatterij in Amersfoort: veelgestelde vragen</h2>',f'<h2>Thuisbatterij in {N}: veelgestelde vragen</h2>')
    # meer over dit onderwerp
    t=re.sub(r'<div class="x-near" style="margin-top:28px"><b>Ook in Amersfoort</b><div class="x-chips">.*?</div></div>',lambda m:f'<div class="x-near" style="margin-top:28px"><b>Thuisbatterij in de buurt</b>{chips_tb(slug)}</div>',t,count=1,flags=re.S)
    t=re.sub(r'<div class="x-near" style="margin-top:18px"><b>[^<]*</b><div class="x-chips">.*?</div></div>',lambda m:f'<div class="x-near" style="margin-top:18px"><b>Ook in {N}</b><div class="x-chips"><a href="{{{{U}}}}/elektricien-{k}/">Elektricien {N}</a></div></div>',t,count=1,flags=re.S)
    t=t.replace('<h2>Thuisbatterij in Amersfoort?</h2>',f'<h2>Thuisbatterij in {N}?</h2>')
    wr(slug+'.html',t)
    ld={"@context":"https://schema.org","@graph":[{"@type":"Service","name":f"Thuisbatterij in {N}","serviceType":"Thuisbatterij","provider":{"@id":"{{U}}/#org"},"areaServed":{"@type":"City","name":N},"url":"{{U}}/"+slug+"/"},
        {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},
        {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"{{U}}/"},{"@type":"ListItem","position":2,"name":"Thuisbatterij","item":"{{U}}/thuisbatterij/"},{"@type":"ListItem","position":3,"name":N,"item":"{{U}}/"+slug+"/"}]}]}
    ttl=f'Thuisbatterij {N} | Advies en installatie | Van Asch'
    if len(ttl)>60: ttl=f'Thuisbatterij {N} | Van Asch Elektrotechniek'
    man[slug]=dict(title=ttl,desc=f'Thuisbatterij in {N} laten installeren? Eerlijk advies over formaat, merk en subsidie. Vaste prijs vooraf, betalen na installatie.',ld=json.dumps(ld,ensure_ascii=False),bodycls=man['thuisbatterij-amersfoort'].get('bodycls',''),scripts=man['thuisbatterij-amersfoort'].get('scripts',[]),focus=f'thuisbatterij {N.lower()}')
    # elektricien-plaats: link naar thuisbatterij-plaats
    f=f'elektricien-{k}.html'; e=rd(f)
    if f'/{slug}/' not in e:
        i=e.find('<div class="x-rows x-rows--1">')
        if i>0:
            i+=len('<div class="x-rows x-rows--1">'); e=e[:i]+f'<a class="x-row" href="{{{{U}}}}/{slug}/"><b>Thuisbatterij in {N}</b><span></span>{ARROW}</a>'+e[i:]
        else:
            e=e.replace(f'{{{{U}}}}/thuisbatterij/',f'{{{{U}}}}/{slug}/',1)
        wr(f,e)

# Amersfoort: chips naar plaatspagina's
t=rd('thuisbatterij-amersfoort.html')
t=re.sub(r'<div class="x-near" style="margin-top:18px"><b>(In de buurt|Thuisbatterij in de buurt)</b><div class="x-chips">.*?</div></div>',lambda m:f'<div class="x-near" style="margin-top:18px"><b>Thuisbatterij in de buurt</b>{chips_tb("thuisbatterij-amersfoort")}</div>',t,count=1,flags=re.S)
wr('thuisbatterij-amersfoort.html',t)
# overal: chipblok 'Thuisbatterij in' naar plaatspagina's laten wijzen
import glob
for f in glob.glob(C+'*.html'):
    s=open(f).read()
    def fix(m):
        b=m.group(0)
        for k in T: b=b.replace(f'{{{{U}}}}/elektricien-{k}/',f'{{{{U}}}}/thuisbatterij-{k}/')
        return b
    s2=re.sub(r'<b>Thuisbatterij in</b><div class="x-chips">.*?</div>',fix,s,flags=re.S)
    if s2!=s: open(f,'w').write(s2)
open(C+'manifest.json','w').write(json.dumps(man,ensure_ascii=False,indent=1))
print('klaar',len(T),'plaatsen')
