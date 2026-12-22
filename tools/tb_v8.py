"""22 dec 13:08 (Rolf): rekentool hoger (actief handelen, tot ca. 1.700 euro/jaar bij grote batterijen; rekentool hoger op de pagina),
configurator goed in beeld en de Sigenergy-batterij zichtbaar in de bovenkant. Draai na tb_verkoop.py. Idempotent.
Model 'actief handelen' (EPEX + onbalans via leverancier/platform): 1,5 cyclus per dag op dagen zonder zonne-overschot,
0,8 extra cyclus op zonnedagen, 20 ct gemiddeld prijsverschil, 10% verlies, plus 4 ct meerwaarde eigen zonnestroom.
10 kWh: ca. 1.100 euro per jaar totaal; 20 kWh: ca. 1.750 euro."""
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
C = os.path.join(R, 'vasch-site', 'content'); A = os.path.join(R, 'vasch-site', 'assets')
def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)

def js():
    p = os.path.join(A, 'tb-tools.js'); s = rd(p)
    if "'actief'" in s: return 'al'
    a = "var hd=dyn&&v('h')!=='nee',hv=0;if(dyn&&!hd)yr+=m.arbK*.12;if(hd){var cp=s*.9;hv=Math.max(0,365-m.days)*cp*.15*.9+m.days*cp*.5*.12*.9+m.st*.04;yr+=hv}"
    assert a in s
    b = ("var hm=v('h'),hd=dyn&&hm!=='nee',hv=0;if(dyn&&!hd)yr+=m.arbK*.12;"
         "if(hd){var cp=s*.9;hv=hm==='actief'?(Math.max(0,365-m.days)*cp*1.5+m.days*cp*.8)*.2*.9+m.st*.04:Math.max(0,365-m.days)*cp*.15*.9+m.days*cp*.5*.12*.9+m.st*.04;yr+=hv}")
    s = s.replace(a, b)
    s = s.replace("hd?'waarvan ca. '+eur(r10(hv))+' door slim handelen':''", "hd?'waarvan ca. '+eur(r10(hv))+(hm==='actief'?' door actief handelen':' door slim handelen'):''")
    s = s.replace("(hd?' en handelt hij daarnaast slim op de EPEX-stroommarkt: laden als stroom goedkoop is, gebruiken als hij duur is.'",
                  "(hd?(hm==='actief'?' en handelt hij daarnaast actief op de stroommarkt (EPEX en onbalans): meerdere keren per dag goedkoop laden en duur leveren.':' en handelt hij daarnaast slim op de EPEX-stroommarkt: laden als stroom goedkoop is, gebruiken als hij duur is.')")
    s = s.replace("(dyn?'dynamisch'+(hd?' + slim handelen':''):'vast')", "(dyn?'dynamisch'+(hd?' + '+(hm==='actief'?'actief':'slim')+' handelen':''):'vast')")
    wr(p, s); return 'ok'

def tool():
    p = os.path.join(C, 'thuisbatterij-terugverdientijd-berekenen.html'); s = rd(p)
    if 'value="actief"' in s: return 'al'
    old = ('<label class="tbc-chip"><input type="radio" name="h" value="ja" checked><span>Ja, automatisch</span></label>'
           '<label class="tbc-chip"><input type="radio" name="h" value="nee"><span>Nee</span></label></div>'
           '<small>De batterij laadt als stroom goedkoop is en levert als hij duur is. Uw energiebeheer regelt het.</small>')
    assert old in s
    new = ('<label class="tbc-chip"><input type="radio" name="h" value="actief" checked><span>Actief handelen</span></label>'
           '<label class="tbc-chip"><input type="radio" name="h" value="ja"><span>Slim laden</span></label>'
           '<label class="tbc-chip"><input type="radio" name="h" value="nee"><span>Nee</span></label></div>'
           '<small>Actief handelen: de batterij handelt meerdere keren per dag op de EPEX- en onbalansmarkt via een leverancier of platform. '
           'Slim laden: één keer per dag goedkoop laden en duur gebruiken. Opbrengsten verschillen per jaar.</small>')
    s = s.replace(old, new)
    s = s.replace('<li>Kiest u slim handelen, dan rekenen wij met gemiddeld 15 cent prijsverschil per kWh op de EPEX-stroommarkt, één laadbeurt per dag buiten de zonnige dagen en een halve extra laadbeurt op zonnige dagen. Extra inkomsten uit de onbalansmarkt tellen wij niet mee.',
                  '<li>Actief handelen: gemiddeld 20 cent prijsverschil per kWh, anderhalve laadbeurt per dag buiten de zonnige dagen en bijna een extra laadbeurt op zonnige dagen. Slim laden: 15 cent en één laadbeurt per dag. Grote batterijen halen met actief handelen zo 1.000 tot 1.700 euro per jaar.')
    s = s.replace('<li>Inclusief slim handelen (EPEX)</li>', '<li>Inclusief actief handelen (EPEX)</li>')
    wr(p, s); return 'ok'

TOWER = ('<a class="tb3-tw" href="#samenstellen" aria-label="Sigenergy thuisbatterij: stel hem samen in de configurator">'
         '<span class="tb3-tw-i"><img src="{{T}}/img/sigen/top.webp" alt="Sigenergy SigenStor thuisbatterij" width="400" height="199">'
         '<img src="{{T}}/img/sigen/mod.webp" alt="Batterijmodule" width="400" height="155"><img src="{{T}}/img/sigen/mod.webp" alt="Batterijmodule" width="400" height="155">'
         '<img src="{{T}}/img/sigen/bot.webp" alt="Voet van de thuisbatterij" width="400" height="222"></span>'
         '<span class="tb3-tw-bar" aria-hidden="true"><i data-tb3-fill></i></span><span class="tb3-tw-l">Sigenergy SigenStor<b>Stel samen</b></span></a>')

def hub():
    p = os.path.join(C, 'thuisbatterij.html'); s = rd(p)
    if 'tb3-tw' in s: return 'al'
    # Sigenergy-batterij in de bovenkant (in plaats van de getekende batterij)
    k = s.find('<div class="tb3-clk"'); assert k > 0
    s = s[:k] + TOWER + s[k:]
    s = s.replace('<path class="tb3-flow tb3-in" d="M384 282C440 282 470 300 478 330"/>', '<path class="tb3-flow tb3-in" d="M384 282C430 282 452 296 460 320"/>')
    s = s.replace('<path class="tb3-flow tb3-out" d="M456 404C430 404 418 404 412 404"/>', '<path class="tb3-flow tb3-out" d="M452 404H412"/>')
    s = s.replace("soc.setAttribute('height',100*c);", "soc.setAttribute('height',100*c);var fb=v.querySelector('[data-tb3-fill]');if(fb)fb.style.height=Math.round(c*100)+'%';")
    assert 'data-tb3-fill]' in s
    # rekentool direct onder de configurator
    m = re.search(r'<section class="x-sec tbt-sec" data-tbt-tools>.*?</section>', s, re.S); assert m
    blk = m.group(0); s = s.replace(blk, '', 1)
    blk = blk.replace('<h2>Rekentool thuisbatterij</h2><p class="x-lead">Gratis, in 1 minuut en zonder dat u gegevens hoeft achter te laten.',
                      '<h2>Bereken wat uw thuisbatterij oplevert</h2><p class="x-lead">Met actief handelen op de stroommarkt verdient een batterij zich vaak binnen 5 tot 7 jaar terug. Reken het gratis uit, in 1 minuut.')
    k = s.find('id="samenstellen"'); k = s.find('</section>', k) + len('</section>')
    s = s[:k] + '\n' + blk + s[k:]
    s = s.replace('<a class="btn btn-cta" href="{{U}}/thuisbatterij-terugverdientijd-berekenen/#dynamisch">Reken uit wat slim handelen u oplevert</a>',
                  '<a class="btn btn-cta" href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">Reken uit wat handelen u oplevert</a>')
    wr(p, s); return 'ok'

CSS = r'''
/* tb8 toren */
.tb3-bat{display:none}
.tb3-tw{position:absolute;left:66.5%;bottom:13.8%;width:22%;display:block;text-decoration:none;filter:drop-shadow(0 14px 18px rgba(0,0,0,.35));transition:transform .3s}
.tb3-tw:hover{transform:translateY(-4px) scale(1.03)}
.tb3-tw-i{display:block}
.tb3-tw-i img{display:block;width:100%;height:auto;margin-top:-1px}
.tb3-tw-i img:nth-child(2){animation:tb8drop .9s .6s both}.tb3-tw-i img:nth-child(3){animation:tb8drop .9s .9s both}
@keyframes tb8drop{from{opacity:0;transform:translateY(-30px)}to{opacity:1;transform:none}}
.tb3-tw-bar{position:absolute;right:-12px;top:22%;bottom:16%;width:7px;border-radius:5px;background:rgba(255,255,255,.35);overflow:hidden}
.tb3-tw-bar i{position:absolute;left:0;right:0;bottom:0;height:60%;background:linear-gradient(#7fd0ab,#2fa36f);border-radius:5px;transition:height .3s linear;box-shadow:0 0 10px #7fd0ab}
.tb3-tw-l{position:absolute;left:50%;top:-30px;transform:translateX(-50%);white-space:nowrap;padding:5px 10px;border-radius:999px;background:#fff;color:#0b3d2c;font-size:11.5px;font-weight:600;box-shadow:0 6px 16px rgba(0,0,0,.2)}
.tb3-tw-l b{margin-left:6px;color:#2fa36f}
@media (max-width:980px){.tb3-tw-l{font-size:10px;top:-26px}.tb3-tw-l b{display:none}}
'''

if __name__ == '__main__':
    print('js', js()); print('tool', tool()); print('hub', hub())
    cp = os.path.join(A, 'style.css'); st = rd(cp)
    if '/* tb8 toren */' not in st: open(cp, 'a', encoding='utf-8').write(CSS)
    print('css ok')
