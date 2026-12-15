"""Echte wijzigingsdatum per pagina voor sitemap <lastmod>.
Hash = zichtbare tekst + links + title/desc (geen opmaak), zodat alleen inhoudelijke wijzigingen tellen.
content/lastmod.json = {slug: {"h": hash, "d": "YYYY-MM-DD"}}. Bij --init wordt de datum uit git afgeleid
(oudste commit met dezelfde hash). Daarna: nieuwe hash => datum vandaag. Wordt door repack.py aangeroepen."""
import datetime,hashlib,json,os,re,subprocess,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');C=os.path.join(R,'vasch-site','content')
LM=os.path.join(C,'lastmod.json')
def norm(html,meta):
    html=re.sub(r'<(script|style)\b.*?</\1>','',html,flags=re.S|re.I)
    links=' '.join(sorted(set(re.findall(r'href="([^"]+)"',html))))
    txt=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',html)).strip()
    return hashlib.md5((meta+'\n'+txt+'\n'+links).encode()).hexdigest()[:12]
def meta(e): return (e or {}).get('title','')+'|'+(e or {}).get('desc','')
def git(*a): return subprocess.run(['git','-C',R]+list(a),capture_output=True,text=True).stdout
m=json.load(open(os.path.join(C,'manifest.json'),encoding='utf-8'))
old=json.load(open(LM)) if os.path.exists(LM) else {}
today=datetime.date.today().isoformat();out={};nieuw=[]
init='--init' in sys.argv
for s,e in m.items():
    f=(s or 'index')+'.html';p=os.path.join(C,f)
    if not os.path.exists(p): continue
    h=norm(open(p,encoding='utf-8').read(),meta(e))
    if s in old and old[s]['h']==h: out[s]=old[s];continue
    d=today
    if init:
        rel='vasch-site/content/'+f
        for line in git('log','--format=%H %cs','--',rel).split('\n'):
            if not line: continue
            c,cd=line.split()
            try:
                src=git('show',f'{c}:{rel}');mf=json.loads(git('show',f'{c}:vasch-site/content/manifest.json') or '{}')
            except Exception: break
            if not src or norm(src,meta(mf.get(s)))!=h: break
            d=cd
    elif s in old: nieuw.append(s)
    out[s]={'h':h,'d':d}
json.dump(out,open(LM,'w'),indent=0,sort_keys=True)
print('lastmod:',len(out),'paginas, gewijzigd vandaag:',len(nieuw),nieuw[:12])
