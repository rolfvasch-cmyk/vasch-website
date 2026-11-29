"""Uitgebreide SEO-teksten per dienstpagina. Per slug: lijst secties (kop, blokken) en extra veelgestelde vragen.
Blok: str = alinea, ("ul", [..]) = opsomming, ("tip", str) = kader."""

LONG = {}

LONG["groepenkast-vervangen"] = dict(
 intro="Een groepenkast gaat tientallen jaren mee, maar de eisen en het stroomgebruik in huis veranderen. Hieronder leest u wanneer vervangen verstandig is, wat er bij komt kijken, wat de prijs bepaalt en hoe wij het aanpakken in Amersfoort en Midden-Nederland.",
 sections=[
  ("Wat is het verschil tussen meterkast en groepenkast?", [
    "In de volksmond heet alles achter de voordeur 'de meterkast'. Technisch bestaat die uit twee delen. De aansluiting en de meter zijn van de netbeheerder, in de regio Utrecht is dat Stedin, rond Nijkerk en Barneveld Liander. Daarachter zit de groepenkast: de kast met hoofdschakelaar, aardlekbeveiliging en groepen. Die is van u, en die vervangen wij.",
    ("tip", "Aan de aansluiting en de meter van de netbeheerder komen wij niet. Wilt u een zwaardere aansluiting, bijvoorbeeld 3-fase, dan vraagt u die aan bij de netbeheerder. Wij adviseren wat u nodig heeft.")]),
  ("Wanneer moet u de groepenkast vervangen?", [
    "Vervangen is niet altijd nodig. Een kast van tien of vijftien jaar oud kan vaak prima uitgebreid worden. In deze situaties raden wij vervangen wel aan:",
    ("ul", ["Er zitten nog draaistoppen (smeltzekeringen) in de kast.","Er is geen aardlekschakelaar, of maar één voor de hele woning.","Er is geen hoofdschakelaar om de stroom in één keer uit te zetten.","De kast zit vol en er moet een kookgroep, warmtepomp, laadpaal of thuisbatterij bij.","De aardlekschakelaar slaat regelmatig af en de oorzaak is niet te vinden in de apparaten.","Er zijn verkleuringen, een brandlucht of losse onderdelen te zien."]),
    "Twijfelt u? Doe de gratis meterkast-check. In een minuut ziet u of uw kast nog in orde is."]),
  ("Wat zit er in een moderne groepenkast?", [
    "Een nieuwe groepenkast is veiliger en overzichtelijker. Wij werken volgens NEN 1010, de norm voor elektrische installaties in woningen.",
    ("ul", ["Een hoofdschakelaar, zodat u de hele woning in één keer spanningsloos maakt.","Aardlekautomaten: per groep een eigen aardlekbeveiliging. Valt één groep uit, dan blijft de rest werken.","Of groepen verdeeld over meerdere aardlekschakelaars, met niet te veel groepen per schakelaar.","Aparte groepen voor zware apparaten zoals oven, vaatwasser, wasmachine en droger.","Vrije ruimte voor later, bijvoorbeeld voor een kookgroep, laadpaal of thuisbatterij.","Een duidelijk groepenschema, zodat u altijd weet welke groep waar loopt."])]),
  ("1-fase of 3-fase groepenkast?", [
    "De meeste woningen hebben een 1-fase aansluiting. Dat is voor gewoon gebruik voldoende. Gaat u elektrisch koken, een warmtepomp of een snelle laadpaal plaatsen, dan biedt 3-fase meer ruimte. Een 3-fase groepenkast kunnen wij alvast plaatsen, ook als de aansluiting later pas wordt verzwaard.",
    "Lees meer op de pagina over de 3-fase aansluiting."]),
  ("Wat bepaalt de prijs?", [
    "Een groepenkast vervangen is maatwerk. Daarom geven wij eerst een vaste prijs, na een foto of een opname. De prijs hangt vooral af van:",
    ("ul", ["Het aantal groepen dat u nodig heeft, nu en straks.","1-fase of 3-fase.","De staat van de bedrading: oude bedrading zonder aarde vraagt soms extra werk.","Extra wensen, zoals een kookgroep, een groep voor de laadpaal of overspanningsbeveiliging.","De bereikbaarheid van de meterkast."]),
    ("tip", "Stuur een foto van uw open meterkast mee met uw offerteaanvraag. Vaak kunnen wij dan al een vaste prijs maken, zonder dat wij eerst langs hoeven te komen.")]),
  ("Hoe gaat het vervangen in zijn werk?", [
    "Een groepenkast vervangen is meestal in één werkdag klaar. U zit een deel van die dag zonder stroom; dat plannen wij vooraf met u.",
    ("ul", ["Wij nemen de bestaande groepen op en meten de installatie door.","De oude kast gaat eruit, de nieuwe wordt geplaatst en aangesloten.","Elke groep wordt gelabeld en getest, ook de aardlekbeveiliging.","U krijgt een nieuw groepenschema en uitleg over de kast."])]),
 ],
 faq=[("Mag ik zelf mijn groepenkast vervangen?","Dat raden wij sterk af. Een groepenkast moet volgens NEN 1010 worden aangelegd en doorgemeten. Een fout kan brand of een elektrische schok veroorzaken, en kan problemen geven met uw verzekering."),
      ("Moet de netbeheerder langskomen?","Voor het vervangen van de groepenkast niet. Alleen als u de aansluiting wilt verzwaren, bijvoorbeeld naar 3-fase, regelt de netbeheerder dat deel."),
      ("Hoeveel groepen heb ik nodig?","Dat hangt af van uw woning en apparaten. Een gemiddelde eengezinswoning heeft vaak acht tot twaalf groepen. Met een inductiekookplaat, warmtepomp of laadpaal komen er groepen bij."),
      ("Wat is een stoppenkast?","Zo heet een oude groepenkast met draaistoppen (smeltzekeringen). Die beveiligen minder goed en hebben vaak geen aardlekbeveiliging. Vervangen is dan verstandig.")])

LONG["groepenkast-uitbreiden"] = dict(
 intro="Komt er een inductiekookplaat, vaatwasser, warmtepomp of laadpaal bij? Dan heeft u vaak een extra groep nodig. In veel gevallen kan uw bestaande groepenkast worden uitgebreid, zonder dat de hele kast vervangen hoeft te worden.",
 sections=[
  ("Wanneer heeft u een extra groep nodig?", [
    "Zware apparaten horen op een eigen groep. Zo voorkomt u dat de zekering eruit springt als meerdere apparaten tegelijk aan staan.",
    ("ul", ["Inductiekookplaat (kookgroep)","Oven, combimagnetron of stoomoven","Vaatwasser, wasmachine en droger","Kokendwaterkraan","Warmtepomp of elektrische boiler","Laadpaal of thuisbatterij","Schuur, tuinhuis of buitenkeuken"])]),
  ("Uitbreiden of vervangen?", [
    "Uitbreiden kan als de kast in goede staat is en er ruimte is, of als er een uitbreidingskast naast kan. Vervangen is verstandiger als er nog draaistoppen in zitten, als er te weinig aardlekbeveiliging is of als de kast vol en verouderd is.",
    ("tip", "Niet zeker? Stuur een foto van uw open meterkast, of doe de gratis meterkast-check. Dan adviseren wij eerlijk wat het beste is.")]),
  ("Hoe leggen wij een extra groep aan?", [
    ("ul", ["Wij plaatsen een nieuwe groep in de kast, met de juiste beveiliging.","Wij trekken een nieuwe kabel naar de plek van het apparaat, zo veel mogelijk weggewerkt.","Wij sluiten aan, meten door en passen het groepenschema aan."]),
    "Een extra groep is meestal binnen een paar uur klaar."]),
  ("Wat bepaalt de prijs?", [
    ("ul", ["Of er ruimte is in de huidige kast, of dat er een uitbreidingskast bij moet.","De afstand van de meterkast naar het apparaat.","Hoe de kabel kan lopen: door een kruipruimte, langs het plafond of in de muur.","1-fase of 3-fase."])]),
 ],
 faq=[("Kan er altijd een groep bij?","Niet altijd. Als de kast vol is of niet meer voldoet, is een uitbreidingskast of een nieuwe kast nodig. Wij kijken wat er kan."),
      ("Hoeveel groepen mogen op één aardlekschakelaar?","Volgens de norm een beperkt aantal. In moderne kasten krijgt elke groep vaak een eigen aardlekautomaat, zodat u daar geen last van heeft."),
      ("Hoe lang duurt het?","Een extra groep met een korte kabel is meestal binnen een paar uur klaar.")])

LONG["3-fase-aansluiting"] = dict(
 intro="Met 3-fase krachtstroom heeft u meer vermogen in huis of bedrijf. Handig voor inductie koken, een warmtepomp, een laadpaal met 11 kW of zware machines. Hier leest u wat 3-fase is, wanneer u het nodig heeft en wat er geregeld moet worden.",
 sections=[
  ("Wat is 3-fase?", [
    "Een gewone woningaansluiting is 1-fase: 230 volt over één fase. Bij 3-fase heeft u drie fasen. Daardoor kunt u meer vermogen tegelijk gebruiken en zware apparaten op 400 volt aansluiten. U ziet het op de meter: 3x230V of 3x230/400V betekent 3-fase.",
    ("tip", "Op de sticker of het display van uw elektriciteitsmeter staat welke aansluiting u heeft.")]),
  ("Wanneer heeft u 3-fase nodig?", [
    ("ul", ["U gaat koken op een grote inductiekookplaat en gebruikt veel apparaten tegelijk.","U plaatst een warmtepomp.","U wilt sneller laden met een laadpaal van 11 kW.","U plaatst een thuisbatterij of veel zonnepanelen.","U heeft een werkplaats met krachtstroommachines, zoals een compressor of zaagmachine."]),
    "Voor veel huishoudens is een goed ingedeelde 1-fase aansluiting genoeg. Wij rekenen eerlijk met u mee."]),
  ("Wat moet er geregeld worden?", [
    ("ul", ["De netbeheerder verzwaart de aansluiting naar 3-fase. Dat vraagt u zelf aan; wij adviseren welke aansluiting u nodig heeft.","Wij plaatsen of vervangen de groepenkast door een 3-fase groepenkast.","Wij verdelen de groepen netjes over de fasen en leggen eventueel krachtstroom (perilex of CEE) aan."]),
    "De planning stemmen wij af op de datum van de netbeheerder, zodat u zo kort mogelijk zonder stroom zit."]),
  ("Krachtstroom voor bedrijven", [
    "In werkplaatsen en bedrijfsunits leggen wij krachtstroom aan voor machines: van CEE-wandcontactdozen tot vaste aansluitingen. Volgens NEN 1010, en voor bedrijven met inspectie volgens NEN 3140."]),
 ],
 faq=[("Kost 3-fase meer vastrecht?","Dat hangt af van uw netbeheerder en de grootte van de aansluiting. Kijk bij de netbeheerder voor de actuele tarieven."),
      ("Kan ik een inductiekookplaat op 1-fase aansluiten?","Vaak wel, met een kookgroep. Dan deelt de kookplaat het vermogen met de rest van het huis. Met 3-fase heeft u meer ruimte."),
      ("Hoe lang duurt het aanpassen van de groepenkast?","Meestal één werkdag, afgestemd op de datum van de netbeheerder.")])

LONG["kookgroep-aanleggen"] = dict(
 intro="Een inductiekookplaat werkt niet op een gewoon stopcontact. U heeft een kookgroep nodig, vaak met een perilex-aansluiting. Hieronder leest u hoe dat zit, wat er nodig is en hoe wij het aanleggen.",
 sections=[
  ("Wat is een kookgroep?", [
    "Een kookgroep is een aparte groep in de groepenkast voor de kookplaat. Meestal bestaat die uit twee groepen van 16 ampère, zodat de kookplaat genoeg vermogen krijgt. De kookplaat sluit u aan op een perilex-contactdoos of op een vaste aansluiting."]),
  ("Wat is een perilex-aansluiting?", [
    "Perilex is een speciale contactdoos met vijf polen voor zware apparaten, zoals een inductiekookplaat. De stekker past alleen in een perilex-doos, zodat u hem niet per ongeluk op een gewoon stopcontact aansluit.",
    ("tip", "Kijk in de handleiding van uw kookplaat welke aansluiting nodig is. Sommige kookplaten worden vast aangesloten in plaats van met een stekker.")]),
  ("Inductie op 1-fase of 3-fase?", [
    "Op een 1-fase aansluiting maken wij een kookgroep met twee groepen. De kookplaat deelt dan het vermogen met de rest van het huis. Met een 3-fase aansluiting verdelen wij de kookgroep over twee fasen en heeft u meer ruimte voor andere apparaten."]),
  ("Van gas naar inductie", [
    "Stapt u over van gas? Dan doppen wij de gasleiding naar het oude kooktoestel veilig af en leggen wij de kookgroep aan. Komt er ook een nieuwe keuken, dan nemen wij alles mee in de keukenvoorbereiding.",
    ("ul", ["Gasaansluiting kooktoestel veilig afdoppen","Kookgroep in de groepenkast","Kabel naar de plek van de kookplaat","Perilex-contactdoos of vaste aansluiting"])]),
  ("Is er ruimte in mijn groepenkast?", [
    "Zit uw kast vol, of zitten er nog draaistoppen in? Dan breiden wij de kast uit of vervangen wij hem. Doe de meterkast-check of de keuken-check om het snel te zien."]),
 ],
 faq=[("Kan ik een inductiekookplaat zelf aansluiten?","Een kookplaat met stekker kunt u zelf in de perilex-doos steken. De kookgroep zelf moet door een erkende installateur worden aangelegd."),
      ("Hoe lang duurt het aanleggen van een kookgroep?","Meestal een halve tot een hele dag, afhankelijk van de afstand tussen meterkast en keuken."),
      ("Heb ik 3-fase nodig voor inductie?","Niet altijd. Op 1-fase kan het ook, met een kookgroep. Gebruikt u veel apparaten tegelijk, dan geeft 3-fase meer ruimte.")])

LONG["elektrotechnische-installaties"] = dict(
 intro="Bij een verbouwing, aanbouw of renovatie is het hét moment om de elektra goed te regelen. Zolang muren en plafonds open zijn, kunnen leidingen netjes worden weggewerkt.",
 sections=[
  ("Waar helpen wij u mee?", [
    ("ul", ["Herbedraden van oudere woningen, met aarde op elke groep","Elektra voor een aanbouw, uitbouw of zolderkamer","Extra stopcontacten en een betere indeling","Verlichting, schakelaars en dimmers","Netwerkkabels voor een stabiele internetverbinding","Groepenkast vernieuwen of uitbreiden"])]),
  ("Oude bedrading: vervangen of niet?", [
    "In woningen van vóór de jaren 70 komen wij nog bedrading zonder aarde tegen, of kabels met verouderde isolatie. Wij meten de installatie door en vertellen eerlijk wat moet en wat kan blijven.",
    ("tip", "Gaat u een oudere woning kopen of verbouwen? Laat de installatie vooraf doormeten. Dan weet u waar u aan toe bent.")]),
  ("Samenwerken met uw aannemer", [
    "Wij stemmen de planning af met uw aannemer, stukadoor en andere vakmensen. Zo ligt de elektra er op tijd in, voordat er gestuct of afgewerkt wordt."]),
  ("Oplevering", [
    "Na de aanleg meten wij alles door volgens NEN 1010. U krijgt een actueel groepenschema en uitleg."]),
 ],
 faq=[("Moet een hele woning herbedraad worden?","Niet altijd. Soms is alleen een deel verouderd. Wij meten het door en adviseren wat nodig is."),
      ("Kunnen jullie ook in een bewoond huis werken?","Ja. Wij werken netjes, dekken af en ruimen dagelijks op.")])

LONG["bedrijfsinstallaties"] = dict(
 intro="Voor kantoren, bedrijfsunits, winkels, praktijken en werkplaatsen in Midden-Nederland verzorgen wij de complete elektrotechnische installatie: van aanleg en uitbreiding tot onderhoud, storingen en NEN 3140-inspectie.",
 sections=[
  ("Wat wij voor bedrijven doen", [
    ("ul", ["Elektra bij inrichting of verbouwing van een bedrijfspand","Krachtstroom voor machines en werkplaatsen","Verlichting, ook led-vervanging","Data- en netwerkbekabeling","Laadpalen voor personeel en bezoekers, via Laadpuntsnel","Storingsdienst 24/7 met vast aanspreekpunt"])]),
  ("Bedrijfsunits en verzamelgebouwen", [
    "Een nieuwe bedrijfsunit is vaak casco. Wij maken een plan voor groepen, verlichting en krachtstroom dat past bij uw bedrijf, en leggen het aan volgens planning."]),
  ("Veilig werken en de NEN 3140", [
    "Als werkgever moet u kunnen aantonen dat uw elektrische installatie en arbeidsmiddelen veilig zijn. Met een periodieke NEN 3140-inspectie krijgt u een rapport met eventuele gebreken en het herstel."]),
 ],
 faq=[("Werken jullie ook buiten kantoortijd?","Ja. Om uw bedrijf niet stil te leggen kunnen wij werkzaamheden in overleg buiten openingstijden uitvoeren."),
      ("Hebben jullie een vast aanspreekpunt?","Ja. U heeft één contactpersoon die uw installatie kent.")])

LONG["nen-3140-inspectie"] = dict(
 intro="De NEN 3140 gaat over het veilig gebruik en beheer van elektrische installaties en arbeidsmiddelen in bedrijven. Met een periodieke inspectie toont u aan dat uw installatie veilig is.",
 sections=[
  ("Wat wordt er gecontroleerd?", [
    ("ul", ["De vaste installatie: groepenkasten, bekabeling, beveiliging en aarding","Arbeidsmiddelen: verlengsnoeren, apparaten en gereedschap","Visuele inspectie en metingen","Rapportage met bevindingen en advies"])]),
  ("Hoe vaak moet het?", [
    "De frequentie hangt af van het soort bedrijf en het risico. Kantoren zitten meestal aan de lage kant, werkplaatsen en bouwplaatsen hoger. Wij adviseren een passende termijn."]),
  ("Na de inspectie", [
    "U krijgt een duidelijk rapport. Gebreken herstellen wij direct of in overleg, zodat u weer voldoet."]),
 ],
 faq=[("Is NEN 3140 verplicht?","Werkgevers moeten volgens de Arbowet zorgen voor een veilige werkomgeving. De NEN 3140 is de gangbare manier om dat voor elektra aan te tonen. Verzekeraars vragen er ook vaak om."),
      ("Wat is het verschil met NEN 1010?","NEN 1010 gaat over het aanleggen van een installatie, NEN 3140 over het veilig gebruik en de periodieke controle.")])
