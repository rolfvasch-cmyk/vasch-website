"""Strikte SEO-meting per pagina (15 checks, zelfde als het Laadpuntsnel-rapport), lokaal op content/ + manifest.
Zoekwoord moet als exacte woordgroep voorkomen (hoofdletters, accenten, leestekens en koppeltekens tellen niet).
Gebruik: python3 tools/seo_audit.py [--json uit.json] [--toon slug]"""
import json, os, re, sys, unicodedata
C = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content')
m = json.load(open(os.path.join(C, 'manifest.json'), encoding='utf-8'))
HDR = open(os.path.join(C, '_header.html'), encoding='utf-8').read()
NOINDEX = {'bedankt'}  # plus alles wat op -concept eindigt (zie filter hieronder)
def norm(s):
    s = unicodedata.normalize('NFD', s or '').encode('ascii', 'ignore').decode().lower()
    return ' ' + ' '.join(re.sub(r'[^a-z0-9]+', ' ', s).split()) + ' '
def has(txt, kw): return norm(kw).strip() and norm(kw) in norm(txt)
def text(h):
    h = re.sub(r'<(script|style|svg|template|noscript)\b.*?</\1>', ' ', h, flags=re.S | re.I)
    h = re.sub(r'<[^>]+>', ' ', h); h = re.sub(r'&nbsp;|&#160;', ' ', h)
    return ' '.join(h.split())
def audit(s):
    p = m[s]; kw = p.get('focus', ''); h = open(os.path.join(C, (s or 'index') + '.html'), encoding='utf-8').read()
    t, d = p.get('title', ''), p.get('desc', '')
    h1 = [text(x) for x in re.findall(r'<h1\b[^>]*>(.*?)</h1>', h, re.S)]
    h2 = [text(x) for x in re.findall(r'<h2\b[^>]*>(.*?)</h2>', h, re.S)]
    imgs = re.findall(r'<img\b[^>]*>', h) + re.findall(r'<img\b[^>]*>', HDR)
    alts = [(re.search(r'\balt="([^"]*)"', i) or [None, None])[1] for i in imgs]
    words = text(h).split()
    c = {'kTitle': has(t, kw), 'kDesc': has(d, kw), 'kH1': any(has(x, kw) for x in h1), 'kFirst': has(' '.join(words[:100]), kw),
         'kH2': any(has(x, kw) for x in h2), 'kAlt': any(has(a or '', kw) for a in alts),
         'tLen': 30 <= len(t) <= 60, 'dLen': 70 <= len(d) <= 155, 'oneH1': len(h1) == 1, 'w300': len(words) >= 300,
         'allAlt': all(a and a.strip() for a in alts), 'canon': not (s in NOINDEX or s.endswith('-concept')), 'index': not (s in NOINDEX or s.endswith('-concept')), 'ld': bool(p.get('ld')), 'og': True}
    ok = sum(c.values())
    return {'s': s, 'kw': kw, 'score': round(ok / 15 * 100), 'fail': [k for k, v in c.items() if not v], 't': t, 'd': d, 'h1': ' / '.join(h1), 'h2': h2[:6], 'w': len(words), 'tl': len(t), 'dl': len(d)}
if __name__ == '__main__':
    res = [audit(s) for s in m]
    if '--toon' in sys.argv:
        s = sys.argv[sys.argv.index('--toon') + 1]; print(json.dumps(audit(s), ensure_ascii=False, indent=1)); sys.exit()
    if '--json' in sys.argv: json.dump(res, open(sys.argv[sys.argv.index('--json') + 1], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    from collections import Counter
    sc = [r['score'] for r in res if not (r['s'] in NOINDEX or r['s'].endswith('-concept'))]
    print('pagina\'s', len(sc), 'gemiddeld', round(sum(sc) / len(sc)), '100%:', sum(1 for x in sc if x == 100))
    print(Counter(f for r in res if not (r['s'] in NOINDEX or r['s'].endswith('-concept')) for f in r['fail']).most_common())
