"""Offertepagina (4 stappen), Over ons en werkgebied met regiokaart."""
import json
from kaarten import regiokaart, contactkaart

DIENSTEN = [
 ("groepenkast","panel","Groepenkast","Vervangen of uitbreiden"),
 ("keuken","home","Keukeninstallatie","Van sloop tot schilderwerk"),
 ("kookgroep","pot","Kookgroep & perilex","Voor inductie koken"),
 ("verlichting","bulb","Verlichting","Binnen, buiten en tuin"),
 ("klein","plug","Stopcontacten & kleine klussen","Bijplaatsen, verplaatsen, aarden"),
 ("installatie","cable","Complete installatie","Nieuwbouw, renovatie, herbedraden"),
 ("zakelijk","build","Bedrijf of NEN 3140","Aanleg, inspectie, onderhoud"),
 ("duurzaam","battery","Thuisbatterij of zonnepanelen","Inclusief aansluiting"),
 ("storing","alert","Storing melden","Er werkt iets niet"),
]
PLAATSEN_OF = ["Amersfoort","Hoogland","Leusden","Soest","Baarn","Bunschoten-Spakenburg","Woudenberg","Nijkerk","Utrecht","Zeist","De Bilt","Anders"]
OF_FAQ = [
 ("Is een offerte gratis?","Ja. Een offerte aanvragen is gratis en vrijblijvend."),
 ("Hoe snel hoor ik iets?","Binnen 1 werkdag nemen wij contact met u op. Bij een storing bellen wij direct terug."),
 ("Komen jullie eerst kijken?","Bij grotere klussen komen wij eerst kijken en meten. Voor kleinere klussen is een foto vaak genoeg voor een vaste prijs."),
 ("Wat heb ik nodig voor een offerte?","Een korte omschrijving en, als het kan, een foto van uw meterkast. Bij een keuken helpt de tekening van uw keukenleverancier."),
]

def _radio(name, opts, ic=None, cls="of-r"):
    out = ""
    for o in opts:
        v, t = (o, o) if isinstance(o, str) else o
        out += f'<label class="{cls}"><input type="radio" name="{name}" value="{v}" required><span>{t}</span></label>'
    return out

def _check(name, opts):
    return "".join(f'<label class="of-r"><input type="checkbox" name="{name}" value="{o}"><span>{o}</span></label>' for o in opts)

def get(g):
    ic, shell, TEL, TELH, URL = g["ic"], g["shell"], g["TEL"], g["TELH"], g["URL"]

    def offerte():
        cards = "".join(f'<label class="of-c{" of-st" if k=="storing" else ""}"><input type="radio" name="dienst" value="{k}" required><span class="si">{ic(i)}</span><b>{t}</b><small>{s}</small></label>' for k,i,t,s in DIENSTEN)
        faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in OF_FAQ)
        steps = "".join(f'<li data-s="{n}"{" class=on" if n==1 else ""}><span>{n}</span>{t}</li>' for n,t in enumerate(["Dienst","Situatie","Gegevens","Versturen"],1))
        plaatsen = "".join(f'<option>{p}</option>' for p in PLAATSEN_OF)
        main = f'''
<section class="lp-hero of-hero"><div class="c">
<nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Offerte aanvragen</span></nav>
<h1>Offerte aanvragen</h1>
<p class="hero-sub" style="max-width:40em">Vertel ons wat u nodig heeft. Het invullen duurt een paar minuten; wij nemen binnen 1 werkdag contact met u op met een vaste prijs.</p>
<ul class="lp-usp"><li>{ic("check")}Gratis en vrijblijvend</li><li>{ic("clock")}Reactie binnen 1 werkdag</li><li>{ic("euro")}Vaste prijs vooraf</li><li>{ic("alert")}24/7 storingsdienst</li></ul>
</div></section>

<section class="sec" style="padding-top:0"><div class="c of-g">
<form class="of-f" id="offerteform" action="offerte-verzonden.html" method="post" enctype="multipart/form-data" novalidate>
<input type="hidden" name="bron" id="ofbron"><input type="hidden" name="uitslag" id="ofuitslag">
<div class="of-top"><p class="of-stl" id="ofstl">Stap 1 van 4: dienst</p><ol class="of-pr">{steps}</ol><div class="of-bar"><i id="ofbar"></i></div></div>

<fieldset class="of-s" data-s="1"><legend>Waarvoor wilt u een offerte?</legend>
<p class="of-sub">Kies wat het beste past. Twijfelt u? Kies de optie die er het dichtst bij komt.</p>
<div class="of-cs">{cards}</div>
<div class="of-alert" id="ofspoed" hidden>{ic("alert")}<div><b>Spoed? Bel direct: <a href="tel:{TELH}">{TEL}</a></b><span>Wij zijn 24/7 bereikbaar. Geen haast? Vul het formulier in, dan bellen wij u zo snel mogelijk terug.</span></div></div>
<p class="of-note">{ic("car")} Een laadpaal nodig? Die regelt ons zusterbedrijf <a href="https://laadpuntsnel.nl/offerte/">Laadpuntsnel</a>.</p>
</fieldset>

<fieldset class="of-s" data-s="2" hidden><legend>Uw situatie</legend>
<p class="of-sub">Een paar vragen, zodat wij u meteen goed kunnen helpen.</p>
<div class="of-q"><p>Om wat voor pand gaat het?</p><div class="of-rs">{_radio("pand",["Woning","Appartement","Bedrijfspand","Nieuwbouw"])}</div></div>
<div class="of-q"><p>Bouwjaar, ongeveer</p><div class="of-rs">{_radio("bouwjaar",["Vóór 1970","1970 – 2000","Na 2000","Weet ik niet"])}</div></div>
<div class="of-q" data-for="groepenkast kookgroep installatie"><p>Wat zit er nu in de meterkast?</p><div class="of-rs">{_radio("meterkast",["Witte automaten","Draaistoppen","Een mix","Weet ik niet"])}</div></div>
<div class="of-q" data-for="groepenkast kookgroep installatie duurzaam"><p>Komt er binnenkort iets bij?</p><div class="of-rs">{_check("erbij",["Inductie koken","Warmtepomp","Laadpaal","Thuisbatterij"])}</div></div>
<div class="of-q" data-for="keuken"><p>Wat mogen wij doen?</p><div class="of-rs">{_check("keukenwerk",["Slopen","Elektra","Waterleiding","Stucwerk","Schilderwerk","Verlichting"])}</div></div>
<div class="of-q" data-for="keuken"><label class="of-in">Wanneer wordt de keuken geleverd?<input name="leverdatum" placeholder="Bijv. maart 2027"></label>
<label class="kp-up of-up">{ic("panel")}<span><b>Keukentekening uploaden</b><small>Pdf, jpg of png (optioneel)</small></span><input name="tekening" type="file" accept=".pdf,image/*"></label></div>
<div class="of-q" data-for="storing"><p>Wat gebeurt er?</p><div class="of-rs">{_radio("storing",["Aardlek slaat steeds af","Een groep valt uit","Stopcontact of lamp werkt niet","Iets anders"])}</div></div>
<div class="of-q" data-for="zakelijk"><p>Waar gaat het om?</p><div class="of-rs">{_radio("zakelijk",["Aanleg of uitbreiding","NEN 3140-inspectie","Storing of onderhoud","Iets anders"])}</div></div>
<div class="of-q" data-for="duurzaam"><p>Wat wilt u?</p><div class="of-rs">{_radio("duurzaam",["Thuisbatterij","Zonnepanelen","Beide"])}</div></div>
<div class="of-q"><p>Wanneer wilt u het laten doen?</p><div class="of-rs">{_radio("wanneer",["Zo snel mogelijk","Binnen 1 maand","Over 1 tot 3 maanden","Ik oriënteer me nog"])}</div></div>
<label class="of-in">Omschrijf kort de klus (optioneel)<textarea name="omschrijving" rows="3" placeholder="Bijvoorbeeld: groepenkast van 1985, wil koken op inductie."></textarea></label>
</fieldset>

<fieldset class="of-s" data-s="3" hidden><legend>Uw gegevens</legend>
<p class="of-sub">Zo kunnen wij contact met u opnemen.</p>
<div class="kh-2"><label class="of-in">Naam<input name="naam" autocomplete="name" required></label><label class="of-in">Telefoon<input name="telefoon" type="tel" autocomplete="tel" required></label></div>
<label class="of-in">E-mail<input name="email" type="email" autocomplete="email" required></label>
<div class="of-adr" id="ofadr"><div class="of-3"><label class="of-in">Postcode<input name="postcode" id="ofpc" autocomplete="postal-code" inputmode="text" maxlength="7" placeholder="3824 ND" required></label><label class="of-in">Huisnr.<input name="huisnummer" id="ofhn" inputmode="numeric" placeholder="23" required></label><label class="of-in">Toev.<input name="toevoeging" id="oftv" maxlength="6" placeholder="A"></label></div>
<div class="of-2a"><label class="of-in">Straat<input name="straat" id="ofstr" autocomplete="address-line1" required></label><label class="of-in">Plaats<input name="plaats" id="ofpl" autocomplete="address-level2" required></label></div>
<p class="of-adr-st" id="ofadrst" aria-live="polite">Vul postcode en huisnummer in, dan vullen wij straat en plaats automatisch aan.</p></div>
<label class="kp-up of-up">{ic("panel")}<span><b>Foto van de meterkast of situatie</b><small>Optioneel, maar helpt voor een snelle prijs</small></span><input name="foto" type="file" accept="image/*" multiple></label>
<div class="of-q"><p>Hoe wilt u benaderd worden?</p><div class="of-rs"><label class="of-r"><input type="radio" name="contact" value="Bellen" checked><span>Bellen</span></label><label class="of-r"><input type="radio" name="contact" value="Mailen"><span>Mailen</span></label></div></div>
</fieldset>

<fieldset class="of-s" data-s="4" hidden><legend>Controleren en versturen</legend>
<p class="of-sub">Klopt alles? Dan kunt u uw aanvraag versturen.</p>
<dl class="of-sum" id="ofsum"></dl>
<label class="of-ok"><input type="checkbox" name="akkoord" required><span>Ik ga akkoord dat Van Asch Elektrotechniek mijn gegevens gebruikt om deze aanvraag te behandelen (zie <a href="privacyverklaring.html">privacyverklaring</a>).</span></label>
</fieldset>

<div class="of-nav"><button type="button" class="btn btn-line" id="ofprev" hidden>Vorige</button><span class="of-err" id="oferr" role="alert"></span><button type="button" class="btn btn-dark" id="ofnext">Volgende stap {ic("arrow")}</button><button type="submit" class="btn btn-cta" id="ofsend" hidden>Verstuur aanvraag</button></div>
</form>

<aside class="of-side">
<div class="of-box of-sp"><span class="si">{ic("alert")}</span><h3>Storing of spoed?</h3><p>Bel direct bij een groep die steeds uitspringt, stroomuitval of een brandlucht. Wij zijn 24/7 bereikbaar.</p><a class="btn btn-cta" href="tel:{TELH}">{ic("phone")} Bel {TEL}</a></div>
<div class="of-box"><span class="si">{ic("phone")}</span><h3>Liever persoonlijk contact?</h3><p>Bel ons of stuur een mail naar <a href="mailto:info@vasch.nl">info@vasch.nl</a>.</p><a class="btn btn-line" href="tel:{TELH}">{ic("phone")} {TEL}</a></div>
<div class="of-box"><h3>Wat gebeurt er na uw aanvraag?</h3><ol class="of-na"><li>Wij bekijken uw aanvraag.</li><li>Binnen 1 werkdag nemen wij contact op.</li><li>Bij grotere klussen komen wij eerst kijken.</li><li>U ontvangt een vaste prijs.</li></ol></div>
<a class="of-box of-kh" href="meterkast-check.html"><span class="eyebrow">Gratis meterkast-check</span><h3>Twijfelt u over uw meterkast?</h3><p>Doe de check in 1 minuut en zie direct of uw groepenkast nog in orde is.</p><span class="of-lnk">Start de meterkast-check {ic("arrow")}</span></a>
</aside>
</div></section>

<section class="sec sec--stone"><div class="c faq">
<div><span class="eyebrow">Veelgestelde vragen</span><h2>Over uw offerte</h2></div>
<div>{faq}</div>
</div></section>
'''
        ld = json.dumps({"@context":"https://schema.org","@graph":[
            {"@type":"WebPage","name":"Offerte aanvragen","url":URL+"/offerte.html"},
            {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in OF_FAQ]}]},ensure_ascii=False)
        return shell("Offerte aanvragen | Van Asch Elektrotechniek Amersfoort",
                     "Vraag gratis een offerte aan voor een groepenkast, keukeninstallatie, kookgroep, verlichting of storing. Reactie binnen 1 werkdag, vaste prijs vooraf.",
                     "offerte.html", main, ld, '<script src="offerte.js" defer></script>', "page-of")

    def over():
        waarden = [("euro","Vaste prijs vooraf","U weet wat het kost voordat wij beginnen. Meerwerk alleen na overleg."),
                   ("user","Eén aanspreekpunt","Van het eerste telefoontje tot de oplevering spreekt u met dezelfde mensen."),
                   ("check","Eerst meten, dan opleveren","Elke groep wordt doorgemeten en wij leggen uit wat er is gedaan."),
                   ("spark","Netjes werken","Wij werken schoon en nemen verpakking, stof en kabelresten mee.")]
        wv = "".join(f'<div class="ov-w"><span class="si">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i,t,d in waarden)
        main = f'''
<section class="ov-hero"><div class="c ov-hg">
<div><nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Over ons</span></nav>
<span class="eyebrow">Over Van Asch</span>
<h1>Elektrotechniek uit Amersfoort, voor heel Midden-Nederland.</h1>
<p class="hero-sub">Van Asch Elektrotechniek B.V. is een elektrotechnisch installatiebedrijf aan het Bitterkruid in Amersfoort. Wij werken voor particulieren, bedrijven, VvE's en aannemers: van een storing in de nacht tot de complete installatie van een nieuwe keuken.</p>
<div class="st-b"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="btn btn-line" href="tel:{TELH}">{ic("phone")} {TEL}</a></div></div>
<div class="ov-map">{regiokaart(ic,"full")}<p class="ov-cap">{ic("pin")} Klik op een plaats voor meer informatie</p></div>
</div></section>

<section class="ov-nums"><div class="c">
<div><b>24/7</b><span>storingsdienst, ook in het weekend</span></div>
<div><b>1 werkdag</b><span>en u hoort van ons</span></div>
<div><b>NEN 1010</b><span>installaties en oplevering</span></div>
<div><b>NEN 3140</b><span>inspecties voor bedrijven</span></div>
</div></section>

<section class="sec"><div class="c about">
<img src="img/team-bus.jpg" alt="Monteurs van Van Asch Elektrotechniek" loading="lazy">
<div><span class="eyebrow">Wie wij zijn</span>
<h2>Vakmensen die hun installatie kennen</h2>
<p>Bij Van Asch werken monteurs die hun vak verstaan. Wij leggen installaties aan volgens NEN 1010, voeren inspecties uit volgens NEN 3140 en zijn VCA-gecertificeerd.</p>
<p>Wij houden van duidelijkheid: een eerlijk advies, een vaste prijs vooraf en een installatie die bij oplevering is doorgemeten.</p>
<div class="badges" style="margin:18px 0 0"><span>NEN 1010</span><span>NEN 3140</span><span>VCA</span></div></div>
</div></section>

<section class="sec sec--stone"><div class="c">
<span class="eyebrow">Waar wij voor staan</span><h2>Vier vaste afspraken, bij elke klus</h2>
<div class="ov-ws">{wv}</div>
</div></section>

<section class="sec"><div class="c">
<span class="eyebrow">Onze bedrijven</span><h2>Eén familie van vakmensen</h2>
<div class="ov-bs">
<div class="ov-b ov-b1"><img src="img/logo-wit.png" alt="Van Asch Elektrotechniek" loading="lazy"><p>Elektrotechnische installaties, groepenkasten, storingen, keukeninstallaties, verlichting, beveiliging, thuisbatterijen en NEN 3140-inspecties.</p><a class="btn btn-cta" href="index.html">Naar Van Asch</a></div>
<div class="ov-b ov-b2"><b class="ov-lp">Laadpuntsnel.nl</b><p>Ons zusterbedrijf voor laadpalen: thuis, bij uw bedrijf en in de parkeergarage van uw VvE. Van advies tot installatie en onderhoud.</p><a class="btn btn-line" href="https://laadpuntsnel.nl">Naar Laadpuntsnel</a></div>
</div></div></section>

<section class="sec sec--stone"><div class="c ov-gg">
<div><span class="eyebrow">Bedrijfsgegevens</span><h2>Zo vindt u ons</h2>
<dl class="ov-dl"><dt>Bedrijf</dt><dd>Van Asch Elektrotechniek B.V.</dd><dt>Adres</dt><dd>Bitterkruid 23, 3824 ND Amersfoort</dd><dt>Telefoon</dt><dd><a href="tel:{TELH}">{TEL}</a></dd><dt>E-mail</dt><dd><a href="mailto:info@vasch.nl">info@vasch.nl</a></dd><dt>KvK</dt><dd>78403855</dd><dt>BTW</dt><dd>NL003329515B66</dd></dl></div>
<div class="ov-tm"><h3>Openingstijden</h3><div class="hours"><b>Maandag – vrijdag</b><span>08:00 – 17:00</span><b>Storingsdienst</b><span>24/7 bereikbaar</span></div>
<a class="btn btn-dark" href="contact.html" style="margin-top:20px">Contact opnemen</a></div>
</div></section>

<section class="sec"><div class="c">
<div class="cta"><div><h2>Kennismaken?</h2><p style="margin:0">Bel ons of vraag een offerte aan. Wij reageren binnen 1 werkdag.</p></div>
<div class="b"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="btn btn-ghost" href="tel:{TELH}">{ic("phone")} Bel {TEL}</a></div></div>
</div></section>
'''
        ld = json.dumps({"@context":"https://schema.org","@type":"AboutPage","name":"Over Van Asch Elektrotechniek","url":URL+"/over-ons.html","about":{"@id":URL+"/#org"}},ensure_ascii=False)
        return shell("Over Van Asch Elektrotechniek | Elektricien uit Amersfoort",
                     "Van Asch Elektrotechniek B.V. uit Amersfoort: elektrotechnische installaties, storingen 24/7, groepenkasten en keukeninstallaties in heel Midden-Nederland. NEN 1010, NEN 3140, VCA.",
                     "over-ons.html", main, ld, "", "page-ov")

    def contact():
        route = "https://www.google.com/maps/dir/?api=1&destination=Bitterkruid+23,+3824+ND+Amersfoort"
        main = f'''
<section class="lp-hero ct-hero"><div class="c">
<nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Contact</span></nav>
<h1>Contact</h1>
<p class="hero-sub" style="max-width:40em">Van Asch Elektrotechniek zit aan het Bitterkruid in Amersfoort. Van hieruit rijden onze monteurs door heel Midden-Nederland. Bel, mail of stuur een bericht; wij reageren binnen 1 werkdag.</p>
</div></section>

<section class="sec" style="padding-top:0"><div class="c ct-g">
<div class="ct-info">
<a class="ct-row ct-st" href="tel:{TELH}"><span><small>Storing? 24/7 bereikbaar</small><b>{TEL}</b></span>{ic("phone")}</a>
<a class="ct-row" href="tel:{TELH}"><span><small>Bellen, op werkdagen 08:00 tot 17:00</small><b>{TEL}</b></span>{ic("phone")}</a>
<a class="ct-row" href="mailto:info@vasch.nl"><span><small>E-mail</small><b>info@vasch.nl</b></span>{ic("arrow")}</a>
<a class="ct-row" href="{route}" rel="noopener" target="_blank"><span><small>Adres</small><b>Bitterkruid 23, 3824 ND Amersfoort</b></span><em>Route plannen</em></a>
<dl class="ct-dl"><dt>KvK</dt><dd>78403855</dd><dt>BTW</dt><dd>NL003329515B66</dd></dl>
</div>
<div class="ct-map">{contactkaart(ic)}<p class="ct-cap">Ringen op 5, 10 en 15 km van ons bedrijf. Klik op een plaats voor meer informatie.</p></div>
</div></section>

<section class="sec sec--stone"><div class="c ct-fg">
<div><p class="eyebrow">Bericht sturen</p><h2>Stel uw vraag</h2>
<p>Een vraag over uw installatie, een afspraak of een lopende klus? Laat een bericht achter, dan nemen wij contact met u op.</p>
<div class="ct-alt"><b>Liever meteen een prijs?</b><p>Vraag een offerte aan in vier korte stappen.</p><a class="btn btn-dark" href="offerte.html">Offerte aanvragen</a></div></div>
<form class="of-f ct-f" action="bericht-verzonden.html" method="post">
<div class="kh-2"><label class="of-in">Naam<input name="naam" autocomplete="name" required></label><label class="of-in">Telefoon<input name="telefoon" type="tel" autocomplete="tel"></label></div>
<label class="of-in">E-mail<input name="email" type="email" autocomplete="email" required></label>
<label class="of-in">Onderwerp<select name="onderwerp"><option>Vraag over mijn installatie</option><option>Afspraak maken of verzetten</option><option>Lopende klus</option><option>Zakelijke samenwerking</option><option>Iets anders</option></select></label>
<label class="of-in">Bericht<textarea name="bericht" rows="5" required></textarea></label>
<button class="btn btn-cta" type="submit">Verstuur bericht</button>
<small class="ct-small">Storing? Bel direct <a href="tel:{TELH}">{TEL}</a>, dan helpen wij u sneller.</small>
</form>
</div></section>
'''
        ld = json.dumps({"@context":"https://schema.org","@type":"ContactPage","name":"Contact Van Asch Elektrotechniek","url":URL+"/contact.html",
            "mainEntity":{"@type":"Electrician","@id":URL+"/#org","name":"Van Asch Elektrotechniek","telephone":"+31 85 303 92 93","email":"info@vasch.nl",
            "address":{"@type":"PostalAddress","streetAddress":"Bitterkruid 23","postalCode":"3824 ND","addressLocality":"Amersfoort","addressCountry":"NL"}}},ensure_ascii=False)
        return shell("Contact | Van Asch Elektrotechniek, Bitterkruid 23 Amersfoort",
                     "Neem contact op met Van Asch Elektrotechniek in Amersfoort: bel 085 303 92 93 (storing 24/7), mail info@vasch.nl of kom langs aan het Bitterkruid 23.",
                     "contact.html", main, ld, "", "page-ct")

    return {"offerte.html": offerte, "over-ons.html": over, "contact.html": contact}
