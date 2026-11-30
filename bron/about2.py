"""Over ons en projecten in de nieuwe stijl."""
import json
from blocks import reviews

def get(g):
    ic, shell, TEL, TELH, URL = g["ic"], g["shell"], g["TEL"], g["TELH"], g["URL"]
    from kaarten import contactkaart

    def cta(h):
        return f'<section class="x-cta"><div class="c"><h2>{h}</h2><div class="x-cta-b"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="x-cta-tel" href="tel:{TELH}">{ic("phone")} {TEL}</a></div></div></section>'

    def over():
        waarden = [("euro","Vaste prijs vooraf","U weet wat het kost voordat wij beginnen. Geen verrassingen achteraf."),
                   ("user","Eén aanspreekpunt","Van de eerste vraag tot de oplevering praat u met dezelfde mensen."),
                   ("check","Doorgemeten en opgeleverd","Elke installatie meten wij door volgens NEN 1010, met een actueel groepenschema."),
                   ("home","Netjes werken","Wij beschermen vloeren en ruimen op. U merkt na afloop alleen dat het werkt.")]
        wl = "".join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for i,t,d in waarden)
        main = f'''
<section class="lo-hero"><div class="c ab-hg">
<div><nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Over ons</span></nav>
<h1>Elektrotechniek uit Amersfoort</h1>
<p class="lo-lead">Van Asch Elektrotechniek B.V. is een installatiebedrijf aan het Bitterkruid in Amersfoort. Wij werken voor particulieren, bedrijven, VvE's en aannemers in heel Midden-Nederland.</p>
<ul class="lo-ticks"><li>{ic("check")}NEN 1010 en NEN 3140</li><li>{ic("shield")}VCA-gecertificeerd</li><li>{ic("clock")}Storingsdienst 24/7</li></ul></div>
<img class="ab-img" src="img/team-bus.jpg" alt="Monteurs van Van Asch Elektrotechniek bij de bedrijfsbus" fetchpriority="high">
</div></section>

<section class="x-sec"><div class="c x-split">
<div><h2>Wie wij zijn</h2></div>
<div class="lf-a"><p>Wij zijn vakmensen die hun installatie kennen. Van een nieuwe groepenkast tot de complete elektra van een bedrijfspand, en als specialiteit: keukens klaarmaken voor montage, van sloop tot schilderwerk.</p>
<p>Bij een storing zijn wij dag en nacht bereikbaar. Laadpalen installeren wij via ons zusterbedrijf <a href="https://laadpuntsnel.nl">Laadpuntsnel</a>.</p>
<dl class="ab-w">{wl}</dl></div>
</div></section>

{reviews(ic, "Wat klanten zeggen")}

<section class="x-sec"><div class="c ab-loc">
<div><h2 class="x-h2">Zo vindt u ons</h2>
<dl class="ab-dl"><dt>Bedrijf</dt><dd>Van Asch Elektrotechniek B.V.</dd><dt>Adres</dt><dd>Bitterkruid 23, 3824 ND Amersfoort</dd><dt>Telefoon</dt><dd><a href="tel:{TELH}">{TEL}</a></dd><dt>E-mail</dt><dd><a href="mailto:info@vasch.nl">info@vasch.nl</a></dd><dt>KvK</dt><dd>78403855</dd><dt>BTW</dt><dd>NL003329515B66</dd><dt>Openingstijden</dt><dd>Ma t/m vr 08:00–17:00, storing 24/7</dd></dl>
<a class="btn btn-dark" href="contact.html">Contact opnemen</a></div>
<div class="ct2-map">{contactkaart(ic)}</div>
</div></section>
{cta("Kennismaken?")}
'''
        ld = json.dumps({"@context":"https://schema.org","@type":"AboutPage","name":"Over Van Asch Elektrotechniek","url":URL+"/over-ons.html","mainEntity":{"@id":URL+"/#org"}},ensure_ascii=False)
        return shell("Over ons | Van Asch Elektrotechniek, elektricien in Amersfoort",
                     "Van Asch Elektrotechniek B.V. uit Amersfoort: elektricien voor woning en bedrijf in Midden-Nederland. NEN 1010, NEN 3140 en VCA, vaste prijs vooraf en storingsdienst 24/7.",
                     "over-ons.html", main, ld, "", "page-ab")

    def projecten():
        P = [("Keuken","Keuken met kookeiland en railspots","img/p/keuken-donker.jpg","Kookeiland met inductiekookplaat met afzuiging, twee ingebouwde ovens, railverlichting en zwarte stopcontacten.","50% 60%"),
             ("Verlichting","Ledverlichting in nissen en plafond","img/p/verlichting-nissen.jpg","Indirecte ledverlichting in wandnissen en een lichtlijn langs het plafond van een penthouse in aanbouw.","60% 50%"),
             ("Nieuwbouw","Elektra en water in de vloer","img/p/nieuwbouw-leidingen.jpg","Elektrabuizen, water en afvoer in één ronde aangelegd vóór het storten.","50% 50%"),
             ("Keuken","Afgewerkte keuken met inbouwspots","img/p/keuken-klaar-1.jpg","Keuken in een woning met uitbouw: inbouwspots in het verlaagde plafond, stopcontacten in de achterwand en aansluitingen voor inductie, oven en combimagnetron.","50% 45%"),
             ("Keuken","Keuken met kookplaat met afzuiging","img/p/keuken-nieuw-1.jpg","Strakke hoekkeuken met inbouwspots, zwarte stopcontacten in de achterwand en een inductiekookplaat met geïntegreerde afzuiging.","50% 40%"),
             ("Keuken","Inbouwapparatuur aangesloten","img/p/keuken-nieuw-ovens.jpg","Oven en combimagnetron in een hoge kast, met de aansluitingen precies op de plek uit het leidingschema.","50% 40%"),
             ("Keuken","Na de sloop: nieuwe leidingen","img/p/keuken-ruw-2.jpg","Oude keuken en tegels eruit. Nieuwe water- en afvoerleidingen en elektra aangelegd voordat er gestuct wordt.","50% 55%"),
             ("Keuken","Leidingen weggewerkt in de wand","img/p/keuken-leidingen.jpg","Nieuwe dozen en buizen ingefreesd volgens de maten van het leidingschema, klaar om dicht te stucen.","50% 45%"),
             ("Keuken","Wand klaar voor montage","img/p/keuken-gereed-1.jpg","Gestuct en geschilderd, met stopcontacten, water en afvoer op de juiste hoogte en wandlampen naast het raam. Klaar voor de keukenmonteur.","50% 45%"),
             ("Keuken","Keuken tijdens de voorbereiding","img/p/keuken-tijdens-1.jpg","Kasten geplaatst, de kookplaat gaat er zo in. De achterwand wordt na het aansluiten afgewerkt.","50% 50%"),
             ("Verlichting","Wandlampen en railspots in de hal","img/p/verlichting-hal.jpg","Railsysteem met spots en wandlampen met licht naar boven en beneden, netjes weggewerkt.","50% 15%"),
             ("Verlichting","Trapverlichting in de wand","img/p/verlichting-trap.jpg","Inbouwlampjes in de trapwand voor veilig licht op de treden, zonder verblinding.","50% 50%"),
             ("Groepenkast","Nieuwe 3-fase groepenkast","img/p/groepenkast-nieuw-3fase.jpg","Twee gekoppelde kasten met aardlekschakelaars, hoofdschakelaar en eigen groepen voor koken en airco.","50% 45%"),
             ("Groepenkast","Groepenkast met twee krachtgroepen","img/p/groepenkast-abb-krachtgroep.jpg","Nieuwe groepenkast met twee 3-fase krachtgroepen, aardlekautomaten en een 4-polige hoofdschakelaar. Elke groep genummerd en gemerkt.","50% 35%"),
             ("Groepenkast","Groepenkast met aardlekschakelaars","img/p/groepenkast-schneider.jpg","Groepenkast met twee aardlekschakelaars, acht groepen en een 4-polige hoofdschakelaar, met ruimte voor uitbreiding.","50% 35%"),
             ("Renovatie","Leidingen in de vloer bij een renovatie","img/p/renovatie-vloer-leidingen.jpg","Vloer opengemaakt voor nieuwe elektraleidingen naar de nieuwe punten in de woonkamer, netjes weggewerkt.","50% 50%"),
             ("Renovatie","Aanbouw met nieuwe elektra","img/p/verbouwing-aanbouw-elektra.jpg","In een aanbouw de lichtpunten in het plafond en de stopcontacten in de wanden voorbereid, vóór het afwerken.","50% 55%"),
             ("Keuken","Wandcontactdozen voorbereid","img/p/keuken-wcd-voorbereid.jpg","Stopcontacten voor het aanrecht en de apparatuur op de juiste hoogte, klaar voor de keukenmontage.","50% 30%"),
             ("Groepenkast","Bestaande kast uitgebreid","img/p/groepenkast-uitgebreid.jpg","Extra groepenkast naast de bestaande installatie, zodat er ruimte is voor nieuwe verbruikers.","50% 45%"),
             ("Zakelijk","Verdeelkast bedrijfspand","img/p/verdeelkast-bedrijf.jpg","Verdeelinrichting met krachtgroepen, aardlekautomaten en tijdklok, volledig gemerkt.","50% 40%"),
             ("Zakelijk","Batterijopslag bij een bedrijf","img/p/batterijopslag-bedrijf.jpg","Twee energieopslagsystemen geplaatst en aangesloten op de installatie van het bedrijf.","50% 55%"),
             ("VvE","Meterruimte met tussenmeters","img/p/meterruimte-vve.jpg","Hoofdverdeling en tussenmeters per unit in een appartementengebouw.","40% 45%"),
             ("Nieuwbouw","Leidingen in de vloer","img/p/nieuwbouw-vloer.jpg","Elektra en afvoer aangelegd op de breedplaatvloer, vóór het storten van het beton.","50% 50%"),
             ("Renovatie","Nieuwe leidingen bij een verbouwing","img/p/renovatie-wand.jpg","Bij een complete renovatie elektra, water en afvoer opnieuw aangelegd.","50% 50%"),
             ("Verlichting","Ledverlichting onder de traptreden","img/p/trapverlichting-poster.jpg","Trapverlichting die trede voor trede aangaat, net na het aansluiten.","50% 40%"),
             ("Groepenkast","Oude kast met draaistoppen","img/p/groepenkast-oud-stoppen.jpg","Zo'n kast komen wij nog regelmatig tegen: draaistoppen en geen aardlekbeveiliging per groep. Tijd voor een nieuwe groepenkast.","50% 50%"),
             ("Groepenkast","Groepenkast vervangen, 3-fase","img/groepenkast-abb.jpg","Kast met draaistoppen vervangen door een 3-fase groepenkast met aardlekautomaten, klaar voor inductie en laadpaal.","50% 30%"),
             ("Uitbreiding","Kookgroep en extra groepen","img/meterkast-installatie.jpg","Kast uitgebreid met een kookgroep voor inductie en eigen groepen voor oven en vaatwasser.","50% 40%"),
             ("Grondkabel","Voeding naar tuinhuis","img/graafwerk.jpg","Grondkabel gelegd naar het tuinhuis, met eigen groep en buitenstopcontacten.","50% 50%"),
             ("Thuisbatterij","Thuisbatterij met eigen groep","img/thuisbatterij-installatie.jpg","Thuisbatterij geplaatst en aangesloten op een eigen groep in de meterkast.","50% 50%"),
             ("Meterkast","Nieuwe meterkast na renovatie","img/meterkast-nieuw.jpg","Meterkast vernieuwd tijdens een renovatie, doorgemeten en opgeleverd met groepenschema.","50% 40%")]
        cats = sorted({p[0] for p in P})
        fil = '<button class="pj-f on" data-f="">Alle</button>' + "".join(f'<button class="pj-f" data-f="{c}">{c}</button>' for c in cats)
        cards = "".join(f'<article class="pj pj2" data-c="{c}"><img src="{img}" alt="{t}" loading="lazy" style="object-position:{op}"><div><span class="pj-tag">{c}</span><h2>{t}</h2><p>{d}</p></div></article>' for c,t,img,d,op in P)
        main = f'''
<section class="lo-hero"><div class="c">
<nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Projecten</span></nav>
<h1>Projecten</h1>
<p class="lo-lead">Een greep uit ons werk in Amersfoort en Midden-Nederland: keukens van sloop tot montage, verlichting, groepenkasten en uitbreidingen.</p>
</div></section>
<section class="x-sec x-sec--tight"><div class="c">
<div class="pj-fs" role="group" aria-label="Filter projecten">{fil}</div>
<div class="pj-g" id="pjg">{cards}</div>
</div></section>
{cta("Ook zo'n project?")}
'''
        ld = json.dumps({"@context":"https://schema.org","@type":"CollectionPage","name":"Projecten Van Asch Elektrotechniek","url":URL+"/projecten.html"},ensure_ascii=False)
        return shell("Projecten | Van Asch Elektrotechniek Amersfoort",
                     "Projecten van Van Asch Elektrotechniek in Amersfoort en Midden-Nederland: groepenkasten, keukenvoorbereiding, uitbreidingen en thuisbatterijen.",
                     "projecten.html", main, ld, "", "page-pj")
    return {"over-ons.html": over, "projecten.html": projecten}
