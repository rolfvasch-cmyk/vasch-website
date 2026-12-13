"""SEO: in kennisbank- en steunpagina's een tekstlink met het zoekwoord naar de hoofdpagina van het cluster.
Google verspreidt 'groepenkast vervangen' nu over 10+ pagina's; zo wordt duidelijk welke pagina de hoofdpagina is.
Pakt de eerste losse vermelding in een gewone alinea (niet in kop of link). Idempotent via data-sa."""
import re, os, glob
C = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content')
CL = [
 ('groepenkast-vervangen', ['groepenkast vervangen', 'groepenkast te vervangen', 'meterkast vervangen', 'nieuwe groepenkast'],
  ['kennisbank-groepenkast-zelf-vervangen', 'kennisbank-groepenkast-vervangen-kosten', 'kennisbank-meterkast-vol', 'kennisbank-groepenkast-merk',
   'kennisbank-meterkast-eisen', 'kennisbank-asbest-in-meterkast', 'kennisbank-hoofdschakelaar-meterkast', 'kennisbank-groepenkast-warmtepomp',
   'kennisbank-zonnepanelen-groepenkast', 'kennisbank-meterkast-opruimen-verplaatsen', 'groepenkast-uitbreiden', 'meterkast-verplaatsen', 'aardlekschakelaar-vervangen'],
  'Meer weten? Lees wat er komt kijken bij <a href="{{U}}/groepenkast-vervangen/" data-sa>groepenkast vervangen</a>.'),
 ('thuisbatterij', ['thuisbatterij laten installeren', 'thuisbatterij installeren', 'thuisbatterij laten plaatsen', 'een thuisbatterij'],
  ['kennisbank-thuisbatterij-subsidie', 'kennisbank-salderen-stopt-thuisbatterij', 'kennisbank-thuisbatterij-hoeveel-kwh', 'kennisbank-sigenergy-thuisbatterij',
   'thuisbatterij-terugverdientijd-berekenen', 'salderen-stopt-berekenen', 'thuisbatterij-dynamisch-contract-berekenen'],
  'Meer weten? Lees alles over <a href="{{U}}/thuisbatterij/" data-sa>thuisbatterij laten installeren</a>.'),
]
def link_first(h, target, phrases):
    # alleen in <p> die niet in een kop of hero staan
    for m in re.finditer(r'<p(?: [^>]*)?>(.*?)</p>', h, re.S):
        inner = m.group(1)
        pre = h[:m.start()]
        if len(re.findall(r'<a\b', pre)) != pre.count('</a>'): continue  # alinea staat in een link-kaart
        if re.search(r'<(details|summary|button|label)\b[^>]*>(?:(?!</\1>).)*$', pre[-3000:], re.S): continue
        if 'href="{{U}}/' + target + '/"' in inner: continue
        for ph in phrases:
            # niet binnen een bestaande <a>
            parts = re.split(r'(<a\b.*?</a>)', inner, flags=re.S)
            for i, part in enumerate(parts):
                if part.startswith('<a'): continue
                k = part.lower().find(ph)
                if k < 0: continue
                orig = part[k:k + len(ph)]
                parts[i] = part[:k] + f'<a href="{{{{U}}}}/{target}/" data-sa>{orig}</a>' + part[k + len(ph):]
                new = ''.join(parts)
                return h[:m.start(1)] + new + h[m.end(1):]
    return None
for target, phrases, pages, fallback in CL:
    for s in pages:
        f = os.path.join(C, s + '.html')
        if not os.path.exists(f): print('ontbreekt', s); continue
        h = open(f, encoding='utf-8').read()
        if 'data-sa' in h and f'/{target}/" data-sa' in h: continue
        n = link_first(h, target, phrases)
        if n is None:
            # zin toevoegen aan de eerste inhoudelijke alinea na de hero
            k = h.find('</section>'); best = None
            for m in re.finditer(r'<p(?: class="[^"]*")?>(.*?)</p>', h[:k], re.S):
                if len(re.sub('<[^>]+>', '', m.group(1))) > 80 and 'Door ' not in m.group(1)[:8]: best = m
            if best is None:
                best = re.search(r'<p(?: class="x-lead")?>(.*?)</p>', h[k:], re.S); off = k
            else: off = 0
            if not best: print('geen plek', s); continue
            a = b = off + best.end(1)
            n = h[:a] + ' ' + fallback + h[b:]
        open(f, 'w', encoding='utf-8').write(n); print('link', s, '->', target)
