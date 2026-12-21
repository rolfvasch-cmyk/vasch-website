"""Homepage-hero v2 (21 dec, wens Rolf: 'eerste stuk met bewegende stuk is nog oude versie').
Uit het nieuwe ontwerp (canvas 'Van Asch homepage concept'):
1. labels in de bewegende tekening zijn klikbaar (en groter), hover geel;
2. groot Storingsdienst-blok direct onder de snelkeuzetegels, met 'Belt u na sluitingstijd? Blijf na het bandje aan de lijn';
3. dezelfde na-sluitingstijd-melding op /storingen/.
Idempotent (markers <!--hh2-->, <!--hh2s-->, /* hh2 */)."""
import re, os
H = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
C = os.path.join(H, 'content')
U = '{{U}}'; T = '{{T}}'
LINK = {'Aansluiting': '3-fase-aansluiting', 'Groepenkast': 'groepenkast-vervangen', 'Bedrading': 'elektrotechnische-installaties',
        'Zonnepanelen': 'zonnepanelen-aansluiten', 'Thuisbatterij': 'thuisbatterij', 'Bedrijfspanden': 'bedrijfsinstallaties'}
NA = ('<div class="hh2-na"><b>Belt u na sluitingstijd?</b> Blijf na het bandje aan de lijn. '
      'U wordt dan doorverbonden met onze storingsdienst.</div>')
STO = ('<!--hh2--><section class="hh2-sto" id="storing"><div class="hh2-in">'
       f'<img src="{T}/img/meterkast-installatie.webp" width="800" height="1452" alt="Monteur van Van Asch aan het werk in een groepenkast" loading="lazy">'
       '<div class="hh2-tx"><p class="hh2-k"><span class="h2-st-dot" aria-hidden="true"></span>24 uur per dag, 7 dagen per week</p>'
       '<h2>Storingsdienst</h2>'
       '<p>Bij een storing wilt u snel iemand die weet wat hij doet. Bel ons en een eigen monteur zoekt de oorzaak en lost het veilig op.</p>'
       '<ul><li>Stroom uit in (een deel van) het huis</li><li>Aardlek die blijft uitslaan</li><li>Kortsluiting of brandlucht</li>'
       '<li>Storing na onweer of lekkage</li><li>Storing in een bedrijfspand</li><li>Groep die steeds uitvalt</li></ul>'
       + NA +
       '<div class="hh2-b"><a class="hc-btn hc-btn--y" href="tel:+31332022455">Bel 033 202 24 55</a>'
       f'<a class="hc-btn hc-btn--w" href="{U}/storingen/">Wat kunt u zelf doen?</a>'
       '<a class="hc-btn hc-btn--w" href="https://wa.me/31639246625">WhatsApp 06 39 24 66 25</a></div>'
       '</div></div></section><!--/hh2-->')

p = os.path.join(C, 'index.html'); t = open(p, encoding='utf-8').read()
# 1. klikbare labels: eerst eventuele eerdere <a> weghalen, dan opnieuw omwikkelen
t = re.sub(r'<a class="hcb-a"[^>]*>(<g class="hcb-lb".*?</g>)</a>', r'\1', t, flags=re.S)
def wrap(m):
    g = m.group(0); name = re.search(r'</tspan>\s*([^<]+)</text>', g).group(1).strip()
    g = re.sub(r'transform="translate\(([\d. ]+)\)(?: scale\([\d.]+\))?"', r'transform="translate(\1) scale(1.3)"', g)
    return f'<a class="hcb-a" href="{U}/{LINK[name]}/" aria-label="{name}">{g}</a>'
t = re.sub(r'<g class="hcb-lb".*?</g>', wrap, t, flags=re.S)
# 2. storingsblok na de snelkeuzetegels
t = re.sub(r'<!--hh2-->.*?<!--/hh2-->', '', t, flags=re.S)
i = t.find('<section class="hc-quick">'); j = t.find('</section>', i) + len('</section>')
t = t[:j] + STO + t[j:]
open(p, 'w', encoding='utf-8').write(t)

# 3. storingspagina
sp = os.path.join(C, 'storingen.html'); s = open(sp, encoding='utf-8').read()
s = re.sub(r'<!--hh2s-->.*?<!--/hh2s-->', '', s, flags=re.S)
s = re.sub(r'(<p class="s3-sub">.*?</p>)', lambda m: m.group(1) + '<!--hh2s-->' + NA + '<!--/hh2s-->', s, count=1, flags=re.S)
open(sp, 'w', encoding='utf-8').write(s)

cp = os.path.join(H, 'assets', 'style.css'); css = open(cp, encoding='utf-8').read()
css = re.sub(r'/\* hh2 \*/[^\n]*\n', '', css)
css += ('/* hh2 */.hcb a.hcb-a{cursor:pointer}.hcb a.hcb-a rect{transition:fill .2s}.hcb a.hcb-a text{transition:fill .2s}'
        '.hcb a.hcb-a:hover rect,.hcb a.hcb-a:focus rect{fill:#f2b200}.hcb a.hcb-a:hover text,.hcb a.hcb-a:hover .n,.hcb a.hcb-a:focus text,.hcb a.hcb-a:focus .n{fill:#0b2c22}'
        '.hc-quick:has(+.hh2-sto){background:linear-gradient(transparent 64px,#062419 64px)}.hh2-sto{background:#062419;color:#cfe0d8;padding-top:56px}.hh2-in{max-width:1320px;margin:0 auto;display:flex;flex-wrap:wrap}'
        '.hh2-in>img{flex:1 1 440px;min-width:300px;height:auto;min-height:520px;align-self:stretch;object-fit:cover;object-position:50% 35%;display:block}'
        '.hh2-tx{flex:1 1 520px;padding:clamp(48px,6vw,88px) clamp(22px,4vw,56px)}'
        '.hh2-k{margin:0 0 14px;display:flex;align-items:center;gap:10px;color:#f2b200;font-weight:600}'
        '.hh2-sto h2{margin:0 0 20px;color:#fff;font-size:clamp(36px,4.2vw,60px);letter-spacing:-.02em;line-height:1.1}'
        '.hh2-tx>p{max-width:540px;margin:0 0 24px}'
        '.hh2-tx ul{margin:0 0 30px;padding:0;list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px 24px;color:#fff}'
        '.hh2-tx li{padding-left:22px;position:relative}.hh2-tx li::before{content:"";position:absolute;left:0;top:.55em;width:8px;height:8px;border-radius:50%;background:#f2b200}'
        '.hh2-na{margin:0 0 28px;padding:18px 20px;background:rgba(242,178,0,.12);border-left:3px solid #f2b200;color:#fff;max-width:560px;border-radius:0 10px 10px 0}'
        '.hh2-na b{display:block;margin-bottom:4px}.hh2-b{display:flex;gap:12px;flex-wrap:wrap}'
        '.s3-call .hh2-na{margin:14px 0;font-size:15px;color:var(--ink);background:#fff6d6}'
        '@media(max-width:640px){.hh2-in>img{min-height:0;height:300px}.hh2-sto{padding-top:32px}}\n')
open(cp, 'w', encoding='utf-8').write(css)
print('home_hero2: labels', t.count('class="hcb-a"'), 'storingsblok ok')
