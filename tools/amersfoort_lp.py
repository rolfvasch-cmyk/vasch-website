"""Amersfoort-landingspagina's (21 dec): extra Amersfoortse inhoud, extra FAQ, 3 nieuwe pagina's,
titels/omschrijvingen voor Google, 'Ook in Amersfoort'-chips, kruimelpad-schema naar home.
Idempotent: markers <!--ams2-->, <!--ams2t-->, <!--ams2f-->; nieuwe pagina's worden telkens opnieuw opgebouwd."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from amersfoort_data import AMS, META, EXTRA, FAQ_EXTRA, NEW

C = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content')
M = os.path.join(C, 'manifest.json')
m = json.load(open(M, encoding='utf-8'))
def rd(s): return open(os.path.join(C, (s or 'index') + '.html'), encoding='utf-8').read()
def wr(s, t): open(os.path.join(C, (s or 'index') + '.html'), 'w', encoding='utf-8').write(t)
def strip(t, mk): return re.sub(r'<!--' + mk + r'-->.*?<!--/' + mk + r'-->', '', t, flags=re.S)
AR = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

def paras(items):
    o = ''
    for p in items:
        if isinstance(p, tuple): o += '<ul class="x-ticklist">' + ''.join(f'<li>{x}</li>' for x in p[1]) + '</ul>'
        else: o += f'<p>{p}</p>'
    return o
def h2sec(i, k, h, items): return f'<h2 id="{i}"><span class="lfv-k">{k}</span>{h}</h2>' + paras(items)
def det(q, a): return f'<details><summary>{q}</summary><p>{a}</p></details>'
def strip_tags(x): return re.sub(r'<[^>]+>', '', x)

def set_faq_ld(s, qa, replace=False):
    ld = json.loads(m[s]['ld']); g = ld['@graph']
    f = next((n for n in g if n.get('@type') == 'FAQPage'), None)
    if f is None: f = {'@type': 'FAQPage', 'mainEntity': []}; g.append(f)
    names = {q for q, _ in qa}
    ent = [] if replace else [e for e in f['mainEntity'] if e['name'] not in names]
    f['mainEntity'] = ent + [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in qa]
    for n in g:  # kruimelpad: 'Elektricien Amersfoort' = home (oude url stuurt door)
        if n.get('@type') == 'BreadcrumbList':
            for it in n['itemListElement']:
                if it.get('item') == '{{U}}/elektricien-amersfoort/': it['item'] = '{{U}}/'
    m[s]['ld'] = json.dumps(ld, ensure_ascii=False)

def chips(cur):
    return ('<b>Ook in Amersfoort</b><div class="x-chips">'
            + ''.join(f'<a href="{{{{U}}}}/{s + "/" if s else ""}">{l}</a>' for s, l in AMS if s != cur) + '</div>')
CHIPS = re.compile(r'<b>Ook in Amersfoort</b>\s*<div class="x-chips">.*?</div>', re.S)

# ---------- 1. bestaande pagina's uitbreiden ----------
def extend(s):
    t = strip(strip(strip(rd(s), 'ams2'), 'ams2t'), 'ams2f')
    secs = EXTRA.get(s, [])
    if secs:
        a = t.find('</article>', t.find('<article class="lf-a'))
        t = t[:a] + '<!--ams2-->' + ''.join(h2sec(*x) for x in secs) + '<!--/ams2-->' + t[a:]
        o = t.find('</ol>', t.find('<aside class="lf-toc">'))
        t = t[:o] + '<!--ams2t-->' + ''.join(f'<li><a href="#{x[0]}">{x[2]}</a></li>' for x in secs) + '<!--/ams2t-->' + t[o:]
    qa = FAQ_EXTRA.get(s, [])
    if qa:
        f = t.find('<div class="x-faq">'); e = t.find('</div>', f)
        t = t[:e] + '<!--ams2f-->' + ''.join(det(q, a) for q, a in qa) + '<!--/ams2f-->' + t[e:]
        set_faq_ld(s, qa)
    else:
        set_faq_ld(s, [])
    t = CHIPS.sub(lambda _: chips(s), t)
    wr(s, t)

# ---------- 2. nieuwe pagina's, opgebouwd uit het sjabloon van krachtstroom-amersfoort ----------
TPL = rd('krachtstroom-amersfoort')
def sect(t, start):
    i = t.find(start); j = t.find('</section>', i) + len('</section>'); return i, j

def build(s, d):
    t = strip(strip(strip(TPL, 'ams2'), 'ams2t'), 'ams2f')
    t = re.sub(r'<!--sv2b:[^>]*-->', '', t)
    # hero
    i, j = sect(t, '<section class="x-hero">')
    src, w, h = d['img']
    hero = (f'<section class="x-hero"><div class="c x-hg"><div><nav class="crumb" aria-label="Kruimelpad"><a href="{{{{U}}}}/">Home</a> / '
            f'<a href="{{{{U}}}}/">Elektricien Amersfoort</a> / <span>{d["crumb"]}</span></nav><h1>{d["h1"]}</h1><p class="x-lead">{d["lead"]}</p>'
            + re.search(r'<div class="x-act">.*?</ul>', t[i:j], re.S).group(0).replace('dienst=groepenkast', 'dienst=' + d['dienst'])
            + f'</div><div class="x-img"><img width="{w}" height="{h}" src="{{{{T}}}}/img/{src}" alt="{d["h1"]}: eigen werk van Van Asch Elektrotechniek in Amersfoort" fetchpriority="high"></div></div></section>')
    t = t[:i] + hero + t[j:]
    # wanneer
    i, j = sect(t, '<section class="x-sec">')
    h, lead, li = d['when']
    t = t[:i] + (f'<section class="x-sec"><div class="c x-split"><div><h2>{h}</h2><p class="x-lead">{lead}</p></div><div><ul class="x-ticklist">'
                 + ''.join(f'<li>{x}</li>' for x in li) + '</ul></div></div></section>') + t[j:]
    # eigen werk
    i, j = sect(t, '<section class="x-sec pf">')
    figs = ''.join(f'<figure><img width="{w}" height="{h}" src="{{{{T}}}}/img/{p}" alt="{b}" loading="lazy"><figcaption><b>{b}</b>{c}</figcaption></figure>' for p, w, h, b, c in d['pics'])
    t = t[:i] + ('<section class="x-sec pf"><div class="c"><div class="x-head"><h2>Uit ons eigen werk</h2><a class="x-headlink" href="{{U}}/projecten/">Alle projecten</a></div>'
                 f'<div class="pf-g pf-g3">{figs}</div></div></section>') + t[j:]
    # hoofdtekst
    i, j = sect(t, '<section class="x-sec lf">')
    toc = ''.join(f'<li><a href="#{x[0]}">{x[2]}</a></li>' for x in d['sec'])
    t = t[:i] + (f'<section class="x-sec lf"><div class="c lf-g"><aside class="lf-toc"><p>Op deze pagina</p><ol>{toc}</ol>'
                 f'<a class="btn btn-cta" href="{{{{U}}}}/offerte/?dienst={d["dienst"]}">Offerte aanvragen</a></aside>'
                 '<article class="lf-a lfv">' + ''.join(h2sec(*x) for x in d['sec']) + '</article></div></section>') + t[j:]
    # middel-cta
    t = re.sub(r'(<section class="mcta">.*?<h2>).*?(</h2>)', lambda mt: mt.group(1) + d['h1'] + ': advies of een offerte?' + mt.group(2), t, count=1, flags=re.S)
    # extra blok + faq + meer
    rv = t.find('</section>', t.find('<section class="rv-mini">')) + len('</section>')
    end = t.find('<section class="x-cta">')
    eh, el, ep = d['extra']
    faq = ''.join(det(q, a) for q, a in d['faq'])
    more = ''.join(f'<a class="x-row" href="{{{{U}}}}/{u}/"><b>{l}</b><span></span>{AR}</a>' for u, l in d['more'])
    near = re.search(r'<div class="x-near" style="margin-top:18px">.*?</div>\s*</div>', t, re.S).group(0)
    mid = (f'<section class="x-sec"><div class="c x-split"><div><h2>{eh}</h2></div><div class="sx2"><p class="x-lead">{el}</p><p>{ep}</p></div></div></section>'
           f'<section class="x-sec"><div class="c x-split"><div><h2>{d["h1"]}: veelgestelde vragen</h2></div><div class="x-faq">{faq}</div></div></section>'
           f'<section class="x-sec x-sec--stone"><div class="c x-split"><div><h2>Meer over dit onderwerp</h2></div><div><div class="x-rows x-rows--1">{more}</div>'
           f'<div class="x-near" style="margin-top:28px">{chips(s)}</div>{near}</div></div></section>\n')
    t = t[:rv] + '\n' + mid + t[end:]
    t = re.sub(r'(<section class="x-cta">.*?<h2>).*?(</h2>)', lambda mt: mt.group(1) + d['h1'].replace(' Amersfoort', ' in Amersfoort') + '?' + mt.group(2), t, count=1, flags=re.S)
    t = re.sub(r'(<section class="x-cta">.*?dienst=)groepenkast', lambda mt: mt.group(1) + d['dienst'], t, count=1, flags=re.S)
    wr(s, t)
    base = dict(m['krachtstroom-amersfoort'])
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Service', 'name': d['h1'].replace(' Amersfoort', ' in Amersfoort'), 'serviceType': d['service'], 'provider': {'@id': '{{U}}/#org'},
         'areaServed': {'@type': 'City', 'name': 'Amersfoort'}, 'url': '{{U}}/' + s + '/'},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': '{{U}}/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Elektricien Amersfoort', 'item': '{{U}}/'},
            {'@type': 'ListItem', 'position': 3, 'name': d['crumb'], 'item': '{{U}}/' + s + '/'}]}]}
    base.update(title=d['title'], desc=d['desc'], focus=d['focus'], ld=json.dumps(ld, ensure_ascii=False),
                bodycls='page-ds2 zk' if d.get('zk') else 'page-ds2', scripts=[])
    m[s] = base
    set_faq_ld(s, d['faq'], replace=True)

# ---------- 3. homepage-chips en sitemap-pagina ----------
def home_chips():
    t = rd('')
    t = re.sub(r'(<div class="wk-chips"><div class="x-chips">).*?(</div>)',
               lambda mt: mt.group(1) + ''.join(f'<a href="{{{{U}}}}/{s}/">{l}</a>' for s, l in AMS if s) + mt.group(2), t, count=1, flags=re.S)
    wr('', t)
def sitemap_page():
    t = rd('sitemap'); t = strip(t, 'ams2s')
    new = ''.join(f'<li><a href="{{{{U}}}}/{s}/">{NEW[s]["h1"]}</a></li>' for s in NEW)
    k = t.find('krachtstroom-amersfoort/'); e = t.find('</li>', k) + 5
    t = t[:e] + '<!--ams2s-->' + new + '<!--/ams2s-->' + t[e:]
    wr('sitemap', t)

for s, d in NEW.items(): build(s, d)
for s in [x for x, _ in AMS if x not in NEW and x != '']: extend(s)
home_chips(); sitemap_page()
for s, (ti, de) in META.items():
    m[s]['title'] = ti
    if de: m[s]['desc'] = de
for s, d in NEW.items():
    m[s]['title'] = d['title']
json.dump(m, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
fj = os.path.join(os.path.dirname(__file__), 'focus.json'); f = json.load(open(fj, encoding='utf-8'))
for s, d in NEW.items(): f[s] = d['focus']
json.dump(f, open(fj, 'w', encoding='utf-8'), ensure_ascii=False)
print('Amersfoort: bijgewerkt', [x for x, _ in AMS if x not in NEW and x], 'nieuw', list(NEW))
