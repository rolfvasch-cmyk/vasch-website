"""Interactieve blokken: keukentekening, verlichtingsdemo, meterkasttest."""

CUR=' aria-current="step"'; PT=' aria-pressed="true"'; PF=' aria-pressed="false"'
# ---------------------------------------------------------------- KEUKEN
K_STEPS = [
 ("Slopen","Oude keuken eruit, leidingen veilig afgedopt en puin afgevoerd."),
 ("Elektra","Kookgroep met perilex, eigen groepen voor oven en vaatwasser, extra stopcontacten en verlichting."),
 ("Waterleiding","Aan- en afvoer voor spoelbak, vaatwasser en kokendwaterkraan."),
 ("Stucwerk","Sleuven dichtgezet en wanden strak gestuct."),
 ("Schilderen","Wanden en plafond in de kleur die u kiest."),
 ("Klaar","Alles getest en klaar voor de montage van uw nieuwe keuken."),
]

def _sym(x, y, label, lx=None, ly=None, anchor="middle", d=0):
    """Wandcontactdoos-symbool met label (installatietekening-stijl)."""
    lx = x if lx is None else lx
    ly = y - 16 if ly is None else ly
    return (f'<g class="sy" style="--d:{d}s"><circle cx="{x}" cy="{y}" r="8"/><path d="M{x-8} {y}h16M{x} {y-8}v-6"/>'
            f'<text x="{lx}" y="{ly}" text-anchor="{anchor}">{label}</text></g>')

def keuken_svg():
    wall = '<rect x="40" y="40" width="740" height="390" class="wall"/>'
    dims = ('<g class="dim"><path d="M40 470h740M40 462v16M780 462v16"/><text x="410" y="490" text-anchor="middle">3.600</text>'
            '<path d="M14 40v390M6 40h16M6 430h16"/><text x="30" y="240" text-anchor="middle" transform="rotate(-90 30 240)">2.600</text>'
            '<path d="M40 430h740" class="floor"/></g>')
    st = '<g class="L" data-from="4"><rect x="41" y="41" width="738" height="388" fill="url(#stuc)"/></g>'
    vf = '<g class="L" data-from="5"><rect x="41" y="41" width="738" height="388" class="paint"/><g class="swatch"><rect x="660" y="438" width="116" height="24" rx="6"/><text x="718" y="454" text-anchor="middle">Wand: RAL 9010</text></g></g>'
    oud = ('<g class="L oud" data-from="1" data-to="1">'
           '<rect class="dr" pathLength="1" x="80" y="320" width="440" height="110"/><rect class="dr" pathLength="1" x="80" y="110" width="440" height="100"/>'
           '<path class="dr" pathLength="1" d="M80 320L520 430M520 320L80 430M80 110L520 210M520 110L80 210"/>'
           '<text x="300" y="295" text-anchor="middle">Oude keuken slopen</text></g>')
    doors = "".join(f'<path class="dr" pathLength="1" d="M{x} 340v90"/>' for x in (167,254,341,515))
    kn = ('<g class="L kn" data-from="6">'
          '<rect class="dr" pathLength="1" x="70" y="328" width="540" height="12"/>'
          '<rect class="dr" pathLength="1" x="80" y="340" width="520" height="90"/>' + doors +
          '<rect class="dr" pathLength="1" x="405" y="350" width="100" height="70"/><rect class="dr" pathLength="1" x="417" y="362" width="76" height="36"/>'
          '<path class="dr" pathLength="1" d="M150 328v-8h90v8M192 320v-38h22v10"/>'
          '<path class="dr" pathLength="1" d="M400 328v-4h110v4"/>'
          '<rect class="dr" pathLength="1" x="80" y="130" width="260" height="100"/><path class="dr" pathLength="1" d="M167 130v100M254 130v100"/>'
          '<path class="dr" pathLength="1" d="M430 40v120h50V40M400 225l30-65h50l30 65z"/>'
          '<rect class="dr" pathLength="1" x="620" y="100" width="130" height="330"/><path class="dr" pathLength="1" d="M620 250h130M735 140v60M735 290v80"/>'
          '</g>')
    wa = ('<g class="L wa" data-from="3">'
          '<path class="dr k" pathLength="1" d="M180 430v-70h18"/><path class="dr w" pathLength="1" d="M195 430v-58h12"/>'
          '<path class="dr a" pathLength="1" d="M225 430v-60"/><path class="dr k" pathLength="1" d="M180 395h120"/>'
          '<g class="sy" style="--d:.9s"><text x="236" y="452" text-anchor="start">Koud · Warm · Afvoer</text></g></g>')
    el = ('<g class="L el" data-from="2">'
          '<path class="dr" pathLength="1" d="M40 72h660"/>'
          '<path class="dr" pathLength="1" d="M300 72v206M545 72v206M455 72v8M455 72v260v38M300 278v114M200 278v128M685 72v300M110 72v163M190 72v163M270 72v163"/>'
          '<g class="mk"><rect x="44" y="60" width="26" height="24" rx="3"/><text x="57" y="100" text-anchor="middle">Meterkast</text></g>'
          + _sym(300,286,"2× wcd",312,304,"start",d=.5) + _sym(545,286,"2× wcd",557,304,"start",d=.6)
          + _sym(455,340,"Perilex kookgroep",467,318,"start",d=.7).replace('class="sy"','class="sy pr"')
          + _sym(455,88,"Afzuigkap",443,92,"end",d=.8) + _sym(300,400,"Vaatwasser",312,404,"start",d=.9)
          + _sym(200,414,"Quooker",150,418,"end",d=1) + _sym(685,380,"Koelkast",697,384,"start",d=1.1)
          + '<g class="sy" style="--d:1.2s">' + "".join(f'<circle cx="{x}" cy="243" r="5" class="led"/>' for x in (110,190,270)) + '<text x="190" y="262" text-anchor="middle">Onderbouwverlichting</text></g>'
          '</g>')
    defs = ('<defs><pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0v20" fill="none" stroke="rgba(255,255,255,.05)"/></pattern>'
            '<pattern id="stuc" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0v8" stroke="rgba(255,255,255,.12)"/></pattern></defs>')
    return (f'<svg class="kt" viewBox="0 0 820 500" role="img" aria-label="Installatietekening van een keukenwand die stap voor stap wordt opgebouwd" data-step="1">'
            f'{defs}<rect width="820" height="500" fill="url(#grid)"/>{st}{vf}{wall}{dims}{oud}{kn}{wa}{el}</svg>')

def keuken(ic, TELH):
    steps = "".join(f'<li><button type="button" data-s="{n}"{CUR if n==1 else ""}><span class="kn-n">{n}</span><span><b>{t}</b><small>{d}</small></span><i class="kn-bar"></i></button></li>' for n,(t,d) in enumerate(K_STEPS,1))
    return f'''<section class="kk" id="keukens"><div class="c">
<div class="kk-h"><div><span class="eyebrow">Keukeninstallatie</span>
<h2>Uw nieuwe keuken, van sloop tot schilderwerk.</h2></div>
<p>Wij doen alles wat vóór de montage moet gebeuren: slopen, elektra, waterleiding, stucwerk en schilderen. Eén partij, één planning en een vaste prijs. Uw keukenmonteur hoeft alleen nog te plaatsen.</p></div>
<div class="kk-g">
<div class="kk-d"><div class="kk-chip"><span id="kkst">Stap 1 van 6</span><b id="kknm">Slopen</b></div>{keuken_svg()}<p class="kk-cap" id="kkcap">{K_STEPS[0][1]}</p></div>
<ol class="kk-s" aria-label="Stappen keukeninstallatie">{steps}</ol>
</div>
<div class="kk-f">
<ul><li>{ic("check")}Afgestemd op de tekening van uw keukenleverancier</li><li>{ic("check")}Kookgroep en perilex volgens NEN 1010</li><li>{ic("check")}Ook voor keukenzaken en aannemers</li></ul>
<div class="st-b"><a class="btn btn-cta" href="keukeninstallatie.html#offerte">Stuur uw keukentekening</a><a class="btn btn-ghost" href="keukeninstallatie.html">Meer over keukeninstallaties</a></div>
</div>
</div></section>'''

# ---------------------------------------------------------------- VERLICHTING
def licht_svg():
    spots = (100,230,360,490)
    cones = "".join(f'<polygon class="g g-spot" points="{x-5},20 {x+5},20 {x+70},270 {x-70},270" fill="url(#cone)"/><ellipse class="g g-spot" cx="{x}" cy="268" rx="70" ry="10" fill="url(#pool)"/>' for x in spots)
    fixtures = "".join(f'<rect x="{x-8}" y="16" width="16" height="4" rx="2" class="fx"/>' for x in spots)
    return f'''<svg class="lr" viewBox="0 0 600 360" role="img" aria-label="Woonkamer met instelbare verlichting">
<defs>
<linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--lc)" stop-opacity=".75"/><stop offset="1" stop-color="var(--lc)" stop-opacity="0"/></linearGradient>
<radialGradient id="pool"><stop offset="0" stop-color="var(--lc)" stop-opacity=".7"/><stop offset="1" stop-color="var(--lc)" stop-opacity="0"/></radialGradient>
<radialGradient id="halo"><stop offset="0" stop-color="var(--lc)" stop-opacity=".95"/><stop offset=".35" stop-color="var(--lc)" stop-opacity=".35"/><stop offset="1" stop-color="var(--lc)" stop-opacity="0"/></radialGradient>
<linearGradient id="ledg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--lc)" stop-opacity=".9"/><stop offset="1" stop-color="var(--lc)" stop-opacity="0"/></linearGradient>
</defs>
<rect width="600" height="270" fill="#e8e2d6"/><rect width="600" height="20" fill="#f3efe7"/>
<polygon points="0,270 600,270 600,360 0,360" fill="#a98863"/><path d="M0 300h600M0 330h600" stroke="#9a7956" stroke-width="2"/>
<rect x="390" y="70" width="140" height="140" fill="#1b2a45"/><circle cx="500" cy="100" r="12" fill="#e9eef7" opacity=".85"/><path d="M460 70v140M390 140h140" stroke="#d8d2c6" stroke-width="6"/><rect x="390" y="70" width="140" height="140" fill="none" stroke="#d8d2c6" stroke-width="8"/>
<rect x="84" y="84" width="58" height="72" fill="#fff" stroke="#3a3a3a" stroke-width="4"/><path d="M98 140l14-24 10 14 8-10 6 20z" fill="#8fb3a5"/>
<rect x="160" y="96" width="44" height="54" fill="#fff" stroke="#3a3a3a" stroke-width="4"/><path d="M168 138q14-30 28-8" stroke="#c98c5a" stroke-width="3" fill="none"/>
<rect x="60" y="170" width="240" height="7" fill="#7b5e44"/>
<rect x="58" y="196" width="250" height="30" rx="10" fill="#4f675c"/><rect x="50" y="218" width="266" height="40" rx="12" fill="#5b7569"/><rect x="62" y="256" width="8" height="12" fill="#2d2d2d"/><rect x="296" y="256" width="8" height="12" fill="#2d2d2d"/>
<rect x="140" y="292" width="120" height="8" rx="3" fill="#6b4f37"/><rect x="150" y="300" width="6" height="22" fill="#4a3626"/><rect x="244" y="300" width="6" height="22" fill="#4a3626"/>
<path d="M340 270h30l-4-34h-22z" fill="#cdbfae"/><g fill="#3f7a5a"><ellipse cx="346" cy="222" rx="9" ry="22" transform="rotate(-25 346 222)"/><ellipse cx="364" cy="218" rx="9" ry="24" transform="rotate(20 364 218)"/><ellipse cx="355" cy="206" rx="8" ry="24"/></g>
<path d="M262 20v84" stroke="#2d2d2d" stroke-width="2"/><path d="M244 120l8-16h20l8 16z" fill="#2d2d2d"/>
<rect x="552" y="120" width="10" height="26" rx="3" fill="#2d2d2d"/><path d="M548 118h18l-4-10h-10z" fill="#3a3a3a"/>
{fixtures}
<rect class="dark" width="600" height="360" fill="#0b0a0f"/>
<g class="glows">
<rect class="g g-led" x="60" y="177" width="240" height="40" fill="url(#ledg)"/>
{cones}
<circle class="g g-pend" cx="262" cy="122" r="120" fill="url(#halo)"/>
<ellipse class="g g-wall" cx="557" cy="128" rx="38" ry="80" fill="url(#halo)"/>
</g>
<g class="bulbs"><rect class="b b-led" x="62" y="176" width="236" height="3" rx="1.5"/><circle class="b b-pend" cx="262" cy="122" r="6"/><circle class="b b-wall" cx="557" cy="114" r="4"/>{"".join(f'<rect class="b b-spot" x="{x-6}" y="19" width="12" height="3" rx="1.5"/>' for x in spots)}</g>
</svg>'''

def licht(ic):
    scenes = [("uit","Uit","Nachtrust","moon"),("helder","Helder","Alles aan","sun"),("avond","Avond","Sfeervol","bulb"),("film","Film","Alleen LED","spark")]
    sb = "".join(f'<button type="button" data-scene="{k}"{PT if k=="avond" else PF}>{ic(i)}<b>{t}</b><small>{s}</small></button>' for k,t,s,i in scenes)
    groups = [("spot","Inbouwspots"),("pend","Hanglamp"),("wall","Wandlamp"),("led","LED-strip")]
    gb = "".join(f'<button type="button" class="lg" data-g="{k}" aria-pressed="true"><i></i>{t}</button>' for k,t in groups)
    return f'''<section class="sec"><div class="c lt">
<div class="lt-t"><span class="eyebrow">Verlichting & schakelmateriaal</span>
<h2>Licht dat past bij het moment.</h2>
<p>Inbouwspots, een hanglamp boven de tafel, LED-strips en dimmers die doen wat ze moeten doen. Wij adviseren over plaatsing en lichtkleur en sluiten alles netjes aan, binnen en buiten.</p>
<ul class="zl lt-l"><li>{ic("bulb")}Inbouwspots en LED-verlichting</li><li>{ic("plug")}Dimmers en slimme schakelaars</li><li>{ic("sun")}Tuin- en gevelverlichting</li><li>{ic("build")}LED-renovatie voor bedrijven</li></ul>
<div class="st-b"><a class="btn btn-dark" href="verlichting.html#advies">Vraag lichtadvies aan</a><a class="btn btn-line" href="verlichting.html">Meer over verlichting</a></div>
<p class="lt-try">{ic("arrow")} Probeer het zelf: kies een scène of zet lampen aan en uit.</p></div>
<div class="lt-w">
<div class="lt-v"><div class="lt-chip"><b>Woonkamer</b><span id="ltsc">Avond</span><span id="ltpc">55%</span></div>{licht_svg()}</div>
<div class="lt-c">
<p class="lt-k">Scènes</p><div class="lt-sc">{sb}</div>
<div class="lt-dim"><label for="ltdim">Helderheid</label><output id="ltdo">55%</output><input type="range" id="ltdim" min="0" max="100" value="55"></div>
<p class="lt-k">Lampen</p><div class="lt-g">{gb}</div>
</div></div>
</div></section>'''

# ---------------------------------------------------------------- METERKASTTEST
MK_Q = [
 ("Zitten er nog draai- of smeltzekeringen (stoppen) in uw meterkast?",[("Ja",3,"Er zitten nog smeltzekeringen in. Die beveiligen minder goed en zijn lastig te vervangen."),("Nee",0,""),("Weet ik niet",1,"Onduidelijk of er nog smeltzekeringen in zitten.")]),
 ("Hoeveel aardlekschakelaars heeft uw groepenkast?",[("Geen",3,"Er is geen aardlekschakelaar: geen bescherming tegen een elektrische schok."),("Eén",2,"Eén aardlekschakelaar: bij een storing valt een groot deel van het huis uit."),("Twee of meer",0,""),("Weet ik niet",1,"Onduidelijk hoeveel aardlekschakelaars er zijn.")]),
 ("Heeft uw groepenkast een hoofdschakelaar?",[("Ja",0,""),("Nee",2,"Er is geen hoofdschakelaar om de installatie in één keer uit te zetten."),("Weet ik niet",1,"")]),
 ("Hoe oud is uw groepenkast ongeveer?",[("Ouder dan 30 jaar",2,"De kast is ouder dan 30 jaar en voldoet waarschijnlijk niet meer aan de huidige eisen."),("10 tot 30 jaar",1,""),("Jonger dan 10 jaar",0,"")]),
 ("Slaat de aardlek of een groep weleens af?",[("Regelmatig",2,"Groepen of aardlek slaan regelmatig af. Daar zit een oorzaak achter die gevonden moet worden."),("Soms",1,"Er slaat af en toe iets af."),("Nooit",0,"")]),
 ("Komt er binnenkort iets bij, zoals inductie, een warmtepomp, laadpaal of thuisbatterij?",[("Ja",2,"Er komt een grote verbruiker bij. Daarvoor zijn meestal extra groepen of 3-fase nodig."),("Nee",0,"")]),
]

def mktest(ic):
    qs = "".join(f'<fieldset class="mq" data-q="{n}"{"" if n==0 else " hidden"}><legend><small>Vraag {n+1} van {len(MK_Q)}</small>{q}</legend><div class="mo">'
                 + "".join(f'<button type="button" data-p="{p}" data-f="{f}">{a}</button>' for a,p,f in opts)
                 + '</div></fieldset>' for n,(q,opts) in enumerate(MK_Q))
    return f'''<section class="sec sec--stone" id="meterkasttest"><div class="c mk-w">
<div class="mk-t"><span class="eyebrow">Meterkasttest</span>
<h2>Is uw meterkast nog in goede staat?</h2>
<p>Beantwoord 6 korte vragen en zie direct of uw groepenkast nog veilig is, of dat vervangen verstandig is. Daarna kunt u meteen een gratis offerte aanvragen.</p>
<div class="gk-i"><img src="img/meterkast-installatie.jpg" alt="Nieuwe groepenkast met aardlekautomaten" loading="lazy"><span class="gk-tag">{ic("check")} Opgeleverd volgens NEN 1010</span></div></div>
<div class="mk-c" aria-live="polite">
<div class="mk-p"><i id="mkbar"></i></div>
<div id="mkqs">{qs}</div>
<div class="mk-r" id="mkr" hidden>
<div class="mk-g"><span class="mk-l" id="mkl"></span><b id="mkh"></b></div>
<p id="mkp"></p><ul id="mkf"></ul>
<div class="st-b"><a class="btn btn-cta" id="mkcta" href="offerte.html?bron=meterkasttest">Vraag een gratis offerte aan</a><a class="btn btn-line" href="tel:+31853039293">{ic("phone")} Bel ons</a></div>
<button type="button" class="mk-again" id="mkagain">Test opnieuw doen</button>
<small class="mk-n">Deze test geeft een indicatie. Bij een opname meten wij uw installatie echt door.</small>
</div>
<button type="button" class="mk-back" id="mkback" hidden>{ic("arrow")} Vorige vraag</button>
</div>
</div></section>'''


# ---------------------------------------------------------------- HOMEPAGE-TEASERS
def keuken_teaser(ic):
    from scenes import keuken_svg
    st = "".join(f'<li><span>{n}</span>{t}</li>' for n,t in enumerate(["Slopen","Elektra","Waterleiding","Stucwerk","Schilderen","Klaar voor montage"],1))
    return f'''<section class="sec kt-sec" id="keukens"><div class="c kt2">
<a class="kt2-art" href="keukeninstallatie.html" aria-label="Bekijk keukeninstallatie">{keuken_svg("final")}</a>
<div><span class="eyebrow">Keukeninstallatie</span>
<h2>Een nieuwe keuken? Wij maken alles klaar voor montage.</h2>
<p>De oude keuken eruit, elektra en waterleiding volgens de keukentekening, stucwerk en schilderwerk. U heeft één aanspreekpunt en één planning, en uw keukenmonteur kan direct plaatsen.</p>
<ol class="kt2-st">{st}</ol>
<div class="st-b"><a class="btn btn-dark" href="keukeninstallatie.html">Bekijk keukeninstallatie</a><a class="btn btn-line" href="keukeninstallatie.html#offerte">Stuur uw keukentekening</a></div></div>
</div></section>'''

def mk_teaser(ic):
    from scenes import meterkast_svg
    svg = meterkast_svg(static=True).replace('viewBox="0 0 1600 1000"','viewBox="600 90 760 780"')
    return f'''<section class="sec sec--stone"><div class="c">
<a class="mkt" href="meterkast-check.html">
<div class="mkt-t"><span class="eyebrow">Gratis meterkast-check</span>
<h2>Is uw meterkast nog in goede staat?</h2>
<p>Beantwoord 7 korte vragen en zie direct of uw groepenkast nog veilig is, of dat vervangen verstandig is. Daarna kunt u meteen een gratis offerte aanvragen.</p>
<span class="btn btn-cta">Doe de meterkast-check {ic("arrow")}</span>
<ul class="kh-meta"><li>{ic("clock")}1 minuut</li><li>{ic("check")}Direct advies</li><li>{ic("euro")}Gratis offerte</li></ul></div>
<div class="mkt-i">{svg}</div>
</a></div></section>'''


# ---------------------------------------------------------------- KEUKEN (lijntekening, beweegt)
def keuken_lijn(keyed=False, stage=False, live=False):
    L = lambda d, cls="ln", delay=0: f'<path class="{cls}" pathLength="1" style="--d:{delay}s" d="{d}"/>'
    R = lambda x,y,w,h, cls="ln", delay=0: L(f"M{x} {y}h{w}v{h}h{-w}Z", cls, delay)
    k = ""
    k += L("M20 500H880", "ln fl", 0)
    k += R(80,120,280,110,"ln",.15) + L("M173 120v110M266 120v110","ln",.3)
    k += L("M150 214h16M243 214h16M336 214h16","ln hd",.45)
    k += L("M520 40V170h50V40","ln",.3) + L("M470 230l50-60h50l50 60Z","ln",.45)
    k += R(60,366,650,14,"ln",.5) + R(70,380,630,120,"ln",.6)
    k += L("M196 380v120M322 380v120M448 380v120M574 380v120","ln",.75)
    k += L("M110 398h40M236 398h40M362 398h40M614 398h40","ln hd",.9)
    k += L("M160 366v-6h110v6","ln",.8) + L("M240 360v-44h-28v10","ln",.9)
    k += L("M480 366v-4h130v4","ln",.8) + R(490,394,100,76,"ln",.95) + R(502,408,76,40,"ln",1.05)
    k += R(720,90,120,410,"ln",.6) + L("M720 260h120M820 130v90M820 300v120","ln",.85)
    k += L("M200 0v64M300 0v64","ln",.5) + L("M182 64h36l-6 20h-24zM282 64h36l-6 20h-24z","ln",.65)
    # stroomkringen: (sleutel, pad)
    circ = [("main","M20 30H780"),("licht","M200 30V64"),("licht","M300 30V64"),("wcd","M330 30V314"),("wcd","M420 30V314"),("kap","M545 30V40"),("inductie","M640 30V395"),("koel","M780 30V300"),("vaat","M150 30V340H290V440")]
    pts = [("wcd",330,320),("wcd",420,320),("inductie",640,395),("koel",780,300),("vaat",290,440),("kap",545,40)]
    labs = [("inductie",640,395,690,452,"Perilex kookgroep"),("wcd",375,320,375,282,"Stopcontacten achterwand"),("kap",545,40,600,70,"Afzuigkap"),("koel",780,300,880,342,"Koelkast"),("vaat",290,440,150,468,"Vaatwasser, eigen groep"),("licht",250,84,250,118,"Hanglampen")]
    if keyed:
        circ += [("oven","M680 30V432H590"),("quooker","M110 30V430H190")]
        pts += [("oven",590,432),("quooker",190,430)]
        labs += [("oven",590,432,440,470,"Oven, eigen groep"),("quooker",190,430,100,300,"Kokendwaterkraan")]
    dk = lambda key: f' data-k="{key}"' if keyed else ""
    cables = "".join(f'<path class="cb" pathLength="1" style="--d:{1.1+i*.08}s" d="{d}"{dk(key)}/>' for i,(key,d) in enumerate(circ))
    flow = "".join(f'<path class="cf" d="{d}"{dk(key)}/>' for key,d in circ)
    dots = "".join(f'<g class="pt" style="--d:{1.9+i*.1}s"{dk(key)}><circle cx="{x}" cy="{y}" r="11" class="pt-h"/><circle cx="{x}" cy="{y}" r="4.5"/></g>' for i,(key,x,y) in enumerate(pts))
    lab = ""
    for i,(key,x,y,lx,ly,t) in enumerate(labs):
        anchor = "end" if lx > 840 else "middle"
        lab += f'<g class="lb" style="--d:{2.4+i*.18}s"{dk(key)}><path d="M{x} {y}L{lx} {ly}"/><text x="{lx}" y="{ly+ (14 if ly>y else -6)}" text-anchor="{anchor}">{t}</text></g>'
    glow = f'<g{dk("licht")} class="glw"><ellipse class="gl" cx="200" cy="120" rx="90" ry="60"/><ellipse class="gl" cx="300" cy="120" rx="90" ry="60"/><circle class="gl2" cx="200" cy="80" r="5"/><circle class="gl2" cx="300" cy="80" r="5"/></g>'
    cls = "kl kl-k" if keyed else "kl"
    if stage:
        pipes = ('<path class="wp wp-k" pathLength="1" d="M95 500V430H205V362"/>'
                 '<path class="wp wp-w" pathLength="1" d="M115 500V445H225V362"/>'
                 '<path class="wp wp-a" pathLength="1" d="M250 500V440H240V362"/>'
                 '<path class="wp wp-k" pathLength="1" d="M95 430H270V448"/>')
        checks = "".join(f'<g class="ck2" style="--i:{i}" transform="translate({x} {y-26})"><circle r="10"/><path d="M-4 0l3 3 6-6"/></g>' for i,(key,x,y) in enumerate(pts))
        plaster = '<path class="pl" d="M20 -10H880V500H20Z"/>'
        marks = "".join(f'<g class="mk2" style="--i:{i}"><path d="M{x-14} {y}H{x+14}M{x} {y-14}V{y+14}"/></g>' for i,(key,x,y) in enumerate(pts))
        return f'''<svg class="kl kl-k kl-s" viewBox="0 -10 900 520" role="img" aria-label="Tekening van een keuken die stap voor stap wordt voorbereid">
<defs><radialGradient id="klg2"><stop offset="0" stop-color="#ffd98a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient></defs>
{cables}{flow}{pipes}{plaster}{glow.replace('klg','klg2')}{k}{marks}{dots}{checks}</svg>'''
    return f'''<svg class="{cls}" viewBox="0 -10 900 520" role="img" aria-label="Lijntekening van een keuken met de elektra">
<defs><radialGradient id="klg"><stop offset="0" stop-color="#ffd98a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient></defs>
{glow}{k}{cables}{flow}{_live_kitchen() if live else ""}{dots}{lab}</svg>'''

def keuken_beweegt(ic):
    st = "".join(f'<li><span>{n:02d}</span>{t}</li>' for n,t in enumerate(["Slopen","Elektra","Waterleiding","Stucwerk","Schilderen","Klaar voor montage"],1))
    return f'''<section class="kb" id="keukens"><div class="c kb-g">
<div class="kb-t"><p class="eyebrow">Onze specialiteit</p>
<h2>Een nieuwe keuken? Wij maken alles klaar voor montage.</h2>
<p>De oude keuken eruit, elektra en waterleiding volgens de keukentekening, daarna stucwerk en schilderwerk. Eén aanspreekpunt, één planning en een vaste prijs. Uw keukenmonteur kan direct plaatsen.</p>
<ol class="kb-st">{st}</ol>
<div class="st-b"><a class="btn btn-cta" href="keukeninstallatie.html">Keuken voorbereiden</a><a class="btn btn-ghost" href="keuken-check.html#start">Doe de keuken-check</a></div></div>
<div class="kb-v">{keuken_lijn(live=True)}</div>
</div></section>'''

def mk_teaser_foto(ic):
    return f'''<section class="sec sec--stone"><div class="c">
<a class="mkt" href="meterkast-check.html">
<div class="mkt-t"><p class="eyebrow">Gratis meterkast-check</p>
<h2>Is uw meterkast nog in goede staat?</h2>
<p>Beantwoord 7 korte vragen en zie direct of uw groepenkast nog veilig is, of dat vervangen verstandig is. Daarna kunt u meteen een gratis offerte aanvragen.</p>
<span class="btn btn-cta">Start de meterkast-check {ic("arrow")}</span>
<ul class="kh-meta"><li>{ic("clock")}1 minuut</li><li>{ic("check")}Direct advies</li><li>{ic("euro")}Gratis offerte</li></ul></div>
<div class="mkt-i"><img src="img/meterkast-installatie.jpg" alt="Groepenkast met aardlekautomaten" loading="lazy"></div>
</a></div></section>'''


def _live_kitchen():
    """Doorlopende animatie bovenop keuken_lijn: kookplaat, stoom, kraan, oven, lampen."""
    steam = "".join(f'<path class="kl-stm" style="--i:{i}" d="M{562+i*16} 344c-6-8 6-14 0-22s6-14 0-22"/>' for i in range(3))
    drops = "".join(f'<circle class="kl-drp" style="--i:{i}" cx="212" cy="330" r="2.6"/>' for i in range(3))
    return (f'<g class="kl-live">'
            f'<ellipse class="kl-hob" cx="515" cy="361" rx="20" ry="3.5"/><ellipse class="kl-hob kl-hob2" cx="578" cy="361" rx="20" ry="3.5"/>'
            f'<path class="kl-pan" d="M558 360v-12h40v12M552 348h52"/>{steam}{drops}'
            f'<rect class="kl-ov" x="503" y="409" width="74" height="38" rx="2"/>'
            f'<circle class="kl-led" cx="828" cy="140" r="3"/></g>')


def inductie_svg():
    """Meterkast -> kookgroep -> perilex -> inductiekookplaat, met doorlopende animatie."""
    sw = "".join(f'<rect class="ia-sw" x="{62+i*20}" y="104" width="12" height="30" rx="2"/>' for i in range(4))
    zones = '<ellipse class="ia-z" cx="352" cy="226" rx="34" ry="7"/><ellipse class="ia-z ia-z2" cx="452" cy="226" rx="34" ry="7"/>'
    steam = "".join(f'<path class="ia-stm" style="--i:{i}" d="M{432+i*20} 196c-8-10 8-18 0-28s8-18 0-28"/>' for i in range(3))
    return f'''<svg class="ia" viewBox="0 0 600 420" role="img" aria-label="Animatie: een kookgroep vanuit de meterkast via een perilex-aansluiting naar de inductiekookplaat">
<rect width="600" height="420" fill="#0b241c"/>
<path class="ia-ln" d="M0 380H600"/>
<rect class="ia-ln" x="40" y="60" width="120" height="200" rx="6"/><path class="ia-ln" d="M52 92H148M52 150H148"/>
{sw}<rect class="ia-kg" x="142" y="104" width="12" height="30" rx="2"/><path class="ia-lev" d="M148 112v14"/>
<text class="ia-t" x="100" y="282" text-anchor="middle">Groepenkast</text>
<path class="ia-cb" pathLength="1" d="M148 150V330H460V318"/><path class="ia-fl" d="M148 150V330H460V318"/>
<rect class="ia-ln" x="250" y="236" width="300" height="144"/><path class="ia-ln" d="M400 236V380M262 260h40M412 260h40"/>
<rect class="ia-pr" x="444" y="300" width="32" height="20" rx="3"/><text class="ia-t ia-ty" x="460" y="352" text-anchor="middle">Perilex</text>
<path class="ia-ln ia-top" d="M240 236H560"/><path class="ia-hob" d="M300 232H510"/>
{zones}
<path class="ia-pan" d="M428 222v-20h48v20M420 202h64"/>{steam}
<text class="ia-t ia-ty" x="300" y="318" text-anchor="middle">Eigen kookgroep</text>
</svg>'''


def kookeiland_svg():
    """Leidingen vanaf de wand onder de vloer door naar het kookeiland."""
    return '''<svg class="ia" viewBox="0 0 600 420" role="img" aria-label="Animatie: stroom en water lopen vanaf de wand onder de vloer naar het kookeiland">
<rect width="600" height="420" fill="#0b241c"/>
<path class="ia-ln" d="M40 30V330"/><path class="ia-ln" d="M40 330H600"/><path class="ia-fl2" d="M40 352H600"/>
<rect class="ia-ln" x="52" y="120" width="60" height="90" rx="4"/><text class="ia-t" x="82" y="232" text-anchor="middle">Groepen</text>
<rect class="ia-ln" x="250" y="210" width="260" height="120"/><path class="ia-ln ia-top" d="M238 210H522"/><path class="ia-ln" d="M380 210V330M262 236h40M392 236h40"/>
<path class="ia-cb" pathLength="1" d="M112 190H130V366H330V300"/><path class="ia-fl" d="M112 190H130V366H330V300"/>
<path class="ia-wk" pathLength="1" d="M60 330V376H440V300"/><path class="ia-ww" pathLength="1" d="M74 330V384H456V300"/>
<rect class="ia-pr" x="314" y="282" width="32" height="18" rx="3"/>
<path class="ia-hob" d="M270 206H360"/><ellipse class="ia-z" cx="296" cy="200" rx="22" ry="5"/><ellipse class="ia-z ia-z2" cx="340" cy="200" rx="18" ry="4"/>
<path class="ia-ln" d="M448 210v-44h-26v10"/><circle class="ia-drp" cx="422" cy="182" r="3"/><circle class="ia-drp" style="--i:1" cx="422" cy="182" r="3"/>
<path class="ia-ln" d="M290 40V96M270 96h40l-6 16h-28z"/><ellipse class="ia-gl" cx="290" cy="130" rx="60" ry="34"/>
<text class="ia-t ia-ty" x="230" y="402" text-anchor="middle">Kookgroep onder de vloer</text><text class="ia-t" x="470" y="402" text-anchor="middle" fill="#7fb6e6">Water en afvoer</text>
</svg>'''
