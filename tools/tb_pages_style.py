"""Alle thuisbatterij-pagina's hetzelfde design (donkere kop zoals /thuisbatterij/ en de keuzehulp) en
de 3 rekentools elk een eigen beeld, zodat ze niet meer op elkaar lijken (Rolf 13 dec).
Terugverdientijd houdt het huis met zonnepanelen; salderen krijgt een aftelklok; dynamisch contract een dagprijs-grafiek.
Draai na tb_hub_order.py."""
import json, re, os
R = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
C = os.path.join(R, 'content')
PAGES = ['thuisbatterij-terugverdientijd-berekenen', 'salderen-stopt-berekenen', 'thuisbatterij-dynamisch-contract-berekenen',
         'thuisbatterij-amersfoort', 'kennisbank-thuisbatterij-hoeveel-kwh', 'kennisbank-thuisbatterij-subsidie',
         'kennisbank-sigenergy-thuisbatterij', 'kennisbank-salderen-stopt-thuisbatterij']
m = json.load(open(os.path.join(C, 'manifest.json'), encoding='utf-8'))
for p in PAGES:
    cls = m[p]['bodycls'].split()
    if 'tbd' not in cls: m[p]['bodycls'] = ' '.join(cls + ['tbd'])
json.dump(m, open(os.path.join(C, 'manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

CD = ('<div class="tbv tbv-cd" aria-hidden="true"><div class="tbv-ring"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="52"/><circle class="tbv-arc" cx="60" cy="60" r="52"/></svg>'
      '<div><b data-tbv-days>…</b><span>dagen</span></div></div><p class="tbv-t">tot salderen stopt op 1 januari 2027</p>'
      '<div class="tbv-cmp"><div><small>Nu</small><b>Teruglevering telt weg</b><i style="--v:100%"></i></div><div><small>Vanaf 2027</small><b>Netto 0 tot 4 cent per kWh</b><i class="lo" style="--v:12%"></i></div></div></div>')
# dagprijzen (winterdag, indicatief): goedkoop 's nachts, duur 's ochtends en 's avonds
pr = [.20,.18,.17,.17,.17,.19,.26,.34,.36,.30,.26,.24,.22,.22,.24,.27,.33,.41,.42,.40,.36,.30,.25,.22]
bars = ''
for i, v in enumerate(pr):
    hgt = round(v / .44 * 150); cl = 'g' if v < .2 else ('r' if v > .35 else 'm')
    bars += f'<rect class="{cl}" x="{8 + i * 21}" y="{170 - hgt}" width="15" height="{hgt}" rx="3" style="--i:{i}"/>'
DY = ('<div class="tbv tbv-dy" aria-hidden="true"><p class="tbv-t">Stroomprijs over een winterdag</p>'
      f'<svg viewBox="0 0 520 210"><g class="tbv-bars">{bars}</g>'
      '<path class="tbv-br" d="M8 186h120"/><text x="68" y="204">Laden: goedkoop</text><path class="tbv-br r" d="M344 186h96"/><text x="392" y="204">Ontladen: duur</text></svg>'
      '<div class="tbv-lg"><span class="g">Goedkoop</span><span class="m">Gemiddeld</span><span class="r">Duur</span></div></div>')
def swap(slug, new):
    f = os.path.join(C, slug + '.html'); h = open(f, encoding='utf-8').read()
    if 'class="tbv ' in h: return
    s = h.find('<div class="x-img--tba'); e = h.find('</section>')
    assert 0 < s < e, slug
    last = h.rfind('</div>', 0, e)
    h = h[:s] + new + h[last:]
    open(f, 'w', encoding='utf-8').write(h); print('beeld', slug)
swap('salderen-stopt-berekenen', CD)
swap('thuisbatterij-dynamisch-contract-berekenen', DY)

JS = '''/* tbv */(function(){var e=document.querySelectorAll('[data-tbv-days]');if(!e.length)return;var d=Math.max(0,Math.ceil((new Date(2027,0,1)-new Date())/864e5));
e.forEach(function(x){x.textContent=d;var a=x.closest('.tbv-ring');if(a)a.style.setProperty('--p',Math.min(1,d/365))})})();
'''
sj = os.path.join(R, 'assets', 'site.js'); t = open(sj, encoding='utf-8').read()
t = re.sub(r'\n?/\* tbv \*/.*?\}\)\(\);\n', '\n', t, flags=re.S)
open(sj, 'w', encoding='utf-8').write(t.rstrip('\n') + '\n' + JS)

CSS = r'''/* tbd */.tbd .x-hero,.tbd .lo-hero{background:radial-gradient(60% 70% at 75% 40%,rgba(29,107,85,.5) 0,rgba(6,20,15,0) 70%),radial-gradient(40% 40% at 90% 90%,rgba(242,178,0,.1) 0,rgba(6,20,15,0) 70%),#06140f}.tbd .x-hero>.c>div:first-child,.tbd .lo-hero{color:#e9f1ee}
.tbd .x-hero>.c>div:first-child h1,.tbd .lo-hero h1{color:#fff}.tbd .x-hero>.c>div:first-child .x-lead,.tbd .lo-hero .lo-lead,.tbd .x-hero>.c>div:first-child p,.tbd .lo-hero p{color:rgba(233,241,238,.8)}
.tbd .x-hero>.c>div:first-child .crumb,.tbd .x-hero>.c>div:first-child .crumb a,.tbd .lo-hero .crumb,.tbd .lo-hero .crumb a{color:rgba(233,241,238,.55)}
.tbd .x-hero>.c>div:first-child a:not(.btn),.tbd .lo-hero a:not(.btn){color:#7fd3b0}
.tbd .x-hero>.c>div:first-child .eyebrow{color:#7fd3b0}.tbd .x-hero>.c>div:first-child .x-ticks li{color:#e9f1ee}
.tbd .lo-hero .pj-tag{background:rgba(63,220,154,.15);color:#7fd3b0}.tbd .lo-hero .kb-by,.tbd .lo-hero .kb-by a{color:rgba(233,241,238,.6)}
.tbd .x-hero>.c>div:first-child .btn-line{color:#fff;border-color:rgba(255,255,255,.3);background:transparent}
.tbd .x-hero{padding-bottom:56px}.tbd .lo-hero{padding-bottom:44px}
.tbv{border-radius:24px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1);padding:28px;color:#e9f1ee}
.tbv-t{margin:0 0 14px;text-align:center;font-weight:700;color:rgba(233,241,238,.85)!important}
.tbv-ring{position:relative;width:220px;height:220px;margin:4px auto 14px}.tbv-ring svg{width:100%;height:100%;transform:rotate(-90deg)}
.tbv-ring circle{fill:none;stroke:rgba(255,255,255,.08);stroke-width:9}.tbv-ring .tbv-arc{stroke:#f2b200;stroke-linecap:round;stroke-dasharray:327;stroke-dashoffset:calc(327*(1 - var(--p,0)));transition:stroke-dashoffset 1.4s cubic-bezier(.2,.7,.2,1)}
.tbv-ring>div{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}.tbv-ring b{font-size:64px;line-height:1;font-weight:800;color:#fff;letter-spacing:-.04em}.tbv-ring span{color:#ffd98a;font-weight:700}
.tbv-cmp{display:grid;gap:12px}.tbv-cmp>div{display:grid;grid-template-columns:90px 1fr;gap:2px 10px;align-items:center}.tbv-cmp small{grid-row:1/3;color:rgba(233,241,238,.6);font-weight:700}.tbv-cmp b{font-size:15px}
.tbv-cmp i{display:block;height:8px;border-radius:4px;background:rgba(255,255,255,.08);position:relative;overflow:hidden}.tbv-cmp i::after{content:"";position:absolute;inset:0;width:var(--v);background:#3fdc9a;border-radius:4px;animation:tbvGrow 1.2s cubic-bezier(.2,.7,.2,1) .3s both}.tbv-cmp i.lo::after{background:#e2574c}
@keyframes tbvGrow{from{width:0}}
.tbv-dy svg{width:100%;height:auto;display:block}.tbv-bars rect{transform-box:fill-box;transform-origin:bottom;animation:tbvBar .6s cubic-bezier(.2,.7,.2,1) both;animation-delay:calc(var(--i)*40ms)}
@keyframes tbvBar{from{transform:scaleY(0)}}
.tbv-bars .g{fill:#3fdc9a}.tbv-bars .m{fill:rgba(233,241,238,.35)}.tbv-bars .r{fill:#f2b200}
.tbv-br{stroke:#3fdc9a;stroke-width:3;stroke-linecap:round}.tbv-br.r{stroke:#f2b200}.tbv-dy text{fill:rgba(233,241,238,.75);font:700 12px Figtree,Arial,sans-serif;text-anchor:middle}
.tbv-lg{display:flex;justify-content:center;gap:16px;margin-top:10px;font-size:13px;color:rgba(233,241,238,.7)}.tbv-lg span::before{content:"";display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:6px;vertical-align:-1px}.tbv-lg .g::before{background:#3fdc9a}.tbv-lg .m::before{background:rgba(233,241,238,.35)}.tbv-lg .r::before{background:#f2b200}
@media(max-width:900px){.tbv{padding:20px;margin-top:18px}.tbv-ring{width:170px;height:170px}.tbv-ring b{font-size:48px}}
@media(prefers-reduced-motion:reduce){.tbv *{animation:none!important;transition:none!important}}
'''
cs = os.path.join(R, 'assets', 'style.css'); t = open(cs, encoding='utf-8').read()
t = re.sub(r'\n/\* tbd \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', t, flags=re.S)
open(cs, 'w', encoding='utf-8').write(t.rstrip('\n') + '\n' + CSS)
print('ok')
