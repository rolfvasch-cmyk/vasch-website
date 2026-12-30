"""FAQPage in manifest gelijk maken aan de zichtbare FAQ-vragen (details/summary/h3.fq) van een pagina."""
import re, json, sys, os, html
C = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content') + '/'
m = json.load(open(C + 'manifest.json'))
for slug in sys.argv[1:]:
    s = open(C + (slug or 'index') + '.html').read()
    qa = []
    for q, a in re.findall(r'<details><summary><h3 class="fq">([^<]+)</h3></summary>(.*?)</details>', s, re.S):
        t = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', a))).strip().replace(' .', '.').replace(' ,', ',')
        qa.append({'@type': 'Question', 'name': html.unescape(q), 'acceptedAnswer': {'@type': 'Answer', 'text': t}})
    ld = json.loads(m[slug]['ld']) if m[slug].get('ld') else {'@context': 'https://schema.org', '@graph': []}
    g = ld.setdefault('@graph', [])
    g[:] = [x for x in g if x.get('@type') != 'FAQPage']
    if qa: g.append({'@type': 'FAQPage', 'mainEntity': qa})
    m[slug]['ld'] = json.dumps(ld, ensure_ascii=False)
    print(slug, len(qa))
json.dump(m, open(C + 'manifest.json', 'w'), ensure_ascii=False, indent=1)
