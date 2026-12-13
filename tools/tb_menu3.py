"""Menu Thuisbatterij in 3 blokken: Kiezen / Rekenen / Weten (Rolf 13 dec: 'opbouw niet logisch').
Amersfoort-pagina uit het menu (blijft in footer en sitemap). Draai na tbk_wizard.py."""
import re, os
R = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
HD = os.path.join(R, 'content', '_header.html')
CS = os.path.join(R, 'assets', 'style.css')
U = '{{U}}'
COLS = [
 ('Kiezen', [('thuisbatterij-keuzehulp', 'Keuzehulp: welke past?'), ('thuisbatterij', 'Thuisbatterij installeren'), ('kennisbank-sigenergy-thuisbatterij', 'Sigenergy uitgelegd')]),
 ('Rekenen', [('thuisbatterij-terugverdientijd-berekenen', 'Terugverdientijd'), ('salderen-stopt-berekenen', 'Salderen stopt 2027'), ('thuisbatterij-dynamisch-contract-berekenen', 'Dynamisch contract')]),
 ('Weten', [('kennisbank-thuisbatterij-hoeveel-kwh', 'Hoeveel kWh nodig?'), ('kennisbank-salderen-stopt-thuisbatterij', 'Salderen stopt: wat nu?'), ('kennisbank-thuisbatterij-subsidie', 'Subsidie en btw')]),
]
ICK = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
desk = ('<div class="dd2 dd2--tb"><div class="dd2-cols">' + ''.join(
    f'<div><p class="dd2-h">{h}</p><ul>' + ''.join(f'<li><a href="{U}/{s}/">{t}</a></li>' for s, t in L) + '</ul></div>' for h, L in COLS) +
    f'</div><a class="dd2-ft" href="{U}/thuisbatterij-keuzehulp/"><span class="dd2-ft-i">{ICK}</span><span><b>Keuzehulp thuisbatterij <em>1 minuut</em></b><small>6 korte vragen, direct advies en offerte.</small></span></a></div>')
mob = ('<div>' + ''.join(f'<span class="h2-mh">{h}</span>' + ''.join(f'<a href="{U}/{s}/">{t}</a>' for s, t in L) for h, L in COLS) +
       f'<a class="h2-mft" href="{U}/thuisbatterij-keuzehulp/">Start de keuzehulp</a></div>')
h = open(HD, encoding='utf-8').read()
h2 = re.sub(r'(<div class="h2-it h2-it--tb">.*?</button>)<div class="dd2[^"]*">.*?</a></div>(</div>)', lambda m: m.group(1) + desk + m.group(2), h, count=1, flags=re.S)
h2 = re.sub(r'(<details class="h2-md-tb"><summary>.*?</summary>)<div>.*?</div>(</details>)', lambda m: m.group(1) + mob + m.group(2), h2, count=1, flags=re.S)
assert h2.count('dd2--tb') == 1 and h2.count('h2-mh') >= 3, 'menu niet gevonden'
open(HD, 'w', encoding='utf-8').write(h2)
CSS = '''/* tbmenu */.dd2--tb{width:620px}.dd2--tb ul{columns:1}.dd2-cols{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px}
.dd2-h{margin:6px 12px 4px;font-size:11.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#6b7b75}
.dd2--tb li a{white-space:normal;font-size:14.5px}.dd2--tb .dd2-ft{max-width:none}
.h2-mh{display:block;margin:12px 0 2px;font-size:11.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#6b7b75}.h2-mh:first-child{margin-top:2px}
'''
t = open(CS, encoding='utf-8').read()
t = re.sub(r'\n/\* tbmenu \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', t, flags=re.S)
open(CS, 'w', encoding='utf-8').write(t.rstrip('\n') + '\n' + CSS)
print('ok')
