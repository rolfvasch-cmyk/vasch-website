"""Voorbeeld-installatietekeningen keuken (21 dec, wens Rolf: 'voorbeelden van keukentekening op de website').
Twee getekende voorbeelden in de huisstijl (wandaanzicht + bovenaanzicht met kookeiland), duidelijk als VOORBEELD:
de echte maten staan op de tekening van de keukenzaak. Op keuken-check en keuken-voorbereiden.
Idempotent: marker <!--ktek-->...<!--/ktek--> en /* ktek */ in style.css."""
import re, os
H = os.path.join(os.path.dirname(__file__), '..', 'vasch-site'); C = os.path.join(H, 'content')

def pt(x, y, n, lab, dx=10, dy=-10, anchor='start'):
    return (f'<g class="kt-p"><circle cx="{x}" cy="{y}" r="9"/><text class="kt-n" x="{x}" y="{y+4}" text-anchor="middle">{n}</text>'
            f'<text class="kt-l" x="{x+dx}" y="{y+dy}" text-anchor="{anchor}">{lab}</text></g>')
def hm(x, y1, y2, lab):  # maatlijn
    return (f'<g class="kt-m"><line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}"/><line x1="{x-5}" y1="{y1}" x2="{x+5}" y2="{y1}"/>'
            f'<line x1="{x-5}" y1="{y2}" x2="{x+5}" y2="{y2}"/><text x="{x-8}" y="{(y1+y2)/2+4}" text-anchor="end">{lab}</text></g>')

# wandaanzicht: vloer y=380, 1 cm ~ 1.5 px (werkblad 90 cm -> y=245)
WAND = ('<svg viewBox="0 0 640 420" role="img" aria-label="Voorbeeld installatietekening keuken, wandaanzicht met aansluitpunten en hoogtes">'
 '<rect class="kt-bg" width="640" height="420" rx="14"/>'
 '<line class="kt-f" x1="40" y1="380" x2="610" y2="380"/>'
 # onderkasten + werkblad
 '<rect class="kt-k" x="110" y="252" width="420" height="128"/><rect class="kt-b" x="104" y="240" width="432" height="12"/>'
 '<line class="kt-k" x1="215" y1="252" x2="215" y2="380"/><line class="kt-k" x1="320" y1="252" x2="320" y2="380"/><line class="kt-k" x1="425" y1="252" x2="425" y2="380"/>'
 # bovenkasten + afzuigkap
 '<rect class="kt-k" x="110" y="60" width="150" height="100"/><rect class="kt-k" x="400" y="60" width="130" height="100"/>'
 '<path class="kt-k" d="M285 60h90v60l25 40h-140l25-40z"/>'
 # hoge kast oven/koelkast
 '<rect class="kt-k" x="540" y="60" width="70" height="320"/><rect class="kt-k" x="548" y="200" width="54" height="44"/>'
 + hm(80, 380, 240, '90 cm') + hm(80, 240, 205, '+ 20 cm') +
 pt(150, 205, 1, 'Stopcontact werkblad', 0, -18, 'middle') + pt(470, 205, 1, 'Stopcontact werkblad', 0, -18, 'middle')
 + pt(330, 52, 2, 'Afzuigkap', 18, 4) + pt(367, 345, 3, 'Kookgroep (perilex)', 0, 30, 'middle')
 + pt(265, 345, 4, 'Vaatwasser', 0, 30, 'middle') + pt(160, 345, 5, 'Quooker', 0, 30, 'middle')
 + pt(575, 222, 6, 'Oven', -16, 4, 'end') + pt(575, 320, 7, 'Koelkast', -16, 4, 'end')
 + '<path class="kt-w" d="M175 380v-35M182 380v-35"/>'
 '<text class="kt-t" x="40" y="34">Wandaanzicht</text></svg>')

PLAN = ('<svg viewBox="0 0 640 420" role="img" aria-label="Voorbeeld installatietekening keuken, bovenaanzicht met kookeiland en leidingen">'
 '<rect class="kt-bg" width="640" height="420" rx="14"/>'
 '<path class="kt-wall" d="M40 60h560v320"/>'
 '<rect class="kt-k" x="60" y="70" width="400" height="60"/><rect class="kt-k" x="520" y="70" width="70" height="140"/>'
 '<rect class="kt-k" x="150" y="230" width="260" height="90" rx="4"/>'
 '<rect class="kt-g" x="560" y="300" width="34" height="60"/><text class="kt-l" x="556" y="352" text-anchor="end">Groepenkast</text>'
 # leidingen
 '<path class="kt-c" d="M577 300V250H500V100H120"/><path class="kt-c" d="M577 300V275H280"/>'
 '<path class="kt-c" d="M584 300V230H230v45"/><path class="kt-wtr" d="M90 130v80h170v45"/>'
 + pt(120, 100, 1, 'Wandcontactdozen', 0, -18, 'middle') + pt(300, 100, 4, 'Vaatwasser', 0, -18, 'middle')
 + pt(555, 140, 6, 'Oven + koelkast', 0, -86, 'middle') + pt(280, 275, 3, 'Kookgroep eiland', 0, 34, 'middle')
 + pt(230, 275, 1, 'Stopcontact eiland', -12, 34, 'end') + pt(260, 255, 5, 'Water eiland', 12, -14)
 + '<text class="kt-t" x="40" y="34">Bovenaanzicht met kookeiland</text>'
 '<g class="kt-lg"><line class="kt-c" x1="60" y1="400" x2="90" y2="400"/><text x="96" y="404">Elektra (eigen groep)</text>'
 '<line class="kt-wtr" x1="270" y1="400" x2="300" y2="400"/><text x="306" y="404">Water en afvoer (vloer)</text></g></svg>')

SEC = ('<!--ktek--><section class="x-sec ktek" id="voorbeeld-tekening"><div class="c">'
 '<div class="ktek-h"><p class="eyebrow">Voorbeeld</p><h2>Zo ziet een installatietekening van een keuken eruit</h2>'
 '<p class="x-lead">Uw keukenzaak maakt een installatietekening. Daarop staat waar elk stopcontact, de kookgroep, de oven, de vaatwasser '
 'en het water komen, en op welke hoogte. Wij werken die tekening op de millimeter uit. Hieronder twee voorbeelden; '
 'de maten op uw eigen tekening zijn leidend.</p></div>'
 '<div class="ktek-g"><figure>' + WAND + '<figcaption>Wandaanzicht: aansluitpunten en hoogtes boven de vloer en het werkblad.</figcaption></figure>'
 '<figure>' + PLAN + '<figcaption>Bovenaanzicht: welke leiding waar loopt, ook naar het kookeiland.</figcaption></figure></div>'
 '<ol class="ktek-lg"><li><b>1</b> Stopcontacten werkblad, vaak op 2 groepen</li><li><b>2</b> Afzuigkap</li>'
 '<li><b>3</b> Kookgroep: perilex of 2 groepen voor inductie</li><li><b>4</b> Vaatwasser, eigen groep</li>'
 '<li><b>5</b> Quooker of kokendwaterkraan</li><li><b>6</b> Oven of combimagnetron, eigen groep</li><li><b>7</b> Koelkast</li></ol>'
 '<p class="ktek-cta">Heeft u de tekening van uw keukenzaak? <a class="lo-btn" href="{{U}}/offerte/">Stuur hem mee met uw aanvraag</a> '
 'Nog geen tekening? <a href="{{U}}/keuken-check/">Doe de keuken-check</a></p></div></section><!--/ktek-->')

PLACES = {'keuken-voorbereiden': '<section class="sec" id="werkwijze">', 'keuken-check': '<section class="sec sec--stone">'}
for s, anchor in PLACES.items():
    p = os.path.join(C, s + '.html'); t = open(p, encoding='utf-8').read()
    t = re.sub(r'<!--ktek-->.*?<!--/ktek-->', '', t, flags=re.S)
    sec = SEC if s != 'keuken-check' else SEC.replace(' Nog geen tekening? <a href="{{U}}/keuken-check/">Doe de keuken-check</a>', ' Nog geen tekening? Start de keuken-check bovenaan deze pagina.')
    i = t.find(anchor); assert i > 0, s
    t = t[:i] + sec + t[i:]
    open(p, 'w', encoding='utf-8').write(t)

cp = os.path.join(H, 'assets', 'style.css'); css = open(cp, encoding='utf-8').read()
css = re.sub(r'/\* ktek \*/[^\n]*\n', '', css)
css += ('/* ktek */.ktek-h{max-width:780px}.ktek-h h2{margin:6px 0 12px}.ktek-g{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:28px}.ktek figure{margin:0}'
 '.ktek svg{width:100%;height:auto;display:block}.ktek figcaption{font-size:14px;color:#5b6a64;margin-top:8px}'
 '.kt-bg{fill:#0b2c22}.kt-k{fill:none;stroke:rgba(233,241,238,.55);stroke-width:1.5}.kt-b{fill:rgba(233,241,238,.25)}'
 '.kt-f,.kt-wall{fill:none;stroke:rgba(233,241,238,.8);stroke-width:3}.kt-g{fill:rgba(242,178,0,.25);stroke:#f2b200}'
 '.kt-c{fill:none;stroke:#f2b200;stroke-width:2.5;stroke-dasharray:6 4}.kt-wtr,.kt-w{fill:none;stroke:#5ab4ff;stroke-width:2.5}'
 '.kt-p circle{fill:#f2b200}.kt-n{fill:#0b2c22;font:700 11px/1 Inter,Arial,sans-serif}'
 '.kt-l,.kt-lg text,.kt-m text{fill:#e9f1ee;font:600 12px/1 Inter,Arial,sans-serif}.kt-t{fill:#f2b200;font:700 14px/1 Inter,Arial,sans-serif;letter-spacing:.04em}'
 '.kt-m line{stroke:rgba(233,241,238,.6);stroke-width:1}'
 '.ktek-lg{list-style:none;padding:0;margin:22px 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:8px 22px;font-size:15px}'
 '.ktek-lg b{display:inline-grid;place-items:center;width:22px;height:22px;border-radius:50%;background:#f2b200;color:#0b2c22;font-size:12px;margin-right:8px}'
 '.ktek-cta{margin-top:22px;display:flex;flex-wrap:wrap;gap:10px 14px;align-items:center}'
 '@media(max-width:860px){.ktek-g{grid-template-columns:1fr}}\n')
open(cp, 'w', encoding='utf-8').write(css)
print('voorbeeldtekeningen op', len(PLACES), "pagina's")
