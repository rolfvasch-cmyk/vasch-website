"""22 dec 20:10 (plan spoor 3: kennisbank met naam en datum). Zichtbare datum 'bijgewerkt op ...' in de auteursregel
van elk kennisbankartikel, gelijk aan dateModified in het schema. Artikelen die vandaag inhoudelijk zijn aangepast
(seo_plan_v1) krijgen 22 december 2026. Draaien NA seo_plan_v1. Idempotent."""
import os, json, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); C = os.path.join(R, 'vasch-site', 'content')
VANDAAG = '2026-12-22'
NU = {'kennisbank-hoofdschakelaar-meterkast', 'kennisbank-tussenmeter', 'kennisbank-afzuigkap-aansluiten', 'kennisbank-elektrische-schok',
      'kennisbank-koelkast-vriezer-groep', 'kennisbank-buitenstopcontact', 'kennisbank-rookmelders-verplicht', 'kennisbank-draaistoppen-vervangen',
      'kennisbank-meterkast-eisen', 'kennisbank-kortsluiting-herkennen'}  # laatste twee: seo_r3 (22 dec 22:30)
MND = ['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober', 'november', 'december']
M = os.path.join(C, 'manifest.json'); m = json.load(open(M, encoding='utf-8')); n = 0
for slug in sorted(k for k in m if k.startswith('kennisbank-')):
    p = os.path.join(C, slug + '.html')
    if not os.path.exists(p): continue
    ld = json.loads(m[slug]['ld']) if m[slug].get('ld') else None
    if not ld: continue
    art = next((x for x in ld.get('@graph', [ld]) if x.get('@type') == 'Article'), None)
    if not art: continue
    if slug in NU: art['dateModified'] = VANDAAG
    d = art.get('dateModified') or art.get('datePublished')
    if not d: continue
    m[slug]['ld'] = json.dumps(ld, ensure_ascii=False)
    y, mo, dd = d[:10].split('-'); txt = f'{int(dd)} {MND[int(mo) - 1]} {y}'
    h = open(p, encoding='utf-8').read()
    h = re.sub(r'<span class="kb-dt">.*?</span>', '', h)
    h2 = re.sub(r'(<p class="kb-by">.*?)(</p>)', lambda x: x.group(1) + f'<span class="kb-dt"> · bijgewerkt op <time datetime="{d[:10]}">{txt}</time></span>' + x.group(2), h, count=1, flags=re.S)
    if h2 != h: n += 1
    open(p, 'w', encoding='utf-8').write(h2)
json.dump(m, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('artikelen met datum:', n)
