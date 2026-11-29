"""Contactpagina, strak en kort."""
import json
from kaarten import contactkaart

MAIL = "info@vasch.nl"
AANVRAAG = "aanvraag@vasch.nl"
ROUTE = "https://www.google.com/maps/dir/?api=1&destination=Bitterkruid+23,+3824+ND+Amersfoort"

def get(g):
    ic, shell, TEL, TELH, URL = g["ic"], g["shell"], g["TEL"], g["TELH"], g["URL"]
    def page():
        main = f'''
<section class="x-top"><div class="c">
<nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Contact</span></nav>
<h1>Contact</h1>
<p class="x-lead">Bel, mail of stuur een bericht. Bij een storing zijn wij dag en nacht bereikbaar.</p>
</div></section>

<section class="x-sec x-sec--tight"><div class="c">
<div class="ct2-cols">
<div class="ct2-col ct2-col--st"><p class="ct2-k"><span class="ct2-dot"></span>Storing, 24/7</p><a class="ct2-big" href="tel:{TELH}">{TEL}</a><p>Stroom uitgevallen, brandlucht of een groep die steeds uitspringt? Bel direct.</p></div>
<div class="ct2-col"><p class="ct2-k">Kantoor, ma t/m vr 08:00–17:00</p><a class="ct2-big" href="tel:{TELH}">{TEL}</a><p><a href="mailto:{MAIL}">{MAIL}</a></p></div>
<div class="ct2-col"><p class="ct2-k">Bezoekadres</p><p class="ct2-big ct2-adr">Bitterkruid 23<br>3824 ND Amersfoort</p><p><a href="{ROUTE}" target="_blank" rel="noopener">Route plannen ↗</a></p></div>
</div>
<div class="ct2-map">{contactkaart(ic)}<p class="ct2-cap">Vanuit Amersfoort rijden onze monteurs door heel Midden-Nederland. Klik op een plaats voor meer informatie.</p></div>
</div></section>

<section class="x-sec x-sec--stone"><div class="c x-split">
<div><h2>Stuur een bericht</h2><p class="x-lead">Een vraag over uw installatie of een lopende klus? Wij reageren binnen 1 werkdag.</p>
<p class="ct2-of">Wilt u een prijs? <a href="offerte.html">Vraag een offerte aan</a>, dan stellen wij meteen de juiste vragen.</p>
<dl class="ct2-dl"><dt>KvK</dt><dd>78403855</dd><dt>BTW</dt><dd>NL003329515B66</dd><dt>Aanvragen</dt><dd><a href="mailto:{AANVRAAG}">{AANVRAAG}</a></dd></dl></div>
<form class="ct2-f js-form" method="post" data-endpoint="" novalidate><input type="hidden" name="formulier" value="Contact">
<div class="hp" aria-hidden="true"><label>Laat dit veld leeg<input name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="of-2a"><label class="of-in">Naam<input name="naam" autocomplete="name" required></label><label class="of-in">Telefoon<input name="telefoon" type="tel" autocomplete="tel"></label></div>
<label class="of-in">E-mailadres<input name="email" type="email" autocomplete="email" required></label>
<fieldset class="oq"><legend>Waar gaat het over?</legend><div class="oq-os">
<label class="oq-o"><input type="radio" name="onderwerp" value="vraag" checked><span>Vraag over mijn installatie</span></label>
<label class="oq-o"><input type="radio" name="onderwerp" value="lopend"><span>Lopende klus of afspraak</span></label>
<label class="oq-o"><input type="radio" name="onderwerp" value="samenwerken"><span>Samenwerken</span></label>
<label class="oq-o"><input type="radio" name="onderwerp" value="anders"><span>Iets anders</span></label></div></fieldset>
<label class="of-in">Bericht<textarea name="bericht" rows="5" required></textarea></label>
<div class="ct2-send"><button class="btn btn-cta" type="submit">Verstuur bericht</button><p class="of-err" role="alert"></p></div>
</form>
</div></section>
'''
        ld = json.dumps({"@context":"https://schema.org","@type":"ContactPage","name":"Contact Van Asch Elektrotechniek","url":URL+"/contact.html",
            "mainEntity":{"@id":URL+"/#org"}},ensure_ascii=False)
        return shell("Contact | Van Asch Elektrotechniek Amersfoort | 24/7 storingsdienst",
                     "Neem contact op met Van Asch Elektrotechniek, Bitterkruid 23 in Amersfoort. Bel 085 303 92 93 (storing 24/7), mail info@vasch.nl of stuur een bericht.",
                     "contact.html", main, ld, "", "page-ct2")
    return {"contact.html": page}
