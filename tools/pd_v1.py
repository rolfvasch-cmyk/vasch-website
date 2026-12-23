"""Plaatspagina's: uitklapbare 'dienst in <plaats>' sectie (vervangt 'Veel gevraagd in <plaats>'). Eerst alleen Leusden als voorbeeld."""
import re,shutil,os,sys
B=os.path.join(os.path.dirname(__file__),'..','vasch-site','content')
D={'leusden':('Leusden',[
 ('groepenkast-vervangen','Groepenkast vervangen in Leusden','Vervangen of uitbreiden','groepenkast',
  'In de oudere woningen in Leusden-Centrum is de groepenkast vaak nog de eerste, met weinig aardlekbeveiliging en geen ruimte voor extra groepen. Wij plaatsen een nieuwe kast met aardlekautomaten en ruimte voor inductie, een warmtepomp of een thuisbatterij. Meestal in één dag, met een nieuw groepenschema bij oplevering.'),
 ('keuken-voorbereiden','Keuken voorbereiden in Leusden','Sloop tot schilderwerk','keuken',
  'Wij maken uw keuken klaar voor montage: slopen, elektra, waterleiding, stucwerk en schilderwerk. Wij werken volgens de tekening van uw keukenleverancier, zodat elk aansluitpunt op de juiste plek zit.'),
 ('inductiekookplaat-aansluiten','Inductiekookplaat aansluiten in Leusden','Eigen kookgroep','kookgroep',
  'Een inductiekookplaat heeft een eigen kookgroep nodig, 1-fase of 2-fase. Is er geen ruimte meer in uw groepenkast, dan breiden wij die eerst uit.'),
 ('warmtepomp-aansluiten','Warmtepomp aansluiten in Leusden','Eigen groep, zo nodig zwaarder','elektra',
  'Een warmtepomp krijgt een eigen groep in de meterkast. Is uw aansluiting te licht, dan vragen wij bij Stedin een zwaardere aansluiting aan en passen wij de groepenkast daarop aan.'),
 ('thuisbatterij','Thuisbatterij in Leusden','Advies, plaatsing en aansluiting','duurzaam',
  'Wij adviseren over het juiste formaat, plaatsen de thuisbatterij en sluiten hem veilig aan op uw groepenkast en zonnepanelen.'),
 ('storingen','Storing in Leusden','24/7 bereikbaar','storing',
  'Valt de stroom uit of slaat de aardlekschakelaar steeds af? Onze storingsdienst is dag en nacht bereikbaar op 033 202 24 55. Wij zitten in Amersfoort, op een paar kilometer van Leusden.'),
])}
def sec(p,items):
    h=f'<section class="x-sec pd"><div class="c x-split">\n<div><h2>Onze diensten in {p}</h2><p class="pd-lead">Klik op een dienst voor meer uitleg.</p></div>\n<div class="pd-l">'
    for slug,t,sub,dn,txt in items:
        cta='<a class="pd-cta" href="tel:+31332022455">Bel 033 202 24 55</a>' if dn=='storing' else f'<a class="pd-cta" href="{{{{U}}}}/offerte/?dienst={dn}">Offerte aanvragen</a>'
        h+=f'<details class="pd-i"><summary><h3>{t}</h3><span>{sub}</span></summary><div class="pd-b"><p>{txt}</p><p class="pd-a">{cta}<a href="{{{{U}}}}/{slug}/">Meer over {t.split(" in ")[0].lower()}</a></p></div></details>'
    return h+'</div></div></section>'
for k,(p,items) in D.items():
    f=os.path.join(B,f'elektricien-{k}.html'); s=open(f).read()
    if 'class="x-sec pd"' in s: print('al gedaan',k); continue
    bk=os.path.join(os.path.dirname(__file__),'backup',f'elektricien-{k}_voor_pd.html'); shutil.copy(f,bk)
    i=s.index(f'<h2>Veel gevraagd in {p}</h2>'); a=s.rfind('<section',0,i); b=s.index('</section>',i)+10
    s=s[:a]+sec(p,items)+s[b:]; open(f,'w').write(s); print('ok',k)
