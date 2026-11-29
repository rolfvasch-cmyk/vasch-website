"""Kennisbank: artikelen over veelgezochte elektravragen."""
import json, re

A = [
 dict(slug="aardlek-slaat-af", cat="Storingen", t="Aardlekschakelaar slaat af: oorzaken en wat u zelf kunt doen",
  d="Slaat uw aardlekschakelaar steeds af? Lees de meest voorkomende oorzaken, hoe u stap voor stap de boosdoener vindt en wanneer u een elektricien belt.",
  intro="Een aardlekschakelaar die afslaat is vervelend, maar hij doet precies waarvoor hij bedoeld is: hij grijpt in als er stroom weglekt. Met een paar stappen vindt u vaak zelf de oorzaak.",
  secs=[("Wat doet een aardlekschakelaar?",["Een aardlekschakelaar meet of de stroom die een groep in gaat ook weer terugkomt. Lekt er stroom weg, bijvoorbeeld via een defect apparaat of via vocht, dan schakelt hij binnen een fractie van een seconde uit. Zo beschermt hij u tegen een elektrische schok en verkleint hij de kans op brand."]),
       ("De meest voorkomende oorzaken",[("ul",["Een apparaat met een defect, zoals een wasmachine, waterkoker, oven of vriezer.","Vocht in een buitenstopcontact, tuinverlichting of buitenlamp.","Een beschadigde kabel of verlengsnoer.","Een oude installatie waarin veel groepen achter één aardlekschakelaar hangen, waardoor kleine lekstromen bij elkaar optellen."])]),
       ("Stap voor stap de oorzaak vinden",[("ul",["Zet alle groepen onder de aardlekschakelaar uit.","Zet de aardlekschakelaar weer aan.","Zet de groepen één voor één aan. Slaat hij af bij een bepaalde groep, dan zit het probleem daar.","Haal op die groep alle stekkers uit het stopcontact en zet de groep weer aan.","Steek de stekkers één voor één terug. Slaat hij af bij een apparaat, dan is dat apparaat waarschijnlijk de oorzaak."]),
         "Slaat de aardlek af terwijl er geen stekkers in zitten, dan zit de fout in de vaste installatie. Dat is werk voor een elektricien."]),
       ("Wanneer belt u een elektricien?",["Bel direct als u een brandlucht ruikt, iets ziet smelten of verkleuren, of als de aardlek blijft afslaan zonder dat u de oorzaak vindt. Bij een storing is onze storingsdienst dag en nacht bereikbaar."]),
       ("Voorkomen: aardlekautomaten per groep",["In een moderne groepenkast heeft elke groep een eigen aardlekautomaat. Slaat er één af, dan blijft de rest van het huis gewoon werken en ziet u direct waar het probleem zit."])],
  faq=[("Is het gevaarlijk als de aardlek steeds afslaat?","De aardlek beschermt u juist. Blijft hij afslaan, laat de oorzaak dan zo snel mogelijk vinden."),("Kan ik de aardlekschakelaar zelf vervangen?","Werk in de groepenkast is werk voor een erkend installateur.")],
  rel=["storingen","groepenkast-vervangen"]),
 dict(slug="groepenkast-vervangen-kosten", cat="Groepenkast", t="Wat kost een groepenkast vervangen? Dit bepaalt de prijs",
  d="Wat bepaalt de prijs van een nieuwe groepenkast? Aantal groepen, 1- of 3-fase, de staat van de bedrading en meer. Zo krijgt u snel een vaste prijs.",
  intro="De prijs van een nieuwe groepenkast verschilt per woning. Daarom noemen wij geen vast bedrag, maar leggen wij uit waar de prijs van afhangt. Zo weet u wat u kunt verwachten.",
  secs=[("De belangrijkste factoren",[("ul",["Het aantal groepen en aardlekautomaten dat u nodig heeft.","1-fase of 3-fase: een 3-fase kast is uitgebreider.","De staat van de bestaande bedrading: is er aarde, moet er iets worden vervangen?","Extra groepen die direct mee worden aangelegd, zoals een kookgroep of een groep voor de warmtepomp.","De bereikbaarheid en de ruimte in de meterkast."])]),
       ("Wat zit er in een goede offerte?",["Een goede offerte noemt precies welke kast u krijgt, hoeveel groepen en aardlekautomaten, welke groepen opnieuw worden aangesloten en wat er extra wordt aangelegd. Ook het doormeten en het groepenschema horen erbij."]),
       ("Vervangen of uitbreiden?",["Is uw kast nog in goede staat en is er ruimte, dan is uitbreiden vaak voordeliger. Zitten er nog draaistoppen in of is er te weinig aardlekbeveiliging, dan is vervangen verstandiger."]),
       ("Zo krijgt u snel een vaste prijs",["Stuur een foto van uw open meterkast mee met uw offerteaanvraag en vertel welke apparaten erbij komen. Dan kunnen wij vaak al een vaste prijs maken zonder langs te komen."])],
  faq=[("Hoe lang duurt het vervangen?","Meestal één werkdag."),("Betaal ik ook voor de netbeheerder?","Alleen als u de aansluiting wilt verzwaren. Die kosten rekent de netbeheerder zelf.")],
  rel=["groepenkast-vervangen","groepenkast-uitbreiden"]),
 dict(slug="hoeveel-groepen-keuken", cat="Keuken", t="Hoeveel groepen heeft een keuken nodig?",
  d="Een moderne keuken vraagt al snel vijf of meer groepen: kookgroep, oven, vaatwasser, kokendwaterkraan en stopcontacten. Zo rekent u het uit.",
  intro="Een nieuwe keuken heeft vaak meer groepen nodig dan de oude. Inductie, een oven, een vaatwasser en een kokendwaterkraan vragen ieder hun eigen groep.",
  secs=[("Welke apparaten een eigen groep krijgen",[("ul",["Inductiekookplaat: een kookgroep, vaak met perilex op 2 of 3 groepen.","Oven: een eigen groep.","Combimagnetron of stoomoven: een eigen groep.","Vaatwasser: een eigen groep.","Kokendwaterkraan: een eigen groep is aan te raden.","Stopcontacten boven het werkblad: één of twee groepen."])]),
       ("Rekenvoorbeeld",["Een keuken met inductie, oven, vaatwasser, kokendwaterkraan en stopcontacten op het werkblad komt al snel op zes of meer groepen. In veel oudere groepenkasten is daar geen ruimte voor."]),
       ("Past het in uw groepenkast?",["Kijk of er nog vrije plekken zijn naast de automaten. Is de kast vol of zitten er nog draaistoppen in, dan moet de kast worden uitgebreid of vervangen. Met onze gratis keuken-check ziet u het in twee minuten."]),
       ("Meenemen in de keukenvoorbereiding",["De groepen nemen wij mee in de complete voorbereiding van uw keuken, volgens het leidingschema van de keukenzaak."])],
  faq=[("Heeft een koelkast een eigen groep nodig?","Meestal niet. Een koelkast kan op een stopcontactgroep."),("Heb ik 3-fase nodig voor een keuken?","Niet altijd. Bij veel grote verbruikers tegelijk kan het verstandig zijn.")],
  rel=["keukeninstallatie","inductiekookplaat-aansluiten"]),
 dict(slug="1-fase-of-3-fase", cat="Groepenkast", t="Heb ik een 1-fase of 3-fase aansluiting? Zo ziet u het",
  d="Zo ziet u op uw meter of in de groepenkast of u een 1-fase of 3-fase aansluiting heeft, en wanneer overstappen verstandig is.",
  intro="Of u 1-fase of 3-fase heeft, bepaalt hoeveel vermogen u tegelijk kunt gebruiken. U ziet het in een paar seconden.",
  secs=[("Kijk op de meter",["Op de elektriciteitsmeter of het typeplaatje staat de aansluiting. Ziet u 3x230V, 3x400V of 3x25A, dan heeft u 3-fase. Staat er 230V of 1x35A of 1x40A, dan heeft u 1-fase."]),
       ("Kijk naar de hoofdkabel en groepenkast",["Bij 3-fase komen er drie fasedraden binnen en ziet u in de groepenkast vaak een hoofdschakelaar met vier polen. Bij 1-fase is de hoofdschakelaar meestal tweepolig."]),
       ("Wanneer is 3-fase verstandig?",["Als u inductie kookt én een warmtepomp, laadpaal of thuisbatterij heeft of wilt. Dan geeft 3-fase meer ruimte. Het verzwaren vraagt u aan bij de netbeheerder; wij passen de groepenkast aan."])],
  faq=[("Kan ik zelf overstappen naar 3-fase?","De aanvraag doet u bij de netbeheerder. Het werk in de groepenkast doet een installateur."),("Is 3-fase duurder in gebruik?","Dat hangt af van de netbeheerder en uw contract. Bekijk de tarieven bij uw netbeheerder.")],
  rel=["3-fase-aansluiting","inductiekookplaat-aansluiten"]),
 dict(slug="keuken-voorbereiden-checklist", cat="Keuken", t="Keuken voorbereiden: planning en checklist",
  d="Een nieuwe keuken besteld? Met deze checklist en planning weet u wat er vóór de montage moet gebeuren: sloop, elektra, water, stucwerk en schilderwerk.",
  intro="Tussen de bestelling en de montage van uw keuken moet de ruimte klaar zijn. Met deze checklist weet u wat er moet gebeuren en in welke volgorde.",
  secs=[("De checklist",[("ul",["Leidingschema van de keukenzaak ontvangen en gecontroleerd.","Leverdatum van de keuken bekend.","Oude keuken gesloopt en leidingen afgedopt.","Elektra en groepen aangelegd volgens het schema.","Water en afvoer verlegd, met hoekstopkranen.","Alles gecontroleerd vóór het stucwerk.","Wanden gestuct en geschilderd.","Schakelmateriaal afgemonteerd."])]),
       ("De planning",["Reken terug vanaf de leverdatum. Het voorwerk start meestal een tot twee weken vóór de levering, zodat het stucwerk kan drogen voordat er geschilderd wordt. Met onze keuken-check ziet u een planning op basis van uw leverdatum."]),
       ("Eén partij of losse vakmensen?",["Met losse vakmensen stemt u zelf de planning af tussen sloper, elektricien, loodgieter, stukadoor en schilder. Bij Van Asch doet één team het hele voorwerk."])],
  faq=[("Wanneer moet ik het voorwerk inplannen?","Zodra u de leverdatum weet."),("Wat als ik nog geen leidingschema heb?","Stuur foto's en een plattegrond, dan maken wij een inschatting.")],
  rel=["keukeninstallatie","inductiekookplaat-aansluiten"]),
 dict(slug="groep-valt-steeds-uit", cat="Storingen", t="Groep valt steeds uit: overbelasting of kortsluiting?",
  d="Valt een groep in uw meterkast steeds uit? Lees het verschil tussen overbelasting en kortsluiting en wat u eraan kunt doen.",
  intro="Een groep die uitvalt is iets anders dan een aardlek die afslaat. Meestal gaat het om overbelasting of kortsluiting.",
  secs=[("Overbelasting",["Er staan te veel apparaten tegelijk aan op dezelfde groep, bijvoorbeeld een waterkoker, magnetron en airfryer. De automaat schakelt uit om de bedrading te beschermen. Oplossing: apparaten verdelen of een extra groep laten aanleggen."]),
       ("Kortsluiting",["De groep valt direct uit zodra u hem aanzet, of bij één bepaald apparaat. Dan is er waarschijnlijk kortsluiting in een apparaat, snoer of de vaste leiding. Haal de stekkers eruit en probeer opnieuw. Blijft het, bel een elektricien."]),
       ("Wanneer een extra groep?",["Valt een groep in de keuken of bij de wasmachine regelmatig uit, dan is een extra groep vaak de beste oplossing."])],
  faq=[("Kan ik een zwaardere automaat plaatsen?","Nee. De automaat hoort bij de dikte van de bedrading. Een zwaardere automaat is gevaarlijk."),("Hoe snel kan er een groep bij?","Meestal binnen een dagdeel.")],
  rel=["groepenkast-uitbreiden","storingen"]),
 dict(slug="stroomstoring-wat-te-doen", cat="Storingen", t="Stroomstoring in huis: wat kunt u zelf doen?",
  d="Geen stroom in huis of in een deel van het huis? Zo checkt u of het aan uw installatie of aan het net ligt, en wanneer u een elektricien belt.",
  intro="Geen stroom? Met een paar checks weet u snel of het aan uw installatie ligt of aan het net van de netbeheerder.",
  secs=[("Ligt het aan het net of aan uw huis?",["Kijk of de buren ook zonder stroom zitten. Is de hele straat donker, dan is het een storing van de netbeheerder. Kijk op de website van uw netbeheerder of de storing al bekend is."]),
       ("Kijk in de groepenkast",[("ul",["Staat de hoofdschakelaar aan?","Staat er een aardlekschakelaar of groep omlaag?","Zet hem weer aan. Slaat hij direct terug, haal dan de stekkers eruit op die groep."])]),
       ("Wanneer belt u ons?",["Als het alleen bij u is en u de oorzaak niet vindt, als iets direct terugslaat of als u een brandlucht ruikt. Onze storingsdienst is 24/7 bereikbaar."])],
  faq=[("Wie is mijn netbeheerder?","In de provincie Utrecht meestal Stedin, in delen van Gelderland Liander."),("Komen jullie ook 's nachts?","Ja, onze storingsdienst is dag en nacht bereikbaar.")],
  rel=["storingen","groepenkast-vervangen"]),
 dict(slug="salderen-stopt-thuisbatterij", cat="Duurzaam", t="Salderen stopt in 2027: is een thuisbatterij slim?",
  d="De salderingsregeling stopt per 1 januari 2027. Wat betekent dat voor uw zonnepanelen en wanneer kan een thuisbatterij lonen?",
  intro="Per 1 januari 2027 stopt de salderingsregeling. Wie zonnepanelen heeft, kan de stroom die hij teruglevert dan niet meer wegstrepen tegen de stroom die hij afneemt.",
  secs=[("Wat verandert er?",["Zonder salderen krijgt u voor teruggeleverde stroom een lagere vergoeding dan u betaalt voor stroom uit het net. Hoe meer u zelf gebruikt van uw eigen zonnestroom, hoe gunstiger."]),
       ("Wat doet een thuisbatterij?",["Een thuisbatterij slaat overdag zonnestroom op, zodat u die 's avonds zelf gebruikt. Of dat loont, hangt af van uw verbruik, het aantal panelen en uw energiecontract."]),
       ("Wat komt erbij kijken in de meterkast?",["Een thuisbatterij krijgt een eigen groep in de groepenkast. Soms moet de kast worden uitgebreid. Wij kijken wat er nodig is en rekenen samen met u uit of opslag voor u zinvol is."])],
  faq=[("Wanneer stopt salderen?","Per 1 januari 2027."),("Moet ik direct een batterij kopen?","Niet per se. Laat eerst uitrekenen of het voor uw situatie loont.")],
  rel=["thuisbatterij","3-fase-aansluiting"]),
]

def get(g):
    ic, shell, TEL, TELH, URL = g["ic"], g["shell"], g["TEL"], g["TELH"], g["URL"]
    import diensten
    TITLES = dict(diensten.TITLES); TITLES.update({"storingen":"Storingsdienst 24/7","keukeninstallatie":"Keuken voorbereiden","leidingschema":"Leidingschema"})
    sid = lambda h: re.sub(r"[^a-z0-9]+","-",h.lower()).strip("-")[:50]
    def blk(b):
        if isinstance(b, tuple): return "<ul>"+"".join(f"<li>{x}</li>" for x in b[1])+"</ul>"
        return f"<p>{b}</p>"
    def cta():
        return f'<section class="x-cta"><div class="c"><h2>Hulp nodig van een elektricien?</h2><div class="x-cta-b"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="x-cta-tel" href="tel:{TELH}">{ic("phone")} {TEL}</a></div></div></section>'
    def card(a):
        return f'<a class="x-card kb-c" href="kennisbank-{a["slug"]}.html"><span class="pj-tag">{a["cat"]}</span><span class="x-card-t"><b>{a["t"]}</b><small>{a["d"][:110]}…</small></span>{ic("arrow")}</a>'

    def index():
        cats = sorted({a["cat"] for a in A})
        fil = '<button class="pj-f on" data-f="">Alles</button>' + "".join(f'<button class="pj-f" data-f="{c}">{c}</button>' for c in cats)
        cards = "".join(card(a).replace('class="x-card kb-c"', f'class="x-card kb-c pj" data-c="{a["cat"]}"') for a in A)
        main = f'''
<section class="lo-hero"><div class="c">
<nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Kennisbank</span></nav>
<h1>Kennisbank</h1>
<p class="lo-lead">Antwoorden op de vragen die wij het vaakst krijgen: over storingen, de groepenkast, uw keuken en duurzame energie.</p>
</div></section>
<section class="x-sec x-sec--tight"><div class="c">
<div class="pj-fs" role="group" aria-label="Filter artikelen">{fil}</div>
<div class="x-cards x-cards--3" id="pjg">{cards}</div>
</div></section>
{cta()}'''
        ld = json.dumps({"@context":"https://schema.org","@type":"CollectionPage","name":"Kennisbank Van Asch Elektrotechniek","url":URL+"/kennisbank.html",
              "hasPart":[{"@type":"Article","headline":a["t"],"url":URL+"/kennisbank-"+a["slug"]+".html"} for a in A]},ensure_ascii=False)
        return shell("Kennisbank elektra | Antwoorden van uw elektricien | Van Asch","Antwoorden van Van Asch Elektrotechniek op veelgestelde vragen over storingen, de groepenkast, keukens, 3-fase en thuisbatterijen.","kennisbank.html",main,ld,"","page-kb")

    def art(a):
        toc = "".join(f'<li><a href="#{sid(h)}">{h}</a></li>' for h,_ in a["secs"])
        body = "".join(f'<h2 id="{sid(h)}">{h}</h2>'+"".join(blk(b) for b in bs) for h,bs in a["secs"])
        faq = "".join(f'<details><summary>{q}</summary><p>{x}</p></details>' for q,x in a["faq"])
        rel = "".join(f'<a class="x-row" href="{r}.html"><b>{TITLES.get(r,r)}</b><span></span>{ic("arrow")}</a>' for r in a["rel"])
        ml = [o for o in A if o is not a and o["cat"]==a["cat"]]
        ml += [o for o in A if o is not a and o not in ml]
        more = "".join(card(o) for o in ml[:3])
        main = f'''
<section class="lo-hero"><div class="c">
<nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <a href="kennisbank.html">Kennisbank</a> / <span>{a["cat"]}</span></nav>
<span class="pj-tag">{a["cat"]}</span>
<h1>{a["t"]}</h1>
<p class="lo-lead">{a["intro"]}</p>
</div></section>
<section class="x-sec x-sec--tight lf"><div class="c lf-g">
<aside class="lf-toc"><p>In dit artikel</p><ol>{toc}</ol><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a></aside>
<article class="lf-a">{body}
<h2>Veelgestelde vragen</h2><div class="x-faq">{faq}</div>
<div class="kb-rel"><p class="mm-h">Lees ook over onze diensten</p><div class="x-rows x-rows--1">{rel}</div></div>
</article></div></section>
<section class="x-sec x-sec--stone"><div class="c"><div class="x-head"><h2>Meer uit de kennisbank</h2><a class="x-headlink" href="kennisbank.html">Alle artikelen {ic("arrow")}</a></div><div class="x-cards x-cards--3">{more}</div></div></section>
{cta()}'''
        ld = json.dumps({"@context":"https://schema.org","@graph":[
            {"@type":"Article","headline":a["t"],"description":a["d"],"inLanguage":"nl-NL","author":{"@id":URL+"/#org"},"publisher":{"@id":URL+"/#org"},"mainEntityOfPage":URL+"/kennisbank-"+a["slug"]+".html"},
            {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in a["faq"]]},
            {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":URL+"/"},{"@type":"ListItem","position":2,"name":"Kennisbank","item":URL+"/kennisbank.html"},{"@type":"ListItem","position":3,"name":a["t"],"item":URL+"/kennisbank-"+a["slug"]+".html"}]}]},ensure_ascii=False)
        title = a["t"] if len(a["t"]) <= 56 else a["t"].split(":")[0]
        return shell(f"{title} | Van Asch", a["d"], "kennisbank-"+a["slug"]+".html", main, ld, "", "page-kba")

    out = {"kennisbank.html": index}
    for a in A: out["kennisbank-"+a["slug"]+".html"] = (lambda a=a: art(a))
    return out
