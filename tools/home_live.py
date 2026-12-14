"""Concept-homepage (groot-bedrijf-ontwerp) wordt de echte homepage (Rolf 14 dec: 'pas alles aan').
Behoudt de SEO-inhoud van de oude homepage: wijkenkaart Amersfoort (wk-sec) en FAQ (met FAQPage-schema in manifest '').
/home-concept/ verdwijnt (301 naar /). Oude index bewaard in tools/backup/index_voor_concept.html.
Draai na home_concept.py. Idempotent: doet niets als index al page-hc is."""
import json, os, re, shutil
B = os.path.dirname(__file__); C = os.path.join(B, '..', 'vasch-site', 'content')
MP = os.path.join(C, 'manifest.json'); m = json.load(open(MP, encoding='utf-8'))
if m[''].get('bodycls', '') == 'page-hc':
    print('al live'); raise SystemExit
idx = open(os.path.join(C, 'index.html'), encoding='utf-8').read()
hc = open(os.path.join(C, 'home-concept.html'), encoding='utf-8').read()
os.makedirs(os.path.join(B, 'backup'), exist_ok=True)
shutil.copy(os.path.join(C, 'index.html'), os.path.join(B, 'backup', 'index_voor_concept.html'))

def section_at(h, start):
    """geeft (start,eind) van de <section> die op start begint (geneste sections meegeteld)"""
    d = 0
    for t in re.finditer(r'<(/?)section\b[^>]*>', h[start:]):
        d += -1 if t.group(1) else 1
        if d == 0: return start, start + t.end()
    raise ValueError

wk = idx.index('<section class="x-sec x-sec--stone wk-sec"'); a, b = section_at(idx, wk)
WK = idx[a:b]
fq = idx.index('<section class="x-sec x-sec--stone">', b); a2, b2 = section_at(idx, fq)
FAQ = idx[a2:b2]
assert 'Veelgestelde vragen' in FAQ and 'wk' in WK
# vervang het werkgebied-blok van het concept door wijkenkaart + FAQ
wg = hc.index('Werkgebied</p>') if 'Werkgebied</p>' in hc else hc.index('Elektricien in Amersfoort en Midden-Nederland')
s = hc.rfind('<section', 0, wg); s, e = section_at(hc, s)
new = hc[:s] + WK + '\n' + FAQ + hc[e:]
open(os.path.join(C, 'index.html'), 'w', encoding='utf-8').write(new)
m['']['bodycls'] = 'page-hc'
hcm = m.pop('home-concept', None)
if hcm and hcm.get('scripts'):
    m['']['scripts'] = sorted(set(m[''].get('scripts', []) + hcm['scripts']))
json.dump(m, open(MP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
p = os.path.join(C, 'home-concept.html')
if os.path.exists(p): os.remove(p)
RP = os.path.join(C, 'redirects.json'); r = json.load(open(RP, encoding='utf-8'))
if isinstance(r, dict): r['home-concept'] = ''
else: r.append({'from': '/home-concept/', 'to': '/'})
json.dump(r, open(RP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(new))
