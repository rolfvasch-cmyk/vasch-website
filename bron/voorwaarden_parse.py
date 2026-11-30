import re, html
SKIP = re.compile(r'^\s*(T 085|E info@|www\.vasch\.nl|Gebouwd op techniek|Gedreven door zekerheid|Algemene Voorwaarden\s*$|Onze spelregels|Algemene voorwaarden Van Asch Elektrotechniek(\s*B\.V\.)?\s*$|Laatst bijgewerkt)')
def parse(path):
    arts=[]; cur=None; item=None
    for raw in open(path, encoding='utf-8').read().replace('\f','\n').split('\n'):
        line=raw.rstrip()
        if not line.strip() or SKIP.match(line) or re.search(r'pagina \d+ uit \d+', line): continue
        t=line.strip().replace('ﬁ','fi').replace('ﬂ','fl')
        m=re.match(r'^Artikel (\d+)\s*[–-]?\s*(.*)$', t)
        if m:
            cur={'n':int(m.group(1)),'t':m.group(2).strip(),'items':[]}; arts.append(cur); item=None; continue
        if cur is None: continue
        m=re.match(r'^(\d+)\.\s+(.*)$', t)
        if m: item={'k':'n','v':m.group(1),'t':m.group(2),'sub':[]}; cur['items'].append(item); continue
        m=re.match(r'^([a-z])\.\s+(.*)$', t) or re.match(r'^[-–•]\s+(.*)$', t)
        if m and item is not None:
            item['sub'].append(m.group(m.lastindex)); continue
        if item is None:
            item={'k':'p','t':t,'sub':[]}; cur['items'].append(item); continue
        tgt=item['sub'] if item['sub'] else None
        def join(a,b):
            if a.endswith('-') and b[:1].islower(): return a[:-1]+b
            return a+' '+b
        if tgt is not None: tgt[-1]=join(tgt[-1],t)
        else: item['t']=join(item['t'],t)
    return arts
def to_html(arts):
    out=[]
    for a in arts:
        out.append(f'<h2 id="art{a["n"]}">Artikel {a["n"]} {html.escape(a["t"])}</h2>')
        ol=[]; 
        for it in a['items']:
            sub=''.join(f'<li>{html.escape(s)}</li>' for s in it['sub'])
            sub=f'<ul>{sub}</ul>' if sub else ''
            if it['k']=='p': 
                if ol: out.append('<ol>'+''.join(ol)+'</ol>'); ol=[]
                out.append(f'<p>{html.escape(it["t"])}</p>{sub}')
            else: ol.append(f'<li value="{it["v"]}">{html.escape(it["t"])}{sub}</li>')
        if ol: out.append('<ol>'+''.join(ol)+'</ol>')
    return '\n'.join(out)
if __name__=='__main__':
    a=parse('content/voorwaarden.txt'); print(len(a),[x['n'] for x in a]); print(sum(len(x['items']) for x in a))
    print(to_html(a)[:1500])
