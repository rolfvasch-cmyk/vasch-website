"""22 dec 15:39: veelgestelde vragen van de samengevoegde keukenpagina's weer als FAQPage-schema op de pagina waar ze nu staan.
Alleen vragen die echt zichtbaar op die pagina staan (in het uitklapblok). Idempotent."""
import os, re, json, html
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); C = os.path.join(R, 'vasch-site', 'content')
PAIRS = {'keuken-voorbereiden': ['elektra', 'water-en-afvoer'], 'inductiekookplaat-aansluiten': ['kookgroep'], 'keuken-voorbereiden-amersfoort': ['inductie']}
def txt(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()
def norm(q): return re.sub(r'[^a-z0-9]+', ' ', txt(q).lower()).strip()
M = os.path.join(C, 'manifest.json'); m = json.load(open(M, encoding='utf-8')); n = 0
for page, ids in PAIRS.items():
    s = open(os.path.join(C, page + '.html'), encoding='utf-8').read()
    ld = json.loads(m[page]['ld']); g = ld['@graph']
    faq = next(i for i in g if i.get('@type') == 'FAQPage')
    seen = set(); faq['mainEntity'] = [q for q in faq['mainEntity'] if not (norm(q['name']) in seen or seen.add(norm(q['name'])))]
    have = set(seen)
    for id_ in ids:
        a = s.index(f'id="{id_}"'); b = s.index('</section>', a)
        for q, ans in re.findall(r'<details><summary>(.*?)</summary>(.*?)</details>', s[a:b], re.S):
            if norm(q) in have or not txt(ans): continue
            faq['mainEntity'].append({'@type': 'Question', 'name': txt(q), 'acceptedAnswer': {'@type': 'Answer', 'text': txt(ans)}}); have.add(norm(q)); n += 1
    m[page]['ld'] = json.dumps(ld, ensure_ascii=False)
json.dump(m, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('vragen toegevoegd', n, {p: len(next(i for i in json.loads(m[p]['ld'])['@graph'] if i.get('@type') == 'FAQPage')['mainEntity']) for p in PAIRS})
