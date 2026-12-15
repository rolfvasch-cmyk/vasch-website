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
T = '{{T}}'
ARR = '<svg class="ic" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
BOLT = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg>'
TILES = [('woning', 'Woning', 'Meterkast, groepen en elektra in en om huis.', 'diensten', 'Alle woningdiensten',
          [('groepenkast-vervangen', 'Groepenkast vervangen'), ('3-fase-aansluiting', 'Krachtstroom en 3-fase'), ('warmtepomp-aansluiten', 'Warmtepomp aansluiten')]),
         ('bedrijven', 'Bedrijven', 'Installaties, beheer en keuringen voor uw pand.', 'bedrijfsinstallaties', 'Alles voor bedrijven',
          [('bedrijfsinstallaties', 'Elektrotechnische installaties'), ('nen-3140-inspectie', 'NEN 3140-inspectie'), ('beheer-onderhoud', 'Beheer en onderhoud')]),
         ('keukens', 'Keukens', 'Van slopen tot een werkende keuken.', 'keuken-voorbereiden', 'Alles over keukens',
          [('keuken-voorbereiden', 'Keuken voorbereiden'), ('keuken-elektra-aanleggen', 'Elektra keuken aanleggen'), ('keukenzaken', 'Voor keukenzaken')])]
ALT = {'woning': 'Nieuwe groepenkast in een woning', 'bedrijven': 'Meterruimte in een bedrijfspand', 'keukens': 'Nieuwe keuken met aangesloten apparatuur'}
def tile(k, ti, sub, hub, hubtxt, L):
    return (f'<div class="mt"><a class="mt-img" href="{U}/{hub}/" tabindex="-1" aria-hidden="true"><img src="{T}/img/menu/{k}.webp" alt="{ALT[k]}" width="480" height="288" loading="lazy" decoding="async"></a>'
            f'<a class="mt-t" href="{U}/{hub}/">{ti}</a><p class="mt-s">{sub}</p><ul>' + ''.join(f'<li><a href="{U}/{s}/">{n}</a></li>' for s, n in L) +
            f'</ul><a class="mt-all" href="{U}/{hub}/">{hubtxt} {ARR}</a></div>')
STOR = (f'<div class="mt mt--st"><span class="mt-ic">{BOLT}</span><a class="mt-t" href="{U}/storingen/">Storing?</a><p class="mt-s">Dag en nacht bereikbaar, ook in het weekend.</p>'
        f'<a class="btn btn-cta mt-call" href="tel:+31332022455">Bel 033 202 24 55</a><ul><li><a href="{U}/storingen/">Storingsdienst</a></li><li><a href="{U}/kennisbank-stroomstoring-wat-te-doen/">Stroom uit: wat te doen?</a></li></ul></div>')
mega = ('<div class="dd2 dd2--mega dd2--tiles"><div class="mt-g">' + ''.join(tile(*x) for x in TILES) + STOR +
        f'</div><div class="dd2-mf"><span class="mt-chk-l">Gratis checks</span><a class="mt-chip" href="{U}/meterkast-check/">Meterkast-check</a><a class="mt-chip" href="{U}/keuken-check/">Keuken-check</a><a class="mt-chip" href="{U}/thuisbatterij-keuzehulp/">Thuisbatterij-check</a>'
        f'<a class="dd2-all" href="{U}/diensten/">Alle diensten {ARR}</a></div></div>')
over = '<div class="dd2 dd2--sm"><ul>' + ''.join(f'<li><a href="{U}/{s}/">{n}</a></li>' for s, n in OVER) + '</ul></div>'
NAV = ('<nav class="h2-nav" aria-label="Hoofdmenu">\n'
       f'<div class="h2-it h2-it--dv"><button type="button" class="h2-a" aria-expanded="false">Diensten {CHEV}</button>{mega}</div>\n'
       + TBD + '\n'
       f'<div class="h2-it"><a class="h2-a" href="{U}/projecten/">Projecten</a></div>\n'
       f'<div class="h2-it"><button type="button" class="h2-a" aria-expanded="false">Over ons {CHEV}</button>{over}</div>\n'
       f'<div class="h2-it"><a class="h2-a" href="{U}/contact/">Contact</a></div>\n</nav>\n')
RIGHT = (f'<div class="h2-r"><a class="h2-st2" href="{U}/storingen/"><span class="h2-st-dot" aria-hidden="true"></span>Storing 24/7</a>{TEL}'
         f'<a class="btn btn-cta h2-of" href="{U}/offerte/">Offerte aanvragen</a>\n{BURGER}</div>\n')
mob_d = ('<details><summary>Diensten ' + CHEV + '</summary><div class="h2-mt">' + ''.join(
         f'<a class="h2-mtg" href="{U}/{hub}/"><img src="{T}/img/menu/{k}.webp" alt="{ALT[k]}" width="480" height="288" loading="lazy"><span><b>{ti}</b><small>{sub}</small></span></a>' +
         ''.join(f'<a class="h2-mtl" href="{U}/{s}/">{n}</a>' for s, n in L) for k, ti, sub, hub, hubtxt, L in TILES) +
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
.h2-nav>.h2-it .dd2.dd2--mega{width:min(1080px,94vw);left:50%;margin-left:calc(min(1080px,94vw)/-2);top:calc(100% - 8px);padding:18px}
.mt-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}
.mt{display:flex;flex-direction:column;min-width:0}
.mt-img{display:block;border-radius:12px;overflow:hidden;aspect-ratio:5/3;background:#eef3f1;margin-bottom:12px}
.mt-img img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .35s}.mt:hover .mt-img img{transform:scale(1.04)}
.mt-t{font-weight:800;font-size:17px;color:var(--ink);text-decoration:none;letter-spacing:-.01em}
.mt-s{margin:3px 0 8px;font-size:13.5px;line-height:1.4;color:#5d6b66}
.mt ul,.h2-nav>.h2-it:first-child .dd2.dd2--tiles ul{list-style:none;margin:0 0 8px;padding:0;columns:auto}.mt li a{display:block;padding:5px 0;font-size:14.5px;color:var(--ink);text-decoration:none;white-space:normal}
.mt li a:hover,.mt-t:hover{color:#1b6b4f}
.mt-all{margin-top:auto;display:inline-flex;align-items:center;gap:6px;font-weight:700;font-size:14px;color:#1b6b4f;text-decoration:none}
.mt--st{background:#0f2a22;color:#fff;border-radius:14px;padding:18px}
.mt--st .mt-t{color:#fff}.mt--st .mt-s{color:rgba(255,255,255,.75)}.mt--st li a{color:rgba(255,255,255,.9)}.mt--st li a:hover{color:#fff}
.mt-ic{display:inline-flex;width:42px;height:42px;border-radius:10px;align-items:center;justify-content:center;background:#f2b705;color:#0f2a22;margin-bottom:12px}
.mt-call{margin:4px 0 12px;width:100%;justify-content:center;font-size:14.5px;padding:10px 12px}
.dd2--tiles .dd2-mf{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-top:16px;padding-top:14px;border-top:1px solid #e3e9e6}
.mt-chk-l{font-size:12px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#5d6b66;margin-right:4px}
.mt-chip{font-size:13.5px;font-weight:700;color:#1b4d3c;text-decoration:none;padding:6px 12px;border:1px solid #d3e3dc;border-radius:999px;background:#f3f8f6}
.mt-chip:hover{background:#e6f1ec}
.dd2--tiles .dd2-all{margin-left:auto;display:inline-flex;align-items:center;gap:6px;font-weight:700;font-size:14px;color:var(--ink);text-decoration:none;padding:6px 4px}
.dd2--sm{width:240px}.dd2--sm ul{columns:1}
.h2-st2{display:inline-flex;align-items:center;gap:8px;font-weight:700;font-size:14.5px;color:#b3261e;text-decoration:none;padding:8px 12px;border:1px solid #f0d4d2;border-radius:999px;white-space:nowrap}
.h2-st2:hover{background:#fdf1f0}
.h2-mt{display:flex;flex-direction:column;padding-bottom:8px}
.h2-mtg{display:flex;align-items:center;gap:12px;margin:12px 0 4px;text-decoration:none;color:var(--ink)}
.h2-mtg img{width:64px;height:44px;object-fit:cover;border-radius:8px;flex:none}
.h2-mtg b{display:block;font-size:16px}.h2-mtg small{display:block;font-size:13px;color:#5d6b66;line-height:1.3}
.h2-mt .h2-mtl{padding:8px 0 8px 76px!important;font-size:15px}
.h2-mob .h2-chk{margin:14px 0 4px}
body.page-hc .hd.h2:not(.hdw) .h2-st2{color:#fff;border-color:rgba(255,255,255,.35)}body.page-hc .hd.h2:not(.hdw) .h2-st2 .h2-st-dot{background:#ff6b5e}
@media (max-width:1180px){.h2-st2{display:none}.mt-g{gap:12px}}
'''
t = open(CS, encoding='utf-8').read()
t = re.sub(r'\n/\* menu5 \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', t, flags=re.S)
open(CS, 'w', encoding='utf-8').write(t.rstrip('\n') + '\n' + CSS)
print('ok')
