"""Hoofdmenu in 5 items (Rolf 14 dec: 'menu zo rommelig'):
Diensten (groot uitklapmenu) · Thuisbatterij · Projecten · Over ons · Contact; rechts Storing 24/7, telefoon, Offerte.
Mobiel dezelfde opbouw. Hergebruikt het thuisbatterij-blok (tb_menu3). Idempotent: bouwt nav + rechterkant + mobiel opnieuw."""
import re, os
R = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
HP = os.path.join(R, 'content', '_header.html'); CS = os.path.join(R, 'assets', 'style.css')
h = open(HP, encoding='utf-8').read()
U = '{{U}}'
CHEV = re.search(r'<svg class="ic chev"[^>]*>.*?</svg>', h, re.S).group(0)
SEARCH1 = re.search(r'<form class="dd2-s" role="search" action="\{\{U\}\}/diensten/"><label class="vh" for="dq1">.*?</form>', h, re.S).group(0)
SEARCH2 = re.search(r'<form class="dd2-s" role="search" action="\{\{U\}\}/diensten/"><label class="vh" for="dq2">.*?</form>', h, re.S).group(0)
TBD = re.search(r'<div class="h2-it h2-it--tb">.*?</a></div></div>', h, re.S).group(0)
TBM = re.search(r'<details class="h2-md-tb">.*?</details>', h, re.S).group(0)
TEL = re.search(r'<a class="h2-tel".*?</a>', h, re.S).group(0)
BURGER = re.search(r'<button class="h2-burger".*?</button>', h, re.S).group(0)
MC = re.search(r'<div class="h2-mc">.*?</div>', h, re.S).group(0)
COLS = [('Meterkast en groepen', [('groepenkast-vervangen', 'Meterkast of groepenkast vervangen'), ('groepenkast-uitbreiden', 'Groepenkast uitbreiden'), ('3-fase-aansluiting', 'Krachtstroom en 3-fase'),
                                  ('aardlekschakelaar-vervangen', 'Aardlekschakelaar vervangen'), ('aardpen-slaan', 'Aardpen en aarding'), ('meterkast-verplaatsen', 'Meterkast verplaatsen')]),
        ('Elektra in en om huis', [('elektrotechnische-installaties', 'Elektra aanleggen'), ('verlichting', 'Verlichting'), ('stopcontacten', 'Stopcontacten en schakelaars'),
                                   ('warmtepomp-aansluiten', 'Warmtepomp aansluiten'), ('zonnepanelen-aansluiten', 'Zonnepanelen aansluiten'), ('tuinverlichting-aanleggen', 'Tuinverlichting en buiten'),
                                   ('elektrische-vloerverwarming-aanleggen', 'Elektrische vloerverwarming'), ('beveiliging', 'Beveiliging')]),
        ('Keukens', [('keuken-voorbereiden', 'Keuken voorbereiden'), ('keuken-elektra-aanleggen', 'Elektra keuken aanleggen'), ('leidingwerk-keuken-verleggen', 'Leidingwerk verleggen'),
                     ('inductiekookplaat-aansluiten', 'Inductiekookplaat aansluiten'), ('kookgroep-aanleggen', 'Kookgroep en perilex'), ('kookeiland-aansluiten', 'Kookeiland aansluiten'), ('keukenzaken', 'Voor keukenzaken')]),
        ('Zakelijk', [('bedrijfsinstallaties', 'Elektrotechnische installaties'), ('nieuwbouw-renovatie', 'Nieuwbouw en renovatie'), ('beheer-onderhoud', 'Technisch beheer en onderhoud'),
                      ('nen-3140-inspectie', 'NEN 3140-inspectie'), ('elektricien-bedrijven-amersfoort', 'Bedrijven in Amersfoort'), ('https://laadpuntsnel.nl', 'Laadpalen via Laadpuntsnel')])]
OVER = [('over-ons', 'Over Van Asch'), ('werkwijze', 'Werkwijze'), ('werkgebied', 'Werkgebied'), ('kennisbank', 'Kennisbank')]
def href(s): return s if s.startswith('http') else f'{U}/{s}/'
CHK = (f'<p class="h2-chk"><span>Gratis checks</span><a href="{U}/meterkast-check/">Meterkast</a><a href="{U}/keuken-check/">Keuken</a><a href="{U}/thuisbatterij-keuzehulp/">Thuisbatterij</a></p>')
mega = ('<div class="dd2 dd2--mega">' + SEARCH1 + '<div class="dd2-cols dd2-cols--4">' + ''.join(
        f'<div><p class="dd2-h">{t}</p><ul>' + ''.join(f'<li><a href="{href(s)}">{n}</a></li>' for s, n in L) + '</ul></div>' for t, L in COLS) +
        f'</div><div class="dd2-mf"><a class="dd2-all" href="{U}/diensten/">Alle diensten bekijken</a>{CHK}</div></div>')
over = '<div class="dd2 dd2--sm"><ul>' + ''.join(f'<li><a href="{U}/{s}/">{n}</a></li>' for s, n in OVER) + '</ul></div>'
NAV = ('<nav class="h2-nav" aria-label="Hoofdmenu">\n'
       f'<div class="h2-it h2-it--dv"><button type="button" class="h2-a" aria-expanded="false">Diensten {CHEV}</button>{mega}</div>\n'
       + TBD + '\n'
       f'<div class="h2-it"><a class="h2-a" href="{U}/projecten/">Projecten</a></div>\n'
       f'<div class="h2-it"><button type="button" class="h2-a" aria-expanded="false">Over ons {CHEV}</button>{over}</div>\n'
       f'<div class="h2-it"><a class="h2-a" href="{U}/contact/">Contact</a></div>\n</nav>\n')
RIGHT = (f'<div class="h2-r"><a class="h2-st2" href="{U}/storingen/"><span class="h2-st-dot" aria-hidden="true"></span>Storing 24/7</a>{TEL}'
         f'<a class="btn btn-cta h2-of" href="{U}/offerte/">Offerte aanvragen</a>\n{BURGER}</div>\n')
mob_d = ('<details><summary>Diensten ' + CHEV + '</summary><div><span class="h2-ms">' + SEARCH2 + '</span>' + ''.join(
         f'<span class="h2-mh">{t}</span>' + ''.join(f'<a href="{href(s)}">{n}</a>' for s, n in L) for t, L in COLS) +
         f'<a class="h2-mft" href="{U}/diensten/">Alle diensten bekijken</a></div></details>')
mob_o = '<details><summary>Over ons ' + CHEV + '</summary><div>' + ''.join(f'<a href="{U}/{s}/">{n}</a>' for s, n in OVER) + '</div></details>'
MOB = ('<nav class="h2-mob" id="mnav" aria-label="Mobiel menu"><div class="h2-mob-in">\n' + mob_d + '\n' + TBM + '\n' +
       f'<a class="h2-ml" href="{U}/projecten/">Projecten</a>\n' + mob_o + '\n' + f'<a class="h2-ml" href="{U}/contact/">Contact</a>\n'
       f'<a class="h2-ml h2-ml-st" href="{U}/storingen/"><span class="h2-st-dot" aria-hidden="true"></span>Storing? 24/7 bereikbaar</a>\n' + CHK + '\n' + MC + '\n</div></nav>')
a = h.find('<nav class="h2-nav"'); b = h.find('<nav class="h2-mob"'); e = h.find('</nav>', h.find('<div class="h2-mob-in">')) + len('</nav>')
c_end = h.rfind('</div>', a, b)  # sluit .h2-c
h2 = h[:a] + NAV + RIGHT + h[c_end:b] + MOB + h[e:]
open(HP, 'w', encoding='utf-8').write(h2)
CSS = '''/* menu5 */.hd.h2 .h2-c{position:relative}.h2-nav>.h2-it--dv{position:static}
.h2-nav>.h2-it .dd2.dd2--mega{width:min(1040px,94vw);left:50%;margin-left:calc(min(1040px,94vw)/-2);top:calc(100% - 8px)}
.dd2--mega .dd2-cols ul{columns:auto!important}.dd2--mega .dd2-h{font-size:12px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#5d6b66;margin:6px 10px 4px}.dd2-cols--4{grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
.dd2--mega li a{white-space:normal;font-size:14.5px}.dd2-mf{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-top:10px;padding-top:12px;border-top:1px solid #e3e9e6}
.dd2-mf .h2-chk{margin:0;padding:0;border:0}.dd2--sm{width:240px}.dd2--sm ul{columns:1}
.h2-st2{display:inline-flex;align-items:center;gap:8px;font-weight:700;font-size:14.5px;color:#b3261e;text-decoration:none;padding:8px 12px;border:1px solid #f0d4d2;border-radius:999px;white-space:nowrap}
.h2-st2:hover{background:#fdf1f0}
.h2-mob .h2-chk{margin:14px 0 4px}
body.page-hc .hd.h2:not(.sc) .h2-st2{color:#fff;border-color:rgba(255,255,255,.35)}body.page-hc .hd.h2:not(.sc) .h2-st2 .h2-st-dot{background:#ff6b5e}
@media (max-width:1180px){.h2-st2{display:none}}
'''
t = open(CS, encoding='utf-8').read()
t = re.sub(r'\n/\* menu5 \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', t, flags=re.S)
open(CS, 'w', encoding='utf-8').write(t.rstrip('\n') + '\n' + CSS)
print('ok')
