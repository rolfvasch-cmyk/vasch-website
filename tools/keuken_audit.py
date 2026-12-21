"""Keukencheck (21 dec): extra strenge controle voor alle keukenpagina's, bovenop seo_audit2.py.
Per pagina: SEO-score 100, eigen woorden (dienst 1000, kennisbank 600, zonder keukencluster),
minimaal 10 interne links ernaartoe, hooguit 2 klikken van de homepage, FAQ in het schema
(diensten), link naar de offerte en de keuken-check. Gebruik: python3 tools/keuken_audit.py"""
import json, re, os, sys, glob, subprocess, collections
R = os.path.join(os.path.dirname(__file__), '..'); C = os.path.join(R, 'vasch-site', 'content')
KEY = r'keuken|kook|inductie|perilex|afzuig|vaatwas|oven|leidingwerk'
tmp = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'keuken_a2.json')
subprocess.run([sys.executable, os.path.join(R, 'tools', 'seo_audit2.py'), '--json', tmp], capture_output=True, cwd=R)
a2 = {r['s']: r for r in json.load(open(tmp))}
m = json.load(open(os.path.join(C, 'manifest.json'), encoding='utf-8'))
g = {}; inl = collections.Counter()
for f in glob.glob(os.path.join(C, '*.html')):
    s = os.path.basename(f)[:-5]; s = '' if s == 'index' else s
    L = set(re.findall(r'href="\{\{U\}\}/([a-z0-9-]*)/?"', open(f, encoding='utf-8').read())); g[s] = L
    for x in L:
        if x != s: inl[x] += 1
dep = {'': 0}; q = ['']
while q:
    u = q.pop(0)
    for v in g.get(u, ()):
        if v not in dep: dep[v] = dep[u] + 1; q.append(v)
rows = []
for s in sorted(x for x in m if re.search(KEY, x)):
    t = open(os.path.join(C, s + '.html'), encoding='utf-8').read(); r = a2[s]
    k = re.search(r'<!--kc-->.*?<!--/kc-->', t, re.S)
    eigen = r['w'] - (len(re.sub(r'<[^>]+>', ' ', k.group(0)).split()) if k else 0)
    dienst = r['kind'] in ('dienst', 'plaats')
    c = {'score100': r['score'] == 100,
         'woorden': eigen >= (1000 if dienst else 600 if r['kind'] == 'kb' else 300),
         'linksIn10': inl[s] >= 10,
         'diepte2': dep.get(s, 9) <= 2,
         'faqSchema': not dienst or 'FAQPage' in (m[s].get('ld') or ''),
         'offerte': '/offerte/' in t or 'tel:' in t,
         'keukenCheck': s == 'keuken-check' or '/keuken-check/' in t}
    fail = [k for k, v in c.items() if not v]
    rows.append((s, round(100 * sum(c.values()) / len(c)), eigen, inl[s], dep.get(s), fail))
for s, sc, w, i, d, f in rows:
    print(f'{sc:3} {s:42} woorden={w:5} links_in={i:3} diepte={d} {f if f else ""}')
ok = sum(1 for r in rows if r[1] == 100)
print(f'keukenpagina\'s: {len(rows)}, 100%: {ok}')
