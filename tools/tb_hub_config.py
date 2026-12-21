"""Samensteller ook op /thuisbatterij/ (21 dec, wens Rolf: 'bij keuzehulp sws en bij thuisbatterij', zoals Bohm).
Kopieert de samensteller-sectie van /thuisbatterij-keuzehulp/ naar de hub, op de plek van het keuzehulp-teaserblok,
met een eigen kop en een link naar de keuzehulp (6 vragen + dagsimulatie). Homepage bewust niet (te veel).
Idempotent: marker <!--tbcfg-->...<!--/tbcfg-->; draai na tb_keuzehulp_page en vóór thuisbatterij_v3."""
import json, re, os
C = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content')
k = open(os.path.join(C, 'thuisbatterij-keuzehulp.html'), encoding='utf-8').read()
i = k.find('<section class="x-sec sgc"'); j = k.find('<section', i + 10)
sec = k[i:j].rstrip()
sec = sec.replace('<p class="eyebrow">Zelf samenstellen</p><h2>Liever zelf samenstellen dan de keuzehulp thuisbatterij?</h2>',
                  '<p class="eyebrow">Samensteller</p><h2>Stel uw thuisbatterij samen</h2>')
sec = re.sub(r'(<p class="x-lead">.*?)</p>', r'\1 Liever een paar vragen beantwoorden? '
             r'<a href="{{U}}/thuisbatterij-keuzehulp/?start">Start de keuzehulp</a> en zie ook hoe de batterij kwartier voor kwartier werkt.</p>',
             sec, count=1, flags=re.S)
assert 'Stel uw thuisbatterij samen' in sec
p = os.path.join(C, 'thuisbatterij.html'); t = open(p, encoding='utf-8').read()
if '<!--tbcfg-->' in t:
    t = re.sub(r'<!--tbcfg-->.*?<!--/tbcfg-->', lambda _: '<!--tbcfg-->' + sec + '<!--/tbcfg-->', t, flags=re.S)
else:
    a = t.find('<section class="x-sec tbk-teaser"'); b = t.find('</section>', a) + len('</section>')
    assert a > 0
    t = t[:a] + '<!--tbcfg-->' + sec + '<!--/tbcfg-->' + t[b:]
open(p, 'w', encoding='utf-8').write(t)
mf = os.path.join(C, 'manifest.json'); m = json.load(open(mf, encoding='utf-8'))
sc = m['thuisbatterij'].get('scripts') or []
if 'sgc.js' not in sc: m['thuisbatterij']['scripts'] = sc + ['sgc.js']
json.dump(m, open(mf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('samensteller op /thuisbatterij/ gezet')
