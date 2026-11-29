"""Keukenvoorbereiding: hoofdpagina, keuken-check en SEO-subpagina's."""
import json
import keuken_extra as KX

WA = "31639246625"
def wa(msg):
    from urllib.parse import quote
    return f"https://wa.me/{WA}?text={quote(msg)}"

FAQ = [
 ("Wat kost het voorbereiden van een keuken?","Dat hangt af van hoeveel leidingen er verlegd worden, hoeveel groepen erbij komen en of de meterkast vervangen moet worden. Na uw leidingschema krijgt u een vaste prijs inclusief btw, met het aantal werkdagen."),
 ("Hoe lang zit ik zonder keuken?","Bij de prijs staat het aantal werkdagen. Slopen, leidingwerk en elektra zijn vaak binnen een paar dagen klaar; het stucwerk moet daarna nog drogen voordat er geschilderd en gemonteerd wordt."),
 ("Halen jullie de oude keuken weg?","Ja. Wij demonteren de oude keuken, doppen leidingen veilig af en voeren alles af."),
 ("Wat als ik nog geen leidingschema heb?","Stuur dan foto's van de ruimte en een plattegrond met de gewenste opstelling. Daarmee kunnen wij al een goede inschatting maken."),
 ("Moet mijn meterkast worden aangepast?","Vaak wel. Een inductiekookplaat, oven, vaatwasser en kokendwaterkraan hebben ieder een eigen groep nodig. Met de keuken-check ziet u direct hoeveel groepen u nodig heeft."),
 ("Wat staat er op een leidingschema?","Het leidingschema (ook aansluittekening) van de keukenzaak laat zien waar stopcontacten, de kookgroep, oven, vaatwasser, water en afvoer komen, met hoogtes en afstanden. Dat schema is voor ons leidend: wij zetten elk punt uit en controleren alles voordat er gestuct wordt."),
 ("Bereiden jullie ook een IKEA-keuken voor?","Ja. Bij een IKEA-keuken gebruiken wij uw keukenplanning als leidingschema. Wij zetten de punten uit op de vaste kastmaten, zodat geen stopcontact achter een zijpaneel verdwijnt, en zorgen dat de ruimte klaar is voor uw monteur."),
 ("Sluiten jullie ook een Quooker aan?","Ja. Een kokendwaterkraan krijgt koud water en een stopcontact in het onderkastje, bij voorkeur op een eigen groep. In een nieuwe keuken nemen wij dat mee in de voorbereiding; in een bestaande keuken kijken wij of er nog een groep vrij is."),
 ("Plaatsen jullie ook de keuken zelf?","Wij maken alles klaar voor de montage. Het plaatsen van de keuken doet uw keukenleverancier of keukenmonteur; wij stemmen de planning met hen af."),
 ("Werken jullie in mijn buurt?","Wij werken vanuit Amersfoort in heel Midden-Nederland: van Nijkerk en Bunschoten tot Utrecht, Zeist en De Bilt."),
]

STAPPEN = [
 ("Voorbereiding en sloop","De oude keuken eruit, leidingen veilig afgedopt, vloer en wanden beschermd en alles afgevoerd."),
 ("Uitzetten volgens schema","Wij zetten alle punten van het leidingschema uit op de wand: stopcontacten, aansluitingen en hoogtes, op de millimeter."),
 ("Elektra","Stopcontacten boven het werkblad, aparte groepen voor kookplaat, oven, vaatwasser en kokendwaterkraan, en verlichting."),
 ("Water en afvoer","Koud en warm water en afvoer naar spoelbak en vaatwasser, met hoekstopkranen onder het aanrecht."),
 ("Controle vóór het stucwerk","Wij meten alles door en controleren elk punt tegen het schema voordat er een laag stuc overheen gaat."),
 ("Stucwerk en schilderwerk","Sleuven dicht, wanden strak gestuct en geschilderd, en het schakelmateriaal afgemonteerd."),
]

SUB = [
 dict(slug="kookeiland-aansluiten", t="Kookeiland aansluiten: stroom, water en afvoer", eb="Kookeiland aansluiten",
  title="Kookeiland aansluiten | Elektra, water en afvoer | Van Asch",
  desc="Een kookeiland vraagt om stroom, water en soms afvoer midden in de ruimte. Wij leggen de leidingen aan via vloer of plafond, volgens het leidingschema van uw keuken.",
  body=[("Leidingen naar het midden","Bij een kookeiland moeten stroom, en vaak ook water en afvoer, midden in de ruimte uitkomen. Dat gaat via de vloer, de kruipruimte of het plafond, afhankelijk van uw woning."),
        ("Kookplaat in het eiland","Komt de kookplaat in het eiland, dan loopt de kookgroep ernaartoe. Ook stopcontacten in het eiland krijgen een eigen voeding."),
        ("Kokendwaterkraan in het eiland","Komt de spoelbak met een Quooker of andere kokendwaterkraan in het eiland? Dan leggen wij er koud water, afvoer en een stopcontact op een eigen groep naartoe."),
        ("Afzuiging","Bij een eiland kiest u voor een plafondkap of een afzuiging in de kookplaat. Wij zorgen voor de juiste voeding op de juiste plek."),
        ("Vooraf goed plannen","Omdat de leidingen in vloer of plafond verdwijnen, werken wij strikt volgens het schema en controleren wij alles voordat de vloer of het plafond dicht gaat."),
        ("Betonvloer, kruipruimte of houten vloer","Met een kruipruimte leggen wij de leidingen er meestal onderdoor en komen ze precies onder het eiland omhoog. Bij een betonvloer zonder kruipruimte frezen wij een sleuf of gebruiken wij de dekvloer, vóórdat de nieuwe vloer erin gaat. Bij een houten vloer werken wij tussen de balken. Wij kijken vooraf welke route het netst en veiligst is."),
        ("Stopcontacten in het eiland","Een eiland is vaak de plek waar gewerkt wordt. Stopcontacten aan de zijkant of in een inbouwunit maken het werkblad bruikbaar voor de mixer of waterkoker. Ze krijgen een eigen voeding, los van de kookgroep."),
        ("Wanneer moet dit gebeuren?","Het aanleggen van leidingen naar een kookeiland moet vóórdat de vloer gelegd of gestort wordt. Laat ons dus vroeg in de verbouwing meekijken. Is de vloer al klaar, dan zoeken wij een route via het plafond of de zijkant van de ruimte."),
        ("Wat kost het?","Dat hangt af van de route naar het eiland, de afstand tot de groepenkast en wat er in het eiland komt: alleen stroom, of ook water, afvoer en een kokendwaterkraan. Stuur het leidingschema en een paar foto's, dan krijgt u een vaste prijs vooraf.")]),
 dict(slug="keukenzaken", t="Voor keukenzaken en keukenmonteurs", eb="Voor keukenzaken",
  title="Keukenvoorbereiding voor keukenzaken | Partner in Midden-Nederland | Van Asch",
  desc="Keukenzaak of keukenmonteur in Midden-Nederland? Van Asch verzorgt het voorwerk bij uw klanten: sloop, elektra, water, stucwerk en schilderwerk, volgens uw leidingschema.",
  body=[("Wat wij voor u doen","U stuurt het leidingschema en de gegevens van uw klant. Wij nemen contact op, plannen het voorwerk en zorgen dat alles klaar is op de leverdatum."),
        ("Volgens uw schema","Uw leidingschema is leidend. Wij zetten alles uit, leggen aan en controleren elk punt voordat er gestuct wordt. Zo past de keuken bij montage."),
        ("Eén aanspreekpunt","Sloop, elektra, water, stucwerk en schilderwerk door één partij. Dat scheelt u en uw klant afstemming tussen verschillende vakmensen."),
        ("Planning op de leverdatum","Wij plannen terug vanaf de leverdatum van de keuken: eerst sloop, uitzetten, elektra en water, daarna stucwerk met droogtijd en als laatste het schilderwerk. Zo staat de ruimte klaar als uw monteur komt, en hoeft de klant niet met meerdere partijen te schuiven."),
        ("Duidelijke communicatie met de klant","Uw klant krijgt van ons één vaste prijs, een planning en één aanspreekpunt. Wij houden u op de hoogte van de voortgang en melden het direct als er iets afwijkt van het schema, bijvoorbeeld een leiding die anders loopt dan verwacht."),
        ("Ook de meterkast","Een nieuwe keuken vraagt vaak meer groepen dan de oude. Wij kijken de groepenkast na en breiden die uit of vervangen hem als dat nodig is, zodat inductie, oven, vaatwasser en kokendwaterkraan elk een eigen groep hebben."),
        ("Werkgebied","Wij werken vanuit Amersfoort in heel Midden-Nederland, onder meer in Utrecht, Zeist, De Bilt, Leusden, Soest, Nijkerk en Veenendaal."),
        ("Samenwerken?","Bel ons of stuur een bericht. Wij maken graag kennis en spreken af hoe wij aanvragen en planning het beste afstemmen.")]),
]

def get(g):
    ic, shell, TEL, TELH, URL = g["ic"], g["shell"], g["TEL"], g["TELH"], g["URL"]
    from widgets import keuken_lijn, kookeiland_svg
    PL = ["Amersfoort","Hoogland","Leusden","Soest","Baarn","Bunschoten-Spakenburg","Woudenberg","Nijkerk","Eemnes","Utrecht","Zeist","De Bilt","Bunnik","Houten","Nieuwegein","Utrechtse Heuvelrug","Veenendaal","Scherpenzeel","Barneveld"]
    pslug = g["pslug"]
    wa_link = wa("Hallo Van Asch, ik wil graag een prijs voor het voorbereiden van mijn keuken. Woonplaats: ... Leverdatum keuken: ...")

    def hub():
        st = "".join(f'<li><span>{n:02d}</span><b>{t}</b><p>{d}</p></li>' for n,(t,d) in enumerate(STAPPEN,1))
        stz = "".join(f'<li data-st="{n}"><span>{n:02d}</span><b>{t}</b><p>{d}</p></li>' for n,(t,d) in enumerate(STAPPEN,1))
        faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)
        subs = "".join(f'<a href="{s["slug"]}.html"><span>{s["eb"]}</span>{ic("arrow")}</a>' for s in SUB)
        pl = "".join(f'<a href="{pslug(p)}.html">Keuken voorbereiden {p}</a>' for p in PL)
        ruw = [("Oude keuken eruit","Gedemonteerd, leidingen afgedopt en afgevoerd."),("Punten uitgezet","Elk stopcontact en elke aansluiting op de juiste hoogte."),("Leidingen en elektra","Groepen, water en afvoer volgens het schema."),("Gestuct en klaar","Strakke wand, schakelmateriaal erop, klaar voor montage.")]
        ruwh = "".join(f'<div class="kv-r"><span>{n:02d}</span><b>{t}</b><p>{d}</p></div>' for n,(t,d) in enumerate(ruw,1))
        main = f'''
<section class="kb kv-hero"><div class="c kb-g">
<div class="kb-t"><nav class="crumb crumb-d" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Keuken voorbereiden</span></nav>
<p class="eyebrow">Keuken voorbereiden in Midden-Nederland</p>
<h1>U kiest de keuken. Wij maken de ruimte klaar.</h1>
<p>Sloop, elektra, water en afvoer, stucwerk en schilderwerk: alles wat vóór de montage moet gebeuren, door één partij en volgens het leidingschema van uw keukenzaak. Met een vaste prijs en een planning vanaf de leverdatum.</p>
<div class="st-b"><a class="btn btn-cta" href="#prijs">Prijs aanvragen</a><a class="btn btn-ghost" href="keuken-check.html#start">Doe de keuken-check</a></div>
<ul class="hx2-meta"><li>Vaste prijs inclusief btw</li><li>Elektra volgens NEN 1010</li><li>Planning vanaf leverdatum</li></ul></div>
<div class="kb-v">{keuken_lijn(live=True)}</div>
</div></section>

{KX.subnav()}
{KX.een_partij()}
{KX.aanleg()}

<section class="sec sec--stone"><div class="c ds-why">
<div><p class="eyebrow">Het leidingschema is leidend</p><h2>Werken op de millimeter</h2>
<p class="lp-lead">De keukenzaak levert een leidingschema met de plek van elk stopcontact, de kookgroep, water en afvoer. Dat schema is voor ons de basis. Wij zetten alle punten uit, frezen en boren, leggen aan en controleren alles voordat er gestuct wordt. Zo past de keuken bij montage precies.</p>
<a class="btn btn-line" href="#vragen">Veelgestelde vragen</a></div>
<ol class="kv-3"><li><b>Stuur uw schema en leverdatum</b><p>Geen schema? Foto's van de ruimte en een plattegrond zijn ook goed.</p></li><li><b>Ontvang een vaste prijs</b><p>Inclusief btw, met het aantal werkdagen erbij.</p></li><li><b>Wij plannen vanaf de leverdatum</b><p>Alles klaar op het moment dat de keuken komt.</p></li></ol>
</div></section>

<section class="sec" id="werkwijze"><div class="c">
<p class="eyebrow">Werkwijze</p><h2>Van sloop tot schakelmateriaal</h2>
<div class="ks"><div class="ks-stage" data-st="1"><div class="ks-card">{keuken_lijn(True, True)}<p class="ks-cap"><span id="kscap">Stap 1: Voorbereiding en sloop</span></p></div></div>
<ol class="ks-steps">{stz}</ol></div>
<div class="kv-notes"><div><b>Nieuwe groepen, nieuwe meterkast?</b><p>Een keuken met inductie, oven, vaatwasser en kokendwaterkraan vraagt vaak meer groepen dan uw meterkast heeft. Wij nemen het uitbreiden of vervangen mee. <a href="keuken-check.html">Bereken het met de keuken-check</a>.</p></div><div><b>Hoekstopkranen standaard</b><p>Onder het aanrecht plaatsen wij hoekstopkranen, zodat u water per aansluiting kunt afsluiten.</p></div></div>
</div></section>

{KX.planning()}

<section class="sec pf"><div class="c">
<div class="x-head"><h2>Van sloop tot montage, uit ons eigen werk</h2><a class="x-headlink" href="projecten.html">Meer projecten {ic("arrow")}</a></div>
<div class="pf-g pf-g5">
<figure><img src="img/p/keuken-ruw-2.jpg" alt="Keuken na de sloop met nieuwe water- en afvoerleidingen" loading="lazy" style="object-position:50% 60%"><figcaption><b>Sloop en leidingen</b>Oude keuken eruit, nieuwe leidingen erin.</figcaption></figure>
<figure><img src="img/p/keuken-leidingen.jpg" alt="Nieuwe elektraleidingen ingefreesd in de keukenwand" loading="lazy"><figcaption><b>Elektra in de wand</b>Dozen en buizen op de maten van het schema.</figcaption></figure>
<figure><img src="img/p/keuken-gereed-1.jpg" alt="Gestucte en geschilderde keukenwand met stopcontacten en wateraansluiting" loading="lazy"><figcaption><b>Klaar voor montage</b>Gestuct, geschilderd, alles op de juiste plek.</figcaption></figure>
<figure><img src="img/p/keuken-donker-kookplaat.jpg" alt="Inductiekookplaat met geïntegreerde afzuiging in het werkblad" loading="lazy"><figcaption><b>Kookplaat aangesloten</b>Inductie met afzuiging op een eigen kookgroep.</figcaption></figure>
<figure><img src="img/p/keuken-donker.jpg" alt="Afgewerkte keuken met kookeiland, railspots en ingebouwde ovens" loading="lazy" style="object-position:50% 60%"><figcaption><b>De keuken staat</b>Railspots, ovens en kookplaat aangesloten.</figcaption></figure>
</div></div></section>

<section class="sec"><div class="c">
<a class="mkt kv-chk" href="keuken-check.html#start"><div class="mkt-t"><p class="eyebrow">Gratis keuken-check</p><h2>Hoeveel groepen heeft uw nieuwe keuken nodig?</h2><p>Kies uw apparaten en zie direct hoeveel aparte groepen u nodig heeft, en of uw meterkast dat aankan.</p><span class="btn btn-cta">Start de keuken-check {ic("arrow")}</span></div>
<div class="kv-chk-v"><ul><li><span>Inductiekookplaat</span><b>Kookgroep</b></li><li><span>Oven</span><b>Eigen groep</b></li><li><span>Vaatwasser</span><b>Eigen groep</b></li><li><span>Quooker</span><b>Eigen groep</b></li><li><span>Werkblad</span><b>Stopcontacten</b></li></ul></div></a>
</div></section>

<section class="sec"><div class="c ds-more">
<div><p class="eyebrow">Meer over keukens</p><h2>Alles over het voorbereiden van uw keuken</h2><div class="ds-rel">{subs}</div></div>
<div class="kv-b2b"><p class="eyebrow">Voor keukenzaken</p><h3>Vaste partner voor het voorwerk</h3><p>Keukenzaak of keukenmonteur? U stuurt het leidingschema en de klantgegevens, wij regelen contact, planning en voorwerk.</p><a class="btn btn-dark" href="keukenzaken.html">Samenwerken</a></div>
</div></section>

<section class="sec sec--stone" id="vragen"><div class="c faq">
<div><p class="eyebrow">Vragen</p><h2>Veelgestelde vragen over keuken voorbereiden</h2><a class="btn btn-dark" href="tel:{TELH}">{ic("phone")} {TEL}</a></div>
<div>{faq}</div>
</div></section>

<section class="sec" id="prijs"><div class="c ct-fg">
<div><p class="eyebrow">Prijs aanvragen</p><h2>Stuur uw leidingschema, wij maken een vaste prijs</h2>
<p>Vul het formulier in of stuur het schema via WhatsApp. U ontvangt een vaste prijs inclusief btw, met het aantal werkdagen.</p>
<a class="btn btn-line kv-wa" href="{wa_link}" target="_blank" rel="noopener">{ic("phone")} Via WhatsApp</a>
</div>
<form class="of-f ct-f js-form" method="post" enctype="multipart/form-data" data-endpoint="" novalidate><input type="hidden" name="formulier" value="Keuken voorbereiden"><div class="hp" aria-hidden="true"><label>Laat dit veld leeg<input name="website" tabindex="-1" autocomplete="off"></label></div>
<input type="hidden" name="dienst" value="keukenvoorbereiding">
<div class="kh-2"><label class="of-in">Naam<input name="naam" autocomplete="name" required></label><label class="of-in">Woonplaats<input name="woonplaats" autocomplete="address-level2" required></label></div>
<div class="kh-2"><label class="of-in">Telefoon<input name="telefoon" type="tel" autocomplete="tel" required></label><label class="of-in">E-mail<input name="email" type="email" autocomplete="email" required></label></div>
<label class="of-in">Wanneer komt de keuken?<input name="leverdatum" placeholder="Bijvoorbeeld: week 12, of maart 2027"></label>
<label class="kp-up of-up">{ic("panel")}<span><b>Leidingschema uploaden</b><small>Pdf of foto. Geen schema? Stuur foto's van de ruimte.</small></span><input name="schema" type="file" accept=".pdf,image/*" multiple></label>
<label class="of-in">Bericht (optioneel)<textarea name="bericht" rows="3"></textarea></label>
<button class="btn btn-cta" type="submit">Prijs aanvragen</button><p class="of-err" role="alert"></p>
</form>
</div></section>
'''
        ld = json.dumps({"@context":"https://schema.org","@graph":[
            {"@type":"Service","name":"Keuken voorbereiden","alternateName":["Keukeninstallatie","Keukenvoorbereiding"],"serviceType":"Keuken voorbereiden: sloop, elektra, water en afvoer, stucwerk en schilderwerk","provider":{"@id":URL+"/#org"},"areaServed":PL,"url":URL+"/keukeninstallatie.html"},
            {"@type":"HowTo","name":"Keuken voorbereiden voor montage","step":[{"@type":"HowToStep","position":n,"name":t,"text":d} for n,(t,d) in enumerate(STAPPEN,1)]},
            {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},
            {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":URL+"/"},{"@type":"ListItem","position":2,"name":"Keuken voorbereiden","item":URL+"/keukeninstallatie.html"}]}]},ensure_ascii=False)
        return shell("Keuken voorbereiden Amersfoort | Sloop, elektra, water, stucwerk | Van Asch",
                     "Keuken laten voorbereiden in Amersfoort en Midden-Nederland: sloop, elektra en groepen, water en afvoer, stucwerk en schilderwerk volgens uw leidingschema. Vaste prijs incl. btw.",
                     "keukeninstallatie.html", main, ld, '<script src="keuken-check.js" defer></script>', "page-kv")

    def check():
        apps = [("inductie","Inductiekookplaat","Kookgroep, 2 of 3 fasen"),("oven","Oven","Eigen groep"),("combi","Combimagnetron of stoomoven","Eigen groep"),
                ("vaat","Vaatwasser","Eigen groep"),("quooker","Kokendwaterkraan","Eigen groep aanbevolen"),("koel","Koelkast en vriezer","Stopcontact"),
                ("kap","Afzuigkap","Stopcontact of vaste aansluiting"),("licht","Verlichting boven werkblad of eiland","Eigen schakelaar"),("eiland","Kookeiland","Voeding via vloer of plafond")]
        ah = "".join(f'<label class="kc-a"><input type="checkbox" name="app" value="{k}"{" checked" if k in ("inductie","oven","vaat","koel","kap") else ""}><span><b>{t}</b><small>{s}</small></span></label>' for k,t,s in apps)
        def r(name, opts):
            return '<div class="kq-os">' + "".join(f'<label class="kq-o"><input type="radio" name="{name}" value="{v}"><span><b>{t}</b>{"<small>"+d+"</small>" if d else ""}</span></label>' for v,t,d in opts) + '</div>'
        Q = [
         ("apps","Welke apparaten komen er in uw nieuwe keuken?","Kies alles wat van toepassing is. In de tekening ziet u de groepen verschijnen.", f'<div class="kc-as">{ah}</div><button type="button" class="btn btn-cta kq-next">Volgende vraag</button>'),
         ("kook","Hoe kookt u nu?","Bij een overstap van gas komt er een kookgroep bij en wordt de gasleiding afgedopt.", r("kook",[("gas","Op gas",""),("elek","Elektrisch of inductie","Er is al een perilex-aansluiting"),("nieuw","Nieuwbouw of nog geen keuken","")])),
         ("fase","Welke aansluiting heeft u?","Kijk op de elektriciteitsmeter: 3x230V is 3-fase, 230V is 1-fase.", r("fase",[("1","1-fase","230V"),("3","3-fase","3x230V"),("?","Weet ik niet","Wij kijken het voor u na")])),
         ("kast","Wat zit er in uw groepenkast?","Open de meterkast en kijk naar de zekeringen.", r("kast",[("auto","Witte automaten","Schakelaars die omlaag springen"),("stop","Draaistoppen","Ronde smeltzekeringen"),("?","Weet ik niet","")])),
         ("vrij","Is er nog ruimte in de groepenkast?","Lege plekken herkent u aan afdekplaatjes naast de automaten.", r("vrij",[("ja","Ja, een paar plekken vrij",""),("nee","Nee, alles is vol",""),("?","Weet ik niet","")])),
         ("lever","Wanneer wordt de keuken geleverd?","Dan rekenen wij terug wanneer het voorwerk moet starten.", '<label class="kq-date"><span>Leverdatum</span><input type="date" name="lever"></label><div class="kq-row"><button type="button" class="btn btn-cta kq-next">Toon mijn uitslag</button><button type="button" class="kq-skip kq-nodate">Weet ik nog niet</button></div>'),
        ]
        n = len(Q)
        qh = "".join(f'<div class="kq" data-q="{k}" hidden><p class="kq-n">Vraag {i} van {n}</p><h2 tabindex="-1">{h}</h2><p class="kq-h">{hint}</p>{body}</div>' for i,(k,h,hint,body) in enumerate(Q,1))
        seg = "".join("<i></i>" for _ in range(n))
        main = f'''
<section class="kc2" id="check" data-state="intro">
<div class="kc2-bar"><img src="img/logo-wit.png" alt="Van Asch Elektrotechniek" width="160" height="40"><div class="kc2-seg" aria-hidden="true">{seg}</div><button type="button" class="kc2-stop" aria-label="Keuken-check stoppen">Stoppen <span aria-hidden="true">&times;</span></button></div>
<div class="c kc2-g">
<div class="kc2-intro">
<nav class="crumb crumb-d" aria-label="Kruimelpad"><a href="index.html">Home</a> / <a href="keukeninstallatie.html">Keuken voorbereiden</a> / <span>Keuken-check</span></nav>
<p class="eyebrow">Gratis keuken-check</p>
<h1>Hoeveel groepen heeft uw nieuwe keuken nodig?</h1>
<p>Zes korte vragen over uw apparaten, uw aansluiting en de leverdatum. U ziet direct hoeveel groepen u nodig heeft, of uw meterkast dat aankan en wanneer het voorwerk moet starten.</p>
<button type="button" class="btn btn-cta kc2-start">Start de keuken-check {ic("arrow")}</button>
<ul class="hx2-meta"><li>2 minuten</li><li>Direct uitslag</li><li>Planning vanaf leverdatum</li></ul>
</div>
<div class="kc2-v">{keuken_lijn(True)}</div>
<div class="kc2-card" role="region" aria-label="Keuken-check" hidden>
<button type="button" class="kq-back" hidden>Vorige vraag</button>
{qh}
<div class="kq-res" hidden>
<p class="kq-n">Uw uitslag</p>
<div class="kc-n"><b id="kcn">0</b><span>aparte groepen<br>voor uw keuken</span></div>
<ul class="kq-l" id="kcl"></ul>
<div class="kc-adv" id="kcadv"></div>
<div class="kq-plan" id="kcplan" hidden><p class="kq-n">Uw planning (indicatie)</p><ol id="kcpl"></ol></div>
<p class="kq-n">Wat komt erbij kijken</p>
<ul class="kq-w" id="kcw"></ul>
<a class="btn btn-cta" id="kccta" href="offerte.html?dienst=keuken">Vraag een vaste prijs aan</a>
<a class="kq-call" href="tel:{TELH}">{ic("phone")} Of bel {TEL}</a>
<button type="button" class="kq-skip kq-again">Check opnieuw doen</button>
<small class="kc-s">Een indicatie. De voorschriften van de fabrikant en het leidingschema van uw keukenzaak zijn leidend.</small>
</div>
</div>
</div>
</section>
<section class="sec sec--stone"><div class="c faq">
<div><p class="eyebrow">Goed om te weten</p><h2>Groepen in de keuken</h2><p class="sub">Een moderne keuken vraagt al snel vijf of meer groepen. In oudere woningen is daar niet altijd ruimte voor.</p><a class="btn btn-dark" href="keukeninstallatie.html">Keuken laten voorbereiden</a></div>
<div>
<details><summary>Waarom heeft een vaatwasser een eigen groep nodig?</summary><p>Een vaatwasser verwarmt water en vraagt even veel vermogen. Op een eigen groep voorkomt u dat de zekering eruit springt als ook de oven of waterkoker aan staat.</p></details>
<details><summary>Wat is een kookgroep?</summary><p>Een aparte groep voor de kookplaat, vaak met een perilex-contactdoos op 2 of 3 fasen. Een inductiekookplaat werkt niet op een gewoon stopcontact.</p></details>
<details><summary>Heeft een oven een eigen groep nodig?</summary><p>Fabrikanten schrijven dat vrijwel altijd voor. Een combimagnetron of stoomoven krijgt ook een eigen groep.</p></details>
<details><summary>Mijn groepenkast is vol. Wat nu?</summary><p>Soms kan er een uitbreidingskast naast. Is de kast oud of zitten er nog draaistoppen in, dan is vervangen vaak verstandiger. <a href="meterkast-check.html">Doe de meterkast-check</a>.</p></details>
<details><summary>Hoe lang van tevoren start het voorwerk?</summary><p>Meestal een tot twee weken vóór de levering, zodat het stucwerk kan drogen voordat er geschilderd wordt. Vraag uw prijs aan zodra u de leverdatum weet.</p></details>
</div></div></section>
'''
        ld = json.dumps({"@context":"https://schema.org","@graph":[{"@type":"WebApplication","name":"Keuken-check: hoeveel groepen heeft uw keuken nodig?","applicationCategory":"UtilitiesApplication","operatingSystem":"Web","offers":{"@type":"Offer","price":"0","priceCurrency":"EUR"},"url":URL+"/keuken-check.html","provider":{"@id":URL+"/#org"}},
            {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":URL+"/"},{"@type":"ListItem","position":2,"name":"Keuken voorbereiden","item":URL+"/keukeninstallatie.html"},{"@type":"ListItem","position":3,"name":"Keuken-check","item":URL+"/keuken-check.html"}]}]},ensure_ascii=False)
        return shell("Keuken-check: hoeveel groepen heeft uw keuken nodig? | Van Asch",
                     "Bereken gratis hoeveel groepen uw nieuwe keuken nodig heeft voor inductie, oven, vaatwasser en Quooker, of uw meterkast dat aankan en wanneer het voorwerk start.",
                     "keuken-check.html", main, ld, '<script src="keuken-check.js" defer></script>', "page-kc")

    def sub(s):
        import re as _re
        sid=lambda h:_re.sub(r"[^a-z0-9]+","-",h.lower()).strip("-")[:50]
        body = "".join(f'<h2 id="{sid(h)}">{h}</h2><p>{p}</p>' for h,p in s["body"])
        toc = "".join(f'<li><a href="#{sid(h)}">{h}</a></li>' for h,_ in s["body"])
        others = "".join(f'<a class="x-row" href="{o["slug"]}.html"><b>{o["eb"]}</b><span></span>{ic("arrow")}</a>' for o in SUB if o is not s)
        main = f'''
<section class="x-hero"><div class="c x-hg">
<div><nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <a href="keukeninstallatie.html">Keuken voorbereiden</a> / <span>{s["eb"]}</span></nav>
<h1>{s["t"]}</h1>
<p class="x-lead">{s["desc"]}</p>
<div class="x-act"><a class="btn btn-cta" href="keukeninstallatie.html#prijs">Prijs aanvragen</a><a class="btn btn-line" href="tel:{TELH}">{ic("phone")} {TEL}</a></div>
<ul class="x-ticks"><li>Volgens leidingschema</li><li>Vaste prijs vooraf</li><li>Eén partij van sloop tot schilderwerk</li></ul></div>
<div class="x-img x-img--anim{" kl-auto" if s["slug"]!="kookeiland-aansluiten" else ""}">{kookeiland_svg() if s["slug"]=="kookeiland-aansluiten" else keuken_lijn(live=True)}</div>
</div></section>
<section class="x-sec x-sec--tight lf"><div class="c lf-g">
<aside class="lf-toc"><p>Op deze pagina</p><ol>{toc}</ol><a class="btn btn-cta" href="keukeninstallatie.html#prijs">Prijs aanvragen</a></aside>
<article class="lf-a">{body}
<a class="hs hs--k kx-feat" href="keukeninstallatie.html"><span class="hs-tag">Onze specialiteit</span><b>Keuken voorbereiden</b><span class="hs-d">Sloop, elektra, water, stucwerk en schilderwerk door één partij, met planning vanaf de leverdatum.</span><span class="hs-go">Bekijk de werkwijze {ic("arrow")}</span></a>
<a class="x-strip" href="keuken-check.html#start"><span class="x-strip-t"><b>Hoeveel groepen heeft uw keuken nodig?</b><span>Doe de gratis keuken-check in 2 minuten.</span></span>{ic("arrow")}</a>
</article>
</div></section>
<section class="x-sec pf"><div class="c"><div class="pf-g pf-g3">
<figure><img src="img/p/keuken-ruw-3.jpg" alt="Nieuwe leidingen in een gestripte keuken" loading="lazy"><figcaption><b>Leidingen aangelegd</b>Volgens het leidingschema.</figcaption></figure>
<figure><img src="img/p/keuken-nieuw-kookplaat.jpg" alt="Inductiekookplaat met afzuiging in een nieuwe keuken" loading="lazy"><figcaption><b>Kookplaat aangesloten</b>Op een eigen kookgroep.</figcaption></figure>
<figure><img src="img/p/keuken-donker-ovens.jpg" alt="Twee ingebouwde ovens in een hoge kastenwand" loading="lazy"><figcaption><b>Apparatuur ingebouwd</b>Elke oven op een eigen groep.</figcaption></figure>
</div></div></section>
<section class="x-sec x-sec--stone"><div class="c x-split"><div><h2>Meer over keukens</h2></div><div class="x-rows x-rows--1">{others}</div></div></section>
<section class="x-cta"><div class="c"><h2>Keuken laten voorbereiden?</h2><div class="x-cta-b"><a class="btn btn-cta" href="keukeninstallatie.html#prijs">Prijs aanvragen</a><a class="x-cta-tel" href="tel:{TELH}">{ic("phone")} {TEL}</a></div></div></section>'''
        ld = json.dumps({"@context":"https://schema.org","@graph":[{"@type":"Article","headline":s["t"],"author":{"@id":URL+"/#org"},"publisher":{"@id":URL+"/#org"},"mainEntityOfPage":URL+"/"+s["slug"]+".html","inLanguage":"nl-NL"},
            {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":URL+"/"},{"@type":"ListItem","position":2,"name":"Keuken voorbereiden","item":URL+"/keukeninstallatie.html"},{"@type":"ListItem","position":3,"name":s["eb"],"item":URL+"/"+s["slug"]+".html"}]}]},ensure_ascii=False)
        return shell(s["title"], s["desc"], s["slug"]+".html", main, ld, "", "page-kv")

    out = {"keukeninstallatie.html": hub, "keuken-check.html": check}
    for s in SUB: out[s["slug"]+".html"] = (lambda s=s: sub(s))
    return out
