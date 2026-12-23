"""Rolf 23 dec 08:40 punt 1+2: homepage van 13 naar 9 blokken, teamfoto direct onder de bovenkant.
Volgorde: hero, team (nw-over), reviews (rv2), diensten (nw-tek + checks), eigen werk, storingsdienst, werkgebied, vragen, afsluiter.
Weg: nw-kast (checks -> in nw-tek), nw-stmt, nw-wie, nw-werk. Werkt vanaf backup index_voor_home9.html (idempotent).
Let op: rv2_v1.py vervangt de nw-quote-sectie op zijn plek; daarna dit script opnieuw draaien."""
import os, re, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); S = os.path.join(R, 'vasch-site')
p = os.path.join(S, 'content', 'index.html'); b = os.path.join(R, 'tools', 'backup', 'index_voor_home9.html')
if not os.path.exists(b): shutil.copy(p, b)
src = open(b, encoding='utf-8').read()
# de reviewsectie altijd uit de huidige rv2-stand nemen
cur = open(p, encoding='utf-8').read()
def sec(h, cls):
    i = h.find(f'<section class="{cls}'); assert i >= 0, cls
    j = h.find('</section>', i) + 10; assert h.find('<section', i + 8, j) < 0, ('genest', cls)
    return i, j, h[i:j]
names = ['nw-s nw-hero', 'nw-s nw-kast', 'nw-s nw-dark nw-sto', 'nw-s nw-stmt', 'nw-s nw-dark nw-tek', 'nw-s nw-wie', 'nw-s nw-over',
         'nw-s nw-proj', 'nw-s nw-werk', 'nw-s nw-quote', 'nw-s x-sec x-sec--stone wk-sec', 'nw-s nw-faq', 'nw-s nw-dark nw-end']
S_ = {n: sec(src, n)[2] for n in names}
S_['nw-s nw-quote'] = sec(cur, 'nw-s nw-quote')[2] if '<section class="nw-s nw-quote' in cur else S_['nw-s nw-quote']
start = sec(src, names[0])[0]; end = sec(src, names[-1])[1]
chk = ('<div class="nw-chks"><span>Handige checks</span><a href="{{U}}/meterkast-check/">Meterkast-check</a>'
       '<a href="{{U}}/keuken-check/">Keuken-check</a><a href="{{U}}/thuisbatterij-keuzehulp/">Thuisbatterij-keuzehulp</a></div>')
tek = S_['nw-s nw-dark nw-tek']
k = tek.rfind('</ul>'); tek = tek[:k + 5] + chk + tek[k + 5:]
over = S_['nw-s nw-over'].replace('loading="lazy"', 'loading="eager" fetchpriority="low"')
order = [S_['nw-s nw-hero'], over, S_['nw-s nw-quote'], tek, S_['nw-s nw-proj'], S_['nw-s nw-dark nw-sto'],
         S_['nw-s x-sec x-sec--stone wk-sec'], S_['nw-s nw-faq'], S_['nw-s nw-dark nw-end']]
out = src[:start] + '\n\n'.join(order) + src[end:]
open(p, 'w', encoding='utf-8').write(out)
css = os.path.join(S, 'assets', 'style.css'); c = open(css, encoding='utf-8').read()
c = re.sub(r'/\* home9 \*/.*?/\* home9-end \*/\n?', '', c, flags=re.S)
c += """/* home9 */
.nw-chks{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:28px;padding-top:22px;border-top:1px solid rgba(255,255,255,.14)}
.nw-chks span{margin-right:6px;font-size:14px;font-weight:650;color:#b9cbc3}
.nw-chks a{display:inline-flex;align-items:center;height:40px;padding:0 16px;border:1px solid rgba(255,255,255,.28);border-radius:999px;color:#fff;font-size:14.5px;font-weight:600;text-decoration:none;transition:background .15s,border-color .15s}
.nw-chks a:hover{background:rgba(255,255,255,.08);border-color:var(--nw-geel)}
@media (max-width:560px){.nw-chks span{flex-basis:100%}}
/* home9-end */
"""
open(css, 'w', encoding='utf-8').write(c)
print('blokken:', out.count('<section class="nw-s'))
