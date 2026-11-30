"""Nieuw hoofdmenu (megamenu zoals mtelektro, in Laadpuntsnel-stijl) en nieuwe footer."""

WONING = [("panel","Groepenkast vervangen","Nieuwe kast, meestal in één dag","groepenkast-vervangen.html"),
          ("grid","Groepenkast uitbreiden","Extra groep bijplaatsen","groepenkast-uitbreiden.html"),
          ("pot","Inductiekookplaat aansluiten","Kookgroep en perilex","inductiekookplaat-aansluiten.html"),
          ("bolt","3-fase aansluiting","Krachtstroom en meer vermogen","3-fase-aansluiting.html"),
          ("cable","Elektra bij verbouwing","Herbedraden, aanbouw, renovatie","elektrotechnische-installaties.html"),
          ("battery","Thuisbatterij en zonnepanelen","Opslag en aansluiting","thuisbatterij.html"),
          ("shield","Beveiliging","Camera, alarm en intercom","beveiliging.html")]
BEDRIJF = [("build","Bedrijfsinstallaties","Kantoor, bedrijfsunit, winkel","bedrijfsinstallaties.html"),
           ("check","NEN 3140-inspectie","Keuring met rapport","nen-3140-inspectie.html"),
           ("helmet","Nieuwbouw en renovatie","Voor aannemers en particulieren","nieuwbouw-renovatie.html"),
           ("wrench","Beheer en onderhoud","Vast aanspreekpunt, ook voor VvE's","beheer-onderhoud.html")]
KK1 = [("home","Keuken voorbereiden","Van sloop tot schilderwerk, één partij","keukeninstallatie.html"),
       ("build","Voor keukenzaken","Vaste partner voor het voorwerk","keukenzaken.html")]
KK2 = [("pot","Inductiekookplaat aansluiten","Kookgroep, perilex, van gas naar inductie","inductiekookplaat-aansluiten.html"),
       ("cable","Kookeiland aansluiten","Stroom, water en Quooker via de vloer","kookeiland-aansluiten.html")]
KEUKEN = [("Keuken voorbereiden","keukeninstallatie.html"),("Inductiekookplaat aansluiten","inductiekookplaat-aansluiten.html"),
          ("Kookeiland aansluiten","kookeiland-aansluiten.html"),("Voor keukenzaken","keukenzaken.html")]

def build(g):
    ic, TEL, TELH, PLAATSEN, pslug = g["ic"], g["TEL"], g["TELH"], g["PLAATSEN"], g["pslug"]
    MAIL = g.get("MAIL", "info@vasch.nl")

    def lk(items):
        return "".join(f'<a class="mm-l" href="{u}"><span class="mm-i">{ic(i)}</span><span><b>{t}</b><small>{d}</small></span></a>' for i,t,d,u in items)

    def mini_kitchen():
        return ('<svg class="mm-kl" viewBox="0 0 220 120" aria-hidden="true"><path class="k1" d="M6 112H214M20 40h80v26H20zM46 40v26M73 40v26M18 86h150v4H18zM22 90h144v22H22zM70 90v22M118 90v22M184 30h28v82h-28zM184 70h28M126 12v18h14V12M116 44l10-14h14l10 14z"/>'
                '<path class="k2" d="M10 8H200M60 8v32M100 8v78M150 8v4M160 8v78M198 8v62"/><circle cx="100" cy="86" r="3"/><circle cx="160" cy="86" r="3"/><circle cx="198" cy="70" r="3"/></svg>')

    def header():
        wg = "".join(f'<a href="{pslug(p)}.html">{p}</a>' for p in PLAATSEN)
        kk = "".join(f'<a href="{u}">{t}</a>' for t,u in KEUKEN[1:])
        def dl(items, extra=""):
            return '<div class="dd2"><ul>' + "".join(f'<li><a href="{u}">{t}</a></li>' for t,u in items) + '</ul>' + extra + '</div>'
        PART = [("Meterkast of groepenkast vervangen","groepenkast-vervangen.html"),("Groepenkast uitbreiden","groepenkast-uitbreiden.html"),
                ("Krachtstroom en 3-fase","3-fase-aansluiting.html"),("Elektra aanleggen","elektrotechnische-installaties.html"),
                ("Verlichting","verlichting.html"),("Stopcontacten en schakelaars","stopcontacten.html"),("Beveiliging","beveiliging.html"),("Thuisbatterij","thuisbatterij.html")]
        ZAK = [("Elektricien voor bedrijven","bedrijfsinstallaties.html"),("Nieuwbouw en renovatie","nieuwbouw-renovatie.html"),
               ("Beheer en onderhoud, ook VvE","beheer-onderhoud.html"),("NEN 3140-inspectie","nen-3140-inspectie.html"),
               ("Beveiliging","beveiliging.html"),("Laadpalen via Laadpuntsnel","https://laadpuntsnel.nl")]
        KEUK = [("Keuken voorbereiden","keukeninstallatie.html"),
                ("Inductiekookplaat aansluiten","inductiekookplaat-aansluiten.html"),("Kookeiland aansluiten","kookeiland-aansluiten.html"),("Voor keukenzaken","keukenzaken.html")]
        def feat(u, t, d, badge="Keuzehulp"):
            return f'<a class="dd2-ft" href="{u}"><span class="dd2-ft-i">{ic("check")}</span><span><b>{t} <em>{badge}</em></b><small>{d}</small></span></a>'
        f_mk = feat("meterkast-check.html","Meterkast-check","In 1 minuut weten of uw groepenkast nog veilig is")
        f_kk = feat("keuken-check.html#start","Keuken-check","Hoeveel groepen heeft uw nieuwe keuken nodig?")
        f_zk = feat("offerte.html?dienst=zakelijk","Zakelijke aanvraag","Bedrijfspand, VvE of project: binnen 1 werkdag reactie","Zakelijk")
        nav = f'''<nav class="h2-nav" aria-label="Hoofdmenu">
<div class="h2-it"><button type="button" class="h2-a" aria-expanded="false">Particulier {ic("chev","ic chev")}</button>{dl(PART, f_mk)}</div>
<div class="h2-it"><button type="button" class="h2-a" aria-expanded="false">Zakelijk {ic("chev","ic chev")}</button>{dl(ZAK, f_zk)}</div>
<div class="h2-it"><button type="button" class="h2-a" aria-expanded="false">Keukens {ic("chev","ic chev")}</button>{dl(KEUK, f_kk)}</div>
<div class="h2-it"><a class="h2-a" href="storingen.html">Storingen</a></div>
<div class="h2-it"><a class="h2-a" href="projecten.html">Projecten</a></div>
</nav>'''
        ml = lambda items: "".join(f'<a href="{u}">{t}</a>' for t,u in items)
        mob = f'''<nav class="h2-mob" id="mnav" aria-label="Mobiel menu"><div class="h2-mob-in">
<details><summary>Particulier {ic("chev")}</summary><div>{ml(PART)}<a class="h2-mft" href="meterkast-check.html">Meterkast-check (keuzehulp)</a></div></details>
<details><summary>Zakelijk {ic("chev")}</summary><div>{ml(ZAK)}</div></details>
<details><summary>Keukens {ic("chev")}</summary><div>{ml(KEUK)}<a class="h2-mft" href="keuken-check.html#start">Keuken-check (keuzehulp)</a></div></details>
<a class="h2-ml" href="storingen.html">Storingsdienst 24/7</a>
<a class="h2-ml" href="projecten.html">Projecten</a>
<a class="h2-ml" href="over-ons.html">Over ons</a>
<a class="h2-ml" href="contact.html">Contact</a>
<div class="h2-mc"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="btn btn-line" href="tel:{TELH}">{ic("phone")} {TEL}</a></div>
</div></nav>'''
        return f'''<header class="hd h2"><div class="c h2-c">
<a class="logo" href="index.html" aria-label="Van Asch Elektrotechniek, naar de homepage"><img src="img/logo.png" alt="Van Asch Elektrotechniek" width="792" height="199"></a>
{nav}
<div class="h2-r"><nav class="h2-sec" aria-label="Over Van Asch"><a href="over-ons.html">Over ons</a><a href="contact.html">Contact</a></nav><a class="h2-tel" href="tel:{TELH}" aria-label="Bel {TEL}">{ic("phone")}<span>{TEL}</span></a><a class="btn btn-cta h2-of" href="offerte.html">Offerte aanvragen</a>
<button class="h2-burger" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span><b>Menu</b></button></div>
</div>{mob}</header>'''

    def footer():
        P = [("Groepenkast vervangen","groepenkast-vervangen.html"),("Groepenkast uitbreiden","groepenkast-uitbreiden.html"),("Krachtstroom en 3-fase","3-fase-aansluiting.html"),("Elektra aanleggen","elektrotechnische-installaties.html"),("Verlichting","verlichting.html"),("Storingsdienst 24/7","storingen.html")]
        Z = [("Elektricien voor bedrijven","bedrijfsinstallaties.html"),("Nieuwbouw en renovatie","nieuwbouw-renovatie.html"),("Beheer en onderhoud","beheer-onderhoud.html"),("NEN 3140-inspectie","nen-3140-inspectie.html"),("Beveiliging","beveiliging.html"),("Laadpalen via Laadpuntsnel","https://laadpuntsnel.nl")]
        K = KEUKEN + [("Meterkast-check","meterkast-check.html"),("Keuken-check","keuken-check.html")]
        li = lambda xs: "".join(f'<li><a href="{u}">{t}</a></li>' for t,u in xs)
        top = ["Amersfoort","Leusden","Soest","Nijkerk","Utrecht","Zeist","Veenendaal"]
        wg = ", ".join(f'<a href="{pslug(p)}.html">{p}</a>' for p in top)
        return f'''<footer class="f2"><div class="c">
<div class="f2-top"><div><img src="img/logo-wit.png" alt="Van Asch Elektrotechniek" width="792" height="199" loading="lazy"><p class="f2-slog">Elektrotechnisch installatiebedrijf uit Amersfoort.</p></div></div>
<div class="f2-g">
<details class="f2-d" open><summary><h4>Particulier</h4></summary><ul>{li(P)}</ul></details>
<details class="f2-d" open><summary><h4>Zakelijk</h4></summary><ul>{li(Z)}</ul></details>
<details class="f2-d" open><summary><h4>Keukens en keuzehulpen</h4></summary><ul>{li(K)}</ul></details>
<div><h4>Contact</h4><address>Van Asch Elektrotechniek B.V.<br>Bitterkruid 23<br>3824 ND Amersfoort</address>
<p><a href="tel:{TELH}">{TEL}</a><br><a href="mailto:{MAIL}">{MAIL}</a></p>
<dl class="f2-h"><dt>Ma t/m vr</dt><dd>08:00–17:00</dd><dt>Storing</dt><dd>24/7 bereikbaar</dd></dl>
<p class="f2-b"><span>NEN 1010</span><span>NEN 3140</span><span>VCA</span></p></div>
</div>
<p class="f2-wgl">Werkgebied: {wg} en <a href="werkgebied.html">heel Midden-Nederland</a>.</p>
<div class="f2-bot"><span>© 2026 Van Asch Elektrotechniek B.V. KvK 78403855. BTW NL003329515B66.</span><span><a href="over-ons.html">Over ons</a>. <a href="kennisbank.html">Kennisbank</a>. <a href="projecten.html">Projecten</a>. <a href="privacy.html">Privacy</a>.</span></div>
</div></footer>'''
    return header, footer
