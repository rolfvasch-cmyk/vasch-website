"""6 overlappende artikelen samenvoegen (Rolf akkoord 13 dec): 301 naar de sterkere pagina, links omzetten.
Idempotent. Draai daarna vasch_motion_sitemap.py (sitemap-pagina)."""
import json, re, os, glob
C = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content')
GO = {'kennisbank-storing-buiten-kantoortijd': 'storingen',
      'kennisbank-stroomstoring-netbeheerder': 'kennisbank-stroomstoring-wat-te-doen',
      'kennisbank-buitenverlichting': 'tuinverlichting-aanleggen',
      'kennisbank-vermogen-berekenen': 'ampere-berekenen',
      'kennisbank-hoeveel-groepen-woning': 'groepen-berekenen',
      'kennisbank-elektra-oud-huis': 'kennisbank-elektra-renovatie-bewoond'}
mf = os.path.join(C, 'manifest.json'); m = json.load(open(mf, encoding='utf-8'))
rp = os.path.join(C, 'redirects.json'); rd = json.load(open(rp, encoding='utf-8'))
for old, new in GO.items():
    m.pop(old, None); rd[old] = new
    f = os.path.join(C, old + '.html')
    if os.path.exists(f): os.remove(f)
json.dump(m, open(mf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(rp, 'w', encoding='utf-8').write('{\n' + ',\n'.join(f'{json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}' for k, v in rd.items()) + '\n}\n')
A = re.compile(r'<a\b[^>]*href="\{\{U\}\}/([a-z0-9-]+)/"[^>]*>.*?</a>', re.S)
for f in glob.glob(os.path.join(C, '*.html')):
    slug = os.path.basename(f)[:-5]
    if slug == 'sitemap': continue
    t = open(f, encoding='utf-8').read(); t0 = t
    def fix(mt):
        tgt = mt.group(1)
        if tgt not in GO: return mt.group(0)
        new = GO[tgt]; tag = mt.group(0)
        card = re.match(r'<a\b[^>]*class="[^"]*(x-card|kb-c|rel)', tag)
        if slug == 'kennisbank' or (card and (slug == new or f'href="{{{{U}}}}/{new}/"' in t)):
            return ''  # kaart weg: staat al elders of is de pagina zelf
        if slug == new:
            return re.sub(r'<[^>]+>', '', tag)  # geen link naar zichzelf
        return tag.replace(f'href="{{{{U}}}}/{tgt}/"', f'href="{{{{U}}}}/{new}/"')
    t = A.sub(fix, t)
    if t != t0: open(f, 'w', encoding='utf-8').write(t); print('links', slug)
print('ok', len(m))
