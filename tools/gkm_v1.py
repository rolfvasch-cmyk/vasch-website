"""22 dec 20:45 (Rolf: 'al die punten fixen'). Groepenkast-pagina's zitten elkaar in de weg: in Search Console
(28 dgn) verschijnen 9 pagina's voor 'groepenkast'-zoekopdrachten, allemaal op plek 73-92.
Samengevoegd naar /groepenkast-vervangen/ (301):
  kennisbank-groepenkast-vervangen-kosten -> groepenkast-vervangen#kosten   (uitklapbaar onder 'Wat kost ...')
  kennisbank-groepenkast-zelf-vervangen   -> groepenkast-vervangen#zelf-vervangen (nieuw blok)
FAQ-vragen van beide gaan mee in de FAQ en het schema. Links op de hele site wijzen naar de nieuwe plek.
groepenkast-uitbreiden blijft apart (andere zoekvraag). Backups: tools/backup/<slug>_voor_gkm.html. Idempotent."""
import os, re, json, glob, shutil, html as H
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
C = os.path.join(R, 'vasch-site', 'content'); B = os.path.join(R, 'tools', 'backup')
HUB = 'groepenkast-vervangen'; KO = 'kennisbank-groepenkast-vervangen-kosten'; ZE = 'kennisbank-groepenkast-zelf-vervangen'
GO = {KO: (HUB, 'kosten'), ZE: (HUB, 'zelf-vervangen')}
def p(n): return os.path.join(C, n + '.html')
def bk(n):
    d = os.path.join(B, n + '_voor_gkm.html')
    if os.path.exists(p(n)) and not os.path.exists(d): shutil.copy(p(n), d)
    return d
def rd(n): return open(bk(n), encoding='utf-8').read()

SKIP_H = ('veelgestelde vragen', 'Vragen over', 'Meer uit de kennisbank', 'Hulp nodig', 'hulp nodig?')
def body_of(n, pre):
    s = rd(n)
    art = re.search(r'<article class="lf-a[^"]*">(.*?)</article>', s, re.S)
    t = art.group(1) if art else ''
    t = re.sub(r'<div class="kb-auth">.*?</div></div>', '', t, flags=re.S)
    t = re.sub(r'<div class="kb-rel">.*', '', t, flags=re.S)
    t = re.sub(r'<div class="x-faq">.*?</div>', '', t, flags=re.S)
    t = re.sub(r'<script.*?</script>|<figure\b.*?</figure>|<div class="lfv-pics">.*?</div>', '', t, flags=re.S)
    t = re.sub(r'<img\b[^>]*>', '', t)
    t = re.sub(r'<a class="(btn|lo-btn)[^"]*"[^>]*>.*?</a>', '', t, flags=re.S)
    t = re.sub(r'<div class="lfv-call">.*?</a></div>', '', t, flags=re.S)
    t = re.sub(r'<span class="lfv-k[^"]*">[^<]*</span>', '', t)
    # koppen die over FAQ/hulp gaan eruit, samen met de tekst tot de volgende kop
    parts = re.split(r'(<h2\b[^>]*>.*?</h2>)', t, flags=re.S)
    keep = [parts[0]]
    for i in range(1, len(parts), 2):
        kop = re.sub('<[^>]+>', '', parts[i])
        if any(k.lower() in kop.lower() for k in SKIP_H): continue
        keep += [parts[i], parts[i + 1] if i + 1 < len(parts) else '']
    t = ''.join(keep)
    t = re.sub(r'<h3\b', '<h4', t).replace('</h3>', '</h4>')
    t = re.sub(r'<h2\b', '<h3', t).replace('</h2>', '</h3>')
    t = re.sub(r'\bid="([^"]+)"', lambda x: f'id="{pre}-{x.group(1)}"', t)
    t = re.sub(r'href="#([^"]+)"', lambda x: f'href="#{pre}-{x.group(1)}"', t)
    return t.strip()

def faqs(n):
    s = rd(n); m = re.search(r'<div class="x-faq">(.*?)</div>', s, re.S)
    if not m: return []
    return [(re.sub('<[^>]+>', '', q).strip(), a.strip()) for q, a in re.findall(r'<details><summary>(.*?)</summary>(.*?)</details>', m.group(1), re.S)]

def norm(t): return re.sub(r'\W+', ' ', H.unescape(re.sub('<[^>]+>', '', t)).lower()).strip()

def run():
    for n in (HUB, KO, ZE): bk(n)
    s = rd(HUB)
    # 1. kosten: id op de bestaande sectie + uitklapbare uitleg
    k = s.find('<h2>Wat kost een groepenkast vervangen?</h2>'); assert k > 0
    a = s.rfind('<section class="x-sec"', 0, k)
    s = s[:a] + '<section class="x-sec" id="kosten"' + s[a + len('<section class="x-sec"'):]
    k = s.find('<h2>Wat kost een groepenkast vervangen?</h2>')
    e = s.find('<p><a class="lo-btn" href="{{U}}/offerte/">Vraag een vaste prijs aan</a></p>', k); assert e > 0
    s = s[:e] + '<details class="tb5-more"><summary>Meer over de prijs: wat er in een goede offerte hoort</summary><div class="tb5-mb">' + body_of(KO, 'kosten') + '</div></details>' + s[e:]
    # 2. zelf vervangen: nieuw blok direct na de kosten-sectie
    e = s.find('</section>', k) + len('</section>')
    zelf = ('\n<section class="x-sec" id="zelf-vervangen"><div class="c x-split">\n<div><h2>Mag u de groepenkast zelf vervangen?</h2></div>\n'
            '<div class="sx2"><p class="x-lead">Nee, laat dit door een erkend installateur doen. U werkt vlak achter de meter, waar de stroom met uw eigen schakelaars niet uit kan, en na het vervangen moet de installatie worden doorgemeten.</p>'
            '<details class="tb5-more"><summary>Waarom niet zelf, en wat u wel zelf kunt doen</summary><div class="tb5-mb">' + body_of(ZE, 'zelf') + '</div></details></div>\n</div></section>')
    s = s[:e] + zelf + s[e:]
    # 3. FAQ aanvullen
    f = s.find('<h2>Veelgestelde vragen</h2>'); fx = s.find('<div class="x-faq">', f); fe = s.find('</div>', fx)
    have = {norm(q) for q in re.findall(r'<summary>(.*?)</summary>', s[fx:fe], re.S)}
    add = [(q, a) for q, a in faqs(KO) + faqs(ZE) if norm(q) not in have]
    s = s[:fe] + ''.join(f'<details><summary>{q}</summary>{a}</details>' for q, a in add) + s[fe:]
    open(p(HUB), 'w', encoding='utf-8').write(s)
    # 4. manifest, schema en redirects
    M = os.path.join(C, 'manifest.json'); Rf = os.path.join(C, 'redirects.json')
    m = json.load(open(M, encoding='utf-8')); r = json.load(open(Rf, encoding='utf-8'))
    ld = json.loads(m[HUB]['ld'])
    for node in ld.get('@graph', [ld]):
        if node.get('@type') == 'FAQPage':
            hv = {norm(x['name']) for x in node['mainEntity']}
            for q, a in add:
                if norm(q) not in hv:
                    node['mainEntity'].append({'@type': 'Question', 'name': H.unescape(q), 'acceptedAnswer': {'@type': 'Answer', 'text': H.unescape(re.sub('<[^>]+>', '', a)).strip()}})
    m[HUB]['ld'] = json.dumps(ld, ensure_ascii=False)
    for n, (t, anc) in GO.items():
        if os.path.exists(p(n)): os.remove(p(n))
        m.pop(n, None); r[n] = t
    for kk, v in list(r.items()):
        if v in GO: r[kk] = GO[v][0]
    alt = '|'.join(map(re.escape, GO))
    for kk, e2 in m.items():
        for fld in ('ld', 'desc'):
            if isinstance(e2.get(fld), str):
                e2[fld] = re.sub(r'\{\{U\}\}/(' + alt + r')/', lambda x: '{{U}}/' + GO[x[1]][0] + '/', e2[fld])
    json.dump(m, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(r, open(Rf, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    # 5. links op de hele site
    Hx = re.compile(r'href="\{\{U\}\}/(' + alt + r')/(#[^"]*)?"'); n = 0
    for fp in glob.glob(os.path.join(C, '*.html')):
        me = os.path.basename(fp)[:-5]; t = open(fp, encoding='utf-8').read()
        # kaartjes in de kennisbank-lijst weghalen in plaats van omleiden
        if me == 'kennisbank':
            t = re.sub(r'<a class="x-card kb-c[^"]*"[^>]*href="\{\{U\}\}/(' + alt + r')/"[^>]*>.*?</a>', '', t, flags=re.S)
        t2 = Hx.sub(lambda x: (f'href="#{GO[x[1]][1]}"' if GO[x[1]][0] == me else f'href="{{{{U}}}}/{GO[x[1]][0]}/#{GO[x[1]][1]}"'), t)
        if t2 != open(fp, encoding='utf-8').read(): open(fp, 'w', encoding='utf-8').write(t2); n += 1
    print('samengevoegd; FAQ erbij:', len(add), '; pagina\'s met links aangepast:', n)

if __name__ == '__main__': run()
