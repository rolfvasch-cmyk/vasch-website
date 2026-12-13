# Thuisbatterij terug naar 9 pagina's (keuze Rolf 13 dec). Draai als LAATSTE builder. Idempotent.
import json,os,re,glob
C=os.path.join(os.path.dirname(__file__),'..','vasch-site','content')
TB='thuisbatterij';AM='thuisbatterij-amersfoort';TV='thuisbatterij-terugverdientijd-berekenen'
DY='thuisbatterij-dynamisch-contract-berekenen';SU='kennisbank-thuisbatterij-subsidie'
SA='kennisbank-salderen-stopt-thuisbatterij';KW='kennisbank-thuisbatterij-hoeveel-kwh'
GO={'thuisbatterij-berekenen':TV,
 **{f'thuisbatterij-{t}':AM for t in 'baarn hilversum leusden nijkerk soest utrecht veenendaal zeist'.split()},
 'kennisbank-subsidie-thuisbatterij-amersfoort-utrecht':SU,'kennisbank-thuisbatterij-aanmelden':TB,
 'kennisbank-terugleverkosten-2027':SA,'kennisbank-thuisbatterij-terugverdientijd':TV,
 'kennisbank-thuisbatterij-dynamisch-contract':DY,'kennisbank-thuisbatterij-zonder-zonnepanelen':DY,
 'kennisbank-thuisbatterij-met-zonnepanelen':KW,'kennisbank-thuisbatterij-noodstroom':TB,
 'kennisbank-thuisbatterij-hoe-werkt-het':TB,'kennisbank-thuisbatterij-voor-en-nadelen':TB,
 'kennisbank-thuisbatterij-waar-plaatsen':TB,'kennisbank-thuisbatterij-zelf-installeren':TB,
 'kennisbank-stekkerbatterij-of-thuisbatterij':TB,
 **{f'kennisbank-{b}-thuisbatterij':TB for b in 'dyness enphase pylontech solis'.split()}}
M=os.path.join(C,'manifest.json');R=os.path.join(C,'redirects.json')
m=json.load(open(M,encoding='utf-8'));r=json.load(open(R,encoding='utf-8'))
for k in GO:
    m.pop(k,None);p=os.path.join(C,k+'.html')
    if os.path.exists(p):os.remove(p)
r.update(GO)
for k in [k for k in r if k in m]: r.pop(k)          # nooit een bestaande pagina wegsturen (o.a. kookgroep-aanleggen)
alt='|'.join(sorted(map(re.escape,GO),key=len,reverse=True))
H=r'href="\{\{U\}\}/('+alt+r')/(#[^"]*)?"'
def fix(s):
    s=re.sub(r'<li[^>]*>\s*<a [^>]*'+H+r'[^>]*>.*?</a>\s*</li>','',s,flags=re.S)       # menu/footer-items weg
    s=re.sub(r'(<div class="x-chips">)(.*?)(</div>)',lambda x:x[1]+re.sub(r'<a [^>]*'+H+r'[^>]*>.*?</a>','',x[2],flags=re.S)+x[3],s,flags=re.S)  # chips weg
    s=re.sub(r'<a class="(?:tbt-card|tbx-st|ad-t|kb-c|kb-card)[^"]*"[^>]*'+H+r'[^>]*>.*?</a>','',s,flags=re.S)
    return re.sub(H,lambda x:f'href="{{{{U}}}}/{GO[x[1]]}/"'.replace(f'{{{{U}}}}/'+TB+'/','{{U}}/'+TB+'/'),s)   # tekstlinks omzetten
n=0
for f in glob.glob(os.path.join(C,'*.html')):
    s=open(f,encoding='utf-8').read();t=fix(s)
    if t!=s:open(f,'w',encoding='utf-8').write(t);n+=1
for k,e in m.items():
    for f in ('ld','desc'):
        if isinstance(e.get(f),str):e[f]=re.sub(r'\{\{U\}\}/('+alt+r')/',lambda x:'{{U}}/'+GO[x[1]]+'/',e[f])
json.dump(m,open(M,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(r,open(R,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
print('pagina\'s over thuisbatterij:',len([k for k in m if 'thuisbatterij' in k or 'salderen' in k]),'| bestanden aangepast:',n)
# zelfverwijzingen ("Lees <a>...</a>.") op de pagina zelf weghalen
for f in glob.glob(os.path.join(C,'*.html')):
    k=os.path.basename(f)[:-5];s=open(f,encoding='utf-8').read()
    t=re.sub(r'\s*Lees <a href="\{\{U\}\}/'+re.escape(k)+r'/"[^>]*>[^<]*</a>\.','',s)
    t=re.sub(r'<a href="\{\{U\}\}/'+re.escape(k)+r'/"[^>]*>([^<]*)</a>',r'\1',t)
    if t!=s:open(f,'w',encoding='utf-8').write(t);print('zelflinks weg:',k)
# oude 'welke batterij past'-link (was /thuisbatterij-berekenen/) is nu dubbel met terugverdientijd
for f in glob.glob(os.path.join(C,'*.html')):
    s=open(f,encoding='utf-8').read()
    t=re.sub(r'<a href="\{\{U\}\}/'+TV+r'/"[^>]*>Rekentool: welke batterij past\?</a>','',s)
    if t!=s:open(f,'w',encoding='utf-8').write(t);print('dubbele menulink weg:',os.path.basename(f))
# homepage-toolblok: knop 'Welke batterij past?' wijst nu ook naar terugverdientijd -> weg
f=os.path.join(C,'index.html');s=open(f,encoding='utf-8').read()
t=re.sub(r'<a href="\{\{U\}\}/'+TV+r'/"><span>(?:(?!</a>).)*?</span>Welke batterij past\?</a>','',s,flags=re.S)
if t!=s:open(f,'w',encoding='utf-8').write(t);print('homepage dubbele toolknop weg')
# 3 toolknoppen: op smal scherm onder elkaar
f=os.path.join(C,'..','assets','style.css');s=open(f,encoding='utf-8').read()
if '/* tbh3 */' not in s:open(f,'a',encoding='utf-8').write('\n/* tbh3 */@media(max-width:600px){.tbh-tools>div{grid-template-columns:1fr}}\n');print('css tbh3')
