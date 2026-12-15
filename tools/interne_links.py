"""Zwak gelinkte pagina's (2-3 interne links) extra links geven vanuit 'Ook interessant' op verwante dienstpagina's. Idempotent."""
import json,os,re
C=os.path.join(os.path.dirname(__file__),'..','vasch-site','content')
m=json.load(open(os.path.join(C,'manifest.json'),encoding='utf-8'))
SVG='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
L={'aardlekschakelaar-vervangen':['stopcontacten','groepenkast-uitbreiden'],
   'aardpen-slaan':['groepenkast-uitbreiden','nieuwbouw-renovatie','3-fase-aansluiting'],
   'elektrische-vloerverwarming-aanleggen':['elektrotechnische-installaties','groepenkast-uitbreiden'],
   'kennisbank-afzuigkap-aansluiten':['keuken-elektra-aanleggen','inductiekookplaat-aansluiten'],
   'kennisbank-oven-eigen-groep':['keuken-elektra-aanleggen','inductiekookplaat-aansluiten'],
   'kennisbank-groepenkast-merk':['groepenkast-vervangen','groepenkast-uitbreiden'],
   'kennisbank-groepenkast-zelf-vervangen':['groepenkast-vervangen'],
   'kennisbank-kabelkleuren':['stopcontacten','verlichting'],
   'kennisbank-storing-bedrijf-stilstand':['bedrijfsinstallaties','beheer-onderhoud','nen-3140-inspectie'],
   'kennisbank-elektra-nieuwbouw-meerwerk':['nieuwbouw-renovatie','elektrotechnische-installaties'],
   'kennisbank-huurwoning-elektra':['elektrotechnische-installaties','beveiliging'],
   'kennisbank-water-en-elektra':['leidingwerk-keuken-verleggen','keuken-elektra-aanleggen'],
   'kennisbank-elektrische-boiler':['leidingwerk-keuken-verleggen','3-fase-aansluiting']}
def naam(s):
    h=open(os.path.join(C,s+'.html'),encoding='utf-8').read()
    t=re.search(r'<h1[^>]*>(.*?)</h1>',h,re.S)
    t=re.sub(r'<[^>]+>','',t.group(1)).strip() if t else m[s]['title'].split(' | ')[0]
    t=re.sub(r'\s+',' ',t).split(':')[0]
    return t[:60]
n=0
for doel,bronnen in L.items():
    assert doel in m,doel
    for b in bronnen:
        p=os.path.join(C,b+'.html');h=open(p,encoding='utf-8').read()
        i=h.find('>Ook interessant</h2>');assert i>0,b
        j=h.find('</div>',h.find('x-rows',i))
        blok=h[i:j]
        if f'/{doel}/"' in blok: continue
        row=f'<a class="x-row" href="{{{{U}}}}/{doel}/"><b>{naam(doel)}</b><span></span>{SVG}</a>'
        k=blok.find('<a class="x-row" href="{{U}}/elektricien-')
        pos=i+(k if k>=0 else len(blok))
        h=h[:pos]+row+h[pos:];open(p,'w',encoding='utf-8').write(h);n+=1
print('links toegevoegd:',n)
