"""Uitgebreide SEO-teksten per dienstpagina. Per slug: lijst secties (kop, blokken) + extra FAQ.
Blok = str (alinea) of ("ul", [items]) of ("tip", tekst)."""

LONG = {}
EXTRA_FAQ = {}

# ---------------------------------------------------------------- groepenkast vervangen
LONG["groepenkast-vervangen"] = [
 ("Wat is het verschil tussen meterkast en groepenkast?", [
  "In de volksmond heet het allemaal de meterkast. Technisch gezien is de meterkast de ruimte waar de aansluiting van de netbeheerder binnenkomt: de hoofdkabel, de hoofdzekering en de elektriciteitsmeter. Die onderdelen zijn van de netbeheerder en daar werken wij niet aan.",
  "De groepenkast hangt daarnaast en is van u. Daarin zit de hoofdschakelaar, de aardlekbeveiliging en de groepen die de stroom verdelen over uw woning. Als wij het over vervangen hebben, gaat het om die groepenkast."]),
 ("Wanneer moet u de groepenkast vervangen?", [
  "Een groepenkast gaat tientallen jaren mee, maar de eisen en het verbruik in huis veranderen. Herkent u een van deze situaties, dan is vervangen meestal de beste keuze:",
  ("ul", ["Er zitten nog draaistoppen (smeltzekeringen) in de kast.",
          "Er is geen aardlekschakelaar, of maar één voor de hele woning.",
          "Er hangen meer dan vier groepen achter één aardlekschakelaar.",
          "De kast heeft geen hoofdschakelaar.",
          "Er is geen ruimte voor extra groepen, terwijl er een inductiekookplaat, warmtepomp, thuisbatterij of laadpaal bij komt.",
          "U ziet verkleuring, ruikt een brandlucht of de kast wordt warm."]),
  "Twijfelt u? Met de gratis meterkast-check ziet u in één minuut hoe uw kast ervoor staat. U kunt ons ook een foto sturen; dan kijken wij mee."]),
 ("Waarom een aardlekautomaat per groep?", [
  "In oudere kasten valt bij een lekstroom de hele aardlekschakelaar uit, en daarmee vaak de helft van het huis. In een moderne kast krijgt elke groep een eigen aardlekautomaat. Gaat er iets mis met de wasmachine, dan valt alleen die groep uit. De koelkast, de verwarming en het licht blijven gewoon werken.",
  "Ook zoeken naar de oorzaak gaat dan veel sneller: u ziet direct welke groep het probleem geeft."]),
 ("Hoeveel groepen heeft u nodig?", [
  "Dat hangt af van de grootte van de woning en de apparaten. Als richtlijn:",
  ("ul", ["Verlichting en stopcontacten: verdeeld over meerdere groepen per verdieping.",
          "Een eigen groep voor de wasmachine, de droger, de vaatwasser, de oven en de kokendwaterkraan.",
          "Een kookgroep (vaak met perilex) voor de inductiekookplaat.",
          "Eigen groepen voor een warmtepomp, thuisbatterij, zonnepanelen of laadpaal.",
          "Een paar vrije plekken voor later."]),
  "Wij houden bij het vervangen altijd ruimte vrij, zodat u niet over een paar jaar opnieuw moet uitbreiden."]),
 ("1-fase of 3-fase?", [
  "De meeste woningen hebben een 1-fase aansluiting. Daarop kunt u prima een moderne groepenkast laten plaatsen. Komen er veel grote verbruikers bij, zoals inductie, een warmtepomp en een laadpaal, dan is een 3-fase aansluiting vaak verstandiger. Die vraagt u aan bij de netbeheerder; in de provincie Utrecht is dat meestal Stedin, in Nijkerk en de Gelderse Vallei vaak Liander.",
  "Wij adviseren welke aansluiting bij uw plannen past en plaatsen een groepenkast die daarop is voorbereid."]),
 ("Wat bepaalt de prijs van een nieuwe groepenkast?", [
  "Wij noemen op de website geen vaste bedragen, omdat elke situatie anders is. U krijgt altijd een vaste prijs vooraf. De prijs hangt vooral af van:",
  ("ul", ["Het aantal groepen en aardlekautomaten.",
          "1-fase of 3-fase.",
          "De staat van de bestaande bedrading: is er aarde, zijn de draden goed?",
          "Extra groepen die direct worden aangelegd, zoals een kookgroep.",
          "De bereikbaarheid van de meterkast."]),
  "Stuur ons een foto van uw open meterkast, dan kunnen wij vaak al een prijs geven zonder langs te komen."]),
 ("Zo verloopt het vervangen", [
  "Op de afgesproken dag schakelen wij de stroom uit en vervangen wij de kast. Bestaande groepen worden opnieuw aangesloten en gelabeld. Daarna meten wij de installatie door: werkt elke aardlekautomaat, is de aarding in orde en zijn de groepen goed belast.",
  "U zit een deel van de dag zonder stroom. Wij spreken vooraf af hoe laat dat is, zodat u daar rekening mee kunt houden. Meestal is alles in één werkdag klaar. U krijgt een actueel groepenschema in de kast."]),
 ("Groepenkast vervangen in Amersfoort en Midden-Nederland", [
  "Wij vervangen groepenkasten in heel Midden-Nederland, van Amersfoort, Leusden en Soest tot Utrecht, Zeist, Nieuwegein en Veenendaal. In oudere wijken zoals het Bergkwartier, Batau of Doorslag komen wij nog veel kasten met draaistoppen tegen. In nieuwere wijken gaat het vaker om uitbreiden voor een warmtepomp of thuisbatterij."]),
]
EXTRA_FAQ["groepenkast-vervangen"] = [
 ("Moet de netbeheerder erbij komen?","Voor het vervangen van de groepenkast niet. Alleen als u de aansluiting wilt verzwaren of verplaatsen, regelt de netbeheerder dat deel."),
 ("Is een stoppenkast gevaarlijk?","Een kast met draaistoppen beschermt minder goed tegen brand en elektrische schokken, omdat er vaak geen aardlekbeveiliging is. Vervangen is aan te raden."),
 ("Hoe lang gaat een nieuwe groepenkast mee?","Een goed geïnstalleerde groepenkast gaat tientallen jaren mee. Wij houden ruimte vrij, zodat u later kunt uitbreiden."),
 ("Kan ik de meterkast laten verplaatsen?","De groepenkast kunnen wij verplaatsen. Moet ook de aansluiting van de netbeheerder mee, dan vraagt u dat bij hen aan. Wij helpen u daarbij."),
]

# ---------------------------------------------------------------- inductiekookplaat aansluiten
LONG["inductiekookplaat-aansluiten"] = [
 ("Wat is er nodig om een inductiekookplaat aan te sluiten?", [
  "Een inductiekookplaat werkt niet op een gewoon stopcontact. Hij heeft een eigen kookgroep nodig in de groepenkast, en meestal een perilex-aansluiting achter of onder de kookplaat. Daarnaast moet uw aansluiting genoeg vermogen kunnen leveren voor de kookplaat en de andere apparaten in huis.",
  "Wij kijken eerst wat er in uw meterkast zit, welke kookplaat u kiest en welke aansluiting de fabrikant voorschrijft."]),
 ("Wat is een perilex-aansluiting?", [
  "Een perilex is een speciale contactdoos en stekker met vijf polen, bedoeld voor kookplaten en andere zware apparaten. Hij kan worden aangesloten op twee of drie fasen. De meeste inductiekookplaten worden op twee groepen aangesloten, zodat de kookzones over die groepen worden verdeeld.",
  "Sommige kookplaten worden niet met een stekker maar vast aangesloten in een aansluitdoos. Wij volgen altijd het voorschrift van de fabrikant."]),
 ("Kan inductie op een 1-fase aansluiting?", [
  "Vaak wel. Ook op een 1-fase aansluiting kunnen wij een kookgroep met twee groepen aanleggen. Wel moet de totale aansluiting het verbruik aankunnen, zeker als u tegelijk kookt, de oven aan heeft en de vaatwasser draait.",
  "Komen er nog meer grote verbruikers bij, zoals een warmtepomp of laadpaal, dan adviseren wij vaak een 3-fase aansluiting. Die vraagt u aan bij de netbeheerder. Wij rekenen samen met u uit wat verstandig is."]),
 ("Van gas naar inductie: wat komt erbij kijken?", [
  "Stapt u over van gas, dan komt er een nieuwe kookgroep bij en wordt de gasleiding naar het oude kooktoestel veilig afgedopt. Vaak is er in een oudere groepenkast geen ruimte meer voor extra groepen. Dan breiden wij de kast uit of vervangen wij hem.",
  ("ul", ["Kookgroep met perilex aanleggen.",
          "Gasleiding naar de kookplaat afdoppen.",
          "Groepenkast uitbreiden of vervangen als dat nodig is.",
          "Alles doormeten en opleveren volgens NEN 1010."])]),
 ("Inductie in een nieuwe keuken", [
  "Komt de kookplaat in een nieuwe keuken, dan nemen wij de kookgroep mee in de complete keukenvoorbereiding. De keukenzaak levert een leidingschema met de plek van de perilex. Wij leggen de leiding op de juiste hoogte aan, samen met de groepen voor oven, vaatwasser en kokendwaterkraan. Met de keuken-check ziet u vooraf hoeveel groepen uw keuken nodig heeft."]),
 ("Wat bepaalt de prijs?", [
  "Wij werken met een vaste prijs vooraf. De prijs hangt af van:",
  ("ul", ["Is er nog ruimte in de groepenkast, of moet die worden uitgebreid of vervangen?",
          "De afstand tussen meterkast en kookplaat en hoe de leiding kan lopen.",
          "1-fase of 3-fase.",
          "Of er een gasleiding moet worden afgedopt."]),
  "Stuur een foto van uw meterkast en de plek van de kookplaat mee met uw aanvraag, dan geven wij snel een prijs."]),
]
EXTRA_FAQ["inductiekookplaat-aansluiten"] = [
 ("Kan ik de kookplaat zelf aansluiten?","Het aanleggen van een kookgroep is werk voor een erkend installateur. Een verkeerde aansluiting kan de kookplaat beschadigen of brand veroorzaken, en kan gevolgen hebben voor uw garantie."),
 ("Hoe lang duurt het aanleggen van een kookgroep?","Meestal een paar uur. Moet de groepenkast worden uitgebreid of vervangen, dan is het vaak in één werkdag klaar."),
 ("Wat is het verschil tussen 2-fase en 3-fase perilex?","Bij 2-fase wordt de kookplaat over twee groepen verdeeld, bij 3-fase over drie. Welke u nodig heeft, staat in het voorschrift van de kookplaat en hangt af van uw aansluiting."),
 ("Werken jullie samen met mijn keukenleverancier?","Ja. Wij werken volgens het leidingschema van de keukenzaak en stemmen de planning af op de leverdatum."),
]

# ---------------------------------------------------------------- groepenkast uitbreiden
LONG["groepenkast-uitbreiden"] = [
 ("Wanneer is een extra groep nodig?", [
  "Een groep is een eigen stroomkring vanuit de groepenkast. Zware apparaten horen op een eigen groep, zodat de zekering niet steeds afslaat en de bedrading niet te warm wordt. Een extra groep is nodig bij:",
  ("ul", ["Een vaatwasser, oven of kokendwaterkraan in de keuken.",
          "Een wasmachine en droger die tegelijk draaien.",
          "Een inductiekookplaat (kookgroep).",
          "Een warmtepomp, airco of elektrische boiler.",
          "Een thuisbatterij, zonnepanelen of laadpaal.",
          "Een schuur, tuinhuis of werkplaats."])]),
 ("Uitbreiden of vervangen?", [
  "Is uw groepenkast nog in goede staat en is er ruimte, dan plaatsen wij de extra groep in de bestaande kast. Is de kast vol, dan kan er soms een uitbreidingskast naast. Zitten er nog draaistoppen in, is er te weinig aardlekbeveiliging of is de kast erg oud, dan is vervangen vaak goedkoper en veiliger op de lange termijn.",
  "Wij geven eerlijk advies: niet vervangen als uitbreiden prima kan."]),
 ("Hoe gaat het aanleggen van een extra groep?", [
  "Wij plaatsen een nieuwe aardlekautomaat in de groepenkast en trekken een nieuwe leiding naar de plek waar het apparaat komt. Waar het kan, gaat de leiding door bestaande buizen. Anders frezen wij een sleuf of werken wij de leiding netjes weg in een kabelgoot.",
  "Na afloop meten wij de groep door en passen wij het groepenschema aan."]),
 ("Wat bepaalt de prijs?", [
  "U krijgt een vaste prijs vooraf. Die hangt af van het aantal groepen, de afstand tot de meterkast, de route van de leiding en of de kast moet worden uitgebreid. Een foto van de open meterkast helpt ons om snel een prijs te maken."]),
 ("Groepen bijplaatsen in Midden-Nederland", [
  "Wij plaatsen extra groepen in heel Midden-Nederland. In nieuwere wijken in Amersfoort, Houten-Zuid of Vathorst is de kast vaak modern maar vol. In oudere wijken combineren wij uitbreiden vaak met het vervangen van de kast."]),
]
EXTRA_FAQ["groepenkast-uitbreiden"] = [
 ("Hoeveel groepen kunnen er in mijn kast?","Dat hangt af van de kast en de hoofdzekering. Wij kijken of er ruimte is en of de aansluiting het extra verbruik aankan."),
 ("Mag een vaatwasser op een gewone groep?","Fabrikanten schrijven vaak een eigen groep voor. Zo voorkomt u dat de groep afslaat als ook andere apparaten aan staan."),
 ("Is het werk in één dag klaar?","Een of twee extra groepen zijn meestal binnen een dagdeel geplaatst."),
]

# ---------------------------------------------------------------- 3-fase aansluiting
LONG["3-fase-aansluiting"] = [
 ("Wat is een 3-fase aansluiting?", [
  "Bij een 1-fase aansluiting komt de stroom over één fase uw woning binnen. Bij een 3-fase aansluiting zijn dat er drie. Daardoor kunt u meer vermogen tegelijk gebruiken en kunnen zware apparaten over de fasen worden verdeeld. Het wordt ook wel krachtstroom genoemd.",
  "Op de elektriciteitsmeter of het typeplaatje ziet u welke aansluiting u heeft: 3x230V of 3x25A betekent 3-fase, 230V of 1x35A betekent 1-fase."]),
 ("Wanneer is 3-fase verstandig?", [
  ("ul", ["U kookt op inductie en heeft ook een warmtepomp.",
          "Er komt een laadpaal die sneller moet laden.",
          "U plaatst een thuisbatterij of veel zonnepanelen.",
          "U heeft een werkplaats met zware machines.",
          "De hoofdzekering slaat af als meerdere apparaten tegelijk aan staan."]),
  "Niet elke woning heeft 3-fase nodig. Wij rekenen samen met u uit wat uw apparaten vragen, nu en straks."]),
 ("Hoe regelt u een 3-fase aansluiting?", [
  "De aansluiting zelf is van de netbeheerder. U vraagt het verzwaren aan bij de netbeheerder in uw regio; in de provincie Utrecht is dat meestal Stedin, in delen van Gelderland Liander. De netbeheerder past de aansluiting en de meter aan.",
  "Wij zorgen voor de rest: een groepenkast die geschikt is voor 3-fase, het verdelen van de groepen over de fasen en het aanleggen van krachtgroepen voor bijvoorbeeld de kookplaat, warmtepomp of laadpaal. Wij stemmen de planning af, zodat u zo kort mogelijk zonder stroom zit."]),
 ("Krachtstroom voor bedrijven en werkplaatsen", [
  "In bedrijfspanden, werkplaatsen en schuren is krachtstroom vaak nodig voor machines, compressoren of laadpunten. Wij leggen krachtgroepen en CEE-contactdozen aan en zorgen dat alles veilig is beveiligd en gekeurd volgens NEN 1010 en NEN 3140."]),
]
EXTRA_FAQ["3-fase-aansluiting"] = [
 ("Wat kost het verzwaren bij de netbeheerder?","De kosten van de netbeheerder zelf vindt u op hun website. Wij geven u een vaste prijs voor het werk aan uw groepenkast en installatie."),
 ("Moet mijn groepenkast vervangen bij 3-fase?","Niet altijd. Is de kast geschikt en is er ruimte, dan kan hij blijven. Een oude kast vervangen wij meestal tegelijk."),
 ("Hoe zie ik of ik al 3-fase heb?","Kijk op de meter of het typeplaatje: 3x230V of 3x25A betekent 3-fase."),
]

# ---------------------------------------------------------------- elektra bij verbouwing
LONG["elektrotechnische-installaties"] = [
 ("Elektra regelen bij een verbouwing", [
  "Bij een verbouwing liggen muren, vloeren en plafonds open. Dat is hét moment om de elektra goed te regelen: extra stopcontacten op logische plekken, verlichting met de juiste schakelaars en voldoende groepen voor nieuwe apparaten. Achteraf aanpassen is duurder en geeft meer rommel."]),
 ("Herbedraden van een oudere woning", [
  "In woningen van vóór de jaren 70 ligt vaak nog bedrading zonder aarde, of zijn leidingen in de loop der jaren aangepast en verlengd. Wij meten de installatie door en adviseren of herbedraden nodig is. Bij herbedraden trekken wij nieuwe draden door bestaande buizen waar dat kan, zodat er zo min mogelijk gefreesd hoeft te worden."]),
 ("Stopcontacten, verlichting en netwerk", [
  ("ul", ["Stopcontacten bijplaatsen of verplaatsen, ook met USB.",
          "Verlichting binnen en buiten, met dimmers, schakelaars of sensoren.",
          "Netwerkkabels naar werkplek, tv en wifi-punten.",
          "Buitenstopcontacten en tuinverlichting op een eigen groep."])]),
 ("Samenwerken met uw aannemer", [
  "Wij stemmen af met de aannemer, stukadoor en andere vakmensen, zodat de elektra klaar is op het juiste moment. Na afloop meten wij alles door volgens NEN 1010 en krijgt u een actueel groepenschema."]),
]

# ---------------------------------------------------------------- bedrijfsinstallaties
LONG["bedrijfsinstallaties"] = [
 ("Elektrotechnisch installatiebedrijf voor uw bedrijfspand", [
  "Van een nieuwe bedrijfsunit tot de verbouwing van een kantoor, winkel of praktijk: wij leggen de complete elektrotechnische installatie aan. Verdeelkasten, krachtgroepen, verlichting, data en noodverlichting, afgestemd op hoe u het pand gebruikt.",
  "U heeft één aanspreekpunt, van de eerste opname tot de oplevering met tekeningen en meetrapport. Na de oplevering blijven wij bereikbaar voor onderhoud, uitbreidingen en storingen."]),
 ("Wat wij aanleggen en onderhouden", [
  ("ul", ["Hoofdverdeler en onderverdeelkasten, ook bij uitbreiding van een bestaand pand",
          "Krachtstroom voor machines, compressoren, liften en keukens",
          "LED-verlichting, noodverlichting en buitenverlichting",
          "Data- en netwerkbekabeling, wifi-punten en camera's",
          "Aansluitingen voor zonnepanelen, energieopslag en laadpleinen",
          "Periodieke inspectie volgens NEN 3140, met rapport en herstel"])]),
 ("Utiliteitsbouw en renovatie van bedrijfspanden", [
  "Bij nieuwbouw en renovatie in de utiliteitsbouw werken wij volgens tekening en bouwplanning. Wij stemmen af met de aannemer en de andere installateurs, zodat leidingen op tijd in vloer en wand liggen en er geen werk dubbel gebeurt.",
  "Bij renovatie van een bestaand pand inventariseren wij eerst de huidige installatie. Wat nog goed is, blijft; wat niet voldoet, vervangen wij. Zo voorkomt u onnodige kosten en weet u precies waar u aan toe bent."]),
 ("Werken terwijl uw bedrijf doordraait", [
  "Een bedrijf kan niet dagen stilliggen. Daarom plannen wij werk in fasen en, als dat nodig is, vroeg in de ochtend, 's avonds of in het weekend. Spanningsloos werken stemmen wij vooraf af, zodat u weet wanneer welk deel even geen stroom heeft."]),
 ("Elektrificatie van uw pand", [
  "Steeds meer bedrijven stappen over van gas naar elektrisch: een warmtepomp, elektrisch koken, laadpalen voor het wagenpark of energieopslag bij zonnepanelen. Dat vraagt vaak meer van de aansluiting en de verdeelkast.",
  "Wij brengen in kaart wat uw installatie nu aankan, wat er nodig is en in welke volgorde. Laadpalen en laadpleinen regelen wij samen met ons zusterbedrijf Laadpuntsnel."]),
 ("Veilig en volgens de regels", [
  "Als werkgever moet u kunnen aantonen dat de elektrische installatie veilig is. Wij werken volgens NEN 1010 bij aanleg en voeren NEN 3140-inspecties uit voor de periodieke controle. U krijgt een duidelijk rapport met eventuele herstelpunten, en die herstellen wij op verzoek direct."]),
 ("Storingen en onderhoud", [
  "Bij een storing wilt u snel weer verder. Onze storingsdienst is 24/7 bereikbaar. Met een vast aanspreekpunt dat uw installatie kent, is de oorzaak sneller gevonden. Met een onderhoudsafspraak plannen wij controles vooruit en voorkomt u storingen."]),
]

LONG["nieuwbouw-renovatie"] = [
 ("Elektrotechnisch partner voor aannemers", [
  "Voor aannemers en bouwbedrijven verzorgen wij de complete elektrotechnische installatie, als vaste onderaannemer voor de elektra. U levert de tekening en de planning; wij zorgen dat de leidingen op tijd liggen en dat de installatie bij oplevering klaar en doorgemeten is.",
  "U heeft één aanspreekpunt voor de elektra, dat de bouwvergaderingen kent en weet wat er op de bouw speelt. Wij stemmen af met de andere partijen, zodat de elektra nooit de reden is dat het werk stilligt."]),
 ("Van tekening tot oplevering", [
  ("ul", ["Tekening en bestek doornemen, met vragen en voorstellen waar het beter of goedkoper kan",
          "Leidingen en dozen in de breedplaatvloer, de wanden en het plafond, op het juiste moment in de bouwplanning",
          "Meterkast en aanvraag van de aansluiting bij de netbeheerder",
          "Bekabeling, groepenkast en afmontage van schakelmateriaal en verlichting",
          "Doormeten en opleveren volgens NEN 1010, met groepenschema, tekeningen en meetrapport"])]),
 ("Elektrotechnische installaties in nieuwbouw", [
  "Bij nieuwbouw ligt een groot deel van de elektra al in de ruwbouw: leidingen in de vloer voordat er gestort wordt, en dozen in de wanden voordat er gestuct wordt. Wij zorgen dat dat op tijd en volgens tekening gebeurt, zodat er later geen sleuven gefreesd hoeven te worden.",
  "Nieuwbouwwoningen krijgen standaard een groepenkast die is voorbereid op inductie, een warmtepomp, zonnepanelen en een laadpaal."]),
 ("Elektra bij renovatie en transformatie", [
  "Bij renovatie van woningen, appartementen of bedrijfspanden begint het met een goede opname van de bestaande installatie. Wij geven aan wat kan blijven, wat vervangen moet en wat dat betekent voor de planning. Bij transformatie, zoals kantoor naar appartementen, ontwerpen wij de nieuwe indeling van meterkasten en tussenmeters."]),
 ("Ook voor particulieren", [
  "Bouwt u zelf, of laat u een aanbouw, opbouw of zolder maken? Ook dan verzorgen wij de elektra, in overleg met uw aannemer of rechtstreeks met u."]),
]

LONG["beheer-onderhoud"] = [
 ("Elektrotechniek voor VvE's", [
  "In een appartementengebouw is de VvE verantwoordelijk voor de installatie in de gemeenschappelijke ruimtes: meterruimtes, trappenhuizen, bergingen, de lift, de parkeergarage en de buitenverlichting. Wij zijn het vaste aanspreekpunt voor die installatie.",
  "Wij controleren de installatie periodiek, lossen storingen op en adviseren over vervanging en verduurzaming. U krijgt een duidelijk overzicht dat u in de ledenvergadering kunt gebruiken."]),
 ("Wat wij voor VvE's doen", [
  ("ul", ["Onderhoud en inspectie van meterruimtes, verdeelkasten en tussenmeters",
          "Verlichting in trappenhuizen, gangen en parkeergarage, vaak met sensoren of LED",
          "Noodverlichting controleren en vervangen",
          "Storingen in gemeenschappelijke ruimtes oplossen, 24/7 bereikbaar",
          "Advies over elektrificatie: laadpalen voor bewoners (via Laadpuntsnel), zonnepanelen en een zwaardere aansluiting",
          "Meerjarenplanning voor de elektrotechnische installatie"])]),
 ("Elektrotechnisch onderhoud voor vastgoedbeheerders", [
  "Voor vastgoedbeheerders en verhuurders onderhouden wij de installaties van woningen en bedrijfspanden. Bij een mutatie controleren wij de installatie voordat de nieuwe huurder erin trekt, en bij storingen zijn wij snel ter plaatse.",
  "U meldt het via één nummer of e-mailadres. Na afloop krijgt u een korte rapportage met foto's van wat er is gedaan."]),
 ("Onderhoud voor bedrijven", [
  "Voor bedrijven combineren wij periodiek onderhoud met de NEN 3140-inspectie. Zo weet u dat de installatie veilig is, kunt u dat aantonen aan de verzekeraar en voorkomt u storingen."]),
 ("Waarom een vast aanspreekpunt?", [
  "Een monteur die uw installatie al kent, vindt een storing sneller en weet welke onderdelen er nodig zijn. Dat scheelt tijd en kosten, en de bewoners of medewerkers merken er zo min mogelijk van."]),
]

# ---------------------------------------------------------------- NEN 3140
LONG["nen-3140-inspectie"] = [
 ("Wat is een NEN 3140-inspectie?", [
  "NEN 3140 is de norm voor het veilig gebruiken en beheren van elektrische installaties en arbeidsmiddelen in bedrijven. Bij een inspectie controleren wij de vaste installatie en, als u dat wilt, ook de elektrische arbeidsmiddelen zoals verlengsnoeren en gereedschap."]),
 ("Is een inspectie verplicht?", [
  "Werkgevers moeten volgens de Arbowet zorgen voor een veilige werkplek, ook als het gaat om elektriciteit. Een periodieke inspectie volgens NEN 3140 is de gangbare manier om dat aan te tonen. Ook verzekeraars vragen er vaak om."]),
 ("Hoe gaat de inspectie?", [
  ("ul", ["Visuele controle van verdeelkasten, leidingen en aansluitingen.",
          "Metingen van isolatie, aarding en aardlekbeveiliging.",
          "Rapport met bevindingen en herstelpunten.",
          "Op verzoek herstellen wij de punten direct."])]),
]


def html(slug, ic):
    secs = LONG.get(slug)
    if not secs: return ""
    def blk(b):
        if isinstance(b, tuple) and b[0] == "ul":
            return "<ul>" + "".join(f"<li>{x}</li>" for x in b[1]) + "</ul>"
        if isinstance(b, tuple) and b[0] == "tip":
            return f'<p class="lf-tip">{b[1]}</p>'
        return f"<p>{b}</p>"
    import re
    def sid(h): return re.sub(r"[^a-z0-9]+", "-", h.lower()).strip("-")[:50]
    toc = "".join(f'<li><a href="#{sid(h)}">{h}</a></li>' for h, _ in secs)
    body = "".join(f'<h2 id="{sid(h)}">{h}</h2>' + "".join(blk(b) for b in bs) for h, bs in secs)
    return f'''<section class="x-sec lf"><div class="c lf-g">
<aside class="lf-toc"><p>Op deze pagina</p><ol>{toc}</ol><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a></aside>
<article class="lf-a">{body}</article>
</div></section>'''
