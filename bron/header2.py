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
       ("grid","Leidingschema","Waar staat wat in uw keuken?","leidingschema.html"),
       ("home","IKEA-keuken voorbereiden","Ruimte klaar voor uw IKEA-keuken","ikea-keuken-voorbereiden.html"),
       ("build","Voor keukenzaken","Vaste partner voor het voorwerk","keukenzaken.html")]
KK2 = [("pot","Inductiekookplaat aansluiten","Kookgroep en perilex","inductiekookplaat-aansluiten.html"),
       ("bolt","Van gas naar inductie","Overstappen en gas afdoppen","van-gas-naar-inductie.html"),
       ("plug","Quooker aansluiten","Kokendwaterkraan op eigen groep","quooker-aansluiten.html"),
       ("cable","Kookeiland aansluiten","Stroom en water via de vloer","kookeiland-aansluiten.html")]
KEUKEN = [("Keuken voorbereiden","keukeninstallatie.html"),("Leidingschema","leidingschema.html"),("Quooker aansluiten","quooker-aansluiten.html"),
          ("Van gas naar inductie","van-gas-naar-inductie.html"),("Kookeiland aansluiten","kookeiland-aansluiten.html"),
          ("IKEA-keuken voorbereiden","ikea-keuken-voorbereiden.html"),("Voor keukenzaken","keukenzaken.html")]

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
        DIENST = [("Groepenkast vervangen","groepenkast-vervangen.html"),("Groepenkast uitbreiden","groepenkast-uitbreiden.html"),("Inductiekookplaat aansluiten","inductiekookplaat-aansluiten.html"),
                  ("3-fase aansluiting","3-fase-aansluiting.html"),("Elektra bij verbouwing","elektrotechnische-installaties.html"),("Nieuwbouw en renovatie","nieuwbouw-renovatie.html"),
                  ("Bedrijfsinstallaties","bedrijfsinstallaties.html"),("NEN 3140-inspectie","nen-3140-inspectie.html"),("Thuisbatterij","thuisbatterij.html"),
                  ("Beveiliging","beveiliging.html"),("Beheer en onderhoud","beheer-onderhoud.html")]
        KEUK = [("Keuken voorbereiden","keukeninstallatie.html"),("Leidingschema","leidingschema.html"),("IKEA-keuken voorbereiden","ikea-keuken-voorbereiden.html"),
                ("Inductiekookplaat aansluiten","inductiekookplaat-aansluiten.html"),("Van gas naar inductie","van-gas-naar-inductie.html"),("Quooker aansluiten","quooker-aansluiten.html"),
                ("Kookeiland aansluiten","kookeiland-aansluiten.html"),("Voor keukenzaken","keukenzaken.html")]
        all_d = f'<a class="dd2-all" href="diensten.html">Alle diensten {ic("arrow")}</a>'
        all_k = f'<a class="dd2-all" href="keuken-check.html#start">Keuken-check {ic("arrow")}</a>'
        all_w = f'<a class="dd2-all" href="werkgebied.html">Heel het werkgebied {ic("arrow")}</a>'
        wgl = [(p, f"{pslug(p)}.html") for p in PLAATSEN]
        nav = f'''<nav class="h2-nav" aria-label="Hoofdmenu">
<div class="h2-it"><button type="button" class="h2-a" aria-expanded="false">Diensten {ic("chev","ic chev")}</button>{dl(DIENST, all_d)}</div>
<div class="h2-it"><button type="button" class="h2-a" aria-expanded="false">Keukens {ic("chev","ic chev")}</button>{dl(KEUK, all_k)}</div>
<div class="h2-it"><a class="h2-a" href="storingen.html">Storingen</a></div>
<div class="h2-it"><button type="button" class="h2-a" aria-expanded="false">Werkgebied {ic("chev","ic chev")}</button>{dl(wgl, all_w).replace('class="dd2"','class="dd2 dd2--wg"')}</div>
<div class="h2-it"><a class="h2-a" href="over-ons.html">Over ons</a></div>
<div class="h2-it"><a class="h2-a" href="contact.html">Contact</a></div>
</nav>'''
        checks = f'''<div class="h2-it h2-it--chk"><button type="button" class="h2-chk" aria-expanded="false"><span class="h2-pulse"></span>Gratis check {ic("chev","ic chev")}</button>
<div class="mm mm--chk"><a href="meterkast-check.html"><span class="mm-i">{ic("panel")}</span><span><b>Meterkast-check</b><small>Is uw groepenkast nog veilig?</small></span></a><a href="keuken-check.html#start"><span class="mm-i">{ic("home")}</span><span><b>Keuken-check</b><small>Hoeveel groepen heeft uw keuken nodig?</small></span></a></div></div>'''
        mob_d = "".join(f'<a href="{u}">{t}</a>' for _,t,_,u in WONING+BEDRIJF) + '<a href="diensten.html">Alle diensten</a><a href="https://laadpuntsnel.nl">Laadpalen (Laadpuntsnel)</a>'
        mob_k = "".join(f'<a href="{u}">{t}</a>' for t,u in KEUKEN)
        mob = f'''<nav class="h2-mob" id="mnav" aria-label="Mobiel menu"><div class="h2-mob-in">

<details><summary>Diensten {ic("chev")}</summary><div>{mob_d}</div></details>
<details><summary>Keukens {ic("chev")}</summary><div>{mob_k}</div></details>
<a class="h2-ml" href="storingen.html">Storingsdienst 24/7</a>
<details><summary>Werkgebied {ic("chev")}</summary><div class="h2-mwg">{wg}</div></details>
<a class="h2-ml" href="kennisbank.html">Kennisbank</a>
<a class="h2-ml" href="over-ons.html">Over ons</a>
<a class="h2-ml" href="contact.html">Contact</a>
<div class="h2-mc"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="btn btn-line" href="tel:{TELH}">{ic("phone")} {TEL}</a></div>
</div></nav>'''
        return f'''<header class="hd h2"><div class="c h2-c">
<a class="logo" href="index.html" aria-label="Van Asch Elektrotechniek, naar de homepage"><img src="img/logo.png" alt="Van Asch Elektrotechniek" width="792" height="199"></a>
{nav}
<div class="h2-r"><a class="h2-tel" href="tel:{TELH}" aria-label="Bel {TEL}">{ic("phone")}<span>{TEL}</span></a><a class="btn btn-cta h2-of" href="offerte.html">Offerte aanvragen</a>
<button class="h2-burger" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span><b>Menu</b></button></div>
</div>{mob}</header>'''

    def footer():
        d = "".join(f'<li><a href="{u}">{t}</a></li>' for _,t,_,u in WONING+BEDRIJF) + '<li><a href="storingen.html">Storingsdienst 24/7</a></li><li><a href="https://laadpuntsnel.nl">Laadpalen via Laadpuntsnel</a></li>'
        k = "".join(f'<li><a href="{u}">{t}</a></li>' for t,u in KEUKEN) + '<li><a href="keuken-check.html">Keuken-check</a></li><li><a href="meterkast-check.html">Meterkast-check</a></li>'
        top = ["Amersfoort","Leusden","Soest","Utrecht","Zeist","Veenendaal"]
        w = "".join(f'<li><a href="{pslug(p)}.html">Elektricien {p}</a></li>' for p in top) + f'<li><a class="f2-more" href="werkgebied.html">Alle {len(PLAATSEN)} plaatsen {ic("arrow")}</a></li>'
        return f'''<footer class="f2"><div class="c">
<div class="f2-top"><div><img src="img/logo-wit.png" alt="Van Asch Elektrotechniek" width="792" height="199" loading="lazy"><p class="f2-slog">Goed aangesloten.</p></div>
<div class="f2-cta"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="f2-tel" href="tel:{TELH}">{ic("phone")}<span><small>Storing? Bel 24/7</small>{TEL}</span></a></div></div>
<div class="f2-g">
<div><h4>Diensten</h4><ul>{d}</ul></div>
<div><h4>Keukens</h4><ul>{k}</ul></div>
<div class="f2-wg"><h4>Werkgebied</h4><ul>{w}</ul></div>
<div><h4>Contact</h4><address>Van Asch Elektrotechniek B.V.<br>Bitterkruid 23<br>3824 ND Amersfoort</address>
<p><a href="tel:{TELH}">{TEL}</a><br><a href="mailto:{MAIL}">{MAIL}</a></p>
<dl class="f2-h"><dt>Ma t/m vr</dt><dd>08:00–17:00</dd><dt>Storing</dt><dd>24/7 bereikbaar</dd></dl>
<p class="f2-b"><span>NEN 1010</span><span>NEN 3140</span><span>VCA</span></p></div>
</div>
<div class="f2-bot"><span>© 2026 Van Asch Elektrotechniek B.V. KvK 78403855. BTW NL003329515B66.</span><span><a href="kennisbank.html">Kennisbank</a>. <a href="projecten.html">Projecten</a>. Laadpalen via <a href="https://laadpuntsnel.nl">Laadpuntsnel</a>. <a href="privacy.html">Privacy</a>. <a href="voorwaarden.html">Voorwaarden</a>.</span></div>
</div></footer>'''
    return header, footer
