"""Particulier | Zakelijk-schakelaar (Rolf 16 dec: 'alles zakelijk, ook offerte; symbooltje achter logo mooier;
op hoofdpagina: klik op zakelijk = naar de zakelijke kant').

- _header.html: schakelaar naast het logo (Particulier actief), menu-item 'Zakelijk' (uitklap) eruit,
  mobiel menu: schakelaar bovenaan, zakelijk-uitklap eruit.
- Gedeelde pagina's (contact, offerte, projecten, over ons, werkwijze, werkgebied, storingen, beveiliging, bedankt,
  projectpagina's) worden zakelijk als de bezoeker van de zakelijke kant komt: PHP/preview zetten data-side="mix",
  een klein script zet body.zk en wisselt header/footer uit een <template>. Google ziet altijd de standaardversie,
  dus geen extra of dubbele pagina's.
- Teksten op gedeelde pagina's: data-zk="..." (en data-zksrc op foto's) wordt in zakelijke stand ingewisseld.
- Offerte: zakelijke tegels (Bedrijfsinstallatie, NEN 3140, Vastgoedbeheer, Nieuwbouw, Beveiliging, Keukenbedrijf,
  Laadplein, Storing), particuliere tegels verborgen in zakelijke stand.
Draai NA menu6.py/zakelijk.py en VOOR zakelijk_menu.py. Idempotent."""
import os, re, json
B = os.path.join(os.path.dirname(__file__), '..', 'vasch-site'); C = os.path.join(B, 'content')
U = '{{U}}'
HOME = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/></svg>'
BLD = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M12 6h.01M16 6h.01M8 10h.01M12 10h.01M16 10h.01M8 14h.01M12 14h.01M16 14h.01"/></svg>'


def switch(side, mob=False):
    on = lambda s: ' on" aria-current="true' if s == side else ''
    return (f'<div class="vsw{" vsw--m" if mob else ""}" role="group" aria-label="Particulier of zakelijk">'
            f'<a class="vsw-a{on("pt")}" href="{U}/" data-side="pt">{HOME}<span>Particulier</span></a>'
            f'<a class="vsw-a{on("zk")}" href="{U}/zakelijk/" data-side="zk">{BLD}<span>Zakelijk</span></a></div>')


# ---------- particuliere header ----------
HP = os.path.join(C, '_header.html'); h = open(HP, encoding='utf-8').read()
h = re.sub(r'<div class="vsw[^"]*".*?</a></div>', '', h, flags=re.S)
h = re.sub(r'<div class="h2-it"><button type="button" class="h2-a" aria-expanded="false">Zakelijk .*?</div></div>\n?', '', h, count=1, flags=re.S)
h = re.sub(r'<details class="h2-md-tb"><summary>Zakelijk .*?</details>\n?', '', h, count=1, flags=re.S)
h = re.sub(r'(<a class="logo"[^>]*>.*?</a>)', lambda m: m.group(1) + '\n' + switch('pt'), h, count=1, flags=re.S)
# 'Particulier' als menu-item dubbelt met de schakelaar: heet nu 'Diensten'
h = h.replace('aria-expanded="false">Particulier <svg', 'aria-expanded="false">Diensten <svg', 1).replace('<summary>Particulier <svg', '<summary>Diensten <svg', 1)
h = h.replace('<div class="h2-mob-in">', '<div class="h2-mob-in">\n' + switch('pt', True), 1)
assert h.count('aria-label="Particulier of zakelijk"') == 2
assert '>Zakelijk <svg' not in h
open(HP, 'w', encoding='utf-8').write(h)

# ---------- manifest: wie is zakelijk, wie gedeeld ----------
MP = os.path.join(C, 'manifest.json'); m = json.load(open(MP, encoding='utf-8'))
def cls(s, add=None, rm=None):
    b = [x for x in (m[s].get('bodycls') or '').split() if x != rm]
    if add and add not in b: b.append(add)
    m[s]['bodycls'] = ' '.join(b)
cls('beveiliging', rm='zk')                      # woning en bedrijf: gedeeld
cls('elektricien-bedrijven-amersfoort', add='zk')
json.dump(m, open(MP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------- teksten op gedeelde pagina's ----------
def dz(path, old, zk, count=1):
    p = os.path.join(C, path); s = open(p, encoding='utf-8').read()
    if zk in s: return
    assert old in s, (path, old[:60]); s = s.replace(old, old[:-1] + f' data-zk="{zk}">' if old.endswith('>') else old, count)
    open(p, 'w', encoding='utf-8').write(s)

def attr(path, pattern, add):
    p = os.path.join(C, path); s = open(p, encoding='utf-8').read()
    if add in s: return
    s2, n = re.subn(pattern, lambda mm: mm.group(0)[:-1] + ' ' + add + '>', s, count=1)
    assert n, (path, pattern); open(p, 'w', encoding='utf-8').write(s2)

# offerte
attr('offerte.html', r'<h1>', 'data-zk="Zakelijke aanvraag"')
attr('offerte.html', r'<p class="lo-lead">', 'data-zk="Vraag vrijblijvend een offerte aan voor uw bedrijfspand, vastgoed of project. Wij nemen meestal binnen 1 werkdag contact met u op."')
_op = os.path.join(C, 'offerte.html'); _o = open(_op, encoding='utf-8').read()
_o = _o.replace(' / <span>Offerte aanvragen</span></nav>', ' / <span data-zk="Zakelijke aanvraag">Offerte aanvragen</span></nav>', 1); open(_op, 'w', encoding='utf-8').write(_o)
attr('offerte.html', r'<img src="\{\{T\}\}/img/p/groepenkast-nieuw-3fase\.webp"[^>]*>', 'data-zksrc="{{T}}/img/p/verdeelkast-vve.webp"')
# contact
attr('contact.html', r'<p class="[^"]*lead[^"]*">', 'data-zk="Zakelijke vraag, project of storing? Bel, app of mail ons. Wij denken graag met u mee."')

# ---------- offerte: tegels ----------
OP = os.path.join(C, 'offerte.html'); o = open(OP, encoding='utf-8').read()
def tile(val, cl=None, b=None, sm=None):
    global o
    m_ = re.search(r'<label class="of-tile[^"]*"><input type="radio" name="dienst" value="' + val + r'" required>.*?</label>', o, re.S)
    assert m_, val; t = m_.group(0)
    if cl and cl not in t: t = t.replace('class="of-tile', f'class="of-tile {cl}', 1)
    if b and 'data-zk' not in t.split('</b>')[0]: t = re.sub(r'<b>', f'<b data-zk="{b}">', t, count=1)
    if sm and 'data-zk' not in t.split('<small')[1]: t = re.sub(r'<small>', f'<small data-zk="{sm}">', t, count=1)
    o = o.replace(m_.group(0), t)
for v in ['groepenkast', 'kookgroep', 'elektra', 'duurzaam']: tile(v, 'of-pt')
tile('zakelijk', b='Bedrijfsinstallatie', sm='Aanleg en uitbreiding')
tile('renovatie', sm='Voor aannemers en ontwikkelaars')
tile('keuken', b='Keukenbedrijf', sm='Montages voor uw klanten')
tile('beveiliging', sm='Camera, alarm, toegang')
tile('storing', sm='Stilstand of uitval, 24/7')
o = o.replace('<small>Via Laadpuntsnel ↗</small>', '<small>Via Laadpuntsnel ↗</small>')
o = re.sub(r'(<a class="of-tile of-tile--ext"[^>]*>.*?<b)>Laadpaal<', r'\1 data-zk="Laadplein">Laadpaal<', o, count=1, flags=re.S) if 'data-zk="Laadplein"' not in o else o
CHK = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 12l2 2 4-4"/><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>'
WRN = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18v3h3l6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/></svg>'
if 'data-sub="nen3140"' not in o:
    extra = (f'<label class="of-tile of-zk"><input type="radio" name="dienst" value="zakelijk" data-sub="nen3140" required><span class="of-ti">{CHK}</span><span class="of-tt"><b>NEN 3140-inspectie</b><small>Keuring met rapport</small></span></label>'
             f'<label class="of-tile of-zk"><input type="radio" name="dienst" value="zakelijk" data-sub="onderhoud" required><span class="of-ti">{WRN}</span><span class="of-tt"><b>Vastgoedbeheer</b><small>Onderhoud en storingen</small></span></label>')
    i = o.find('<label class="of-tile"><input type="radio" name="dienst" value="renovatie"')
    if i < 0: i = re.search(r'<label class="of-tile[^"]*"><input type="radio" name="dienst" value="renovatie"', o).start()
    o = o[:i] + extra + o[i:]
# 'Hoe kookt u nu?' is niet voor keukenbedrijven
o = re.sub(r'<fieldset class="oq"( data-for="keuken"[^>]*><legend>Hoe kookt u nu\?)', r'<fieldset class="oq oq-pt"\1', o, count=1)
open(OP, 'w', encoding='utf-8').write(o)

# ---------- offerte.js ----------
JP = os.path.join(B, 'assets', 'offerte.js'); j = open(JP, encoding='utf-8').read()
if 'ZK=' not in j:
    j = j.replace("function dienst(){", "var ZK=document.body.classList.contains('zk');if(ZK){var fm=f.querySelector('[name=formulier]');if(fm)fm.value='Zakelijke aanvraag'}\n  function tname(){var r=f.querySelector('input[name=dienst]:checked');if(!r)return '';var b=r.closest('.of-tile');b=b&&b.querySelector('b');return ZK&&b?b.textContent:(NAMES[r.value]||'')}\n  function dienst(){", 1)
    j = j.replace("f.querySelectorAll('[data-for]').forEach(function(q){var on=q.dataset.for.split(' ').indexOf(d)>-1;",
                  "f.querySelectorAll('[data-for]').forEach(function(q){var on=q.dataset.for.split(' ').indexOf(d)>-1&&!(ZK&&q.classList.contains('oq-pt'));", 1)
    j = j.replace("f.querySelector('.of-bedrijf').hidden=!(d==='zakelijk'||aann);", "f.querySelector('.of-bedrijf').hidden=!(d==='zakelijk'||aann||ZK);", 1)
    j = j.replace("var n=NAMES[d]||'';", "var n=tname();", 1)
    j = j.replace("esc(NAMES[dienst()]||'')", "esc(tname())", 1)
    j = j.replace("var rows=[['Dienst',NAMES[dienst()]||'']];", "var rows=[['Dienst',tname()]];", 1)
    j = j.replace("if(t.name==='dienst'){apply();", "if(t.name==='dienst'){if(t.dataset.sub){var so=f.querySelector('input[name=zk_wat][value=\"'+t.dataset.sub+'\"]');if(so)so.checked=true}apply();", 1)
    assert j.count('tname()') == 4 and 'oq-pt' in j and 'aann||ZK' in j and 'dataset.sub' in j, 'offerte.js patch'
    open(JP, 'w', encoding='utf-8').write(j)

# ---------- site.js: schakelaar onthoudt keuze, projecten filteren ----------
SP = os.path.join(B, 'assets', 'site.js'); sj = open(SP, encoding='utf-8').read()
sj = re.sub(r'\n/\* vsw \*/.*?/\* /vsw \*/', '', sj, flags=re.S)
sj += ("\n/* vsw */\n(function(){document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.vsw-a');if(!a)return;try{localStorage.setItem('vside',a.dataset.side)}catch(x){}});"
       "if(document.body.classList.contains('zk')&&document.body.getAttribute('data-side')==='mix'){var pf=document.querySelector('.pj-f[data-f=\"Zakelijk\"]');if(pf)setTimeout(function(){pf.click()},0)}})();\n/* /vsw */\n")
open(SP, 'w', encoding='utf-8').write(sj)

# ---------- CSS ----------
CSSP = os.path.join(B, 'assets', 'style.css'); c = open(CSSP, encoding='utf-8').read()
c = re.sub(r'\n/\* vsw \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', c, flags=re.S)
c = c.rstrip() + '''
/* vsw */
.h2 .logo{flex:none}
.vsw{display:inline-flex;align-items:center;gap:2px;padding:3px;margin:0 6px 0 16px;border-radius:999px;background:#f2f5f3;border:1px solid #e1e9e5;flex:none}
.vsw-a{display:inline-flex;align-items:center;gap:6px;height:32px;padding:0 13px;border-radius:999px;font:600 13.5px/1 Inter,system-ui,sans-serif;color:#51605a;text-decoration:none;white-space:nowrap;transition:background .2s,color .2s,box-shadow .2s}
.vsw-a .ic{width:15px;height:15px;flex:none;stroke-width:2}
.vsw-a:hover{color:var(--va);background:rgba(255,255,255,.8)}
.vsw-a.on{background:var(--va);color:#fff;box-shadow:0 2px 8px rgba(13,43,34,.22)}
.vsw-a.on .ic{color:var(--y,#f2b200)}
body.zk .vsw{background:#eef2f8;border-color:#d9e2ee}
body.zk .vsw-a.on{background:linear-gradient(180deg,#183a66,#0f2340);box-shadow:0 2px 10px rgba(15,35,64,.3)}
.vsw--m{display:flex;margin:0 0 14px;padding:4px}.vsw--m .vsw-a{flex:1;justify-content:center;height:42px;font-size:15px}
.h2 .h2-c>.vsw--m{display:none}
@media (max-width:1440px){.vsw{margin-left:12px}.vsw-a{padding:0 11px}}
@media (max-width:1280px){.h2 .h2-c>.vsw{margin-right:auto}}
@media (max-width:640px){.h2 .h2-c>.vsw{margin-left:8px;padding:2px}.h2 .h2-c>.vsw .vsw-a{height:28px;padding:0 10px;font-size:12.5px;gap:5px}.h2 .h2-c>.vsw .vsw-a:not(.on){display:none}body:not(.zk) .h2 .h2-c>.vsw{display:none}}
.page-hc:not(.open) .hd.h2:not(.hdw) .h2-c>.vsw{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.2)}
.page-hc:not(.open) .hd.h2:not(.hdw) .h2-c>.vsw .vsw-a{color:rgba(255,255,255,.8)}.page-hc:not(.open) .hd.h2:not(.hdw) .h2-c>.vsw .vsw-a:hover{color:#fff;background:rgba(255,255,255,.1)}
.page-hc:not(.open) .hd.h2:not(.hdw) .h2-c>.vsw .vsw-a.on{background:#fff;color:var(--va);box-shadow:0 2px 10px rgba(0,0,0,.25)}.page-hc:not(.open) .hd.h2:not(.hdw) .h2-c>.vsw .vsw-a.on .ic{color:var(--leaf)}
body.zk .of-pt,body:not(.zk) .of-zk{display:none!important}
body.zk{--lo-g:#235c9e;--lo-g2:#0f2340}
body.zk .of-tile:not(:has(input:checked)) .of-ti{background:#e9eff7;color:#183a66}
body.zk .of-tile:has(input[value=zakelijk]:not([data-sub])){order:1}body.zk .of-tile:has([data-sub=nen3140]){order:2}body.zk .of-tile:has([data-sub=onderhoud]){order:3}
body.zk .of-tile:has([value=renovatie]){order:4}body.zk .of-tile:has([value=beveiliging]){order:5}body.zk .of-tile:has([value=keuken]){order:6}body.zk .of-tile--ext{order:7}body.zk .of-tile:has([value=storing]){order:8}
'''
open(CSSP, 'w', encoding='utf-8').write(c)
print('zijde ok')
