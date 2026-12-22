"""Menu 6 (21 dec, wens Rolf): menu logischer, elke keuzehulp/check maar 1x, Keukens in 2 kolommen,
en hover-fout op donkere header (tekst 'Thuisbatterij' werd onzichtbaar). Alleen de particuliere header.
Idempotent: vervangt de dropdowns op basis van vaste markers in _header.html."""
import re, os
H = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
P = os.path.join(H, 'content', '_header.html')
t = open(P, encoding='utf-8').read()
U = '{{U}}'

def cols(spec):
    out = ''
    for h, items in spec:
        out += f'<div><p class="dd2-h">{h}</p><ul>' + ''.join(f'<li><a href="{U}/{s}">{l}</a></li>' for s, l in items) + '</ul></div>'
    return '<div class="dd2-cols">' + out + '</div>'
def mob(spec):
    return ''.join(f'<span class="h2-mh">{h}</span>' + ''.join(f'<a href="{U}/{s}">{l}</a>' for s, l in items) for h, items in spec)

D_CHECK = ('Gratis checks', [('meterkast-check/', 'Meterkast-check'), ('groepen-berekenen/', 'Groepen berekenen'), ('ampere-berekenen/', 'Ampère berekenen')])
TB = [('Kiezen', [('thuisbatterij/', 'Thuisbatterij installeren'), ('kennisbank-thuisbatterij-hoeveel-kwh/', 'Hoeveel kWh nodig?'),
                  ('kennisbank-sigenergy-thuisbatterij/', 'Sigenergy thuisbatterij'), ('thuisbatterij-amersfoort/', 'Thuisbatterij Amersfoort')]),
      ('Rekenen', [('thuisbatterij-terugverdientijd-berekenen/', 'Terugverdientijd'), ('salderen-stopt-berekenen/', 'Salderen stopt 2027'),
                   ('thuisbatterij-dynamisch-contract-berekenen/', 'Dynamisch contract')]),
      ('Weten', [('kennisbank-salderen-stopt-thuisbatterij/', 'Salderen stopt: wat nu?'), ('kennisbank-thuisbatterij-subsidie/', 'Subsidie en btw'),
                 ('thuisbatterij/#noodstroom', 'Noodstroom bij storing')])]
KK = [('Keuken installeren', [('keuken-voorbereiden/', 'Complete keukeninstallatie'), ('keuken-elektra-aanleggen/', 'Elektra keuken aanleggen'),
                              ('leidingwerk-keuken-verleggen/', 'Leidingwerk verleggen'), ('keukenzaken/', 'Voor keukenzaken')]),
      ('Aansluiten', [('kookgroep-aanleggen/', 'Kookgroep en perilex'), ('inductiekookplaat-aansluiten/', 'Inductiekookplaat'),
                      ('kookeiland-aansluiten/', 'Kookeiland')])]

# --- desktop: Diensten, 3e kolom zonder dubbele keuken-check/keuzehulp ---
t = re.sub(r'<div><p class="dd2-h">(Checks en rekentools|Gratis checks en rekentools|Gratis checks)</p><ul>.*?</ul></div>',
           lambda _: cols([D_CHECK])[len('<div class="dd2-cols">'):-len('</div>')], t, count=1, flags=re.S)
# --- desktop: Thuisbatterij ---
t = re.sub(r'(<div class="h2-it h2-it--tb">.*?<div class="dd2 dd2--tb">)<div class="dd2-cols">.*?</div></div>(<a class="dd2-ft")',
           lambda mm: mm.group(1) + cols(TB) + mm.group(2), t, count=1, flags=re.S)
# --- desktop: Keukens in 2 kolommen ---
t = re.sub(r'(<button type="button" class="h2-a" aria-expanded="false">Keukens.*?</button>)<div class="dd2 (?:dd2--1|dd2--tb dd2--kk)">(?:<ul>.*?</ul>|<div class="dd2-cols">.*?</div></div>)(<a class="dd2-ft")',
           lambda mm: mm.group(1) + '<div class="dd2 dd2--tb dd2--kk">' + cols(KK) + mm.group(2), t, count=1, flags=re.S)
# --- mobiel ---
t = re.sub(r'<span class="h2-mh">(Checks en rekentools|Gratis checks en rekentools|Gratis checks)</span>.*?</div></details>',
           lambda _: mob([D_CHECK]) + '</div></details>', t, count=1, flags=re.S)
t = re.sub(r'(<summary>Thuisbatterij.*?</summary><div>).*?(</div></details>)',
           lambda mm: mm.group(1) + f'<a href="{U}/thuisbatterij-keuzehulp/"><b>Keuzehulp thuisbatterij</b></a>' + mob(TB) + mm.group(2), t, count=1, flags=re.S)
t = re.sub(r'(<summary>Keukens.*?</summary><div>).*?(</div></details>)',
           lambda mm: mm.group(1) + f'<a href="{U}/keuken-check/"><b>Keuken-check</b></a>' + mob(KK) + mm.group(2), t, count=1, flags=re.S)
open(P, 'w', encoding='utf-8').write(t)

cp = os.path.join(H, 'assets', 'style.css'); css = open(cp, encoding='utf-8').read()
css = re.sub(r'/\* menu6 \*/[^\n]*\n', '', css)
css += ('/* menu6 */.page-hc .hd.h2:not(.hdw) .h2-nav>.h2-it>.h2-a:hover,.page-hc .hd.h2:not(.hdw) .h2-nav>.h2-it.open>.h2-a'
        '{background:rgba(255,255,255,.14);color:#fff}'
        '.dd2--kk{width:470px}.dd2--kk .dd2-cols{grid-template-columns:repeat(2,minmax(0,1fr))}\n')
open(cp, 'w', encoding='utf-8').write(css)
print('menu6 klaar; keuzehulp-links in header:', t.count('/thuisbatterij-keuzehulp/'), 'keuken-check:', t.count('/keuken-check/'))
