import json,re,sys
sys.path.insert(0,'/home/claude/tools'); import importlib; A=importlib.import_module(sys.argv[1]).A
C='/home/claude/vasch-website/vasch-site/content/'
ARROW='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
man=json.loads(open(C+'manifest.json').read())
def strip(h): return re.sub(r'\s+',' ',re.sub('<[^>]+>','',h)).strip()
for slug,d in A.items():
    key='kennisbank-'+slug; f=C+key+'.html'; t=open(f).read()
    # lead
    t=re.sub(r'<p class="lo-lead">.*?</p>',lambda m:f'<p class="lo-lead">{d["lead"]}</p>',t,count=1,flags=re.S)
    toc='<ol>'+''.join(f'<li><a href="#{i}">{h}</a></li>' for i,h,_ in d['secs'])+'</ol>'
    t=re.sub(r'(<aside class="lf-toc"><p>In dit artikel</p>)<ol>.*?</ol>',lambda m:m.group(1)+toc,t,count=1,flags=re.S)
    body=''.join(f'<h2 id="{i}">{h}</h2>{html}' for i,h,html in d['secs'])
    h1=re.search(r'<h1>(.*?)</h1>',t).group(1)
    fh=re.search(r'</article>',t)
    art_start=t.find('<article class="lf-a">')+len('<article class="lf-a">')
    faq_h=re.search(r'<h2>([^<]*)</h2><div class="x-faq">',t[art_start:]).group(1)
    faq=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in d['faq'])
    rel='<div class="kb-rel"><p class="mm-h">Lees ook over onze diensten</p><div class="x-rows x-rows--1">'+''.join(f'<a class="x-row" href="{{{{U}}}}/{s}/"><b>{b}</b><span>{sm}</span>{ARROW}</a>' for s,b,sm in d['rel'])+'</div></div>'
    new_art=body+f'\n<h2>{faq_h}</h2><div class="x-faq">{faq}</div>\n{rel}\n'
    end=t.find('</article>',art_start)
    t=t[:art_start]+new_art+t[end:]
    open(f,'w').write(t)
    ld=json.loads(man[key]['ld'])
    for g in ld['@graph']:
        if g['@type']=='FAQPage':
            g['mainEntity']=[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':strip(a)}} for q,a in d['faq']]
        if g['@type']=='Article':
            g['dateModified']='2026-12-06'
    man[key]['ld']=json.dumps(ld,ensure_ascii=False)
    print(key, len(strip(new_art).split()))
open(C+'manifest.json','w').write(json.dumps(man,ensure_ascii=False,indent=0))
