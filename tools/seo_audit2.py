"""Strengere SEO-meting (v2), bovenop tools/seo_audit.py (15 checks).
Extra checks per pagina:
  uTitle  titel uniek op de site            uDesc   omschrijving uniek
  uFocus  hoofdzoekwoord maar op 1 pagina   kSlug   zoekwoord (of kern ervan) in de URL
  wMin    genoeg woorden (dienst/plaats 700, kennisbank 500, overig 300)
  h2x3    minstens 3 tussenkoppen (H2)      linksIn minstens 3 tekstlinks vanaf andere pagina's (menu/footer tellen niet)
  linksOut minstens 3 interne tekstlinks    cta     belknop of offertelink op de pagina
  faq     FAQ-schema op dienst- en plaatspagina's
  uniek   tekst lijkt voor minder dan 70% op een andere pagina
Gebruik: python3 tools/seo_audit2.py [--json uit.json] [--fails]"""
import json, os, re, sys, collections, difflib
sys.path.insert(0, os.path.dirname(__file__))
import seo_audit as A
C, m = A.C, A.m
LEGAL = {'algemene-voorwaarden', 'privacyverklaring'}  # juridische tekst: geen dienst-eisen
SKIP = {'bedankt', 'algemene-voorwaarden', 'privacyverklaring', 'sitemap', 'contact', 'offerte'}
pages = {s: open(os.path.join(C, (s or 'index') + '.html'), encoding='utf-8').read() for s in m if not s.endswith('-concept') and s != 'bedankt'}
def kind(s):
    if s.startswith('kennisbank'): return 'kb'
    if s.startswith('elektricien-') or s.endswith('-amersfoort'): return 'plaats'
    if re.search(r'berekenen|check|keuzehulp', s): return 'tool'
    if s in SKIP or s in ('', 'diensten', 'kennisbank', 'projecten', 'over-ons', 'werkwijze', 'werkgebied', 'zakelijk'): return 'overig'
    return 'dienst'
def body(h):  # tekst zonder ingesloten menu/footer
    return A.text(h)
txt = {s: body(h) for s, h in pages.items()}
lin = collections.Counter(); lout = {}
for s, h in pages.items():
    tg = set(t.strip('/') for t in re.findall(r'\{\{U\}\}/([a-z0-9-]*/?)(?=["#?])', h)) - {s}
    lout[s] = len(tg)
    for t in tg: lin[t] += 1
tc = collections.Counter(m[s].get('title', '').strip().lower() for s in pages)
dc = collections.Counter(m[s].get('desc', '').strip().lower() for s in pages)
fc = collections.Counter(A.norm(m[s].get('focus', '')) for s in pages)
STOP = {'de', 'het', 'een', 'en', 'van', 'in', 'op', 'voor', 'met', 'uw', 'wat', 'is'}
def sim_max(s):
    a = txt[s].split()[:700]; best = (0, '')
    k = kind(s)
    for o in pages:
        if o == s or kind(o) != k: continue
        r = difflib.SequenceMatcher(None, a, txt[o].split()[:700], autojunk=False).ratio()
        if r > best[0]: best = (r, o)
    return best
def audit2(s):
    base = A.audit(s); k = kind(s); p = m[s]; h = pages[s]
    kw = [w for w in A.norm(p.get('focus', '')).split() if w not in STOP]
    slugw = set((s or 'home').split('-'))
    wmin = {'dienst': 700, 'plaats': 700, 'kb': 500}.get(k, 300)
    c = {
        'uTitle': tc[p.get('title', '').strip().lower()] == 1,
        'uDesc': dc[p.get('desc', '').strip().lower()] == 1,
        'uFocus': fc[A.norm(p.get('focus', ''))] == 1,
        'kSlug': k not in ('dienst', 'plaats', 'kb') or not kw or sum(1 for w in kw if any(w[:5] in x or (len(x) > 4 and x in w) for x in slugw)) >= max(1, len(kw) // 2),
        'wMin': base['w'] >= wmin,
        'h2x3': len(re.findall(r'<h2\b', h)) >= 3 or k == 'tool' or s in LEGAL,
        'linksIn': lin[s] >= 3 or k == 'overig',
        'linksOut': lout[s] >= 3 or s in LEGAL,
        'cta': bool(re.search(r'href="tel:|/offerte/', h)),
        'faq': k not in ('dienst', 'plaats') or 'FAQPage' in (p.get('ld') or ''),
    }
    if k == 'plaats' or '--sim' in sys.argv:
        r, o = sim_max(s); c['uniek'] = r < 0.70; base['sim'] = (round(r, 2), o)
    else:
        c['uniek'] = True
    fails = base['fail'] + [x for x, v in c.items() if not v]
    tot = 15 + len(c)
    return dict(base, kind=k, fail=fails, score=round((tot - len(fails)) / tot * 100), linksIn=lin[s], linksOut=lout[s])
if __name__ == '__main__':
    res = [audit2(s) for s in pages]
    if '--json' in sys.argv: json.dump(res, open(sys.argv[sys.argv.index('--json') + 1], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    sc = [r['score'] for r in res]
    print("pagina's", len(sc), 'gemiddeld', round(sum(sc) / len(sc), 1), '100%:', sum(1 for x in sc if x == 100))
    print(collections.Counter(f for r in res for f in r['fail']).most_common())
    if '--fails' in sys.argv:
        for r in sorted(res, key=lambda r: r['score']):
            if r['fail']: print(r['score'], r['s'] or '/', r['kind'], r['w'], r['fail'], r.get('sim', ''))
