"""Reviewcijfer en -aantal als placeholders ({{RV_S}}, {{RV_N}}) zodat ze automatisch meegaan met Google (vasch_rv_fill in PHP).
Idempotent. Backups *_voor_rvph.html"""
import os, glob, shutil, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); S = os.path.join(R, 'vasch-site'); B = os.path.join(R, 'tools', 'backup')
n = 0
for p in glob.glob(os.path.join(S, 'content', '*.html')):
    s = open(p, encoding='utf-8').read(); o = s
    s = s.replace('<b>5,0</b>', '<b>{{RV_S}}</b>')
    s = s.replace('</span> 5,0 uit 12 Google-reviews', '</span> {{RV_S}} uit {{RV_N}} Google-reviews')
    s = re.sub(r'uit 12 (Google-reviews|reviews van klanten)', r'uit {{RV_N}} \1', s)
    if s != o:
        d = os.path.join(B, os.path.basename(p)[:-5] + '_voor_rvph.html')
        if not os.path.exists(d): shutil.copy(p, d)
        open(p, 'w', encoding='utf-8').write(s); n += 1
for t in ['hx_v1.py', 'rv2_v1.py']:
    p = os.path.join(R, 'tools', t); s = open(p, encoding='utf-8').read()
    s = s.replace('<b>5,0</b> uit 12 Google-reviews', '<b>{{RV_S}}</b> uit {{RV_N}} Google-reviews')
    open(p, 'w', encoding='utf-8').write(s)
print('pagina\'s met placeholders:', n)
