# Auteursregel + auteurskaart + Person-auteur in schema voor alle kennisbankartikelen (idempotent)
import json,re,glob
C='/home/claude/vasch-website/vasch-site/content/'
man=json.load(open(C+'manifest.json'))
BY='<p class="kb-by">Door <a href="{{U}}/over-ons/#rolf">Rolf van Asch</a>, eigenaar van Van Asch Elektrotechniek</p>'
CARD='<div class="kb-auth"><span class="kb-auth-i" aria-hidden="true">RvA</span><div><p class="kb-auth-n">Geschreven door Rolf van Asch</p><p>Eigenaar van Van Asch Elektrotechniek in Amersfoort. Wij werken volgens NEN 1010 en NEN 3140 en zijn VCA-gecertificeerd. Dit artikel is gebaseerd op wat wij dagelijks bij klanten in Amersfoort en omgeving tegenkomen. <a href="{{U}}/over-ons/">Meer over ons</a></p></div></div>'
for f in sorted(glob.glob(C+'kennisbank-*.html')):
    k=f.split('/')[-1][:-5]; t=open(f).read()
    if 'kb-by' not in t: t=re.sub(r'(<p class="lo-lead">.*?</p>)',lambda m:m.group(1)+'\n'+BY,t,count=1,flags=re.S)
    if 'kb-auth' not in t:
        i=t.find('<div class="kb-rel">')
        if i<0: i=t.find('</article>')
        t=t[:i]+CARD+'\n'+t[i:]
    open(f,'w').write(t)
    ld=json.loads(man[k]['ld'])
    for g in ld['@graph']:
        if g['@type']=='Article': g['author']={"@type":"Person","@id":"{{U}}/over-ons/#rolf","name":"Rolf van Asch","url":"{{U}}/over-ons/"}
    man[k]['ld']=json.dumps(ld,ensure_ascii=False)
open(C+'manifest.json','w').write(json.dumps(man,ensure_ascii=False,indent=0))
print('ok')
