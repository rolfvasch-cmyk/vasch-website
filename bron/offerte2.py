"""Offertepagina: 4 stappen zoals Laadpuntsnel, met eigen vragen per dienst."""
import json
from blocks import rating_inline

MAIL_TO = "rolf@vasch.nl"

# key, icoon, titel, sub
DIENSTEN = [
 ("groepenkast","panel","Groepenkast","Vervangen of uitbreiden"),
 ("keuken","home","Keuken voorbereiden","Sloop tot schilderwerk"),
 ("kookgroep","pot","Kookgroep of inductie","Perilex, 2 of 3 fasen"),
 ("elektra","plug","Elektra in huis","Stopcontacten, verlichting"),
 ("renovatie","helmet","Nieuwbouw of renovatie","Voor particulier en aannemer"),
 ("zakelijk","build","Bedrijfspand","Aanleg, NEN 3140, onderhoud"),
 ("beveiliging","shield","Beveiliging","Camera, alarm, intercom"),
 ("duurzaam","battery","Thuisbatterij","Of zonnepanelen"),
 ("laadpaal","car","Laadpaal","Via Laadpuntsnel"),
 ("storing","alert","Storing melden","Er werkt iets niet"),
]

WK = ("?","Weet ik niet")
# per dienst: lijst vragen (naam, label, type radio|check|text, opties)
VRAGEN = {
 "groepenkast": [("gk_wat","Wat wilt u?","radio",[("vervangen","Vervangen"),("uitbreiden","Uitbreiden met groepen"),("advies","Eerst advies")]),
                 ("gk_nu","Wat zit er nu in de groepenkast?","radio",[("automaten","Automaten"),("stoppen","Draaistoppen"),WK]),
                 ("fase","Welke aansluiting heeft u?","radio",[("1","1-fase"),("3","3-fase"),WK]),
                 ("bouwjaar","Bouwjaar van de woning","radio",[("<1970","Vóór 1970"),("1970-1990","1970 tot 1990"),("1990-2010","1990 tot 2010"),(">2010","Na 2010"),WK])],
 "keuken": [("kk_werk","Wat moet er gebeuren?","check",[("slopen","Oude keuken slopen"),("elektra","Elektra"),("water","Water en afvoer"),("stucwerk","Stucwerk"),("schilderwerk","Schilderwerk")]),
            ("kk_schema","Heeft u een leidingschema van de keukenzaak?","radio",[("ja","Ja"),("nog-niet","Nog niet")]),
            ("kk_kook","Hoe kookt u nu?","radio",[("gas","Op gas"),("elektrisch","Elektrisch of inductie"),("nieuw","Nog geen keuken")]),
            ("leverdatum","Wanneer wordt de keuken geleverd?","text","Bijvoorbeeld: week 12 of maart 2027")],
 "kookgroep": [("kg_nu","Hoe kookt u nu?","radio",[("gas","Op gas"),("elektrisch","Elektrisch"),WK]),
               ("fase","Welke aansluiting heeft u?","radio",[("1","1-fase"),("3","3-fase"),WK]),
               ("kg_ruimte","Is er nog ruimte in de groepenkast?","radio",[("ja","Ja"),("nee","Nee, hij is vol"),WK])],
 "elektra": [("el_wat","Waar gaat het om?","check",[("stopcontacten","Stopcontacten"),("verlichting","Verlichting binnen"),("buiten","Tuin- of buitenverlichting"),("herbedraden","Herbedraden"),("netwerk","Data en netwerk"),("anders","Iets anders")]),
             ("bouwjaar","Bouwjaar van de woning","radio",[("<1970","Vóór 1970"),("1970-1990","1970 tot 1990"),("1990-2010","1990 tot 2010"),(">2010","Na 2010"),WK])],
 "renovatie": [("rn_type","Wat voor project is het?","radio",[("nieuwbouw","Nieuwbouw"),("renovatie","Renovatie"),("uitbouw","Aanbouw of uitbouw")]),
               ("rn_rol","U bent","radio",[("particulier","Particulier"),("aannemer","Aannemer of bouwbedrijf")]),
               ("rn_tek","Is er een tekening?","radio",[("ja","Ja"),("nee","Nee"),WK])],
 "zakelijk": [("zk_wat","Waar gaat het om?","radio",[("nen3140","NEN 3140-inspectie"),("aanleg","Aanleg of uitbreiding"),("onderhoud","Onderhoud en storingen"),("anders","Iets anders")]),
              ("zk_pand","Wat voor pand?","radio",[("kantoor","Kantoor"),("unit","Bedrijfsunit of werkplaats"),("winkel","Winkel of horeca"),("anders","Anders")])],
 "beveiliging": [("bv_wat","Wat zoekt u?","check",[("camera","Camera's"),("alarm","Alarmsysteem"),("intercom","Intercom"),("toegang","Toegangscontrole")]),
                 ("bv_pand","Voor welk pand?","radio",[("woning","Woning"),("bedrijf","Bedrijf")])],
 "duurzaam": [("dz_wat","Waar heeft u interesse in?","radio",[("batterij","Thuisbatterij"),("zon","Zonnepanelen"),("beide","Allebei")]),
              ("dz_pv","Heeft u al zonnepanelen?","radio",[("ja","Ja"),("nee","Nee")]),
              ("fase","Welke aansluiting heeft u?","radio",[("1","1-fase"),("3","3-fase"),WK])],
 "storing": [("st_wat","Wat is er aan de hand?","radio",[("springt","Groep of aardlek springt eruit"),("geen-stroom","Geen stroom in een deel van het huis"),("schade","Brandlucht of zichtbare schade"),("anders","Iets anders")]),
             ("st_spoed","Hoe snel moet het?","radio",[("vandaag","Vandaag nog"),("werkdag","Op een werkdag is goed")])],
}
FOTO = {
 "groepenkast":[("meterkast","Meterkast open"),("overig","Overige foto's")],
 "keuken":[("schema","Leidingschema"),("ruimte","De ruimte nu")],
 "kookgroep":[("meterkast","Meterkast open"),("kookplaat","Plek kookplaat")],
 "elektra":[("situatie","De situatie"),("meterkast","Meterkast open")],
 "renovatie":[("tekening","Tekening"),("situatie","De situatie")],
 "zakelijk":[("installatie","Installatie of verdeler"),("overig","Overige foto's")],
 "beveiliging":[("situatie","Gevel of ruimte"),("overig","Overige foto's")],
 "duurzaam":[("meterkast","Meterkast open"),("plek","Plek batterij")],
 "storing":[("meterkast","Meterkast open"),("situatie","Foutmelding of schade")],
}
WANNEER = [("snel","Zo snel mogelijk"),("maand","Binnen een maand"),("1-3","Over 1 tot 3 maanden"),("orienteren","Ik oriënteer me nog")]
GEVONDEN = ["Google of andere zoekmachine","AI-assistent (bijv. ChatGPT)","Social media","Aanbeveling van iemand","Via keukenzaak of aannemer","Bus of reclame","Anders"]
FAQ = [("Is een offerte gratis?","Ja. Een offerte aanvragen is gratis en vrijblijvend."),
       ("Hoe snel hoor ik iets?","Binnen 1 werkdag nemen wij contact met u op. Bij een storing met spoed belt u ons direct."),
       ("Wat heb ik nodig voor een offerte?","Uw adres en een korte omschrijving. Met een foto van de meterkast of de situatie kunnen wij vaak al een vaste prijs maken."),
       ("Komen jullie eerst kijken?","Bij grotere klussen, zoals een keuken of renovatie, komen wij eerst langs om op te meten.")]


def get(g):
    ic, shell, TEL, TELH, URL = g["ic"], g["shell"], g["TEL"], g["TELH"], g["URL"]

    def opt(name, typ, v, t):
        return f'<label class="oq-o"><input type="{typ}" name="{name}" value="{v}"><span>{t}</span></label>'

    def vraag(d, q):
        name, label, typ, opts = q
        if typ == "text":
            return f'<label class="of-in oq-t" data-for="{d}">{label}<input name="{name}" placeholder="{opts}"></label>'
        tt = "radio" if typ == "radio" else "checkbox"
        req = ' data-req="1"' if typ == "radio" else ""
        return f'<fieldset class="oq" data-for="{d}"{req}><legend>{label}</legend><div class="oq-os">{"".join(opt(name, tt, v, t) for v,t in opts)}</div></fieldset>'

    def page():
        tiles = ""
        for k, i, t, s in DIENSTEN:
            if k == "laadpaal":
                tiles += f'<a class="of-tile of-tile--ext" href="https://laadpuntsnel.nl/offerte/" target="_blank" rel="noopener"><span class="of-ti">{ic(i)}</span><span class="of-tt"><b>{t}</b><small>{s} ↗</small></span></a>'
            else:
                tiles += f'<label class="of-tile"><input type="radio" name="dienst" value="{k}" required><span class="of-ti">{ic(i)}</span><span class="of-tt"><b>{t}</b><small>{s}</small></span></label>'
        vragen = "".join(vraag(d, q) for d, qs in VRAGEN.items() for q in qs)
        fotos = "".join(f'<label class="of-ph" data-for="{d}"><input type="file" name="foto_{k}" accept="image/*,.pdf" multiple><span class="of-ph-i">+</span><b>{t}</b><small>+ toevoegen</small><em></em></label>' for d, fs in FOTO.items() for k, t in fs)
        wanneer = "".join(opt("wanneer", "radio", v, t) for v, t in WANNEER)
        gevonden = "".join(f"<option>{x}</option>" for x in GEVONDEN)
        dnames = {k: t for k, _, t, _ in DIENSTEN}
        faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
        steps = ["Uw aanvraag","Situatie","Gegevens","Versturen"]
        prog = "".join(f'<li data-s="{n}"></li>' for n, t in enumerate(steps, 1))
        main = f'''
<section class="lo-hero"><div class="c">
<nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Offerte aanvragen</span></nav>
<h1>Offerte aanvragen</h1>
<p class="lo-lead">Vraag hier vrijblijvend een offerte aan. Het invullen duurt een paar minuten. Wij nemen binnen 1 werkdag contact met u op.</p>
<ul class="lo-ticks"><li>{ic("check")}Vrijblijvend</li><li>{ic("clock")}Reactie binnen 1 werkdag</li><li>{ic("euro")}Vaste prijs vooraf</li><li>{ic("shield")}NEN 1010 en VCA</li></ul>
</div></section>

<section class="lo-main"><div class="c of2 lo">
<form class="of2-f lo-card" id="offerteform" method="post" enctype="multipart/form-data" data-endpoint="" data-mailto="{MAIL_TO}" novalidate>
<input type="hidden" name="formulier" value="Offerte"><input type="hidden" name="bron" id="ofbron"><input type="hidden" name="uitslag" id="ofuitslag">
<div class="hp" aria-hidden="true"><label>Laat dit veld leeg<input name="website" tabindex="-1" autocomplete="off"></label></div>
<p class="lo-stl" id="ofstl" aria-live="polite">Stap 1 van 4: uw aanvraag</p>
<ol class="of2-pr lo-meter" aria-hidden="true">{prog}</ol><i id="ofbar" hidden></i>

<fieldset class="of-s" data-s="1"><legend>Waarvoor wilt u een offerte?</legend>
<p class="of-sub">Kies wat het beste past. Twijfelt u? Kies de optie die er het dichtst bij komt.</p>
<div class="of-tiles">{tiles}</div>
</fieldset>

<fieldset class="of-s" data-s="2" hidden><legend>Wat is uw situatie?</legend>
<p class="of2-chip"><span>Uw aanvraag: <b id="ofdn"></b></span> <button type="button" class="of2-edit" data-go="1">Wijzigen</button></p>
<div class="of-spoed" id="ofspoed" hidden>{ic("alert")}<div><b>Spoed of gevaarlijke situatie?</b><span>Bel direct, ook 's nachts en in het weekend: <a href="tel:{TELH}">{TEL}</a></span></div></div>
<p class="of-sub">Weet u iets niet? Kies dan "Weet ik niet".</p>
{vragen}
<fieldset class="oq" data-for="groepenkast keuken kookgroep elektra renovatie zakelijk beveiliging duurzaam" data-req="1"><legend>Wanneer wilt u het laten doen?</legend><div class="oq-os">{wanneer}</div></fieldset>
<div class="of-adr" id="ofadr">
<div class="of-3"><label class="of-in">Postcode<input name="postcode" id="ofpc" autocomplete="postal-code" maxlength="7" placeholder="3824 ND" required></label><label class="of-in">Huisnummer<input name="huisnummer" id="ofhn" inputmode="numeric" placeholder="23" required></label><label class="of-in">Toevoeging<input name="toevoeging" id="oftv" maxlength="6"></label></div>
<div class="of-2a"><label class="of-in">Straatnaam <small>(vullen wij automatisch in)</small><input name="straat" id="ofstr" placeholder="Vul eerst postcode en huisnummer in" autocomplete="address-line1" required></label><label class="of-in">Plaats<input name="plaats" id="ofpl" autocomplete="address-level2" required></label></div>
<p class="of-adr-st" id="ofadrst" aria-live="polite"></p></div>
<div class="oq"><p class="oq-l">Foto's toevoegen <span>(optioneel, maar handig)</span></p><p class="lo-hint">Maak een foto van uw <b>open meterkast</b> (met de groepen zichtbaar) en van de plek van de klus.</p>
<div class="of-phs">{fotos}</div><p class="of-hint">Maximaal 5 foto's, samen maximaal 10 MB.</p></div>
<label class="of-in">Opmerkingen (optioneel)<textarea name="omschrijving" rows="3" placeholder="Bijvoorbeeld: groepenkast uit 1985, wij willen op inductie koken."></textarea></label>
</fieldset>

<fieldset class="of-s" data-s="3" hidden><legend>Uw contactgegevens</legend>
<p class="of2-chip"><span>Uw aanvraag: <b class="ofdn2"></b></span> <button type="button" class="of2-edit" data-go="1">Wijzigen</button></p>
<p class="of-sub">Zodat wij contact met u kunnen opnemen over uw aanvraag.</p>
<label class="of-in">Naam<input name="naam" autocomplete="name" required></label>
<label class="of-in of-bedrijf" hidden>Bedrijfsnaam<input name="bedrijf" autocomplete="organization"></label>
<div class="of-2a"><label class="of-in">E-mailadres<input name="email" type="email" autocomplete="email" required></label><label class="of-in">Telefoonnummer<input name="telefoon" type="tel" autocomplete="tel" required></label></div>
<label class="of-in">Hoe heeft u ons gevonden?<select name="gevonden"><option value="">Maak een keuze</option>{gevonden}</select></label>
</fieldset>

<fieldset class="of-s" data-s="4" hidden><legend>Controleer en verstuur</legend>
<p class="of-sub">Klopt alles? Verstuur dan uw aanvraag.</p>
<div class="of2-sum" id="ofsum"></div>
<label class="of-ok"><input type="checkbox" name="akkoord" required><span>Ik ga akkoord dat Van Asch Elektrotechniek mijn gegevens gebruikt om deze aanvraag te behandelen. Lees meer in de <a href="privacyverklaring.html">privacyverklaring</a>.</span></label>
</fieldset>

<div class="of2-nav"><button type="button" class="lo-btn lo-btn--ghost" id="ofprev" hidden>Vorige stap</button><p class="of-err" id="oferr" role="alert"></p><button type="button" class="lo-btn lo-btn--go" id="ofnext">Volgende stap</button><button type="submit" class="lo-btn lo-btn--send" id="ofsend" hidden>Aanvraag versturen</button></div>
</form>

<aside class="of2-side lo-side">
<div class="lo-tile lo-tile--st"><span class="lo-badge">{ic("alert")}</span><h2>Storing of spoed?</h2><p>Bel direct, 24/7, bij stroomuitval, brandlucht of een groep die steeds uitspringt.</p><a class="lo-btn" href="tel:{TELH}">{ic("phone")} Bel {TEL}</a><p class="lo-small">Geen haast? Kies in het formulier voor <b>Storing melden</b>. Wij nemen op werkdagen zo snel mogelijk contact op.</p></div>
<div class="lo-tile lo-tile--cb"><span class="lo-badge">{ic("headset")}</span><h2>Liever gebeld worden?</h2><p>Laat uw naam en nummer achter. Wij bellen u op werkdagen binnen 1 werkdag terug.</p>
<form class="cb-f js-form" method="post" data-endpoint="" novalidate><input type="hidden" name="formulier" value="Terugbelverzoek"><div class="hp" aria-hidden="true"><label>Laat dit veld leeg<input name="website" tabindex="-1" autocomplete="off"></label></div>
<label class="vh" for="cbn">Naam</label><input id="cbn" name="naam" autocomplete="name" placeholder="Uw naam" required>
<label class="vh" for="cbt">Telefoonnummer</label><input id="cbt" name="telefoon" type="tel" autocomplete="tel" placeholder="Telefoonnummer" required>
<input type="hidden" name="akkoord" value="ja"><button type="submit" class="lo-btn">Bel mij terug</button><p class="of-err" role="alert"></p>
<p class="lo-small">Wij gebruiken uw nummer alleen om u terug te bellen. <a href="privacyverklaring.html">Privacyverklaring</a></p></form>
<p class="lo-small">Of bel zelf: <a href="tel:{TELH}">{TEL}</a>, of mail naar <a href="mailto:{MAIL_TO}">{MAIL_TO}</a></p></div>
<div class="lo-tile"><h2>Wat gebeurt er na uw aanvraag?</h2><ol class="lo-ol"><li>Wij bekijken uw aanvraag.</li><li>Binnen 1 werkdag nemen wij contact met u op.</li><li>U ontvangt een vaste prijs, of wij komen eerst kijken.</li></ol></div>
<div class="lo-tile"><h2>Wat vinden klanten?</h2><p>Lees de ervaringen van klanten op Google.</p>{rating_inline()}</div>
<div class="lo-note">{ic("shield")}<p>Uw aanvraag is vrijblijvend en wordt veilig verwerkt. Wij gebruiken uw gegevens alleen om uw aanvraag te behandelen en delen ze niet met anderen.</p></div>
</aside>
</div></section>

<section class="lo-khc"><div class="c"><div class="lo-khc-b"><span class="lo-badge lo-badge--lg">{ic("panel")}</span><div><b>Niet zeker wat u nodig heeft?</b><p>Doe de meterkast-check of de keuken-check: in 2 minuten weet u of uw meterkast geschikt is en hoeveel groepen u nodig heeft.</p></div><div class="lo-khc-a"><a class="lo-btn" href="meterkast-check.html">Meterkast-check</a><a class="lo-btn" href="keuken-check.html">Keuken-check</a></div></div></div></section>
<section class="lo-faq"><div class="c"><h2>Vragen over uw offerte</h2><div class="x-faq">{faq}</div></div></section>
<script type="application/json" id="ofnames">{json.dumps(dnames, ensure_ascii=False)}</script>
'''
        ld = json.dumps({"@context":"https://schema.org","@graph":[
            {"@type":"WebPage","name":"Offerte aanvragen","url":URL+"/offerte.html"},
            {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]},ensure_ascii=False)
        return shell("Offerte aanvragen | Van Asch Elektrotechniek Amersfoort",
                     "Vraag vrijblijvend een offerte aan bij Van Asch Elektrotechniek: groepenkast, keuken voorbereiden, kookgroep, elektra, renovatie, bedrijfspand of thuisbatterij. Reactie binnen 1 werkdag.",
                     "offerte.html", main, ld, '<script src="offerte.js" defer></script>', "page-of2")

    return {"offerte.html": page}
