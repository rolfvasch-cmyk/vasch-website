"""404-pagina: groepenkast met storing."""

def kast():
    autom = ""
    for i in range(6):
        x = 112 + i * 34
        trip = ' class="e4-trip"' if i == 3 else ''
        autom += (f'<g{trip}><rect x="{x}" y="150" width="30" height="74" rx="4" fill="#f6f4ef" stroke="#c9c3b6"/>'
                  f'<rect class="e4-lev" x="{x+10}" y="166" width="10" height="20" rx="2" fill="#22302a"/>'
                  f'<rect x="{x+5}" y="212" width="20" height="3" fill="#e3b400"/></g>')
    return f'''<svg class="e4-svg" viewBox="0 0 420 340" role="img" aria-label="Groepenkast met een storing: een groep slaat af en het display toont 404">
<ellipse cx="210" cy="322" rx="150" ry="10" fill="#0e2a21" opacity=".08"/>
<path d="M150 20V60M190 20V60M230 20V60M270 20V60" stroke="#b9b3a6" stroke-width="5" stroke-linecap="round"/>
<rect x="70" y="56" width="280" height="252" rx="16" fill="#0e2a21"/>
<rect x="84" y="70" width="252" height="224" rx="10" fill="#f1ede4"/>
<rect x="104" y="84" width="128" height="46" rx="6" fill="#1b231f"/>
<text class="e4-lcd" x="168" y="116" text-anchor="middle">404</text>
<text x="168" y="127" text-anchor="middle" font-size="7.5" fill="#ff8a7a" font-weight="700" letter-spacing=".12em">STORING</text>
<circle class="e4-led" cx="256" cy="100" r="7"/><circle cx="280" cy="100" r="7" fill="#c9c3b6"/><circle cx="304" cy="100" r="7" fill="#c9c3b6"/>
<path d="M98 142H322M98 236H322" stroke="#9aa09c" stroke-width="4"/>
{autom}
<g fill="#f6f4ef" stroke="#c9c3b6">{"".join(f'<rect x="{112+i*34}" y="246" width="30" height="38" rx="4"/>' for i in range(6))}</g>
<g class="e4-spark" stroke="#ffcf3a" stroke-width="3" stroke-linecap="round"><path d="M240 150l-10-16M256 146l4-18M268 156l16-10M236 160l-16-4"/></g>
<path class="e4-smoke" d="M250 132q-8-14 2-26q8-10-2-24" fill="none" stroke="#9aa09c" stroke-width="3" stroke-linecap="round"/>
<path d="M336 260q40 0 40 30v30" fill="none" stroke="#22302a" stroke-width="6" stroke-linecap="round"/>
<rect x="364" y="312" width="24" height="16" rx="3" fill="#22302a"/>
</svg>'''

def get(g):
    ic, shell, TEL, TELH = g["ic"], g["shell"], g["TEL"], g["TELH"]
    def page():
        T = [("panel","Groepenkast vervangen","Nieuwe kast, meestal in één dag","groepenkast-vervangen.html"),
             ("alert","Storing of spoed","24/7 bereikbaar","storingen.html"),
             ("home","Keuken voorbereiden","Sloop, elektra, water, stucwerk","keukeninstallatie.html"),
             ("build","Elektricien voor bedrijven","Kantoor, bedrijfsunit, winkel","bedrijfsinstallaties.html"),
             ("check","Meterkast-check","Is uw groepenkast nog veilig?","meterkast-check.html"),
             ("grid","Alle diensten","Bekijk alles wat wij doen","diensten.html")]
        tiles = "".join(f'<a class="ad-t" href="{u}"><span class="ad-i">{ic(i)}</span><b>{t}</b><small>{d}</small></a>' for i,t,d,u in T)
        main = f'''
<section class="e4"><div class="c e4-g">
<div class="e4-v">{kast()}</div>
<div class="e4-t">
<span class="e4-chip">Foutcode 404</span>
<h1>Storing: deze pagina bestaat niet (meer)</h1>
<p>Misschien is de link veranderd of zat er een typfout in het adres. Deze storing lossen wij zelf op. Hieronder vindt u snel de juiste plek.</p>
<div class="e4-act"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="btn btn-line" href="index.html">Naar de homepage</a></div>
<a class="e4-st" href="tel:{TELH}"><span class="ct2-dot"></span><span><b>Heeft u thuis echt een storing?</b><small>Bel ons. Wij zijn 24/7 bereikbaar en komen eraan.</small></span><span class="e4-tel">{ic("phone")} {TEL}</span></a>
</div></div></section>
<section class="x-sec x-sec--tight"><div class="c">
<h2 class="dv-h">Waar was u naar op zoek?</h2>
<form class="ad-s e4-s" role="search" action="diensten.html"><label class="vh" for="e4q">Zoek een dienst</label>{ic("search")}<input id="e4q" name="q" type="search" placeholder="Zoek een dienst, bijvoorbeeld: stopcontact" autocomplete="off"></form>
<div class="ad-g" style="margin-top:20px">{tiles}</div>
</div></section>
'''
        return shell("Pagina niet gevonden | Van Asch Elektrotechniek", "Deze pagina bestaat niet (meer). Vind snel de juiste dienst of bel bij een storing: 24/7 bereikbaar.",
                     "404.html", main, "{}", '<meta name="robots" content="noindex">', "page-404")
    return {"404.html": page}
