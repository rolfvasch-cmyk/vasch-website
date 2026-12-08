# Bouwt de thuisbatterij-artikelen (thuisbatterij_kb.py) en past hub, Amersfoort-pagina, kennisbank en homepage aan. Idempotent.
import json,re,sys,html
sys.path.insert(0,'/home/claude/vasch-website/tools')
from thuisbatterij_kb import A, L, ul, P
from thuisbatterij_kb2 import A as A2
A={**A, **A2}
C='/home/claude/vasch-website/vasch-site/content/'
ARROW='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CARD='<div class="kb-auth"><span class="kb-auth-i" aria-hidden="true">RvA</span><div><p class="kb-auth-n">Geschreven door Rolf van Asch</p><p>Eigenaar van Van Asch Elektrotechniek in Amersfoort. Wij werken volgens NEN 1010 en NEN 3140 en zijn VCA-gecertificeerd. Dit artikel is gebaseerd op wat wij dagelijks bij klanten in Amersfoort en omgeving tegenkomen. <a href="{{U}}/over-ons/">Meer over ons</a></p></div></div>'
DATE='2026-12-08'
man=json.load(open(C+'manifest.json'))
def strip(h): return re.sub(r'\s+',' ',re.sub('<[^>]+>','',h)).strip()
def short(s,n=110): return s if len(s)<=n else s[:n].rsplit(' ',1)[0]+'…'
def card(slug,title,desc): return f'<a class="x-card kb-c" href="{{{{U}}}}/{slug}/"><span class="pj-tag">Duurzaam</span><span class="x-card-t"><b>{title}</b><small>{html.escape(short(desc),quote=False)}</small></span>{ARROW}</a>'
TPL=open(C+'kennisbank-thuisbatterij-hoe-werkt-het.html').read()
keys=['kennisbank-'+k for k in A]
# alle thuisbatterij-artikelen (nieuw + bestaand) voor 'Meer uit de kennisbank'
ALLTB=keys+['kennisbank-salderen-stopt-thuisbatterij','kennisbank-thuisbatterij-hoe-werkt-het']

for slug,d in A.items():
    key='kennisbank-'+slug; t=TPL
    t=re.sub(r'<h1>.*?</h1>',f'<h1>{d["h1"]}</h1>',t,count=1)
    t=re.sub(r'<p class="lo-lead">.*?</p>',lambda m:f'<p class="lo-lead">{d["lead"]}</p>',t,count=1,flags=re.S)
    toc='<ol>'+''.join(f'<li><a href="#{i}">{h}</a></li>' for i,h,_ in d['secs'])+'</ol>'
    t=re.sub(r'(<aside class="lf-toc"><p>In dit artikel</p>)<ol>.*?</ol>',lambda m:m.group(1)+toc,t,count=1,flags=re.S)
    body=''.join(f'<h2 id="{i}">{h}</h2>{x}' for i,h,x in d['secs'])
    faq=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in d['faq'])
    rel='<div class="kb-rel"><p class="mm-h">Lees ook over onze diensten</p><div class="x-rows x-rows--1">'+''.join(f'<a class="x-row" href="{{{{U}}}}/{s}/"><b>{b}</b><span>{sm}</span>{ARROW}</a>' for s,b,sm in d['rel'])+'</div></div>'
    art='<article class="lf-a">'+body+f'\n<h2>Veelgestelde vragen</h2><div class="x-faq">{faq}</div>\n{CARD}\n{rel}\n</article>'
    t=re.sub(r'<article class="lf-a">.*?</article>',lambda m:art,t,count=1,flags=re.S)
    others=[k for k in ALLTB if k!=key][:3] if key!=keys[0] else [k for k in ALLTB if k!=key][:3]
    # kies 3 andere, roterend zodat elk artikel anders linkt
    i=ALLTB.index(key); others=[ALLTB[(i+j)%len(ALLTB)] for j in (1,2,3)]
    def ct(k):
        if k in man: return man[k]['title'].split(' | ')[0], man[k]['desc']
        dd=A[k[len('kennisbank-'):]]; return dd['title'], dd['desc']
    cards=''.join(card(k,*ct(k)) for k in others)
    t=re.sub(r'(<h2>Meer uit de kennisbank</h2>.*?<div class="x-cards x-cards--3">).*?(</div></div></section>)',lambda m:m.group(1)+cards+m.group(2),t,count=1,flags=re.S)
    open(C+key+'.html','w').write(t)
    ld={"@context":"https://schema.org","@graph":[
        {"@type":"Article","headline":d['title'],"description":d['desc'],"inLanguage":"nl-NL","author":{"@type":"Person","@id":"{{U}}/over-ons/","name":"Rolf van Asch","url":"{{U}}/over-ons/"},"publisher":{"@id":"{{U}}/#org"},"mainEntityOfPage":"{{U}}/"+key+"/","datePublished":DATE,"dateModified":DATE},
        {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q,a in d['faq']]},
        {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"{{U}}/"},{"@type":"ListItem","position":2,"name":"Kennisbank","item":"{{U}}/kennisbank/"},{"@type":"ListItem","position":3,"name":d['h1'],"item":"{{U}}/"+key+"/"}]}]}
    title=d['title']+' | Van Asch' if len(d['title'])+11<=62 else d['title']
    man[key]=dict(title=title,desc=d['desc'],ld=json.dumps(ld,ensure_ascii=False),bodycls='page-kba',scripts=[],focus=d['focus'])
    print(key,len(strip(art).split()),'woorden',len(title),len(d['desc']))

# kennisbank-overzicht: kaarten + schema
kb=open(C+'kennisbank.html').read()
anchor='href="{{U}}/kennisbank-thuisbatterij-hoe-werkt-het/"'
i=kb.find(anchor); end=kb.find('</a>',i)+4
add=''
for k in keys:
    if f'/{k}/"' in kb: continue
    d=A[k[len('kennisbank-'):]]
    add+=f'<a class="x-card kb-c pj" data-c="Duurzaam" href="{{{{U}}}}/{k}/"><span class="pj-tag">Duurzaam</span><span class="x-card-t"><b>{d["title"]}</b><small>{html.escape(short(d["desc"]),quote=False)}</small></span>{ARROW}</a>'
kb=kb[:end]+add+kb[end:]; open(C+'kennisbank.html','w').write(kb)
ld=json.loads(man['kennisbank']['ld'])
have={p['url'] for p in ld['hasPart']}
for k in keys:
    u='{{U}}/'+k+'/'
    if u not in have: ld['hasPart'].append({"@type":"Article","headline":A[k[len('kennisbank-'):]]['title'],"url":u})
man['kennisbank']['ld']=json.dumps(ld,ensure_ascii=False)

# bestaande thuisbatterij-artikelen: 'Meer uit de kennisbank' naar nieuwe artikelen
for k,new in [('kennisbank-thuisbatterij-hoe-werkt-het',['kennisbank-thuisbatterij-hoeveel-kwh','kennisbank-thuisbatterij-terugverdientijd','kennisbank-stekkerbatterij-of-thuisbatterij']),
              ('kennisbank-salderen-stopt-thuisbatterij',['kennisbank-thuisbatterij-terugverdientijd','kennisbank-thuisbatterij-subsidie','kennisbank-thuisbatterij-hoeveel-kwh'])]:
    t=open(C+k+'.html').read()
    cards=''.join(card(x,A[x[11:]]['title'],A[x[11:]]['desc']) for x in new)
    t=re.sub(r'(<h2>Meer uit de kennisbank</h2>.*?<div class="x-cards x-cards--3">).*?(</div></div></section>)',lambda m:m.group(1)+cards+m.group(2),t,count=1,flags=re.S)
    open(C+k+'.html','w').write(t)

def add_faq(t,head,items):
    fi=t.find(head); assert fi>0, head
    st=t.find('<div class="x-faq">',fi); en=t.find('</details></div>',st)+len('</details>'); assert st>0 and en>st
    seg=t[st:en]; addf=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in items if f'<summary>{q}</summary>' not in seg)
    return t[:en]+addf+t[en:]
# ---------- hub /thuisbatterij/ ----------
p=C+'thuisbatterij.html'; t=open(p).read()
NEWSECS=[('wat-kost-een-thuisbatterij','Wat kost een thuisbatterij?',P('Dat hangt af van de capaciteit, het merk, of er een nieuwe omvormer nodig is en wat er in de meterkast moet gebeuren. Daarom noemen wij geen bedrag op de website, maar krijgt u van ons een vaste prijs vooraf, zonder verrassingen achteraf.','Op een thuisbatterij zit 21% btw; het btw-nultarief geldt alleen voor zonnepanelen. Combineert u de batterij met zonnepanelen of het uitbreiden van de groepenkast, dan is alles in één keer vaak voordeliger. Lees ook '+L('kennisbank-thuisbatterij-terugverdientijd','wanneer een thuisbatterij loont')+'.')),
 ('subsidie-en-aanmelden','Subsidie en aanmelden',P('Er is geen landelijke subsidie voor een thuisbatterij. Soms heeft een provincie of gemeente een eigen regeling. Lees '+L('kennisbank-thuisbatterij-subsidie','alles over subsidie, btw en energiebelasting')+'.','Na de installatie meldt u de batterij verplicht aan bij Energieleveren.nl. Wij geven u alle gegevens die u daarvoor nodig heeft. Lees '+L('kennisbank-thuisbatterij-aanmelden','hoe aanmelden werkt')+'.')),
 ('stekkerbatterij-of-vaste-batterij','Stekkerbatterij of vaste thuisbatterij?',P('Een stekkerbatterij steekt u zelf in het stopcontact. Die is kleiner en eenvoudiger, maar kan minder vermogen leveren en heeft meestal geen noodstroom. Een vaste thuisbatterij krijgt een eigen groep, kan meer opslaan en is vaak uit te breiden. Heeft u al een stekkerbatterij? Dan leggen wij er een eigen groep voor aan. Lees '+L('kennisbank-stekkerbatterij-of-thuisbatterij','de verschillen op een rij')+'.')),
 ('waar-komt-de-batterij','Waar komt de batterij te staan?',P('Op een droge, vorstvrije en goed bereikbare plek, niet in een slaapkamer of vluchtroute. Vaak is dat de garage, berging of zolder. Sommige systemen kunnen ook buiten hangen. Lees '+L('kennisbank-thuisbatterij-waar-plaatsen','waar u een thuisbatterij plaatst')+'.'))]
if 'id="wat-kost-een-thuisbatterij"' not in t:
    blk=''.join(f'<h2 id="{i}">{h}</h2>{x}' for i,h,x in NEWSECS)
    t=t.replace('<h2 id="zo-gaat-de-installatie">',blk+'<h2 id="zo-gaat-de-installatie">',1)
    toc=''.join(f'<li><a href="#{i}">{h}</a></li>' for i,h,_ in NEWSECS)
    t=t.replace('<li><a href="#zo-gaat-de-installatie">',toc+'<li><a href="#zo-gaat-de-installatie">',1)
    # wegwijzer naar alle artikelen, direct na 'Zo gaat de installatie'
BR=['kennisbank-sigenergy-thuisbatterij','kennisbank-enphase-thuisbatterij','kennisbank-dyness-thuisbatterij','kennisbank-solis-thuisbatterij','kennisbank-pylontech-thuisbatterij']
row=lambda k:f'<a class="x-row" href="{{{{U}}}}/{k}/"><b>{A[k[11:]]["h1"]}</b><span></span>{ARROW}</a>'
qa=[k for k in keys if k not in BR]
alles=('<h2 id="alles-over-thuisbatterijen">Alles over thuisbatterijen</h2><div class="x-rows x-rows--1">'+''.join(row(k) for k in qa)
 +f'<a class="x-row" href="{{{{U}}}}/kennisbank-salderen-stopt-thuisbatterij/"><b>Salderen stopt in 2027: is een thuisbatterij slim?</b><span></span>{ARROW}</a></div>'
 +'<h2 id="merken-uitgelegd">Merken uitgelegd</h2><div class="x-rows x-rows--1">'+''.join(row(k) for k in BR)+'</div>')
t=re.sub(r'<h2 id="alles-over-thuisbatterijen">.*?(?=</article>)','',t,count=1,flags=re.S)
t=re.sub(r'(<h2 id="zo-gaat-de-installatie">Zo gaat de installatie</h2><p>.*?</p>)',lambda m:m.group(1)+alles,t,count=1,flags=re.S)
HUBFAQ=[('Is er subsidie voor een thuisbatterij?','Er is geen landelijke subsidie. Soms heeft een provincie of gemeente een eigen regeling met een beperkt budget.'),
 ('Moet ik mijn thuisbatterij aanmelden?','Ja. Een thuisbatterij van 0,8 kW of meer meldt u na de installatie aan bij Energieleveren.nl. Wij geven u de gegevens die u nodig heeft.'),
 ('Stekkerbatterij of vaste thuisbatterij?','Een stekkerbatterij is kleiner en eenvoudiger. Een vaste thuisbatterij kan meer vermogen leveren, is vaak uit te breiden en heeft soms noodstroom.'),
 ('Waar plaatst u een thuisbatterij?','Op een droge, vorstvrije en goed bereikbare plek, niet in een slaapkamer of vluchtroute. Vaak de garage, berging of zolder.'),
 ('Mag ik een thuisbatterij zelf installeren?','Een vaste thuisbatterij hoort op een eigen groep met de juiste beveiliging, aangesloten volgens NEN 1010 en de voorschriften van de fabrikant. Laat dat door een vakman doen, ook voor uw garantie en verzekering.'),
 ('Hoe lang gaat een thuisbatterij mee?','Veel fabrikanten geven ongeveer tien jaar garantie. Met een goede installatie en slimme aansturing gaat een batterij vaak langer mee.')]
t=add_faq(t,'<h2>Thuisbatterij installeren: veelgestelde vragen</h2>',HUBFAQ)
open(p,'w').write(t)
m=man['thuisbatterij']; m['title']='Thuisbatterij installeren | Thuisaccu installateur | Van Asch'
m['desc']='Thuisbatterij laten installeren? Eerlijk advies, eigen groep in de meterkast, onder meer Sigenergy en Bliq. U betaalt pas na installatie.'
ld=json.loads(m['ld'])
for g in ld['@graph']:
    if g['@type']=='FAQPage':
        have={x['name'] for x in g['mainEntity']}
        g['mainEntity']+=[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in HUBFAQ if q not in have]
m['ld']=json.dumps(ld,ensure_ascii=False)

# ---------- Amersfoort ----------
p=C+'thuisbatterij-amersfoort.html'; t=open(p).read()
AMS=[('subsidie-thuisbatterij-amersfoort','Subsidie voor een thuisbatterij in Amersfoort?',P('Er is geen landelijke subsidie voor een thuisbatterij. Of de gemeente Amersfoort of de provincie Utrecht op dit moment een regeling heeft, ziet u op hun websites. Wij kijken bij de offerte graag met u mee. Lees '+L('kennisbank-thuisbatterij-subsidie','alles over subsidie en btw')+'.')),
 ('vol-stroomnet','Een vol stroomnet in Amersfoort',P('Ook in Amersfoort raakt het stroomnet van netbeheerder Stedin op drukke momenten vol, bijvoorbeeld op zonnige middagen als veel zonnepanelen tegelijk terugleveren. Een thuisbatterij vangt uw overschot op, zodat u minder terugleveert op die piekmomenten. Dat is goed voor uw portemonnee en voor het net in uw wijk.')),
 ('veel-gestelde-zoekvragen','Meer weten?',ul(L('kennisbank-thuisbatterij-hoeveel-kwh','Welke thuisbatterij heb ik nodig: 5, 10 of 20 kWh?'),L('kennisbank-thuisbatterij-terugverdientijd','Terugverdientijd van een thuisbatterij'),L('kennisbank-stekkerbatterij-of-thuisbatterij','Stekkerbatterij of vaste thuisbatterij?'),L('kennisbank-thuisbatterij-aanmelden','Thuisbatterij aanmelden bij Energieleveren.nl'),L('kennisbank-sigenergy-thuisbatterij','Sigenergy thuisbatterij (SigenStor)')))]
if 'id="subsidie-thuisbatterij-amersfoort"' not in t:
    i=t.find('</article>'); t=t[:i]+''.join(f'<h2 id="{a}">{h}</h2>{x}' for a,h,x in AMS)+t[i:]
    toc=''.join(f'<li><a href="#{a}">{h}</a></li>' for a,h,_ in AMS[:2])
    t=re.sub(r'(<aside class="lf-toc"><p>[^<]*</p><ol>.*?)(</ol>)',lambda m:m.group(1)+toc+m.group(2),t,count=1,flags=re.S)
AMSFAQ=[('Is er subsidie voor een thuisbatterij in Amersfoort?','Er is geen landelijke subsidie. Kijk bij de gemeente Amersfoort en de provincie Utrecht of er een regeling loopt; wij kijken bij de offerte met u mee.'),
 ('Wie installeert thuisbatterijen in Amersfoort?','Van Asch Elektrotechniek, gevestigd aan het Bitterkruid in Amersfoort. Wij adviseren, leveren en installeren de batterij en sluiten hem veilig aan op uw groepenkast.')]
t=add_faq(t,'veelgestelde vragen</h2>',AMSFAQ)
open(p,'w').write(t)
m=man['thuisbatterij-amersfoort']; m['title']='Thuisbatterij Amersfoort | Lokale installateur | Van Asch'
m['desc']='Thuisbatterij in Amersfoort laten installeren? Lokale installateur, eerlijk advies over formaat en subsidie. U betaalt pas na installatie.'
ld=json.loads(m['ld'])
for g in ld['@graph']:
    if g['@type']=='FAQPage':
        have={x['name'] for x in g['mainEntity']}
        g['mainEntity']+=[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in AMSFAQ if q not in have]
m['ld']=json.dumps(ld,ensure_ascii=False)

# ---------- homepage ----------
p=C+'index.html'; t=open(p).read()
t=t.replace('<span class="tbh-badge">Salderen stopt 1 januari 2027</span>','<span class="tbh-badge" data-salderen>Salderen stopt 1 januari 2027</span>')
if 'tbh-more' not in t:
    more='<p class="tbh-more"><span>Veelgestelde vragen:</span> '+' · '.join(L(k,tx) for k,tx in [('kennisbank-thuisbatterij-subsidie','Subsidie'),('kennisbank-thuisbatterij-terugverdientijd','Terugverdientijd'),('kennisbank-thuisbatterij-hoeveel-kwh','5, 10 of 20 kWh?'),('kennisbank-stekkerbatterij-of-thuisbatterij','Stekker of vast?'),('kennisbank-thuisbatterij-aanmelden','Aanmelden')])+'</p>'
    t=t.replace('<div class="x-act"><a class="btn btn-cta" href="{{U}}/thuisbatterij/">Meer over thuisbatterijen</a>',more+'<div class="x-act"><a class="btn btn-cta" href="{{U}}/thuisbatterij/">Meer over thuisbatterijen</a>',1)
open(p,'w').write(t)
open(C+'manifest.json','w').write(json.dumps(man,ensure_ascii=False,indent=1))
print('klaar')
