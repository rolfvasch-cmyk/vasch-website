"""Landingspagina's per dienst (opzet zoals Laadpuntsnel)."""
import json

D = [
 dict(slug="groepenkast-vervangen", key="groepenkast", eb="Groepenkast vervangen", h1="Meterkast of groepenkast vervangen in Amersfoort en omgeving",
  title="Groepenkast vervangen Amersfoort | Vaste prijs, meestal in 1 dag | Van Asch",
  desc="Groepenkast vervangen of uitbreiden in Amersfoort en omgeving. Nieuwe kast met aardlekautomaten, volgens NEN 1010, meestal in één dag. Vaste prijs vooraf.",
  sub="Een nieuwe groepenkast met aardlekautomaten, gelabelde groepen en ruimte voor uitbreiding. Meestal in één dag geplaatst, volgens NEN 1010 en met een vaste prijs vooraf.",
  img="groepenkast-abb.jpg", pos="50% 30%",
  why_h="Wanneer is vervangen verstandig?",
  why="Een groepenkast gaat lang mee, maar de eisen veranderen. Oudere kasten hebben vaak te weinig aardlekbeveiliging en geen ruimte voor nieuwe groepen. Herkent u een van deze punten, dan is vervangen meestal de beste keuze.",
  signs=["Er zitten nog draaistoppen (smeltzekeringen) in","Er is geen of maar één aardlekschakelaar","Er is geen hoofdschakelaar","Er is geen ruimte voor een extra groep","U gaat koken op inductie of plaatst een warmtepomp","Er slaat regelmatig iets af"],
  steps=[("Opname of foto","Wij bekijken uw meterkast ter plaatse of aan de hand van een foto en bespreken wat erbij moet komen."),("Vaste prijs","U ontvangt een offerte met precies welke kast, welke groepen en welke werkzaamheden."),("Vervangen","Op de afgesproken dag plaatsen wij de nieuwe kast. U zit zo kort mogelijk zonder stroom."),("Meten en uitleggen","Elke groep wordt gelabeld en doorgemeten. Wij leggen uit wat waar zit.")],
  info=[("Aardlekautomaten","In een moderne kast heeft elke groep een eigen aardlekautomaat, of zijn de groepen verdeeld over meerdere aardlekschakelaars. Valt er één groep uit, dan blijft de rest werken."),("Ruimte voor later","Wij houden plek vrij voor een kookgroep, warmtepomp, laadpaal of thuisbatterij, zodat u later niet opnieuw hoeft te verbouwen."),("1-fase of 3-fase","Heeft u veel vermogen nodig, dan kan een 3-fase kast verstandig zijn. Het verzwaren van de aansluiting vraagt u aan bij de netbeheerder; wij adviseren wat u nodig heeft.")],
  faq=[("Hoe lang duurt het vervangen van een groepenkast?","Meestal één werkdag. U zit een deel van die dag zonder stroom; dat plannen wij vooraf met u."),("Kan mijn groepenkast ook uitgebreid worden?","Soms wel: als de kast nog goed is en er ruimte is, plaatsen wij extra groepen. Is de kast oud of vol, dan is vervangen vaak voordeliger."),("Moet de netbeheerder erbij komen?","Voor het vervangen van de groepenkast niet. Alleen als uw aansluiting zwaarder moet, bijvoorbeeld naar 3-fase, loopt dat via de netbeheerder."),("Wat kost een nieuwe groepenkast?","Dat hangt af van het aantal groepen en wat erbij komt. U krijgt altijd een vaste prijs vooraf.")],
  rel=["inductiekookplaat-aansluiten","storingen","thuisbatterij"], check=True),
 dict(slug="storingen", key="storing", eb="Storingsdienst 24/7", h1="Storing? Wij zijn dag en nacht bereikbaar",
  title="Storingsdienst elektra Amersfoort 24/7 | Aardlek slaat af | Van Asch",
  desc="Stroomstoring, aardlekschakelaar die steeds afslaat of een groep die uitvalt? De storingsdienst van Van Asch Elektrotechniek is 24/7 bereikbaar in Amersfoort en omgeving.",
  sub="Slaat de aardlekschakelaar steeds af, valt een groep uit of ruikt u iets branderigs? Bel ons. Wij zoeken de oorzaak met meetapparatuur en maken uw installatie direct weer veilig.",
  img="meterkast-installatie.jpg", pos="50% 35%",
  why_h="Veelvoorkomende storingen",
  why="De meeste storingen hebben een duidelijke oorzaak: een apparaat met een lekstroom, vocht in een buitenstopcontact of een losse verbinding. Die zoeken wij gericht op, zodat het niet terugkomt.",
  signs=["De aardlekschakelaar slaat steeds af","Eén groep valt uit en blijft uitvallen","Stopcontacten of lampen werken niet meer","Er klinkt geknetter of u ruikt een brandlucht","Een buitenstopcontact of tuinverlichting geeft problemen","Na onweer werkt er iets niet meer"],
  steps=[("Bel ons","Bel 085 303 92 93, ook 's avonds en in het weekend. Wij vragen kort wat er gebeurt."),("Eerst veilig","Wij vertellen wat u zelf veilig kunt doen tot de monteur er is."),("Oorzaak zoeken","De monteur meet de installatie door en zoekt de echte oorzaak."),("Oplossen en uitleggen","Wij herstellen het probleem en vertellen wat er aan de hand was.")],
  info=[("Wat kunt u zelf doen?","Zet alle groepen uit en de aardlekschakelaar weer aan. Zet daarna de groepen één voor één aan. Slaat hij af bij een bepaalde groep, haal dan op die groep alle stekkers eruit."),("Wanneer direct bellen?","Bij een brandlucht, geknetter, rook of een verkleurd stopcontact: zet de hoofdschakelaar uit en bel ons direct."),("Ook voor bedrijven","Valt de stroom uit in uw bedrijf of winkel? Wij komen zo snel mogelijk, zodat u weer verder kunt.")],
  faq=[("Zijn jullie echt 24/7 bereikbaar?","Ja. Op 085 303 92 93 zijn wij dag en nacht bereikbaar, ook in het weekend."),("Waarom slaat mijn aardlekschakelaar steeds af?","Meestal door een apparaat met een lekstroom, vocht of een beschadigde kabel. Met de groepen één voor één aan te zetten vindt u vaak de groep; wij zoeken daarna de oorzaak."),("Kan ik zelf een zekering vervangen?","Een automaat kunt u gewoon terugzetten. Blijft hij uitvallen, ga dan niet zelf in de installatie aan de slag, maar bel ons."),("Komen jullie ook buiten Amersfoort?","Ja, in heel ons werkgebied: van Nijkerk tot Utrecht en Zeist.")],
  rel=["groepenkast-vervangen","stopcontacten","bedrijfsinstallaties"], check=False),
 dict(slug="inductiekookplaat-aansluiten", key="kookgroep", eb="Inductie aansluiten", h1="Inductiekookplaat aansluiten: kookgroep en perilex",
  title="Inductiekookplaat aansluiten | Kookgroep en perilex | Van Asch Amersfoort",
  desc="Overstappen op inductie? Van Asch Elektrotechniek legt een aparte kookgroep met perilex-aansluiting aan, op 2-fase of 3-fase. Vaste prijs vooraf, in Amersfoort en omgeving.",
  sub="Een inductiekookplaat vraagt veel vermogen en heeft een eigen kookgroep nodig, meestal met een perilex-aansluiting. Wij kijken wat uw aansluiting aankan en leggen de groep veilig aan.",
  img="meterkast-nieuw.jpg", pos="50% 50%",
  why_h="Wat heeft u nodig voor inductie?",
  why="De meeste inductiekookplaten worden aangesloten op een aparte groep, via een perilex-contactdoos of een vaste aansluiting. Of dat 2-fase of 3-fase is, hangt af van uw kookplaat en uw aansluiting.",
  signs=["U stapt over van gas op inductie","Uw kookplaat heeft een perilex-stekker","De zekering slaat af als alles tegelijk aan staat","U krijgt een nieuwe keuken","Er is nog geen aparte kookgroep","U wilt ook oven en vaatwasser op een eigen groep"],
  steps=[("Gegevens kookplaat","Stuur ons het type kookplaat of een foto van het typeplaatje."),("Meterkast bekijken","Wij kijken of er ruimte is voor een extra groep en wat uw aansluiting aankan."),("Aanleggen","Wij leggen de kabel en de kookgroep aan en plaatsen de perilex-contactdoos."),("Testen","Wij meten de groep door, zodat u veilig kunt koken.")],
  info=[("2-fase of 3-fase?","Veel kookplaten werken op 2-fase via één aansluiting; met een 3-fase aansluiting is er meer ruimte voor andere apparaten. Wij adviseren wat bij uw situatie past."),("Groepenkast vol?","Is er geen plek voor een kookgroep, dan breiden wij de kast uit of vervangen wij hem. Doe gerust eerst de meterkast-check."),("Samen met de keuken","Komt er een nieuwe keuken? Dan nemen wij de kookgroep mee in de complete keukeninstallatie.")],
  faq=[("Kan ik een inductiekookplaat op een gewoon stopcontact aansluiten?","Meestal niet. Een inductiekookplaat heeft een aparte kookgroep nodig. Er bestaan kleine modellen met een gewone stekker, maar die hebben minder vermogen."),("Wat is een perilex-aansluiting?","Een speciale contactdoos voor kookplaten met grote vermogens, aangesloten op een eigen groep met 2 of 3 fasen."),("Heb ik 3-fase nodig?","Niet altijd. Wij kijken naar uw kookplaat en uw aansluiting en adviseren wat nodig is."),("Hoe lang duurt het aanleggen?","Vaak binnen een dagdeel, afhankelijk van de afstand tussen meterkast en keuken.")],
  rel=["groepenkast-vervangen","keukeninstallatie","stopcontacten"], check=True),
 dict(slug="verlichting", key="verlichting", eb="Verlichting", h1="Verlichting laten aanleggen, binnen en buiten",
  title="Verlichting laten aanleggen | Inbouwspots, dimmers, tuinverlichting | Van Asch",
  desc="Inbouwspots, LED-verlichting, dimmers en tuin- en gevelverlichting laten aanleggen in Amersfoort en omgeving. Advies over plaatsing en lichtkleur, netjes aangesloten.",
  sub="Inbouwspots, een hanglamp boven de tafel, LED onder de keukenkastjes of verlichting in de tuin. Wij adviseren over plaatsing en lichtkleur en sluiten alles netjes aan.",
  img="p/verlichting-hal.jpg", pos="50% 35%",
  why_h="Wat wij voor u aanleggen",
  why="Goede verlichting begint bij de plek van de lichtpunten en schakelaars. Wij denken mee over sfeer, functie en bediening, en zorgen dat alles veilig is aangesloten.",
  signs=["Inbouwspots in plafond of keuken","Dimmers en slimme schakelaars","LED-strips onder kastjes of in nissen","Tuin- en gevelverlichting met grondkabel","Bewegingsmelders en tijdschakelaars","LED-renovatie voor bedrijven"],
  steps=[("Wensen bespreken","Welke ruimte, welke sfeer en hoe wilt u het bedienen?"),("Lichtplan","Wij adviseren over plaats en aantal lichtpunten en de lichtkleur."),("Aanleggen","Leidingen netjes weggewerkt, schakelaars en dimmers op de juiste plek."),("Instellen","Wij stellen dimmers en sensoren in en laten zien hoe het werkt.")],
  info=[("Lichtkleur","Warm wit (rond 2700 kelvin) is prettig in de woonkamer, iets koeler licht werkt goed in keuken en werkruimte."),("Dimbaar","Niet elke LED-lamp is dimbaar en niet elke dimmer past bij elke lamp. Wij kiezen een combinatie die zonder flikkeren werkt."),("Buiten","Buitenverlichting krijgt een eigen beveiligde groep en waterdichte armaturen en verbindingen.")],
  faq=[("Kunnen inbouwspots in elk plafond?","In de meeste plafonds wel. Bij een betonplafond kijken wij naar een verlaagd plafond of opbouwspots."),("Waarom flikkert mijn LED-lamp met dimmer?","Meestal past de dimmer niet bij de lamp. Een LED-dimmer met de juiste lamp lost dat op."),("Leggen jullie ook tuinverlichting aan?","Ja, inclusief grondkabel, buitenstopcontacten en bediening met schakelaar, tijdklok of bewegingsmelder."),("Doen jullie ook verlichting voor bedrijven?","Ja, bijvoorbeeld het vervangen van oude TL-verlichting door zuinige LED-armaturen.")],
  rel=["stopcontacten","keukeninstallatie","bedrijfsinstallaties"], check=False),
 dict(slug="stopcontacten", key="klein", eb="Stopcontacten en schakelaars", h1="Stopcontacten en schakelaars bijplaatsen of verplaatsen",
  title="Stopcontact bijplaatsen of verplaatsen | Elektricien Amersfoort | Van Asch",
  desc="Extra stopcontact, buitenstopcontact of schakelaar nodig? Van Asch Elektrotechniek plaatst, verplaatst en aardt stopcontacten in Amersfoort en omgeving. Netjes en volgens NEN 1010.",
  sub="Een extra dubbel stopcontact bij het bureau, een buitenstopcontact op het terras of een schakelaar op een handigere plek. Wij doen ook de kleinere klussen, netjes en veilig.",
  img="p/keuken-nieuw-kookplaat.jpg", pos="50% 40%",
  why_h="Veel gevraagd",
  why="Kleine aanpassingen maken een huis een stuk handiger. Wij zorgen dat ieder punt goed geaard is en op de juiste groep zit.",
  signs=["Extra stopcontacten in woonkamer of slaapkamer","Stopcontacten verplaatsen bij een verbouwing","Buitenstopcontact op terras of oprit","Stopcontacten zonder randaarde vervangen","Schakelaars verplaatsen of wisselschakelaars","Stopcontact in de badkamer, op veilige afstand"],
  steps=[("Bespreken","Waar wilt u welke punten? Een foto of korte uitleg is genoeg."),("Vaste prijs","U krijgt vooraf een vaste prijs voor het werk."),("Aanleggen","Wij werken netjes, met zo min mogelijk breekwerk."),("Controleren","Elk punt wordt gemeten op aarding en de juiste aardlekbeveiliging.")],
  info=[("Randaarde","In oudere woningen zitten nog stopcontacten zonder aarde. Voor apparaten met een metalen behuizing is aarde nodig; wij vervangen ze waar dat kan."),("Badkamer","In de badkamer gelden strenge regels voor de afstand tot bad en douche. Wij plaatsen stopcontacten veilig volgens NEN 1010."),("Buiten","Een buitenstopcontact krijgt een spatwaterdichte uitvoering en zit achter een aardlekschakelaar.")],
  faq=[("Doen jullie ook kleine klussen?","Ja. Ook voor één extra stopcontact kunt u bij ons terecht."),("Mag ik zelf een stopcontact verplaatsen?","Wij raden het af: een fout in de aansluiting is niet altijd zichtbaar, maar wel gevaarlijk."),("Kunnen jullie stopcontacten zonder aarde aarden?","Dat hangt af van de bedrading. Wij meten het door en vertellen wat mogelijk is."),("Hoe snel kunnen jullie komen?","Kleine klussen plannen wij meestal binnen korte tijd in. Bel of vraag een offerte aan.")],
  rel=["verlichting","groepenkast-vervangen","storingen"], check=False),
 dict(slug="nen-3140-inspectie", key="zakelijk", eb="NEN 3140-inspectie", h1="NEN 3140-inspectie voor uw bedrijf",
  title="NEN 3140-inspectie | Elektrische installatie bedrijf keuren | Van Asch Amersfoort",
  desc="Periodieke NEN 3140-inspectie van uw elektrische installatie en arbeidsmiddelen, met rapport en herstel van gebreken. Voor bedrijven in Amersfoort en Midden-Nederland.",
  sub="Als werkgever moet u kunnen laten zien dat uw elektrische installatie en arbeidsmiddelen veilig zijn. Wij inspecteren volgens NEN 3140, leggen alles vast in een rapport en herstellen gebreken.",
  img="meterkast-installatie.jpg", pos="50% 40%",
  why_h="Voor wie is een NEN 3140-inspectie?",
  why="De Arbowet verplicht werkgevers te zorgen voor een veilige werkomgeving. Een periodieke inspectie volgens NEN 3140 is de gangbare manier om dat voor de elektrische installatie aan te tonen, bijvoorbeeld richting verzekeraar of arbeidsinspectie.",
  signs=["Kantoren en praktijken","Winkels en horeca","Werkplaatsen en productieruimtes","Bedrijfspanden met huurders","Scholen en verenigingen","Bouwplaatsen en tijdelijke installaties"],
  steps=[("Afspraak","Wij plannen de inspectie op een moment dat het uw bedrijf zo min mogelijk stoort."),("Visuele inspectie","Wij controleren de installatie op zichtbare gebreken en de juiste beveiliging."),("Metingen","Wij meten isolatie, aarding en aardlekbeveiliging door."),("Rapport en herstel","U ontvangt een rapport met bevindingen en een voorstel om gebreken te herstellen.")],
  info=[("Hoe vaak?","De frequentie bepaalt u op basis van de risico's in uw bedrijf. Wij adviseren een termijn die past bij uw situatie."),("Arbeidsmiddelen","Ook verlengkabels, haspels en elektrisch gereedschap vallen onder NEN 3140. Die nemen wij mee."),("Gebreken herstellen","Komen er gebreken uit de inspectie, dan herstellen wij die direct of in overleg, zodat u alles op orde heeft.")],
  faq=[("Is een NEN 3140-inspectie verplicht?","Werkgevers moeten de veiligheid van hun installatie aantonen. Een NEN 3140-inspectie is daarvoor de gangbare methode."),("Wat is het verschil met een Scope 10-inspectie?","Een Scope 10-inspectie is een specifieke inspectie op brandrisico's, vaak gevraagd door verzekeraars. NEN 3140 gaat over de veiligheid van de installatie en arbeidsmiddelen in het algemeen."),("Moet de stroom eraf tijdens de inspectie?","Een deel van de metingen kan onder spanning. Waar de stroom eraf moet, plannen wij dat vooraf met u."),("Krijg ik een rapport?","Ja, met alle bevindingen, metingen en een voorstel voor herstel.")],
  rel=["bedrijfsinstallaties","storingen","verlichting"], check=False),
 dict(slug="bedrijfsinstallaties", key="zakelijk", eb="Zakelijk", h1="Elektricien voor bedrijven: elektrotechnische installaties",
  title="Elektricien voor bedrijven Amersfoort | Installaties, onderhoud, NEN 3140 | Van Asch",
  desc="Vaste elektricien voor uw bedrijf in Amersfoort en Midden-Nederland: aanleg en uitbreiding van installaties, krachtstroom, LED-verlichting, storingsdienst en NEN 3140-inspecties.",
  sub="Voor kantoren, winkels, praktijken en werkplaatsen. Wij leggen aan, breiden uit, onderhouden en zijn bereikbaar als er iets stilvalt. Eén aanspreekpunt dat uw installatie kent.",
  img="graafwerk.jpg", pos="50% 50%",
  why_h="Wat wij voor bedrijven doen",
  why="Een bedrijf kan niet wachten op een elektricien. Daarom werken wij met vaste afspraken en een vast aanspreekpunt, zodat wij snel weten wat er speelt.",
  signs=["Aanleg en uitbreiding van installaties","Krachtstroom en machines aansluiten","LED-verlichting en noodverlichting","Data- en netwerkbekabeling","NEN 3140-inspecties met rapport","Storingsdienst, 24/7 bereikbaar"],
  steps=[("Kennismaken","Wij bekijken uw pand en bespreken wat u nodig heeft."),("Plan en prijs","Een duidelijk plan met een vaste prijs of afspraken over onderhoud."),("Uitvoeren","Wij werken buiten drukke momenten als dat nodig is, en houden de werkplek netjes."),("Onderhouden","Periodieke controle en snelle hulp bij storingen.")],
  info=[("Vast aanspreekpunt","U belt met mensen die uw installatie kennen. Dat scheelt uitleg en tijd."),("Ook voor aannemers","Bij nieuwbouw en renovatie leveren wij de complete elektra volgens tekening en bouwplanning."),("Laadpalen","Laadpalen bij uw pand regelt ons zusterbedrijf Laadpuntsnel, in overleg met ons.")],
  faq=[("Werken jullie ook buiten kantoortijd?","Ja, als dat voor uw bedrijf beter uitkomt plannen wij werk vroeg, laat of in het weekend."),("Bieden jullie een onderhoudscontract?","Wij maken graag afspraken over periodieke controle en onderhoud. Vraag naar de mogelijkheden."),("Doen jullie ook NEN 3140-inspecties?","Ja, inclusief rapport en herstel van gebreken."),("Voor welke bedrijven werken jullie?","Kantoren, winkels, horeca, praktijken, werkplaatsen, VvE's en aannemers in Midden-Nederland.")],
  rel=["nen-3140-inspectie","storingen","verlichting"], check=False),
 dict(slug="thuisbatterij", key="duurzaam", eb="Thuisbatterij", h1="Thuisbatterij aansluiten op uw groepenkast",
  title="Thuisbatterij aansluiten op uw groepenkast | Van Asch",
  desc="Thuisbatterij laten installeren in Amersfoort en omgeving. Dyness en Pylontech, inclusief aansluiting op uw groepenkast. Salderen stopt per 1 januari 2027: wij rekenen uit of het loont.",
  sub="Met een thuisbatterij slaat u zonnestroom op en gebruikt u die later zelf. Wij zorgen dat uw groepenkast er klaar voor is en sluiten de batterij veilig aan. Voor advies over batterijen en de aanschaf werken wij samen met ons zusterbedrijf Thuisaccusnel.",
  img="thuisbatterij-installatie.jpg", pos="50% 40%",
  why_h="Waarom nu een thuisbatterij?",
  why="Per 1 januari 2027 stopt de salderingsregeling. Teruggeleverde stroom levert dan minder op, en veel leveranciers rekenen al terugleverkosten. Hoe meer van uw eigen zonnestroom u zelf gebruikt, hoe meer u eraan overhoudt.",
  signs=["U heeft zonnepanelen en levert veel terug","U betaalt terugleverkosten","U heeft een dynamisch energiecontract","U wilt minder afhankelijk zijn van het net","Er komt een warmtepomp of laadpaal","U wilt weten of het voor u loont"],
  steps=[("Verbruik bekijken","Wij kijken naar uw verbruik, teruglevering en zonnepanelen."),("Advies en prijs","Een batterij die past bij uw situatie, met een vaste prijs."),("Installeren","Batterij, omvormer en aansluiting op de groepenkast, volgens de voorschriften."),("Instellen","Wij stellen het systeem in en laten zien hoe u het volgt.")],
  info=[("Thuisaccusnel","Advies, batterijen en energiemanagement regelt ons zusterbedrijf Thuisaccusnel. Kijk op <a href='https://thuisaccusnel.nl'>thuisaccusnel.nl</a> of vraag het ons."),("Groepenkast","Een thuisbatterij krijgt een eigen groep. Wij kijken of uw groepenkast dat aankan."),("Btw","Op een thuisbatterij betaalt u 21% btw. Wij rekenen eerlijk uit wat de terugverdientijd is.")],
  faq=[("Is een thuisbatterij interessant voor mij?","Dat hangt af van uw zonnepanelen, uw verbruik en uw energiecontract. Wij rekenen het vooraf voor u uit."),("Wat gebeurt er als salderen stopt?","Per 1 januari 2027 kunt u teruggeleverde stroom niet meer wegstrepen tegen uw verbruik. Zelf opslaan en gebruiken wordt dan belangrijker."),("Hoe groot moet de batterij zijn?","Dat hangt af van uw verbruik en opwek. Wij adviseren een formaat dat past, zonder te groot te kopen."),("Doen jullie ook zonnepanelen?","Ja, inclusief eigen groep in de meterkast en aansluiting op uw installatie.")],
  rel=["groepenkast-vervangen","bedrijfsinstallaties","verlichting"], check=True),
]
D += [
 dict(slug="elektrotechnische-installaties", key="elektra", eb="Elektra aanleggen", h1="Elektra aanleggen of vervangen bij verbouwing en renovatie",
  title="Elektrotechnische installaties woning | Verbouwing, herbedraden | Van Asch",
  desc="Elektra laten aanleggen bij een verbouwing, aanbouw of renovatie in Amersfoort en Midden-Nederland. Herbedraden, extra groepen, stopcontacten, verlichting en data. Vaste prijs vooraf.",
  sub="Gaat u verbouwen, een aanbouw plaatsen of de woning opknappen? Wij leggen de complete elektra aan: van groepen en bedrading tot stopcontacten, verlichting en netwerk.",
  img="meterkast-nieuw.jpg", pos="50% 40%",
  why_h="Wanneer schakelt u ons in?",
  why="Bij een verbouwing is het hét moment om de elektra goed te regelen, zolang muren en plafonds nog open zijn.",
  signs=["U gaat verbouwen of een aanbouw plaatsen","De bedrading is oud of nog zonder aarde","U wilt meer stopcontacten en een betere indeling","Er komt nieuwe verlichting of een netwerk bij","U plaatst een warmtepomp of inductiekookplaat","Na aankoop van een oudere woning"],
  steps=[("Opname","Wij bekijken de woning en uw plannen, en denken mee over indeling en groepen."),("Vaste prijs","U krijgt een offerte met precies wat wij aanleggen."),("Aanleg","Op de afgesproken dagen, afgestemd op uw aannemer en andere vakmensen."),("Oplevering","Alles doorgemeten volgens NEN 1010, met een nieuw groepenschema.")],
  info=[], faq=[("Kan de bedrading in mijn oude woning blijven?","Dat hangt af van de staat. Wij meten de installatie door en adviseren eerlijk wat moet en wat kan blijven."),("Werken jullie samen met mijn aannemer?","Ja. Wij stemmen de planning af, zodat de elektra klaar is voordat er gestuct of afgewerkt wordt."),("Leggen jullie ook netwerk en data aan?","Ja. Wij trekken netwerkkabels naar de plekken waar u ze nodig heeft, zodat u niet alleen op wifi bent aangewezen."),("Krijg ik een groepenschema?","Ja. Bij oplevering krijgt u een actueel groepenschema in de meterkast.")],
  rel=["groepenkast-vervangen","nieuwbouw-renovatie","keukeninstallatie"], check=True),
 dict(slug="nieuwbouw-renovatie", key="renovatie", eb="Nieuwbouw en renovatie", h1="Elektra voor nieuwbouw en renovatie, voor aannemers en particulieren",
  title="Elektra nieuwbouw en renovatie | Voor aannemers en particulieren | Van Asch",
  desc="Elektrotechnische installaties voor nieuwbouw en renovatie in Midden-Nederland. Voor aannemers, bouwbedrijven en particulieren. Volgens tekening, NEN 1010 en planning.",
  sub="Voor aannemers, bouwbedrijven en particulieren verzorgen wij de complete elektra bij nieuwbouw, renovatie en aanbouw. Volgens tekening en planning, met één vast aanspreekpunt.",
  img="graafwerk.jpg", pos="50% 50%",
  why_h="Wat wij voor u regelen",
  why="Van de eerste leiding in de vloer tot de oplevering met groepenschema.",
  signs=["Elektra volgens bouwtekening","Leidingen in vloer, wand en plafond","Meterkast en aansluiting netbeheerder","Afmontage van schakelmateriaal","Doormeten en opleveren volgens NEN 1010","Afstemming met uw planning en andere partijen"],
  steps=[("Tekening","U stuurt de tekening, wij bekijken wat er nodig is en stellen vragen waar dat nodig is."),("Vaste prijs","Een duidelijke offerte, afgestemd op de bouwfasen."),("Uitvoering","Volgens de planning, met een vast team en één aanspreekpunt."),("Oplevering","Doorgemeten, met groepenschema en meetrapport.")],
  info=[], faq=[("Werken jullie voor aannemers?","Ja. Wij werken voor aannemers en bouwbedrijven in Midden-Nederland, als vaste partner voor de elektra."),("Kunnen jullie de netbeheerder regelen?","Wij adviseren welke aansluiting u nodig heeft en helpen bij de aanvraag."),("Doen jullie ook kleine renovaties?","Ja. Ook een aanbouw, zolder of badkamer is welkom."),("Hoe snel kunnen jullie starten?","Dat hangt af van de planning. Neem vroeg contact op, dan reserveren wij tijd.")],
  rel=["elektrotechnische-installaties","groepenkast-vervangen","bedrijfsinstallaties"], check=False),
 dict(slug="beveiliging", key="beveiliging", eb="Beveiliging", h1="Camerabeveiliging en alarm laten installeren",
  title="Camerabeveiliging en alarmsysteem | Woning en bedrijf | Van Asch",
  desc="Camerabeveiliging, alarmsysteem en intercom laten installeren voor woning of bedrijf in Amersfoort en Midden-Nederland. Advies, aanleg en onderhoud door Van Asch Elektrotechniek.",
  sub="Camera's, een alarmsysteem of een intercom voor uw woning of bedrijfspand. Wij adviseren, leggen de bekabeling aan en installeren alles netjes.",
  img="woning-avond.jpg", pos="50% 60%",
  why_h="Waar wij u mee helpen",
  why="Een goed systeem begint bij de juiste plek voor elke camera en sensor.",
  signs=["Camera's rond woning of bedrijfspand","Alarmsysteem met melding op uw telefoon","Intercom of videodeurbel","Bekabeling netjes weggewerkt","Advies over plaatsing en zicht","Onderhoud en uitbreiding"],
  steps=[("Advies","Wij bekijken de plek en bespreken wat u wilt zien en beveiligen."),("Vaste prijs","U krijgt een offerte met systeem, bekabeling en montage."),("Installatie","Wij leggen aan, monteren en stellen alles in."),("Uitleg","Wij leggen uit hoe het werkt en zorgen dat u meldingen ontvangt.")],
  info=[], faq=[("Is dit ook voor bedrijven?","Ja. Wij beveiligen woningen en bedrijfspanden."),("Kan ik de camera's op mijn telefoon bekijken?","Bij de meeste systemen wel. Wij stellen het samen met u in."),("Leggen jullie de kabels netjes weg?","Ja. Waar het kan gaan kabels door wand of plafond, anders in nette goten."),("Doen jullie ook onderhoud?","Ja. Wij controleren en breiden systemen uit wanneer dat nodig is.")],
  rel=["bedrijfsinstallaties","beheer-onderhoud","elektrotechnische-installaties"], check=False),
 dict(slug="beheer-onderhoud", key="zakelijk", eb="Beheer en onderhoud", h1="Elektrotechnisch onderhoud voor VvE, vastgoed en bedrijven",
  title="Beheer en onderhoud elektrische installatie | Bedrijven en VvE | Van Asch",
  desc="Beheer en onderhoud van elektrische installaties voor bedrijven, VvE's en vastgoed in Midden-Nederland. Vast aanspreekpunt, periodieke controle en storingsdienst 24/7.",
  sub="Voor bedrijven, VvE's en vastgoedbeheerders zijn wij het vaste aanspreekpunt voor de installatie. Wij houden alles veilig, lossen storingen op en plannen onderhoud vooruit.",
  img="team-bus.jpg", pos="50% 50%",
  why_h="Wat u van ons krijgt",
  why="Eén partij die uw installatie kent, dat scheelt tijd bij elke storing.",
  signs=["Vast aanspreekpunt voor uw installatie","Periodieke controle en onderhoud","Storingsdienst 24/7","NEN 3140-inspectie met rapport","Kleine aanpassingen en uitbreidingen","Advies over vervanging en verduurzaming"],
  steps=[("Kennismaking","Wij bekijken uw panden en installaties en maken afspraken over de aanpak."),("Afspraken","Wat wij doen, hoe vaak, en hoe u ons bereikt bij een storing."),("Onderhoud","Wij controleren volgens planning en melden wat er speelt."),("Rapportage","U krijgt een duidelijk overzicht van wat er is gedaan en wat er komt.")],
  info=[], faq=[("Voor wie is dit bedoeld?","Voor bedrijven, VvE's en vastgoedbeheerders met één of meer panden."),("Is de storingsdienst inbegrepen?","Wij maken vooraf afspraken over bereikbaarheid en tarieven bij storingen."),("Doen jullie ook NEN 3140?","Ja. De periodieke inspectie nemen wij mee in het onderhoud."),("Werken jullie ook voor VvE's?","Ja. Voor VvE's beheren wij de installatie van gemeenschappelijke ruimtes en meterkasten.")],
  rel=["nen-3140-inspectie","bedrijfsinstallaties","storingen"], check=False),
]

D += [
 dict(slug="groepenkast-uitbreiden", key="groepenkast", eb="Groepenkast uitbreiden", h1="Groepenkast uitbreiden of extra groep aanleggen",
  title="Groepenkast uitbreiden | Extra groep aanleggen Amersfoort | Van Asch",
  desc="Extra groep nodig voor inductie, vaatwasser, warmtepomp of laadpaal? Wij breiden uw groepenkast uit of leggen een extra groep aan in Amersfoort en Midden-Nederland. Vaste prijs vooraf.",
  sub="Komt er een zwaar apparaat bij? Dan heeft u vaak een extra groep nodig. In veel gevallen breiden wij uw bestaande groepenkast uit, meestal binnen een paar uur.",
  img="meterkast-installatie.jpg", pos="50% 40%",
  why_h="Wanneer een extra groep?", why="Zware apparaten horen op een eigen groep.",
  signs=["U gaat koken op inductie","Er komt een vaatwasser of oven bij","U plaatst een warmtepomp","Er komt een laadpaal of thuisbatterij","De zekering springt er vaak uit","U wilt stroom in schuur of tuin"],
  steps=[("Foto of opname","Wij bekijken uw groepenkast en de plek van het apparaat."),("Vaste prijs","U krijgt een offerte met wat er nodig is."),("Aanleg","Nieuwe groep, kabel en aansluiting."),("Doormeten","Alles getest en het groepenschema aangepast.")],
  info=[], faq=[("Kan mijn kast nog uitgebreid worden?","Als hij in goede staat is en er ruimte is, vaak wel. Zo niet, dan adviseren wij een uitbreidingskast of vervanging."),("Hoe snel kunnen jullie komen?","Meestal binnen enkele werkdagen. Neem contact op voor een afspraak.")],
  rel=["groepenkast-vervangen","3-fase-aansluiting","inductiekookplaat-aansluiten"], check=True),
 dict(slug="3-fase-aansluiting", key="groepenkast", eb="3-fase aansluiting", h1="Krachtstroom en 3-fase aansluiting aanleggen",
  title="3-fase aansluiting en krachtstroom | Groepenkast 3-fase | Van Asch",
  desc="Overstappen op 3-fase voor inductie, warmtepomp of laadpaal? Van Asch plaatst de 3-fase groepenkast en legt krachtstroom aan in Amersfoort en Midden-Nederland. Advies over verzwaren.",
  sub="Meer vermogen voor inductie, een warmtepomp, een snelle laadpaal of machines. Wij adviseren over verzwaren, plaatsen de 3-fase groepenkast en leggen krachtstroom aan.",
  img="groepenkast-abb.jpg", pos="50% 30%",
  why_h="Wanneer is 3-fase verstandig?", why="Bij veel zware verbruikers tegelijk biedt 3-fase meer ruimte.",
  signs=["Inductie koken met veel apparaten tegelijk","Warmtepomp","Laadpaal van 11 kW","Thuisbatterij of veel zonnepanelen","Werkplaats met machines","De zekering springt er vaak uit"],
  steps=[("Advies","Wij kijken wat u nodig heeft en of verzwaren zin heeft."),("Netbeheerder","U vraagt de verzwaring aan, wij stemmen de planning af."),("Groepenkast","Wij plaatsen de 3-fase kast en verdelen de groepen."),("Krachtstroom","Waar nodig perilex of CEE-aansluitingen.")],
  info=[], faq=[("Wie vraagt de verzwaring aan?","Dat doet u bij de netbeheerder. Wij adviseren welke aansluiting past."),("Kan de groepenkast al eerder 3-fase worden?","Ja. Wij kunnen een 3-fase kast plaatsen die nu op 1-fase werkt en later wordt omgezet.")],
  rel=["groepenkast-vervangen","inductiekookplaat-aansluiten","thuisbatterij"], check=True),
]

D += [
 dict(slug="groepenkast-uitbreiden", key="groepenkast", eb="Groepenkast uitbreiden", h1="Groepenkast uitbreiden of extra groep aanleggen",
  title="Groepenkast uitbreiden of extra groep aanleggen | Amersfoort | Van Asch",
  desc="Extra groep nodig voor vaatwasser, oven, warmtepomp of laadpaal? Wij breiden uw groepenkast uit in Amersfoort en Midden-Nederland. Eerlijk advies, vaste prijs vooraf.",
  sub="Een extra groep voor de vaatwasser, oven, warmtepomp of schuur? Wij breiden uw groepenkast uit, of adviseren eerlijk wanneer vervangen slimmer is.",
  img="meterkast-installatie.jpg", pos="50% 40%",
  why_h="Wanneer heeft u een extra groep nodig?",
  why="Zware apparaten horen op een eigen groep, zodat er niets afslaat en de bedrading niet te warm wordt.",
  signs=["Er komt een vaatwasser, oven of kokendwaterkraan bij","De groep slaat af als meerdere apparaten aan staan","U plaatst een warmtepomp, airco of boiler","Er komt een thuisbatterij of laadpaal","U wilt stroom in de schuur of werkplaats","Uw kast is vol maar verder in goede staat"],
  steps=[("Foto of opname","Stuur een foto van uw open meterkast, of wij komen kijken."),("Vaste prijs","U krijgt een prijs voor de extra groepen en de leidingen."),("Aanleggen","Nieuwe aardlekautomaat en leiding naar het apparaat."),("Doormeten","Groep gemeten en groepenschema bijgewerkt.")],
  info=[], faq=[("Kan er altijd een groep bij?","Als er ruimte is in de kast en de aansluiting het aankan wel. Anders breiden wij de kast uit of vervangen wij hem."),("Wat is een uitbreidingskast?","Een extra kastje naast de bestaande groepenkast, voor als de kast vol is maar verder goed."),("Moet ik thuis zijn?","Ja, wij hebben toegang nodig tot de meterkast en de plek van het apparaat."),("Krijg ik een nieuw groepenschema?","Ja, wij werken het groepenschema bij.")],
  rel=["groepenkast-vervangen","inductiekookplaat-aansluiten","3-fase-aansluiting"], check=True),
 dict(slug="3-fase-aansluiting", key="groepenkast", eb="3-fase aansluiting", h1="Krachtstroom en 3-fase aansluiting aanleggen",
  title="3-fase aansluiting en krachtstroom aanleggen | Midden-Nederland | Van Asch",
  desc="Overstappen op een 3-fase aansluiting voor inductie, warmtepomp of laadpaal? Wij passen uw groepenkast aan en leggen krachtgroepen aan in Amersfoort en Midden-Nederland.",
  sub="Meer vermogen voor inductie, warmtepomp, laadpaal of werkplaats. Wij regelen de groepenkast en de krachtgroepen, u vraagt het verzwaren aan bij de netbeheerder.",
  img="groepenkast-abb.jpg", pos="50% 30%",
  why_h="Wanneer is 3-fase verstandig?",
  why="Als er meerdere grote verbruikers tegelijk aan staan, geeft 3-fase meer ruimte.",
  signs=["Inductie koken én een warmtepomp","Een laadpaal die sneller moet laden","Een thuisbatterij of veel zonnepanelen","Een werkplaats met zware machines","De hoofdzekering slaat af bij piekverbruik","U wilt voorbereid zijn op de toekomst"],
  steps=[("Advies","Wij rekenen uit wat uw apparaten nodig hebben, nu en straks."),("Aanvraag netbeheerder","U vraagt het verzwaren aan, wij helpen met de gegevens."),("Groepenkast","Wij plaatsen of passen de kast aan voor 3-fase."),("Krachtgroepen","Kookgroep, warmtepomp of laadpaal aangesloten en doorgemeten.")],
  info=[], faq=[("Wie regelt de aansluiting zelf?","De netbeheerder. In de provincie Utrecht is dat meestal Stedin, in delen van Gelderland Liander."),("Heb ik 3-fase nodig voor inductie?","Niet altijd. Een inductieplaat kan vaak ook op 1-fase. Bij meerdere grote verbruikers is 3-fase verstandig."),("Wat is krachtstroom?","Een andere naam voor een 3-fase aansluiting of een groep op 3 fasen, bijvoorbeeld voor machines."),("Doen jullie dit ook voor bedrijven?","Ja, ook in bedrijfspanden en werkplaatsen.")],
  rel=["groepenkast-vervangen","inductiekookplaat-aansluiten","thuisbatterij"], check=False),
]
for _d in D:
    if _d["slug"]=="kookgroep-aanleggen":
        _d.update(slug="inductiekookplaat-aansluiten", eb="Inductiekookplaat aansluiten", h1="Inductiekookplaat aansluiten: kookgroep en perilex",
          title="Inductiekookplaat aansluiten | Kookgroep en perilex | Van Asch Amersfoort",
          desc="Inductiekookplaat laten aansluiten in Amersfoort en Midden-Nederland. Kookgroep en perilex-aansluiting op 2 of 3 fasen, ook bij overstap van gas. Vaste prijs vooraf.",
          rel=["groepenkast-uitbreiden","3-fase-aansluiting","keukeninstallatie"])

TITLES = {d["slug"]: d["eb"] for d in D}
TITLES["keukeninstallatie"] = "Keuken voorbereiden"
PL = ["Amersfoort","Hoogland","Leusden","Soest","Baarn","Bunschoten-Spakenburg","Woudenberg","Nijkerk","Eemnes","Utrecht","Zeist","De Bilt","Bunnik","Houten","Nieuwegein","Utrechtse Heuvelrug","Veenendaal","Scherpenzeel","Barneveld"]

def get(g):
    ic, shell, TEL, TELH, URL = g["ic"], g["shell"], g["TEL"], g["TELH"], g["URL"]
    pslug = g["pslug"]
    def page(d):
        signs = "".join(f"<li>{s}</li>" for s in d["signs"])
        steps = "".join(f'<li><span>{n:02d}</span><b>{t}</b><p>{x}</p></li>' for n,(t,x) in enumerate(d["steps"],1))
        info = "".join(f'<div class="ds-i"><h3>{t}</h3><p>{x}</p></div>' for t,x in d["info"])
        faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in d["faq"])
        rel = "".join(f'<a href="{r}.html"><span>{TITLES.get(r,r)}</span>{ic("arrow")}</a>' for r in d["rel"])
        plaats = "".join(f'<a href="{pslug(p)}.html">{d["eb"]} {p}</a>' for p in PL)
        check = f'''<section class="sec" style="padding-top:0"><div class="c"><a class="mkt" href="meterkast-check.html"><div class="mkt-t"><p class="eyebrow">Gratis meterkast-check</p><h2>Twijfelt u over uw meterkast?</h2><p>Beantwoord 7 korte vragen en zie direct of uw groepenkast nog in orde is.</p><span class="btn btn-cta">Start de meterkast-check {ic("arrow")}</span></div><div class="mkt-i"><img src="img/groepenkast-abb.jpg" alt="" loading="lazy"></div></a></div></section>''' if d["check"] else ""
        of = f'offerte.html?dienst={d["key"]}'
        main = f'''
<section class="ds-hero"><div class="c ds-hg">
<div><nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <a href="werkzaamheden.html">Diensten</a> / <span>{d["eb"]}</span></nav>
<p class="eyebrow">{d["eb"]}</p>
<h1>{d["h1"]}</h1>
<p class="hero-sub">{d["sub"]}</p>
<div class="st-b"><a class="btn btn-cta" href="{of}">Offerte aanvragen</a><a class="btn btn-line" href="tel:{TELH}">{ic("phone")} {TEL}</a></div>
<ul class="hx2-meta ds-meta"><li>Reactie binnen 1 werkdag</li><li>Vaste prijs vooraf</li><li>Volgens NEN 1010</li></ul></div>
<div class="ds-img"><img src="img/{d["img"]}" alt="{d["eb"]} door Van Asch Elektrotechniek" style="object-position:{d["pos"]}" fetchpriority="high"></div>
</div></section>

<section class="sec"><div class="c ds-why">
<div><h2>{d["why_h"]}</h2><p class="lp-lead">{d["why"]}</p></div>
<ul class="ds-signs">{signs}</ul>
</div></section>

<section class="sec sec--stone"><div class="c">
<p class="eyebrow">Zo werken wij</p><h2>Van aanvraag tot oplevering</h2>
<ol class="ds-steps">{steps}</ol>
</div></section>

<section class="sec"><div class="c">
<p class="eyebrow">Goed om te weten</p><h2>{d["eb"]}: waar let u op?</h2>
<div class="ds-info">{info}</div>
</div></section>
{check}
<section class="sec sec--stone"><div class="c faq">
<div><p class="eyebrow">Veelgestelde vragen</p><h2>Vragen over {d["eb"].lower()}</h2><p class="sub">Staat uw vraag er niet tussen? Bel ons, wij denken graag mee.</p><a class="btn btn-dark" href="tel:{TELH}">{ic("phone")} {TEL}</a></div>
<div>{faq}</div>
</div></section>

<section class="sec"><div class="c ds-more">
<div><p class="eyebrow">In uw plaats</p><h2>{d["eb"]} in Midden-Nederland</h2><div class="ds-pl">{plaats}</div></div>
<div><p class="eyebrow">Ook interessant</p><div class="ds-rel">{rel}</div></div>
</div></section>

<section class="sec" style="padding-top:0"><div class="c">
<div class="cta"><div><h2>{d["eb"]} nodig?</h2><p style="margin:0">Vraag een offerte aan of bel ons. Wij reageren binnen 1 werkdag.</p></div>
<div class="b"><a class="btn btn-cta" href="{of}">Offerte aanvragen</a><a class="btn btn-ghost" href="tel:{TELH}">{ic("phone")} Bel {TEL}</a></div></div>
</div></section>
'''
        ld = json.dumps({"@context":"https://schema.org","@graph":[
            {"@type":"Service","name":d["eb"],"serviceType":d["eb"],"provider":{"@id":URL+"/#org"},"areaServed":PL,"url":URL+"/"+d["slug"]+".html"},
            {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in d["faq"]]},
            {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":URL+"/"},{"@type":"ListItem","position":2,"name":d["eb"],"item":URL+"/"+d["slug"]+".html"}]}]},ensure_ascii=False)
        return shell(d["title"], d["desc"], d["slug"]+".html", main, ld, "", "page-ds")
    return {d["slug"]+".html": (lambda d=d: page(d)) for d in D}
