"""Eén interactieve uitleg-animatie per dienstpagina, direct onder de hero."""


def _wrap(cls, h2, txt, controls, svg, cap, light=False, script=""):
    return f'''<section class="x-sec fxs"><div class="c">
<div class="fx {cls}{' fx--l' if light else ''}" data-fx>
<div class="fx-t"><h2>{h2}</h2><p>{txt}</p><div class="fx-c">{controls}</div><p class="fx-cap" aria-live="polite">{cap}</p></div>
<div class="fx-v">{svg}</div>
</div></div></section>{script}'''


def thuisbatterij():
    panels = "".join(f'<rect class="fx-pv" x="{352+i*34}" y="146" width="30" height="16" rx="2"/>' for i in range(3))
    svg = f'''<svg class="fx-svg" viewBox="0 0 600 360" role="img" aria-label="Overdag laden de zonnepanelen de thuisbatterij op, 's avonds levert de batterij stroom aan het huis">
<rect class="fx-sky" width="600" height="360"/>
<g class="fx-sun"><circle cx="110" cy="80" r="26"/><path d="M110 36v-12M110 136v-12M66 80H54M166 80h-12M79 49l-8-8M149 119l-8-8M141 49l8-8M71 119l8-8"/></g>
<path class="fx-moon" d="M128 56a30 30 0 1 0 0 52a24 24 0 1 1 0-52z"/>
<path class="fx-l" d="M0 330H600"/>
<path class="fx-l" d="M330 330V190H560V330M310 200L445 112L580 200"/>
<g transform="rotate(-33 400 160)">{panels}</g>
<rect class="fx-l" x="348" y="246" width="40" height="52" rx="4"/><text class="fx-tx" x="368" y="314" text-anchor="middle">Omvormer</text>
<rect class="fx-l" x="420" y="254" width="44" height="68" rx="5"/><rect class="fx-lvl" x="424" y="258" width="36" height="60" rx="3"/>
<text class="fx-tx" x="442" y="344" text-anchor="middle">Thuisbatterij</text>
<path class="fx-l" d="M500 200v12"/><path class="fx-lamp" d="M488 212h24l-5 10h-14z"/><ellipse class="fx-glow" cx="500" cy="250" rx="46" ry="40"/>
<path class="fx-w" d="M380 172V246"/><path class="fx-w" d="M388 280H420"/><path class="fx-w" d="M368 246V232H500V222"/>
<path class="fx-f fx-day" d="M380 172V246"/><path class="fx-f fx-day" d="M388 280H420"/><path class="fx-f" d="M368 246V232H500V222"/>
<path class="fx-f fx-eve" d="M420 290H388"/>
</svg>'''
    ctl = '<div class="fx-tg" role="group" aria-label="Moment van de dag"><button type="button" data-s="dag" aria-pressed="true">Overdag</button><button type="button" data-s="avond" aria-pressed="false">\'s Avonds</button></div>'
    js = '''<script>(function(){var r=document.currentScript.previousElementSibling.querySelector('[data-fx]'),c=r.querySelector('.fx-cap'),bs=r.querySelectorAll('.fx-tg button'),T={dag:"Overdag leveren de zonnepanelen meer dan u gebruikt. Het overschot gaat de batterij in, in plaats van voor weinig terug het net op.",avond:"'s Avonds en 's nachts levert de batterij de opgeslagen zonnestroom aan uw huis. Zo gebruikt u meer van uw eigen stroom."},auto=1;
function s(v){r.dataset.s=v;c.textContent=T[v];bs.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.s===v)})}
bs.forEach(function(b){b.onclick=function(){auto=0;s(b.dataset.s)}});s('dag');
if(!matchMedia('(prefers-reduced-motion:reduce)').matches)setInterval(function(){if(auto)s(r.dataset.s==='dag'?'avond':'dag')},7000)})();</script>'''
    return _wrap("fx-bat", "Zo werkt een thuisbatterij", "Overdag opslaan, 's avonds zelf gebruiken. Wij sluiten de batterij aan op een eigen groep in uw groepenkast.", ctl, svg, "", script=js)


def drie_fase():
    apps = [("Inductie", 60), ("Warmtepomp", 132), ("Laadpaal", 204), ("Wasmachine", 276)]
    boxes = "".join(f'<g class="fx-app" style="--i:{i}"><rect x="400" y="{y-24}" width="160" height="48" rx="10"/><text x="480" y="{y+5}" text-anchor="middle">{n}</text></g>' for i, (n, y) in enumerate(apps))
    ph = ["l1", "l2", "l3", "l1"]
    wires = "".join(f'<path class="fx-ph fx-{ph[i]}" d="M180 {130+i*30}H290V{y}H400"/><path class="fx-ph1" d="M180 {130+i*30}H290V{y}H400"/>' for i, (n, y) in enumerate(apps))
    svg = f'''<svg class="fx-svg" viewBox="0 0 600 340" role="img" aria-label="Vier grote verbruikers tegelijk: op 1-fase te veel voor de aansluiting, op 3-fase verdeeld over drie fasen">
<rect class="fx-kast" x="40" y="70" width="140" height="210" rx="10"/><text class="fx-tx2" x="110" y="300" text-anchor="middle">Groepenkast</text>
<rect class="fx-hs" x="58" y="92" width="30" height="40" rx="4"/><path class="fx-lev" d="M73 100v14"/>
{"".join(f'<rect x="{98+i*20}" y="92" width="14" height="40" rx="2" class="fx-grp"/>' for i in range(4))}
{wires}{boxes}
<g class="fx-warn"><rect x="40" y="18" width="240" height="34" rx="17"/><text x="160" y="40" text-anchor="middle">Te zwaar: de zekering slaat af</text></g>
</svg>'''
    bars = '<div class="fx-bars">' + "".join(f'<div class="fx-bar fx-b{i}"><span>L{i}</span><i></i></div>' for i in (1, 2, 3)) + '</div>'
    ctl = '<div class="fx-tg" role="group" aria-label="Aansluiting"><button type="button" data-s="1" aria-pressed="false">1-fase</button><button type="button" data-s="3" aria-pressed="true">3-fase</button></div>' + bars
    js = '''<script>(function(){var r=document.currentScript.previousElementSibling.querySelector('[data-fx]'),c=r.querySelector('.fx-cap'),bs=r.querySelectorAll('.fx-tg button'),T={"1":"Op 1-fase loopt alles over één fase. Koken, de warmtepomp en de laadpaal tegelijk is dan te veel: de zekering slaat af.","3":"Op 3-fase verdelen wij de grote verbruikers over drie fasen. Alles kan tegelijk aan, zonder dat er iets afslaat."};
function s(v){r.dataset.s=v;c.textContent=T[v];bs.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.s===v)})}
bs.forEach(function(b){b.onclick=function(){s(b.dataset.s)}});s('3')})();</script>'''
    return _wrap("fx-3f", "Waarom 3-fase?", "Tik op 1-fase of 3-fase en zie wat er gebeurt als alles tegelijk aanstaat.", ctl, svg, "", light=True, script=js)


def verlichting():
    spots = "".join(f'<g><circle class="fx-spot" cx="{x}" cy="40" r="5"/><path class="fx-beam" d="M{x-6} 44L{x-46} 300H{x+46}L{x+6} 44z"/></g>' for x in (150, 300, 450))
    svg = f'''<svg class="fx-svg" viewBox="0 0 600 340" role="img" aria-label="Kamer met inbouwspots en een hanglamp die u met de dimmer feller of zachter zet">
<defs><radialGradient id="fxg"><stop offset="0" stop-color="#ffe3a3" stop-opacity=".9"/><stop offset="1" stop-color="#ffe3a3" stop-opacity="0"/></radialGradient></defs>
<rect width="600" height="340" fill="#e9e3d6"/>
<path d="M0 36H600" stroke="#cfc6b4" stroke-width="3"/><path d="M0 300H600" stroke="#cfc6b4" stroke-width="3"/>
<rect x="60" y="120" width="120" height="110" rx="4" fill="#cfdde6" stroke="#b9b3a6" stroke-width="3"/><path d="M120 120v110M60 175h120" stroke="#b9b3a6" stroke-width="3"/>
<path d="M300 36v80" stroke="#55786a" stroke-width="2"/><path d="M276 116h48l-8 22h-32z" fill="#22302a"/>
<ellipse class="fx-pend" cx="300" cy="190" rx="130" ry="90" fill="url(#fxg)"/>
<rect x="230" y="236" width="140" height="10" rx="2" fill="#8a6a4a"/><path d="M244 246v54M356 246v54" stroke="#8a6a4a" stroke-width="6"/>
<path d="M480 300v-90h56v90" fill="#c9c3b6"/><path d="M508 210c-30-20-26-60 0-80c26 20 30 60 0 80z" fill="#3c7a5a"/>
{spots}
<rect class="fx-dark" width="600" height="340"/>
</svg>'''
    ctl = ('<div class="fx-tg" role="group" aria-label="Lichtscène"><button type="button" data-v="0">Uit</button><button type="button" data-v="35">Sfeer</button><button type="button" data-v="100">Helder</button></div>'
           '<label class="fx-dim"><span>Dimmer</span><input type="range" min="0" max="100" value="35" aria-label="Dimmer"></label>')
    js = '''<script>(function(){var r=document.currentScript.previousElementSibling.querySelector('[data-fx]'),c=r.querySelector('.fx-cap'),i=r.querySelector('input'),bs=r.querySelectorAll('.fx-tg button');
function s(v){v=+v;i.value=v;r.style.setProperty('--b',v/100);c.textContent=v===0?'Licht uit.':v<60?'Sfeerlicht: gedimd, voor de avond.':'Helder licht: om te werken of te koken.';bs.forEach(function(b){b.setAttribute('aria-pressed',+b.dataset.v===v)})}
i.oninput=function(){s(i.value)};bs.forEach(function(b){b.onclick=function(){s(b.dataset.v)}});s(35)})();</script>'''
    return _wrap("fx-lt", "Licht dat u zelf regelt", "Inbouwspots en een hanglamp op een dimmer. Schuif zelf, of kies een lichtscène.", ctl, svg, "", light=True, script=js)


def inductie():
    svg = '''<svg class="fx-svg" viewBox="0 0 600 340" role="img" aria-label="Van gas naar inductie: de gasleiding wordt afgedopt en een eigen kookgroep met perilex voedt de inductiekookplaat">
<rect width="600" height="340" fill="#0b241c"/>
<rect class="fx-l" x="30" y="60" width="90" height="150" rx="6"/><text class="fx-tx" x="75" y="228" text-anchor="middle">Groepenkast</text>
<rect class="fx-kgr" x="92" y="84" width="14" height="34" rx="2"/>
<path class="fx-l" d="M160 250H600M160 250V330M600 250"/><path class="fx-l" d="M200 240H560"/>
<path class="fx-gas" d="M0 300H340V256"/><text class="fx-tx fx-gast" x="60" y="292">Gasleiding</text>
<path class="fx-cap2" d="M330 300h20"/><text class="fx-tx fx-capt" x="250" y="320">afgedopt</text>
<path class="fx-w fx-perw" d="M106 118V150H460V230"/><path class="fx-f fx-per" d="M106 118V150H460V230"/>
<rect class="fx-prl" x="446" y="222" width="28" height="16" rx="3"/><text class="fx-tx fx-prlt" x="460" y="212" text-anchor="middle">Perilex</text>
<g class="fx-flame"><path d="M320 236c-10-12-4-22 4-30c0 10 10 12 8 22c6-4 6-10 4-16c10 10 8 22-2 26z"/><path d="M296 238c-6-8-2-14 3-19c0 6 6 8 5 14z"/><path d="M350 238c-6-8-2-14 3-19c0 6 6 8 5 14z"/></g>
<ellipse class="fx-zone" cx="330" cy="236" rx="46" ry="6"/>
<path class="fx-l" d="M290 228v-24h80v24M282 204h96"/>
</svg>'''
    ctl = '<div class="fx-tg" role="group" aria-label="Koken op"><button type="button" data-s="gas" aria-pressed="false">Gas</button><button type="button" data-s="ind" aria-pressed="true">Inductie</button></div>'
    js = '''<script>(function(){var r=document.currentScript.previousElementSibling.querySelector('[data-fx]'),c=r.querySelector('.fx-cap'),bs=r.querySelectorAll('.fx-tg button'),T={gas:"Koken op gas: de pan staat op een open vlam en de gasleiding loopt naar de kookplaat.",ind:"Overstappen op inductie: wij doppen de gasleiding af en leggen een eigen kookgroep met perilex aan. De kookplaat verwarmt de pan direct."};
function s(v){r.dataset.s=v;c.textContent=T[v];bs.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.s===v)})}
bs.forEach(function(b){b.onclick=function(){s(b.dataset.s)}});s('ind')})();</script>'''
    return _wrap("fx-ind", "Van gas naar inductie", "Wat er verandert als u overstapt: tik op gas of inductie.", ctl, svg, "", script=js)


def _kast_oud():
    stops = "".join(f'<g><circle cx="{120+i*70}" cy="150" r="24" fill="#efe9dc" stroke="#b9ad96" stroke-width="3"/><circle cx="{120+i*70}" cy="150" r="9" fill="#c9bfa8"/></g>' for i in range(4))
    return f'''<rect width="600" height="340" fill="#d9cdb2"/><rect x="60" y="40" width="480" height="260" rx="6" fill="#b48a5a" stroke="#8a6a44" stroke-width="4"/>
<rect x="84" y="60" width="140" height="56" rx="4" fill="#2b2b2b"/><circle cx="154" cy="88" r="16" fill="#e5e0d2"/><path d="M154 88l10-6" stroke="#2b2b2b" stroke-width="3"/>
{stops}<path d="M110 180c20 40 40 20 60 60s50 10 70 40M190 180c10 50 60 40 90 80M260 180c-10 40 30 60 20 100M330 180c30 30 10 60 60 90" fill="none" stroke="#3b3b3b" stroke-width="4"/>
<rect x="400" y="200" width="110" height="70" rx="4" fill="#efe9dc" stroke="#b9ad96" stroke-width="3"/><text x="455" y="242" text-anchor="middle" font-size="14" fill="#6b5f4a" font-weight="700">draaistoppen</text>'''


def _kast_nieuw():
    row = lambda y, n: "".join(f'<g><rect x="{204+i*36}" y="{y}" width="32" height="70" rx="3" fill="#fff" stroke="#c9c3b6"/><rect x="{214+i*36}" y="{y+14}" width="12" height="20" rx="2" fill="#22302a"/><rect x="{210+i*36}" y="{y+58}" width="20" height="3" fill="#e3b400"/></g>' for i in range(n))
    return f'''<rect width="600" height="340" fill="#e8eef0"/><rect x="60" y="30" width="480" height="280" rx="12" fill="#fbfbf9" stroke="#c9c3b6" stroke-width="3"/>
<path d="M80 64H520M80 164H520M80 264H520" stroke="#9aa09c" stroke-width="4"/>
<rect x="90" y="74" width="100" height="70" rx="4" fill="#fff" stroke="#c9c3b6"/><rect x="118" y="88" width="44" height="30" rx="3" fill="#c0392b"/><text x="140" y="136" text-anchor="middle" font-size="11" fill="#555">hoofdschakelaar</text>
{row(74, 9)}{row(174, 9)}
<rect x="90" y="174" width="100" height="70" rx="4" fill="#fff" stroke="#c9c3b6"/><text x="140" y="214" text-anchor="middle" font-size="11" fill="#555">kookgroep</text>
<text x="300" y="296" text-anchor="middle" font-size="14" fill="#1d6b55" font-weight="700">aardlekautomaat per groep</text>'''


def groepenkast():
    svg = f'''<div class="fx-ba" style="--p:50%">
<svg class="fx-svg" viewBox="0 0 600 340" role="img" aria-label="Na: moderne groepenkast met hoofdschakelaar en aardlekautomaten">{_kast_nieuw()}</svg>
<svg class="fx-svg fx-ba-o" viewBox="0 0 600 340" role="img" aria-label="Voor: oude kast met draaistoppen op een houten plank">{_kast_oud()}</svg>
<span class="fx-ba-l">Voor</span><span class="fx-ba-r">Na</span><span class="fx-ba-h" aria-hidden="true"></span>
<input type="range" min="0" max="100" value="50" aria-label="Schuif tussen voor en na">
</div>'''
    js = '''<script>(function(){var w=document.currentScript.previousElementSibling.querySelector('.fx-ba'),i=w.querySelector('input');i.oninput=function(){w.style.setProperty('--p',i.value+'%')}})();</script>'''
    return _wrap("fx-gk", "Voor en na", "Van draaistoppen op een houten plank naar een moderne groepenkast met een aardlekautomaat per groep. Schuif om het verschil te zien.", "", svg,
                 "Een moderne kast is veiliger: valt er iets uit, dan alleen die ene groep.", light=True, script=js)


FX = {"thuisbatterij": thuisbatterij, "3-fase-aansluiting": drie_fase, "verlichting": verlichting,
      "inductiekookplaat-aansluiten": inductie, "groepenkast-vervangen": groepenkast}


def get(slug):
    f = FX.get(slug)
    return f() if f else ""
