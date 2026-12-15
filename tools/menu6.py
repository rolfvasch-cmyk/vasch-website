"""Menu 6 (Rolf 15 dec: 'Vorige was beter', Keukens en rekentools terug, Projecten/Over ons/Contact rechts).
Links: Particulier, Thuisbatterij, Keukens, Zakelijk (dropdowns met lijsten, geen fototegels).
Rechts: Projecten, Over ons, Contact, Storing 24/7, telefoon, Offerte.
Particulier heeft een kolom 'Checks en rekentools'. Mobiel menu volgt dezelfde indeling.
Backup: tools/backup/_header_voor_menu6.html. Idempotent: vervangt <nav class="h2-nav">..</nav> en het mobiele menu."""
import os, re
B = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
P = os.path.join(B, 'content', '_header.html'); CSSP = os.path.join(B, 'assets', 'style.css')
h = open(P, encoding='utf-8').read()
U = '{{U}}'
CH = '<svg class="ic chev" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'
CK = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
ARR = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def href(s): return s if s.startswith('http') else f'{U}/{s}/'
def ul(L): return '<ul>' + ''.join(f'<li><a href="{href(s)}">{n}</a></li>' for s, n in L) + '</ul>'
def ft(s, b, em, sm): return f'<a class="dd2-ft" href="{href(s)}"><span class="dd2-ft-i">{CK}</span><span><b>{b} <em>{em}</em></b><small>{sm}</small></span></a>'

PART = [('Meterkast en groepen', [('groepenkast-vervangen', 'Groepenkast vervangen'), ('groepenkast-uitbreiden', 'Groepenkast uitbreiden'),
                                  ('3-fase-aansluiting', 'Krachtstroom en 3-fase'), ('aardlekschakelaar-vervangen', 'Aardlekschakelaar vervangen'),
                                  ('aardpen-slaan', 'Aardpen en aarding'), ('meterkast-verplaatsen', 'Meterkast verplaatsen')]),
        ('In en om huis', [('elektrotechnische-installaties', 'Elektra aanleggen'), ('verlichting', 'Verlichting'),
                           ('stopcontacten', 'Stopcontacten en schakelaars'), ('warmtepomp-aansluiten', 'Warmtepomp aansluiten'),
                           ('zonnepanelen-aansluiten', 'Zonnepanelen aansluiten'), ('tuinverlichting-aanleggen', 'Tuinverlichting en buiten'),
                           ('elektrische-vloerverwarming-aanleggen', 'Elektrische vloerverwarming'), ('beveiliging', 'Alarm en camera')]),
        ('Checks en rekentools', [('meterkast-check', 'Meterkast-check'), ('keuken-check', 'Keuken-check'),
                                  ('thuisbatterij-keuzehulp', 'Thuisbatterij-keuzehulp'), ('groepen-berekenen', 'Groepen berekenen'),
                                  ('ampere-berekenen', 'Ampère berekenen')])]
TB = [('Kiezen', [('thuisbatterij-keuzehulp', 'Keuzehulp: welke past?'), ('thuisbatterij', 'Thuisbatterij installeren'), ('kennisbank-sigenergy-thuisbatterij', 'Sigenergy uitgelegd')]),
      ('Rekenen', [('thuisbatterij-terugverdientijd-berekenen', 'Terugverdientijd'), ('salderen-stopt-berekenen', 'Salderen stopt 2027'), ('thuisbatterij-dynamisch-contract-berekenen', 'Dynamisch contract')]),
      ('Weten', [('kennisbank-thuisbatterij-hoeveel-kwh', 'Hoeveel kWh nodig?'), ('kennisbank-salderen-stopt-thuisbatterij', 'Salderen stopt: wat nu?'), ('kennisbank-thuisbatterij-subsidie', 'Subsidie en btw')])]
KEUK = [('keuken-voorbereiden', 'Keukeninstallatie compleet'), ('keuken-elektra-aanleggen', 'Elektra keuken aanleggen'),
        ('leidingwerk-keuken-verleggen', 'Leidingwerk verleggen'), ('inductiekookplaat-aansluiten', 'Inductiekookplaat aansluiten'),
        ('kookeiland-aansluiten', 'Kookeiland aansluiten'), ('kookgroep-aanleggen', 'Kookgroep en perilex'), ('keukenzaken', 'Voor keukenzaken')]
ZAK = [('bedrijfsinstallaties', 'Elektrotechnische installaties'), ('nieuwbouw-renovatie', 'Nieuwbouw en renovatie'),
       ('beheer-onderhoud', 'Technisch beheer en onderhoud'), ('nen-3140-inspectie', 'NEN 3140-inspectie'),
       ('beveiliging', 'Alarm- en camerasystemen'), ('https://laadpuntsnel.nl', 'Laadpalen via Laadpuntsnel')]
OVER = [('over-ons', 'Over Van Asch'), ('werkwijze', 'Werkwijze'), ('werkgebied', 'Werkgebied'), ('kennisbank', 'Kennisbank')]

def cols(G): return '<div class="dd2-cols">' + ''.join(f'<div><p class="dd2-h">{t}</p>{ul(L)}</div>' for t, L in G) + '</div>'
def it(label, dd, cls=''): return f'<div class="h2-it{cls}"><button type="button" class="h2-a" aria-expanded="false">{label} {CH}</button>{dd}</div>'
nav = ('<nav class="h2-nav" aria-label="Hoofdmenu">\n'
       + it('Particulier', f'<div class="dd2 dd2--tb dd2--pt">{cols(PART)}<a class="dd2-all" href="{U}/diensten/">Alle diensten bekijken {ARR}</a></div>') + '\n'
       + it('Thuisbatterij', f'<div class="dd2 dd2--tb">{cols(TB)}' + ft('thuisbatterij-keuzehulp', 'Keuzehulp thuisbatterij', '1 minuut', '6 korte vragen, direct advies en offerte.') + '</div>', ' h2-it--tb') + '\n'
       + it('Keukens', '<div class="dd2 dd2--1">' + ul(KEUK) + ft('keuken-check', 'Keuken-check', 'Keuzehulp', 'Hoeveel groepen heeft uw nieuwe keuken nodig?') + '</div>') + '\n'
       + it('Zakelijk', '<div class="dd2 dd2--1">' + ul(ZAK) + ft('offerte/?dienst=zakelijk', 'Zakelijke aanvraag', 'Zakelijk', 'Bedrijfspand, VvE of project: meestal binnen 1 werkdag reactie.') + '</div>') + '\n'
       + f'<div class="h2-it h2-it--r"><a class="h2-a" href="{U}/projecten/">Projecten</a></div>\n'
       + it('Over ons', '<div class="dd2 dd2--sm">' + ul(OVER) + '</div>') + '\n'
       + f'<div class="h2-it"><a class="h2-a" href="{U}/contact/">Contact</a></div>\n</nav>')
h = re.sub(r'<nav class="h2-nav".*?</nav>', lambda m: nav, h, count=1, flags=re.S)

def mdet(label, G=None, L=None):
    inner = ''
    if G:
        for t, LL in G: inner += f'<span class="h2-mh">{t}</span>' + ''.join(f'<a href="{href(s)}">{n}</a>' for s, n in LL)
    else:
        inner = ''.join(f'<a href="{href(s)}">{n}</a>' for s, n in L)
    return f'<details class="h2-md-tb"><summary>{label} {CH}</summary><div>{inner}</div></details>'
mob_old = re.search(r'<div class="h2-mob-in">(.*?)<a class="h2-ml h2-ml-st"', h, re.S)
mob_new = ('\n' + mdet('Particulier', G=PART) + '\n' + mdet('Thuisbatterij', G=TB) + '\n' + mdet('Keukens', L=KEUK) + '\n'
           + mdet('Zakelijk', L=ZAK) + f'\n<a class="h2-ml" href="{U}/projecten/">Projecten</a>\n' + mdet('Over ons', L=OVER)
           + f'\n<a class="h2-ml" href="{U}/contact/">Contact</a>\n')
h = h[:mob_old.start(1)] + mob_new + h[mob_old.end(1):]
open(P, 'w', encoding='utf-8').write(h)

CSS = """
/* menu6 */
.h2-nav .dd2.dd2--pt{width:780px!important;max-width:94vw!important;min-width:0}.h2-nav>.h2-it:first-child .dd2--pt ul{columns:1}.h2-nav .dd2--pt li a{white-space:nowrap;font-size:14.5px}.dd2--pt .dd2-cols{grid-template-columns:1fr 1.15fr 1fr}.dd2--pt .dd2-cols>div:last-child{background:var(--mint);border-radius:12px;padding-bottom:6px}
.dd2--pt .dd2-all{margin:8px 0 0;width:100%;justify-content:space-between;box-sizing:border-box}.dd2--pt .dd2-all .ic{width:16px;height:16px}
.dd2--1{width:300px}.dd2--1 ul{columns:1}.dd2--1 li a{white-space:normal}

"""
c = open(CSSP, encoding='utf-8').read()
c = re.sub(r'\n/\* menu6 \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', c, flags=re.S)
open(CSSP, 'w', encoding='utf-8').write(c.rstrip() + '\n' + CSS)
print('menu6 ok')
