#!/usr/bin/env python3
"""Keuken-check: klikbare onderdelen in de tekening, compleet-pakketblok in de uitslag,
grotere en duidelijkere tekening in volledig scherm. Idempotent (markers)."""
import os, re
R = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
H = os.path.join(R, 'content', 'keuken-check.html')
CSS = os.path.join(R, 'assets', 'style.css')

# aanklikbare vlakken: (sleutel, naam, vorm)
HITS = [
    ('licht', 'Verlichting', '<rect x="168" y="-6" width="164" height="100" rx="10"/>'),
    ('kap', 'Afzuigkap', '<rect x="462" y="30" width="166" height="206" rx="10"/>'),
    ('koel', 'Koelkast en vriezer', '<rect x="712" y="82" width="136" height="424" rx="10"/>'),
    ('kast', 'Groepenkast', '<rect x="6" y="104" width="76" height="168" rx="10"/>'),
    ('wcd', 'Stopcontacten boven het werkblad', '<rect x="298" y="270" width="156" height="72" rx="10"/>'),
    ('inductie', 'Inductiekookplaat', '<rect x="470" y="338" width="196" height="40" rx="10"/>'),
    ('oven', 'Oven', '<rect x="484" y="386" width="112" height="92" rx="10"/>'),
    ('quooker', 'Kokendwaterkraan', '<rect x="150" y="300" width="100" height="62" rx="10"/>'),
    ('vaat', 'Vaatwasser', '<rect x="262" y="384" width="58" height="114" rx="10"/>'),
    ('water', 'Water en afvoer', '<rect x="198" y="384" width="62" height="114" rx="10"/>'),
]
hits = '<!--kchit--><g class="kh-hits">' + ''.join(
    f'<g class="hit" data-h="{k}" tabindex="0" role="button" aria-label="{n}: uitleg in de tekening">{shape}</g>' for k, n, shape in HITS) + '</g><!--/kchit-->'

PAKKET = ('<!--kcpk--><div class="kc-pk"><p class="kc-pk-t">Compleet pakket: wij maken uw keuken klaar voor montage</p>'
          '<ul><li>Oude keuken slopen en afvoeren</li><li>Elektra, kookgroep en groepenkast</li><li>Water en afvoer aanpassen of verleggen</li>'
          '<li>Stucwerk en schilderwerk</li></ul><p class="kc-pk-s">Eén aanspreekpunt en één offerte. Uw keukenzaak plaatst daarna de keuken.</p></div><!--/kcpk-->')

s = open(H).read()
s = re.sub(r'<!--kchit-->.*?<!--/kchit-->', '', s, flags=re.S)
i = s.find('<svg class="kl kl-k"'); j = s.find('</svg>', i)
s = s[:j] + hits + s[j:]
s = s.replace('<svg class="kl kl-k" viewBox="0 -10 900 520" role="img"', '<svg class="kl kl-k" viewBox="0 -10 900 520" role="group"')
s = re.sub(r'<!--kcpk-->.*?<!--/kcpk-->', '', s, flags=re.S)
a = '<a class="btn btn-cta" id="kccta"'
assert s.count(a) == 1
s = s.replace(a, PAKKET + a)
open(H, 'w').write(s)

BLOK = """/* kc3 */.kc2 .kl .hit rect{fill:transparent;stroke:transparent;stroke-width:1.5;transition:fill .2s,stroke .2s}
.kc2 .kl .hit{cursor:pointer;outline:none}
.kc2 .kl .hit:hover rect,.kc2 .kl .hit:focus-visible rect,.kc2 .kl .hit.sel rect{fill:rgba(255,210,63,.09);stroke:var(--y);stroke-dasharray:5 5}
.kc2[data-state=intro] .kl .hit:hover rect{fill:transparent;stroke:transparent}
.kc-pk{margin:6px 0 20px;padding:16px 18px;border-radius:12px;background:var(--mint,#edf7f3);border:1px solid #cfe5db}
.kc-pk-t{margin:0 0 8px;font-weight:700;color:#16241f;font-size:15.5px;line-height:1.35}
.kc-pk ul{margin:0;padding:0;list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:6px 14px}
.kc-pk li{position:relative;padding-left:22px;font-size:14px;line-height:1.4;color:#16241f}
.kc-pk li::before{content:"";position:absolute;left:2px;top:4px;width:11px;height:6px;border-left:2px solid #1d6b55;border-bottom:2px solid #1d6b55;transform:rotate(-45deg)}
.kc-pk-s{margin:10px 0 0;font-size:13.5px;color:var(--muted,#5a6a64)}
@media(max-width:520px){.kc-pk ul{grid-template-columns:1fr}}
@media(min-width:1001px){.kc2.is-full .kc2-g{max-width:1560px;grid-template-columns:minmax(0,1fr) 580px;gap:40px}
.kc2.is-full .kc2-v{width:100%;align-self:center;padding:22px 22px 60px}
.kc2.is-full .kc2-v svg{width:100%;height:auto;max-height:calc(100dvh / .9 - 230px)}
.kc2.is-full .kc2-cap{font-size:16px;left:24px;right:24px;bottom:20px}}
.kc2.is-full .kl .ln{stroke:#e2ede8;stroke-width:2;opacity:1}
.kc2.is-full .kl .cb{stroke-width:2.6}
.kc2.is-full .kl .lb text{font-weight:600}
.kc2.is-full .kl .lb path{stroke:#a9c2b7;stroke-width:1.4}
/* /kc3 */
"""
c = open(CSS).read()
c = re.sub(r'/\* kc3 \*/.*?/\* /kc3 \*/\n', '', c, flags=re.S)
open(CSS, 'w').write(c.rstrip('\n') + '\n' + BLOK)
print('ok')
