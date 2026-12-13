# Dienstpagina's: auteur + bijgewerkt-datum, gratis fotocheck, extra FAQ groepenkast (n.a.v. Louwmans). Idempotent.
import json,os,re,glob
C=os.path.join(os.path.dirname(__file__),'..','vasch-site','content');A=os.path.join(C,'..','assets')
DATUM='13 december 2026';ISO='2026-12-13'
FOTO=os.path.exists(os.path.join(A,'img','rolf.webp'))
AV=('<img src="{{T}}/img/rolf.webp" alt="Rolf van Asch" width="40" height="40" loading="lazy">' if FOTO else '<span aria-hidden="true">RvA</span>')
BY=(f'<p class="dp-by" data-dpby><span class="dp-by-a">{AV}</span><span>Gecontroleerd door <a href="{{{{U}}}}/over-ons/">Rolf van Asch</a>, eigenaar Van Asch Elektrotechniek'
    f'<br><small>Bijgewerkt <time datetime="{ISO}">{DATUM}</time> · NEN 1010 en VCA</small></span></p>')
FC={'groepenkast-vervangen':'groepenkast','groepenkast-uitbreiden':'groepenkast','3-fase-aansluiting':'groepenkast','aardlekschakelaar-vervangen':'groepenkast',
    'meterkast-verplaatsen':'groepenkast','kookgroep-aanleggen':'keuken','inductiekookplaat-aansluiten':'keuken','aardpen-slaan':'groepenkast'}
def fcheck(d):
    return ('<section class="x-sec dp-fc" data-dpfc><div class="c"><div class="dp-fc-in">'
     '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h3l2-3h6l2 3h3v12H4z"/><circle cx="12" cy="13" r="4"/></svg>'
     '<div><h2>Gratis meterkastcheck via foto</h2><p>Maak een foto van uw groepenkast en stuur die mee. Wij kijken gratis mee en zeggen eerlijk wat er nodig is. Is uw kast nog in orde, dan hoort u dat ook.</p></div>'
     f'<div class="dp-fc-b"><a class="btn btn-cta" href="{{{{U}}}}/offerte/?dienst={d}&amp;bron=fotocheck">Foto uploaden</a>'
     '<a class="btn btn-line" href="https://wa.me/31639246625?text=Hallo%2C%20hierbij%20een%20foto%20van%20mijn%20groepenkast.">Via WhatsApp</a></div>'
     '</div></div></section>')
QA=[("Wat staat er in de offerte?","Een vaste prijs met alles erin: de nieuwe groepenkast, aardlekautomaten en materiaal, het werk, het afvoeren van de oude kast en het doormeten na afloop. U ziet vooraf wat het kost; meerwerk alleen na overleg."),
    ("Moet ik mijn energieleverancier inlichten?","Nee. Uw energieleverancier heeft niets met de groepenkast te maken. Alleen als de aansluiting zelf verandert, zoals bij 3-fase of verzwaren, regelen wij dat met de netbeheerder.")]
M=os.path.join(C,'manifest.json');m=json.load(open(M,encoding='utf-8'));nb=nf=0
for f in glob.glob(os.path.join(C,'*.html')):
    k=os.path.basename(f)[:-5];s=open(f,encoding='utf-8').read();o=s
    if '/diensten/">Diensten</a>' in s and '<section class="x-hero"' in s:
        s=re.sub(r'<p class="dp-by" data-dpby>.*?</p>','',s,flags=re.S)
        s=re.sub(r'(<div class="x-act">.*?</div>)',lambda x:x[1]+BY,s,count=1,flags=re.S);nb+=1
    if k in FC and 'data-dpfc' not in s:
        i=s.find('<section class="rv-mini">')
        if i<0:i=s.find('<section class="x-cta">')
        s=s[:i]+fcheck(FC[k])+s[i:];nf+=1
    if k=='groepenkast-vervangen' and QA[0][0] not in s:
        s=s.replace('<div class="x-faq">',('<div class="x-faq">'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in QA)),1)
        d=json.loads(m[k]['ld']);g=d['@graph'] if isinstance(d,dict) else d
        [x for x in g if x.get('@type')=='FAQPage'][0]['mainEntity'][:0]=[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in QA]
        m[k]['ld']=json.dumps(d,ensure_ascii=False)
    if s!=o:open(f,'w',encoding='utf-8').write(s)
json.dump(m,open(M,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
css=os.path.join(A,'style.css');t=open(css,encoding='utf-8').read()
if '/* dptrust */' not in t:
    open(css,'a',encoding='utf-8').write('\n/* dptrust */.dp-by{display:flex;align-items:center;gap:10px;margin:16px 0 0;font-size:13.5px;line-height:1.4;color:var(--ink)}.dp-by a{color:inherit;font-weight:700}.dp-by small{color:#5b6660;font-size:12.5px}'
    '.dp-by-a{flex:none;width:40px;height:40px;border-radius:50%;overflow:hidden;display:grid;place-items:center;background:#0b3d2c;color:#f2b200;font-weight:800;font-size:12px}.dp-by-a img{width:100%;height:100%;object-fit:cover}'
    '.dp-fc{padding-top:0}.dp-fc-in{display:grid;grid-template-columns:auto 1fr auto;gap:18px;align-items:center;padding:22px 24px;border-radius:16px;background:#fff7d6;border:1px solid #f2d36b}'
    '.dp-fc-in>svg{width:44px;height:44px;fill:none;stroke:#0b3d2c;stroke-width:1.8;stroke-linejoin:round}.dp-fc h2{font-size:20px;margin:0 0 4px}.dp-fc p{margin:0}.dp-fc-b{display:flex;gap:8px;flex-wrap:wrap}'
    '@media(max-width:760px){.dp-fc-in{grid-template-columns:1fr}.dp-fc-in>svg{display:none}.dp-fc-b .btn{flex:1;justify-content:center}}\n')
print('byline',nb,'fotocheck',nf)
