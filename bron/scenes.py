"""Geïllustreerde scènes (vlakke stijl, Laadpuntsnel-achtig) voor meterkast-check en keukenpagina."""

# ------------------------------------------------------------------ METERKAST
def meterkast_svg(static=False):
    """Hal met open meterkast. De groepenkast (#gk) wordt door JS opgebouwd op basis van de antwoorden.
    static=True levert een vaste, moderne kast (voor teasers)."""
    planks = "".join(f'<path d="M0 {y}H1600" stroke="#5c4330" stroke-width="3"/>' for y in (900, 945))
    seams = "".join(f'<path d="M{x} {860 if i%2 else 900}v{40 if i%2 else 45}" stroke="#5c4330" stroke-width="3"/>' for i,x in enumerate(range(80,1600,190)))
    cables = ('<g stroke-width="7" fill="none" stroke-linecap="round">'
              '<path d="M700 860V700" stroke="#2b2b2b"/><path d="M720 860V700" stroke="#2b2b2b"/>'
              '<path d="M712 520V380" stroke="#6b4a2f"/><path d="M732 520V380" stroke="#3d6fb6"/><path d="M752 520V380" stroke="#2b2b2b"/>'
              '<path d="M772 300c30 0 40-10 60-10" stroke="#6b4a2f"/><path d="M772 316c32 0 44-6 60-6" stroke="#3d6fb6"/>'
              '</g>'
              '<g stroke-width="5" fill="none" stroke-linecap="round" opacity=".9">'
              + "".join(f'<path d="M{x} 170V105" stroke="{c}"/>' for x,c in ((870,"#9aa3a8"),(900,"#9aa3a8"),(930,"#e9e4d8"),(960,"#9aa3a8"),(990,"#e9e4d8"),(1020,"#9aa3a8"),(1050,"#9aa3a8"),(1080,"#e9e4d8"),(1110,"#9aa3a8")))
              + '</g>')
    gk_static = ''
    if static:
        mods = ''
        x = 862
        for kind in ("h","a","m","m","m","m","a","m","m","m"):
            w = 84 if kind=="h" else (42 if kind=="a" else 21)
            mods += _mod(kind, x, 250, w)
            x += w + 1
        x = 862
        for kind in ("a","m","m","m","m","m","e","e","e","e","e"):
            w = 42 if kind=="a" else 21
            mods += _mod(kind, x, 430, w)
            x += w + 1
        gk_static = mods
    return f'''<svg class="mkscene" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Illustratie van een meterkast met kWh-meter en groepenkast">
<defs>
<linearGradient id="mkwall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ece3d4"/><stop offset="1" stop-color="#e2d6c3"/></linearGradient>
<linearGradient id="mkply" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#dcc39b"/><stop offset="1" stop-color="#cdb085"/></linearGradient>
<radialGradient id="mklamp" cx=".5" cy="0" r="1"><stop offset="0" stop-color="#fff6d8" stop-opacity=".55"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0"/></radialGradient>
</defs>
<rect width="1600" height="1000" fill="url(#mkwall)"/>
<rect y="860" width="1600" height="140" fill="#6f523a"/>{planks}{seams}
<rect y="846" width="1600" height="16" fill="#f4efe6"/>
<g><rect x="120" y="250" width="250" height="210" fill="#2f3a36"/><rect x="138" y="268" width="214" height="174" fill="#8fb5a5"/><path d="M150 430l70-110 50 70 30-36 52 76z" fill="#4f7d69"/></g>
<g><rect x="1390" y="300" width="18" height="18" rx="9" fill="#2f3a36"/><path d="M1399 318v40" stroke="#2f3a36" stroke-width="4"/><path d="M1370 360h58l-10 120h-38z" fill="#1f4a3a"/></g>
<rect x="592" y="82" width="616" height="786" fill="#f6f2ea"/>
<rect x="620" y="110" width="560" height="750" fill="url(#mkply)"/>
<rect x="620" y="110" width="560" height="750" fill="url(#mklamp)"/>
<path d="M1208 82l150 50v700l-150 36z" fill="#faf7f1"/><path d="M1208 82l150 50v700l-150 36z" fill="#000" opacity=".05"/>
<rect x="1322" y="440" width="12" height="70" rx="6" fill="#c9c2b4"/>
<g id="mkmeter"><rect x="650" y="200" width="150" height="180" rx="10" fill="#f2f2ee" stroke="#c9c6bd" stroke-width="3"/>
<rect x="668" y="222" width="114" height="46" rx="5" fill="#a9c9a0"/><text id="mkfase" x="725" y="254" text-anchor="middle" font-family="ui-monospace,Menlo,monospace" font-size="24" font-weight="700" fill="#1f3a2a">3x230V</text>
<rect x="668" y="280" width="114" height="34" fill="#fff" stroke="#d8d5cc"/><text x="725" y="302" text-anchor="middle" font-family="Figtree,Arial" font-size="13" font-weight="700" fill="#333" id="mkfase2">3x230/400V</text>
<rect x="668" y="330" width="34" height="14" rx="3" fill="#3d6fb6"/><rect x="760" y="330" width="16" height="12" fill="#333"/><circle cx="772" cy="300" r="0"/></g>
<g><rect x="650" y="520" width="150" height="190" rx="8" fill="#bfc3c1" stroke="#a5aaa8" stroke-width="3"/><rect x="668" y="545" width="114" height="22" fill="#fff"/><rect x="668" y="545" width="114" height="6" fill="#c8312b"/><text x="725" y="563" text-anchor="middle" font-family="Figtree,Arial" font-size="11" font-weight="700" fill="#333">Niet openen</text><circle cx="770" cy="690" r="6" fill="#e2b33a"/></g>
{cables}
<g id="gkbox"><rect id="gkpanel" x="840" y="170" width="300" height="520" rx="10" fill="#fafaf7" stroke="#cfccc3" stroke-width="3"/>
<rect x="852" y="232" width="276" height="6" fill="#9aa0a4"/><rect x="852" y="412" width="276" height="6" fill="#9aa0a4"/>
<g id="gk">{gk_static}</g>
<g id="gkold" style="display:none"><rect x="852" y="190" width="276" height="300" rx="6" fill="#3b2f27"/></g>
</g>
<g id="mktags"></g>
</svg>'''

def _mod(kind, x, y, w, trip=False):
    """Eén module op een DIN-rail (gebruikt door de statische variant; JS heeft een eigen kopie)."""
    if kind == "e":
        return f'<rect x="{x}" y="{y}" width="{w}" height="76" rx="2" fill="#ecebe6" stroke="#d6d3ca"/>'
    if kind == "h":
        return (f'<rect x="{x}" y="{y}" width="{w}" height="76" rx="3" fill="#f4f4f1" stroke="#cfcdc5"/>'
                f'<rect x="{x+w/2-16}" y="{y+18}" width="32" height="30" rx="3" fill="#c8312b"/><text x="{x+w/2}" y="{y+68}" text-anchor="middle" font-size="9" font-family="Figtree,Arial" fill="#555">0 – I</text>')
    if kind == "a":
        return (f'<rect x="{x}" y="{y}" width="{w}" height="76" rx="3" fill="#f4f4f1" stroke="#cfcdc5"/>'
                f'<rect x="{x+6}" y="{y+24}" width="12" height="22" rx="2" fill="#2d2d2d"/><circle cx="{x+w-11}" cy="{y+14}" r="6" fill="#3d6fb6"/><text x="{x+w-11}" y="{y+17}" text-anchor="middle" font-size="8" font-weight="700" font-family="Figtree,Arial" fill="#fff">T</text><rect x="{x+4}" y="{y+60}" width="{w-8}" height="6" fill="#3d6fb6" opacity=".6"/>')
    # automaat
    return (f'<rect x="{x}" y="{y}" width="{w}" height="76" rx="2" fill="#f4f4f1" stroke="#cfcdc5"/>'
            f'<rect x="{x+5}" y="{y+(42 if trip else 22)}" width="{w-10}" height="16" rx="2" fill="{"#c8312b" if trip else "#2d2d2d"}"/><rect x="{x+4}" y="{y+64}" width="{w-8}" height="4" fill="#e2b33a"/>')


# ------------------------------------------------------------------ KEUKEN
def keuken_svg(mode="player"):
    """Vlakke illustratie van een keukenwand. Lagen: oud, kaal (sleuven+kabels), water, stuc, verf, nieuw.
    mode='final' toont direct de nieuwe keuken met lichtpunten (voor de homepage)."""
    floor = ('<rect y="600" width="1200" height="160" fill="#7a5b40"/>'
             + "".join(f'<path d="M0 {y}H1200" stroke="#6a4c33" stroke-width="3"/>' for y in (640, 690, 735))
             + "".join(f'<path d="M{x} {y1}V{y2}" stroke="#6a4c33" stroke-width="3"/>' for x,y1,y2 in ((180,600,640),(520,600,640),(860,600,640),(90,640,690),(420,640,690),(760,640,690),(1080,640,690),(300,690,735),(640,690,735),(980,690,735))))
    # oude keuken
    oud = ('<g class="ky" data-l="oud">'
           '<rect x="140" y="300" width="720" height="118" fill="#cfd8d3"/>'
           + "".join(f'<path d="M140 {y}H860" stroke="#b7c3bd" stroke-width="2"/>' for y in range(320,418,20))
           + "".join(f'<path d="M{x} 300V418" stroke="#b7c3bd" stroke-width="2"/>' for x in range(160,860,20))
           + '<rect x="140" y="160" width="380" height="140" fill="#dccca4"/><path d="M267 160v140M393 160v140" stroke="#b9a678" stroke-width="3"/>'
           '<rect x="130" y="414" width="740" height="16" fill="#9b7a58"/>'
           '<rect x="140" y="430" width="720" height="170" fill="#dccca4"/>'
           + "".join(f'<path d="M{x} 430V600" stroke="#b9a678" stroke-width="3"/><rect x="{x-30}" y="450" width="18" height="5" rx="2" fill="#7a6040"/>' for x in (260,380,500,620,740))
           + '<rect x="210" y="404" width="110" height="12" fill="#b5b5b0"/><path d="M262 404v-34h20" stroke="#9a9a96" stroke-width="7" fill="none"/>'
           '<g class="kx"><path d="M150 170L850 590M850 170L150 590" stroke="#d9553b" stroke-width="8" stroke-linecap="round" stroke-dasharray="22 16"/></g>'
           '<g class="ktag" transform="translate(410 120)"><rect x="-110" y="-26" width="220" height="44" rx="22" fill="#d9553b"/><text y="3" text-anchor="middle" fill="#fff">Oude keuken eruit</text></g></g>')
    # kale wand met sleuven en kabels
    kaal = ('<g class="ky" data-l="kaal">'
            '<rect x="100" y="90" width="1000" height="510" fill="#cbbfac"/>'
            + "".join(f'<path d="M100 {y}H1100" stroke="#bfb29d" stroke-width="2"/>' for y in range(120,600,30))
            + '<g class="kab" fill="none" stroke-linecap="round">'
              '<path d="M100 120H1000" stroke="#a8987f" stroke-width="22"/>'
              + "".join(f'<path d="M{x} 120V{y}" stroke="#a8987f" stroke-width="18"/>' for x,y in ((300,380),(470,380),(630,250),(630,520),(800,380),(980,520),(980,300),(240,550)))
              + '<path class="kc" d="M100 120H1000" stroke="#ffb800" stroke-width="6"/>'
              + "".join(f'<path class="kc" d="M{x} 120V{y}" stroke="#ffb800" stroke-width="5"/>' for x,y in ((300,380),(470,380),(630,250),(630,520),(800,380),(980,520),(980,300),(240,550)))
              + '</g>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#8d7d66"/><circle cx="{x}" cy="{y}" r="9" fill="#ffb800"/>' for x,y in ((300,380),(470,380),(630,250),(630,520),(800,380),(980,520),(980,300),(240,550)))
            + _tag(630,505,"Perilex kookgroep",-1) + _tag(385,345,"Stopcontacten",-1) + _tag(630,228,"Afzuigkap",-1) + _tag(980,280,"Oven & koelkast",-1) + _tag(240,578,"Vaatwasser",1)
            + '</g>')
    water = ('<g class="ky" data-l="water">'
             '<path d="M330 600V470h40" stroke="#3d8fd6" stroke-width="10" fill="none" stroke-linecap="round"/>'
             '<path d="M352 600V490h26" stroke="#e0574a" stroke-width="10" fill="none" stroke-linecap="round"/>'
             '<path d="M400 600V500" stroke="#8a8f8c" stroke-width="18" stroke-linecap="round"/>'
             '<path d="M330 560H250" stroke="#3d8fd6" stroke-width="8" fill="none"/>'
             + _tag(365,452,"Water & afvoer",-1) + '</g>')
    stuc = ('<g class="ky" data-l="stuc"><rect x="100" y="90" width="1000" height="510" fill="#e3ddd3"/>'
            + "".join(f'<rect x="{x-14}" y="{y-14}" width="28" height="28" rx="4" fill="#fbfaf7" stroke="#d3ccbf" stroke-width="2"/>' for x,y in ((300,380),(470,380),(630,250),(630,520),(800,380),(980,520),(980,300),(240,550)))
            + _tag(600,150,"Strak gestuct",-1) + '</g>')
    verf = ('<g class="ky" data-l="verf"><rect x="100" y="90" width="1000" height="510" fill="#f1ebe1"/>'
            '<rect x="100" y="90" width="1000" height="510" fill="#1d6b55" opacity="0" class="accent"/>'
            + "".join(f'<rect x="{x-14}" y="{y-14}" width="28" height="28" rx="4" fill="#fff" stroke="#ddd6ca" stroke-width="2"/>' for x,y in ((300,380),(470,380),(630,250),(630,520),(800,380),(980,520),(980,300),(240,550)))
            + '<g transform="translate(860 170)"><rect x="0" y="0" width="150" height="54" rx="12" fill="#fff" stroke="#ddd6ca" stroke-width="2"/><circle cx="28" cy="27" r="14" fill="#f1ebe1" stroke="#cfc6b6" stroke-width="2"/><text x="52" y="33" font-size="18" fill="#16241f">Uw kleur</text></g>'
            + '</g>')
    nieuw = ('<g class="ky" data-l="nieuw">'
             # achterwand
             '<rect x="130" y="300" width="760" height="126" fill="#e9e3d8"/>'
             # open planken
             '<rect x="150" y="214" width="300" height="12" fill="#c49a68"/><rect x="150" y="300" width="300" height="12" fill="#c49a68"/>'
             '<rect class="led" x="152" y="226" width="296" height="40" fill="url(#kled)"/><rect class="led" x="152" y="312" width="296" height="60" fill="url(#kled)"/>'
             '<g><rect x="170" y="176" width="34" height="38" rx="6" fill="#f4efe6"/><rect x="214" y="186" width="28" height="28" rx="5" fill="#d9c8ae"/><path d="M290 214c0-30 10-40 20-46M300 214c0-24 16-34 30-36M296 214c-6-22-20-30-30-30" stroke="#3f7a5a" stroke-width="6" fill="none" stroke-linecap="round"/><rect x="282" y="196" width="30" height="18" rx="4" fill="#c8b394"/>'
             '<rect x="350" y="268" width="60" height="32" rx="4" fill="#2b2b2b"/><rect x="180" y="270" width="22" height="30" rx="4" fill="#f4efe6"/><rect x="208" y="262" width="22" height="38" rx="4" fill="#f4efe6"/></g>'
             # afzuigkap
             '<path d="M610 90h60v150h-60z" fill="#b9bfbd"/><path d="M560 300l40-62h80l40 62z" fill="#cfd4d2"/><rect x="560" y="298" width="160" height="8" fill="#a8aeac"/>'
             # werkblad + onderkasten
             '<rect x="110" y="426" width="790" height="22" fill="#d2ad7c"/><rect x="110" y="444" width="790" height="4" fill="#b88f5c"/>'
             '<rect x="120" y="448" width="770" height="152" fill="#1f4a3a"/>'
             + "".join(f'<path d="M{x} 448V600" stroke="#173a2d" stroke-width="4"/>' for x in (270,430,590,740))
             + "".join(f'<rect x="{x+20}" y="470" width="{w-40}" height="5" rx="2.5" fill="#c9a46e"/>' for x,w in ((120,150),(270,160),(430,160),(590,150),(740,150)))
             + '<rect x="120" y="588" width="770" height="12" fill="#14302a"/>'
             # spoelbak + quooker
             '<rect x="290" y="420" width="120" height="8" rx="3" fill="#8f9592"/><path d="M372 420v-58h-30" stroke="#2b2b2b" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="380" cy="404" r="5" fill="#2b2b2b"/>'
             # kookplaat
             '<rect x="580" y="420" width="120" height="7" rx="3" fill="#1b1b1b"/>'
             '<ellipse class="hob" cx="615" cy="420" rx="22" ry="4" fill="#ff6b3d" opacity="0"/>'
             # plant + snijplank
             '<rect x="770" y="388" width="70" height="38" rx="8" fill="#c49a68"/><path d="M190 426c-4-30 6-44 16-52M200 426c2-26 18-36 30-40M196 426c-12-18-28-24-38-22" stroke="#3f7a5a" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M178 426l6-24h28l6 24z" fill="#e9e3d8"/>'
             # kolomkast oven + koelkast
             '<rect x="910" y="130" width="170" height="470" fill="#1f4a3a"/><path d="M910 300h170M910 420h170" stroke="#173a2d" stroke-width="4"/>'
             '<rect x="928" y="312" width="134" height="96" rx="6" fill="#151515"/><rect x="942" y="326" width="106" height="56" rx="4" fill="#2a2a2a"/><rect x="946" y="390" width="98" height="6" rx="3" fill="#c9a46e"/>'
             '<rect x="1066" y="160" width="5" height="110" rx="2.5" fill="#c9a46e"/><rect x="1066" y="440" width="5" height="130" rx="2.5" fill="#c9a46e"/>'
             # hanglampen
             '<path d="M330 0v60M500 0v60" stroke="#2b2b2b" stroke-width="3"/><path d="M308 60h44l-8 26h-28z" fill="#1f4a3a"/><path d="M478 60h44l-8 26h-28z" fill="#1f4a3a"/>'
             '<ellipse class="glow" cx="330" cy="120" rx="120" ry="70" fill="url(#kglow)"/><ellipse class="glow" cx="500" cy="120" rx="120" ry="70" fill="url(#kglow)"/>'
             '</g>')
    pins = ''
    if mode == "final":
        pins = ('<g class="kpins">' + _pin(300,240,"LED onder de planken",1) + _pin(372,365,"Quooker op eigen groep",-1)
                + _pin(470,384,"Stopcontacten achterwand",1) + _pin(995,330,"Oven op eigen groep",-1)
                + _pin(640,423,"Perilex kookgroep",1,64) + _pin(260,520,"Water & afvoer",1) + '</g>')
    wall = '<rect width="1200" height="600" fill="#e9e1d4"/>'
    return f'''<svg class="ksc" viewBox="0 0 1200 760" role="img" aria-label="Illustratie van een keukeninstallatie" data-mode="{mode}">
<defs><linearGradient id="kled" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd98a" stop-opacity=".85"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></linearGradient>
<radialGradient id="kglow" cx=".5" cy=".2" r=".8"><stop offset="0" stop-color="#ffe3a3" stop-opacity=".6"/><stop offset="1" stop-color="#ffe3a3" stop-opacity="0"/></radialGradient></defs>
{wall}{floor}<rect y="590" width="1200" height="12" fill="#f4efe6"/>
{kaal}{water}{stuc}{verf}{oud}{nieuw}{pins}
</svg>'''

def _tag(x, y, label, side=1):
    w = 16 + len(label) * 10.2
    tx = x + 14 if side > 0 else x - w - 14
    return (f'<g class="ktag"><rect x="{tx}" y="{y-20}" width="{w}" height="40" rx="20" fill="#062419"/>'
            f'<text x="{tx + w/2}" y="{y+6}" text-anchor="middle" fill="#fff">{label}</text></g>')

def _pin(x, y, label, side=1, dy=0):
    w = 26 + len(label) * 11.6
    tx = x + 24 if side > 0 else x - w - 24
    ly = y + dy
    line = f'<path d="M{x} {y}V{ly}" stroke="#062419" stroke-width="2"/>' if dy else ''
    if dy: tx = x - w/2
    return (f'<g class="kpin">{line}<circle cx="{x}" cy="{y}" r="16" fill="#ffb800" opacity=".35"/><circle cx="{x}" cy="{y}" r="8" fill="#ffb800" stroke="#062419" stroke-width="2.5"/>'
            f'<rect x="{tx}" y="{ly-22 if not dy else ly}" width="{w}" height="44" rx="22" fill="#062419"/>'
            f'<text x="{tx + w/2}" y="{(ly+7) if not dy else ly+29}" text-anchor="middle" fill="#fff">{label}</text></g>')
