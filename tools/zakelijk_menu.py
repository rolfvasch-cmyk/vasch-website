"""Zakelijk menu (Rolf 15 dec: 'thuisbatterij zakelijk heb je niet, keukens alleen voor keukenbedrijven').
Maakt content/_header_zk.html uit _header.html: links Diensten, Voor wie; rechts Projecten, Over ons, Contact, 'Particulier' (terug naar woning),
Storing 24/7, telefoon, 'Zakelijke aanvraag'. Mobiel menu idem, zonder gratis checks voor particulieren. PHP/preview kiezen dit bij bodycls zk.
Draai NA menu6.py. Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
B = os.path.join(os.path.dirname(__file__), '..', 'vasch-site'); C = os.path.join(B, 'content')
h = open(os.path.join(C, '_header.html'), encoding='utf-8').read()
_m = re.search(r'<div class="vsw"[^>]*>.*?</a></div>', h, re.S); assert _m, 'draai eerst zijde.py'
def _flip(x): return x.replace(' on" aria-current="true"', '"').replace('class="vsw-a" href="{{U}}/zakelijk/"', 'class="vsw-a on" aria-current="true" href="{{U}}/zakelijk/"')
SW = _flip(_m.group(0)); SWM = SW.replace('class="vsw"', 'class="vsw vsw--m"', 1)
U = '{{U}}'
CH = '<svg class="ic chev" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'
CK = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
ARR = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def href(s): return s if s.startswith('http') else f'{U}/{s}/'
def ul(L): return '<ul>' + ''.join(f'<li><a href="{href(s)}">{n}</a></li>' for s, n in L) + '</ul>'
DIENST = [('Installaties', [('bedrijfsinstallaties', 'Bedrijfsinstallaties'), ('nieuwbouw-renovatie', 'Nieuwbouw en renovatie'), ('beveiliging', 'Alarm en camera'), ('https://laadpuntsnel.nl', 'Laadpalen via Laadpuntsnel')]),
          ('Beheer en keuring', [('beheer-onderhoud', 'Vastgoedbeheer en onderhoud'), ('nen-3140-inspectie', 'NEN 3140-inspectie'), ('storingen', 'Storingsdienst 24/7')])]
WIE = [('bedrijfsinstallaties', 'Bedrijven en kantoren'), ('beheer-onderhoud', "Vastgoed en VvE's"), ('nieuwbouw-renovatie', 'Aannemers en ontwikkelaars'), ('keukenzaken', 'Keukenbedrijven')]
OVER = [('over-ons', 'Over Van Asch'), ('werkwijze', 'Werkwijze'), ('werkgebied', 'Werkgebied'), ('kennisbank', 'Kennisbank')]
def it(label, dd, cls=''): return f'<div class="h2-it{cls}"><button type="button" class="h2-a" aria-expanded="false">{label} {CH}</button>{dd}</div>'
cols = '<div class="dd2-cols dd2-cols--2">' + ''.join(f'<div><p class="dd2-h">{t}</p>{ul(L)}</div>' for t, L in DIENST) + '</div>'
nav = ('<nav class="h2-nav" aria-label="Hoofdmenu zakelijk">\n'
       + it('Diensten', f'<div class="dd2 dd2--tb dd2--zk">{cols}<a class="dd2-ft" href="{U}/offerte/?type=zakelijk"><span class="dd2-ft-i">{CK}</span><span><b>Zakelijke aanvraag <em>Zakelijk</em></b><small>Bedrijfspand, vastgoed of project: meestal binnen 1 werkdag reactie.</small></span></a></div>') + '\n'
       + it('Voor wie', '<div class="dd2 dd2--1">' + ul(WIE) + '</div>') + '\n'
       + f'<div class="h2-it h2-it--r"><a class="h2-a" href="{U}/projecten/">Projecten</a></div>\n'
       + it('Over ons', '<div class="dd2 dd2--sm">' + ul(OVER) + '</div>') + '\n'
       + f'<div class="h2-it"><a class="h2-a" href="{U}/contact/">Contact</a></div>\n</nav>')
z = re.sub(r'<nav class="h2-nav".*?</nav>', lambda m: nav, h, count=1, flags=re.S)
def mdet(label, G=None, L=None):
    inner = ''.join(f'<span class="h2-mh">{t}</span>' + ''.join(f'<a href="{href(s)}">{n}</a>' for s, n in LL) for t, LL in G) if G else ''.join(f'<a href="{href(s)}">{n}</a>' for s, n in L)
    return f'<details class="h2-md-tb"><summary>{label} {CH}</summary><div>{inner}</div></details>'
mob = ('\n' + mdet('Diensten', G=DIENST) + '\n' + mdet('Voor wie', L=WIE)
       + f'\n<a class="h2-ml" href="{U}/projecten/">Projecten</a>\n' + mdet('Over ons', L=OVER) + f'\n<a class="h2-ml" href="{U}/contact/">Contact</a>\n'
       + f'<a class="h2-ml h2-ml-st" href="{U}/storingen/"><span class="h2-st-dot" aria-hidden="true"></span>Storing? 24/7 bereikbaar</a>\n'
       )
z = re.sub(r'(<div class="h2-mob-in">).*?(?=<div class="h2-mc">)', lambda m: m.group(1) + '\n' + SWM + mob, z, count=1, flags=re.S)
# schakelaar: Zakelijk actief; logo naar de zakelijke voorpagina
z = re.sub(r'<div class="vsw"[^>]*>.*?</a></div>', lambda m: SW, z, count=1, flags=re.S)
z = z.replace(f'<a class="logo" href="{U}/" aria-label="Van Asch Elektrotechniek, naar de homepage">', f'<a class="logo" href="{U}/zakelijk/" aria-label="Van Asch Elektrotechniek Zakelijk, naar de zakelijke voorpagina">', 1)
z = z.replace(f'href="{U}/offerte/">Offerte aanvragen</a>', f'href="{U}/offerte/?type=zakelijk">Zakelijke aanvraag</a>')
assert 'Thuisbatterij' not in re.sub(r'<svg.*?</svg>', '', z), 'thuisbatterij nog in zakelijk menu'
open(os.path.join(C, '_header_zk.html'), 'w', encoding='utf-8').write(z)
CSSP = os.path.join(B, 'assets', 'style.css'); c = open(CSSP, encoding='utf-8').read()
c = re.sub(r'\n/\* zkmenu \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', c, flags=re.S)
c = c.rstrip() + '''
/* zkmenu */
.dd2--zk{width:560px}.dd2--zk .dd2-cols--2{grid-template-columns:1fr 1fr}.dd2--zk ul{columns:1!important}.dd2--zk li a{white-space:nowrap}
.h2-sw{display:inline-flex;align-items:center;gap:6px;opacity:.8;font-size:14px}.h2-sw .ic{width:14px;height:14px}.h2-sw:hover{opacity:1}
'''
open(CSSP, 'w', encoding='utf-8').write(c)
print('zakelijk menu ok')
