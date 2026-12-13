"""Homepage korter (Rolf 13 dec: 'klopt niet', te lang op mobiel: 15 blokken).
Nieuw: hero -> wat wij doen -> groepenkast -> keukens -> thuisbatterij -> eigen werk -> reviews -> Amersfoort en omgeving (met wijkenkaart) -> vragen -> CTA.
Weg (staan elders): thuisbatterijmerken (op /thuisbatterij/), disciplines (dubbel met 'wat wij doen'), particulier/zakelijk/projecten (menu), zo werken wij (/werkwijze/).
Idempotent."""
import re, os
P = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content', 'index.html')
h = open(P, encoding='utf-8').read()
def sec(pred):
    for m in re.finditer(r'<section([^>]*)>(.*?)</section>', h, re.S):
        if pred(m.group(1), m.group(2)): return m
    return None
def h2(inner):
    x = re.search(r'<h2[^>]*>(.*?)</h2>', inner, re.S); return re.sub('<[^>]+>', '', x.group(1)) if x else ''
# 1. disciplines-tekst naar 'wat wij doen', daarna disciplines weg
d = sec(lambda a, i: 'dl8s' in a)
if d:
    lead = re.search(r'<p class="x-lead">(.*?)</p>', d.group(2), re.S).group(1)
    w = sec(lambda a, i: h2(i).startswith('Wat wij doen'))
    new = w.group(0).replace('<a class="x-headlink"', f'<p class="x-lead">{lead}</p><a class="x-headlink"', 1) if 'x-lead' not in w.group(2)[:600] else w.group(0)
    h = h.replace(w.group(0), new).replace(d.group(0), '')
# 2. weg
for pred in (lambda a, i: 'mrk' in a, lambda a, i: ' grp' in a, lambda a, i: h2(i) == 'Zo werken wij'):
    m = sec(pred)
    if m: h = h.replace(m.group(0), '')
# 3. 'Elektricien in Amersfoort en omgeving' samen met de wijkenkaart
o = sec(lambda a, i: h2(i) == 'Elektricien in Amersfoort en omgeving')
wk = sec(lambda a, i: 'wk-sec' in a)
if o and wk:
    ps = re.findall(r'<p(?: class="x-lead")?>.*?</p>', o.group(2), re.S)
    chips = ''.join(re.findall(r'<div class="x-chips"[^>]*>.*?</div>', o.group(2), re.S))
    head_old = re.search(r'<div class="x-split"><div><h2>Uw elektricien in de buurt, in elke wijk van Amersfoort</h2></div><p class="x-lead">Wij werken in alle wijken van Amersfoort. Klik op uw wijk.</p></div>', wk.group(0)).group(0)
    head_new = ('<div class="x-split"><div><h2>Elektricien in Amersfoort en omgeving</h2></div><div>' + ''.join(ps) + '<p><b>Klik op uw wijk</b> en zie wat wij daar het vaakst doen.</p></div></div>')
    nw = wk.group(0).replace(head_old, head_new, 1)
    nw = nw[:-len('</div></section>')] + '<div class="wk-chips">' + chips + '</div></div></section>'
    h = h.replace(wk.group(0), nw).replace(o.group(0), '')
# 4. volgorde: thuisbatterij na keukens
order = ['hh', 'WAT', 'mkh', 'kb-play', 'tbh', 'pj-st', 'rv', 'wk-sec', 'FAQ', 'x-cta']
ms = list(re.finditer(r'<section([^>]*)>(.*?)</section>', h, re.S))
def key(m):
    a, i = m.group(1), m.group(2)
    if h2(i).startswith('Wat wij doen'): return 'WAT'
    if h2(i).startswith('Veelgestelde vragen'): return 'FAQ'
    for k in order:
        if re.search(r'class="[^"]*\b' + re.escape(k) + r'\b', a): return k
    return None
keys = [key(m) for m in ms]
if None not in keys and len(set(keys)) == len(keys) and set(keys) <= set(order):
    pre = h[:ms[0].start()]; post = h[ms[-1].end():]
    by = {key(m): m.group(0) for m in ms}
    h = pre + '\n'.join(by[k] for k in order if k in by) + post
else:
    print('volgorde niet aangepast:', keys)
open(P, 'w', encoding='utf-8').write(h)
print('secties:', len(re.findall(r'<section[ >]', h)))
