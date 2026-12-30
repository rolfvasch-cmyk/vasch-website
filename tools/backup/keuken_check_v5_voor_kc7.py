"""Keuken-check v5 (30 dec): de keukentekening is het podium. Vragen: slopen, plek, apparaten, koken, afwerking, levering, tekening, fase, groepenkast.
Idempotent t.o.v. tools/backup/keuken-check_voor_kc5.html."""
import re, os
B = os.path.join(os.path.dirname(__file__), 'backup', 'keuken-check_voor_kc5.html')
P = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content', 'keuken-check.html')
s = open(B).read()
# 1. tekening: meubels markeren
i = s.find('<div class="kc2-v">'); e = s.find('<p class="kc2-cap"', i); t = s[i:e]
keep = {'M20 500H880', 'M200 0v64M300 0v64', 'M182 64h36l-6 20h-24zM282 64h36l-6 20h-24z'}
kast_s = t.find('<g data-k="kast"'); kast_e = t.find('</g>', kast_s) + 4
def tag(m):
    if kast_s <= m.start() < kast_e: return m.group(0)
    d = re.search(r'd="([^"]+)"', m.group(0)).group(1)
    if d in keep: return m.group(0)
    return m.group(0).replace('class="ln', 'class="ln fur', 1)
t = re.sub(r'<path class="ln[^"]*"[^>]*/>', tag, t)
# 2. extra lagen: hakwerk, tegels, gas, eiland, spookpunten (geest van de oude plek), label klaar
L = '#d7e6df'
wall = ''.join(f'<path d="M{x} {y}l14 -10M{x+6} {y+8}l10 -7"/>' for x, y in [(110,260),(230,300),(360,250),(470,300),(600,262),(150,330),(420,330),(660,320),(300,280),(540,336)])
tiles = ''.join(f'<path d="M70 {y}H700"/>' for y in range(244, 366, 20)) + ''.join(f'<path d="M{x} 236V364"/>' for x in range(90, 700, 30))
extra = (f'<g class="ks-wall">{wall}</g>'
         f'<g class="ks-tile">{tiles}</g>'
         '<g class="ks-gas"><path class="ks-gp" d="M612 500V420H600V384"/><path class="ks-gp2" d="M600 384V370"/>'
         '<g class="ks-cap"><rect class="ks-cap-b" x="591" y="366" width="18" height="18" rx="3"/><clipPath id="kscc"><rect x="591" y="366" width="18" height="18" rx="3"/></clipPath>'
         '<g clip-path="url(#kscc)"><path class="ks-thr" d="M580 386l14 -22M586 386l14 -22M592 386l14 -22M598 386l14 -22M604 386l14 -22M610 386l14 -22"/></g><rect class="ks-cap-t" x="589" y="363" width="22" height="5" rx="2"/></g>'
         '<text class="ks-t ks-gt" x="584" y="414" text-anchor="end">Gas afgedopt</text></g>'
         '<g class="ka-fx">'
         '<g class="ka-plug"><rect x="628" y="402" width="24" height="16" rx="3"/><path d="M634 402v-6M640 402v-6M646 402v-6"/></g>'
         '<g class="ka-zones"><ellipse cx="515" cy="362" rx="22" ry="4"/><ellipse cx="575" cy="362" rx="22" ry="4"/></g>'
         '<g class="ka-wplug"><rect x="321" y="328" width="18" height="14" rx="3"/><path d="M326 328v-5M334 328v-5"/></g><path class="ka-spark" d="M342 306l6 8-5 1 7 9"/>'
         '<circle class="ka-drop" cx="212" cy="334" r="4"/><path class="ka-wflow ka-wk" d="M240 500V372"/><path class="ka-wflow ka-ww" d="M252 500V372"/>'
         '<g class="ka-air"><path d="M520 160c-10-18 10-24 0-42"/><path d="M545 160c-10-18 10-24 0-42"/><path d="M570 160c-10-18 10-24 0-42"/></g>'
         '<g class="ka-mods"><rect x="24" y="162" width="40" height="8" rx="2"/><rect x="24" y="178" width="40" height="8" rx="2"/><rect x="24" y="194" width="40" height="8" rx="2"/><rect x="24" y="210" width="40" height="8" rx="2"/><rect x="24" y="226" width="40" height="8" rx="2"/></g>'
         '</g>'
         '<g class="ks-eil"><path class="ks-route" d="M640 500V512H420V500"/><path class="ks-island" d="M300 440h250v60h-250Z"/><path class="ks-island-t" d="M292 432h266v8h-266Z"/><circle class="ks-ep" cx="425" cy="452" r="9"/><text class="ks-t" x="425" y="480" text-anchor="middle">Kookeiland: via de vloer</text></g>'
         '<g class="ks-ghosts"></g>'
         '<g class="ks-done"><rect x="330" y="-9" width="240" height="30" rx="15"/><text x="450" y="11" text-anchor="middle">Klaar voor montage</text></g>')
t = t.replace('<g data-k="water" class="wl">', extra + '<g class="ks-inst"><g data-k="water" class="wl">', 1)
t = t.replace('<!--kchit-->', '</g><!--kchit-->', 1)
t = t.replace('<!--/kchit-->', '<!--/kchit--><g class="hit ks-hitgas" data-h="gas" tabindex="0" role="button" aria-label="Gasleiding afdoppen"><rect x="578" y="356" width="50" height="150" rx="10"/></g>', 1)
s = s[:i] + t + s[e:]
# 3. # groepenkast-podium blijft: bij de meterkastvragen gaat het beeld van de keuken naar de meterkast
# 4. vragen opnieuw
qa = s.find('<div class="kq" data-q="koop"'); qb = s.find('<div class="kq-res"')
apps = re.search(r'<div class="kq" data-q="apps".*?</div><button type="button" class="btn btn-cta kq-next">Volgende vraag</button></div>', s[qa:qb], re.S).group(0)
apps = re.sub(r'<label class="kc-a"><input type="checkbox" name="app" value="eiland">.*?</label>', '', apps, flags=re.S)
apps = apps.replace('Welke apparaten komen er in uw nieuwe keuken?', 'Welke apparaten komen er in de nieuwe keuken?').replace('In de tekening ziet u de groepen verschijnen.', 'Elk apparaat met een eigen groep krijgt in de tekening een gele lijn naar de groepenkast.')
kook = re.search(r'<div class="kq" data-q="kook".*?</div></div>', s[qa:qb], re.S).group(0)
kook = kook.replace('Bij een overstap van gas komt er een perilex-aansluiting bij en wordt de gasleiding afgedopt.', 'Stapt u over van gas, dan dopt onze installateur de gasleiding veilig af en komt er een perilex-aansluiting voor de kookplaat.')
kook = kook.replace('<h2 tabindex="-1">Hoe kookt u nu?</h2>', '<h2 tabindex="-1">Kookt u nu op gas?</h2>')
kook = kook.replace('<span><b>Op gas</b></span>', '<span><b>Ja, de gasleiding moet weg</b><small>Wij doppen de leiding veilig af</small></span>')
kook = kook.replace('<b>Elektrisch of inductie</b>', '<b>Nee, ik kook al elektrisch</b>')
lever = re.search(r'<div class="kq" data-q="lever".*?</div></div>', s[qa:qb], re.S).group(0)
tek = re.search(r'<div class="kq" data-q="tek".*?</div></div>', s[qa:qb], re.S).group(0)
fase = re.search(r'<div class="kq" data-q="fase".*?</div></div>', s[qa:qb], re.S).group(0)
kast = re.search(r'<div class="kq" data-q="kast".*?</div></div>', s[qa:qb], re.S).group(0)
kast = kast.replace('Open de meterkast en kijk naar de zekeringen.', 'In de tekening ziet u waar de nieuwe groepen bij komen. Open de meterkast en kijk naar de zekeringen.')
def radio(q, h2, hint, opts):
    o = ''.join(f'<label class="kq-o"><input type="radio" name="{q}" value="{v}"><span><b>{b}</b>' + (f'<small>{sm}</small>' if sm else '') + '</span></label>' for v, b, sm in opts)
    return f'<div class="kq" data-q="{q}" hidden><p class="kq-n">Vraag</p><h2 tabindex="-1">{h2}</h2><p class="kq-h">{hint}</p><div class="kq-os">{o}</div></div>'
slopen = radio('slopen', 'Moet de oude keuken eruit?', 'In de tekening ziet u wat er achter de kastjes zit: de leidingen en de aansluitingen.',
    [('ja', 'Ja, de oude keuken moet eruit', 'Wij slopen en voeren alles af'), ('leeg', 'Nee, de ruimte is al leeg', 'Nieuwbouw, of de keuken is al weg')])
plek = radio('plek', 'Komt de nieuwe keuken op dezelfde plek?', 'Op dezelfde plek kunnen de aansluitingen vaak blijven zitten. Komt de keuken anders te staan, dan verleggen wij ze naar de plek op uw tekening.',
    [('zelfde', 'Ja, op dezelfde plek', 'De installatie blijft waar die zit'), ('anders', 'Nee, op een andere plek', 'Wij verleggen elektra, water en afvoer'), ('eiland', 'Er komt een kookeiland', 'Stroom en water via de vloer naar het eiland')])
afw = ('<div class="kq" data-q="afwerk" hidden><p class="kq-n">Vraag</p><h2 tabindex="-1">Wat moet er na het leidingwerk gebeuren?</h2><p class="kq-h">Na het hak- en leidingwerk maken wij de wanden klaar. Kies wat u door ons wilt laten doen.</p><div class="kc-as">'
       '<label class="kc-a"><input type="checkbox" name="afw" value="stuc" checked><span><b>Stucwerk</b><small>Wanden strak na het hakwerk</small></span></label>'
       '<label class="kc-a"><input type="checkbox" name="afw" value="tegel"><span><b>Tegelwerk</b><small>Achterwand of vloer</small></span></label>'
       '<label class="kc-a"><input type="checkbox" name="afw" value="schilder"><span><b>Schilderwerk</b><small>Klaar voor de montage</small></span></label>'
       '</div><button type="button" class="btn btn-cta kq-next">Volgende vraag</button></div>')
new_q = slopen + plek + apps + kook + afw + lever + tek + fase + kast
s = s[:qa] + new_q + s[qb:]
s = re.sub(r'<p class="kq-n">Vraag \d+ van \d+</p>', '<p class="kq-n">Vraag</p>', s)
s = s.replace('<div class="kc2-seg" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>', '<div class="kc2-seg" aria-hidden="true">' + '<i></i>' * 9 + '</div>')
s = s.replace('<p>Acht korte vragen over uw keuken, de levering, de tekening en uw meterkast.', '<p>Negen korte vragen over uw keuken, de levering, de tekening en uw meterkast.')
s = s.replace('<section class="kc2 kc4" id="check"', '<section class="kc2 kc4 kc5" id="check"')
open(P, 'w').write(s)
print('ok', s.count('data-q='))
