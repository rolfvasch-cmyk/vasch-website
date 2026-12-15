"""Technische punten 15 dec: width/height op alle <img>, keurmerken PNG->WebP. Idempotent."""
import re,glob,os
from PIL import Image
B=os.path.join(os.path.dirname(__file__),'..','vasch-site')
A=os.path.join(B,'assets')
# 1) keurmerken naar webp
for p in glob.glob(os.path.join(A,'img','keur','*.png')):
    w=p[:-4]+'.webp'
    if not os.path.exists(w):
        im=Image.open(p); im.save(w,'WEBP',quality=90,method=6,lossless=im.mode in('RGBA','P','LA'))
def path(src):
    s=src.replace('{{T}}',A).split('?')[0]
    s=re.sub(r'^https?://vasch\.nl/wp-content/plugins/vasch-site/assets',A,s)
    return s if os.path.exists(s) else None
n=0;miss=set()
files=glob.glob(os.path.join(B,'content','*.html'))+glob.glob(os.path.join(B,'*.php'))+glob.glob(os.path.join(B,'includes','*.php'))
for f in files:
    h=open(f,encoding='utf-8').read(); o=h
    h=re.sub(r'(img/keur/[a-z0-9-]+)\.png',r'\1.webp',h)
    def fix(m):
        global n
        t=m.group(0)
        if re.search(r'\swidth=',t): return t
        s=re.search(r'src="([^"]+)"',t)
        if not s: return t
        p=path(s.group(1))
        if not p or p.endswith('.svg') and False: miss.add(s.group(1)); return t
        try:
            if p.endswith('.svg'):
                v=open(p).read(); vb=re.search(r'viewBox="[\d.\s-]*?([\d.]+)\s+([\d.]+)"',v)
                if not vb: miss.add(s.group(1)); return t
                w,hh=round(float(vb.group(1))),round(float(vb.group(2)))
            else: w,hh=Image.open(p).size
        except Exception: miss.add(s.group(1)); return t
        n+=1
        return t.replace('<img','<img width="%d" height="%d"'%(w,hh),1)
    h=re.sub(r'<img\b[^>]*>',fix,h)
    if h!=o: open(f,'w',encoding='utf-8').write(h)
print('maten toegevoegd:',n,'niet gevonden:',sorted(miss)[:10])
