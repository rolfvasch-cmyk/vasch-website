"""Extra secties voor de keukenpagina: één partij, wat wij aanleggen, planning en subnavigatie."""
from widgets import keuken_lijn

AANLEG = [
 ("inductie","Kookgroep voor inductie","Een eigen groep met perilex-aansluiting op 2 of 3 fasen, op de plek en hoogte uit het leidingschema."),
 ("oven","Oven en combimagnetron","Ieder apparaat een eigen groep, met de aansluiting in de kast achter het apparaat."),
 ("vaat","Vaatwasser","Een eigen groep, plus water en afvoer onder het aanrecht met een hoekstopkraan."),
 ("quooker","Kokendwaterkraan","Een stopcontact in het onderkastje op een eigen groep, en koud water naar het reservoir."),
 ("wcd","Stopcontacten werkblad","Op de hoogtes uit het schema en verdeeld over één of twee groepen, zodat waterkoker en airfryer tegelijk kunnen."),
 ("koel","Koelkast en vriezer","Een stopcontact op de plek die past bij de kolomkast of inbouwkoelkast."),
 ("kap","Afzuigkap","Voeding op de juiste hoogte boven de kookplaat, voor recirculatie of afvoer naar buiten."),
 ("licht","Verlichting","Hanglampen boven werkblad of eiland en verlichting onder de kastjes, met een eigen schakelaar."),
]

TRADES = ["Sloper","Elektricien","Loodgieter","Stukadoor","Schilder"]

def subnav():
    return '''<nav class="kv-sub" aria-label="Op deze pagina"><div class="c">
<a href="#aanleg">Wat wij aanleggen</a><a href="#werkwijze">Werkwijze</a><a href="#planning">Planning</a><a href="keuken-check.html#start">Keuken-check</a><a href="#vragen">Vragen</a>
<a class="btn btn-cta btn-sm" href="#prijs">Prijs aanvragen</a></div></nav>'''

def een_partij():
    pills = "".join(f'<li style="--i:{i}"><b>{t}</b><span>eigen afspraak</span></li>' for i,t in enumerate(TRADES))
    ys = [24,82,140,198,256]
    curves = "".join(f'<path pathLength="1" style="--i:{i}" d="M0 {y} C70 {y} 70 140 140 140"/>' for i,y in enumerate(ys))
    return f'''<section class="sec"><div class="c kv-1p">
<div class="kv-1p-t"><p class="eyebrow">Eén partij</p><h2>Vijf vakmensen, één afspraak</h2>
<p class="lp-lead">Voor een nieuwe keuken heeft u normaal een sloper, elektricien, loodgieter, stukadoor en schilder nodig, en moet u hun planning op elkaar afstemmen. Bij Van Asch doet één team het hele voorwerk, in de juiste volgorde.</p>
<ul class="kv-1p-l"><li>Eén aanspreekpunt van sloop tot schilderwerk</li><li>Eén planning, afgestemd op de leverdatum</li><li>Eén vaste prijs inclusief btw</li></ul></div>
<div class="kv-1p-v" aria-hidden="true"><ul class="kv-tr">{pills}</ul>
<svg class="kv-cv" viewBox="0 0 140 280" preserveAspectRatio="none">{curves}</svg>
<div class="kv-one"><img src="img/logo-wit.png" alt="" width="150" height="38"><b>Van Asch doet het voorwerk</b><span>Eén team, één planning</span></div></div>
</div></section>'''

def aanleg():
    items = "".join(f'<li><button type="button" data-k="{k}"{" class=on" if i==0 else ""}><b>{t}</b><span>{d}</span></button></li>' for i,(k,t,d) in enumerate(AANLEG))
    return f'''<section class="sec kv-ex" id="aanleg"><div class="c">
<div class="kv-ex-h"><p class="eyebrow">Wat wij aanleggen</p><h2>Alles wat achter uw keuken zit</h2><p>Klik op een onderdeel en zie waar de leiding loopt.</p></div>
<div class="kv-ex-g"><div class="kv-ex-v">{keuken_lijn(True)}</div><ul class="kv-ex-l">{items}</ul></div>
</div></section>'''

def planning():
    st = [("2 weken vóór levering","Start: sloop, uitzetten, elektra en water"),("3 dagen later","Stucwerk"),("Daarna","Droogtijd stucwerk"),("Paar dagen vóór levering","Schilderwerk en afmonteren"),("Leverdatum","Uw keuken wordt geleverd")]
    li = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in st)
    return f'''<section class="sec sec--stone" id="planning"><div class="c kv-pl">
<div><p class="eyebrow">Planning</p><h2>Wij plannen terug vanaf uw leverdatum</h2>
<p class="lp-lead">Vul in wanneer de keuken komt. U ziet wanneer het voorwerk start en wanneer alles klaar is voor montage.</p>
<label class="kq-date"><span>Leverdatum keuken</span><input type="date" id="kvpd"></label>
<small class="kc-s" style="color:#66746e">Een indicatie. De precieze planning stemmen wij met u en uw keukenzaak af.</small></div>
<ol class="kv-tl" id="kvtl">{li}</ol>
</div></section>'''
