# Batch E: kennisbank uitbreiden. U-vorm, geen prijzen, geen harde beloftes.
def L(s,t): return f'<a href="{{{{U}}}}/{s}/">{t}</a>'
def ul(*xs): return '<ul>'+''.join(f'<li>{x}</li>' for x in xs)+'</ul>'
def ol(*xs): return '<ol>'+''.join(f'<li>{x}</li>' for x in xs)+'</ol>'
def P(*xs): return ''.join(f'<p>{x}</p>' for x in xs)
A={}

A['huurwoning-elektra']=dict(
lead='In een huurwoning is de verhuurder verantwoordelijk voor een veilige elektrische installatie. Kleine dingen regelt de huurder zelf. Hier leest u wie waarvoor zorgt, hoe u een gebrek meldt en wat u doet bij gevaar.',
secs=[('verhuurder','Wat regelt de verhuurder?',P('De verhuurder zorgt voor een veilige elektrische installatie: de groepenkast, de bedrading en de vaste onderdelen zoals vaste verlichting buiten en in gemeenschappelijke ruimtes. Ook rookmelders zijn de verantwoordelijkheid van de verhuurder: sinds 1 juli 2022 moet er op elke verdieping met een verblijfsruimte een rookmelder hangen.')),
('huurder','Wat regelt de huurder?',P('Kleine dingen, zoals een lamp vervangen of een stekker van uw eigen apparaat, regelt u zelf. Wat precies voor rekening van de huurder is, staat in het huurcontract en in de regels voor kleine herstellingen. Twijfelt u, vraag het dan na bij de verhuurder.')),
('gebrek-melden','Een gebrek melden',P('Meld een gebrek schriftelijk bij de verhuurder, met een omschrijving en eventueel foto\'s. Denk aan een groep die steeds uitvalt, stopcontacten zonder aarde in de keuken of een kapotte buitenlamp. Bewaar een kopie van uw melding.')),
('bij-gevaar','Bij gevaar',P(f'Bij een gevaarlijke situatie, zoals brandlucht, een schok of water bij de elektra, zet u de groep of de hoofdschakelaar uit en belt u direct de verhuurder of de storingsdienst die de verhuurder heeft opgegeven. Bij rook of vuur belt u 112. Lees ook {L("kennisbank-brandlucht-stopcontact-of-meterkast","brandlucht bij stopcontact of meterkast")}.')),
('zelf-aanpassen','Zelf iets aanpassen',P('Wilt u een extra stopcontact, een andere lamp aan het plafond of een eigen groep voor een droger? Overleg altijd eerst met de verhuurder. Vraag schriftelijke toestemming en laat het werk door een installateur doen. Bij het einde van de huur kan de verhuurder anders vragen om alles terug te brengen in de oude staat.')),
('voor-verhuurders','Voor verhuurders',P(f'Verhuurt u woningen, dan helpt periodiek onderhoud om storingen en klachten te voorkomen. Wij werken voor particuliere verhuurders en beheerders, met vaste afspraken voor onderhoud en storingen. Zie {L("beheer-onderhoud","beheer en onderhoud")}.'))],
faq=[('Mag ik als huurder zelf een stopcontact bijplaatsen?','Overleg altijd eerst met de verhuurder.'),
('Werken jullie voor verhuurders?','Ja, ook voor woningverhuurders en beheerders.'),
('Wie betaalt de rookmelders?','In een huurwoning de verhuurder.'),
('Mijn verhuurder reageert niet. Wat nu?','Leg uw melding schriftelijk vast. Bij een gevaarlijke situatie zet u de groep uit en belt u de verhuurder of zijn storingsdienst. Bij een blijvend geschil kunt u zich laten adviseren, bijvoorbeeld door een huurteam.')],
rel=[('beheer-onderhoud','Beheer en onderhoud','Voor verhuurders en beheerders'),('storingen','Storingsdienst 24/7','Bij gevaar direct hulp')])

A['alarmsysteem-kiezen']=dict(
lead='Een alarmsysteem schrikt inbrekers af en waarschuwt u als er iets mis is. Er zijn veel varianten, van een eenvoudig draadloos systeem tot een bedraad systeem met doormelding naar een meldkamer. Hier leest u waar u op let.',
secs=[('bedraad-of-draadloos','Bedraad of draadloos',P('Een bedraad systeem is stabiel en heeft geen batterijen in de sensoren. Het is ideaal bij nieuwbouw of een grote verbouwing. Een draadloos systeem is sneller geplaatst en flexibeler. In een bestaande woning kiezen veel mensen draadloos. Er zijn ook combinaties.')),
('onderdelen','Uit welke onderdelen bestaat het?',ul('Een centrale met bediening via een paneel of app.','Bewegingsmelders in de belangrijkste ruimtes.','Deur- en raamcontacten.','Een sirene binnen en eventueel buiten.','Eventueel rookmelders, watermelders of een paniekknop die op het alarm zijn aangesloten.')),
('doormelding','Doormelding',P('Bij een melding krijgt u een bericht op uw telefoon. Wilt u dat er iemand actie onderneemt, ook als u niet kunt reageren, dan kan het systeem doormelden naar een particuliere alarmcentrale. Die beoordeelt de melding en schakelt zo nodig hulp in.')),
('verzekering','Verzekering',P('Sommige verzekeraars stellen eisen aan het alarmsysteem, zeker bij bedrijven of bij een hoge inboedelwaarde. Soms moet het systeem gecertificeerd zijn en worden doorgemeld. Vraag het na voordat u kiest.')),
('combineren','Combineren met camera\'s en intercom',P(f'Veel systemen werken samen met camera\'s en een video-intercom. Zo ziet u bij een melding direct wat er aan de hand is. Zie {L("kennisbank-camera-ophangen-regels","camera ophangen: wat mag?")} en {L("kennisbank-video-intercom","video-intercom of slimme deurbel")}.')),
('wat-wij-doen','Wat wij doen',P(f'Wij adviseren welk systeem past bij uw woning of bedrijf, plaatsen het, sluiten het aan en leggen u uit hoe het werkt. Zie {L("beveiliging","beveiliging")}.'))],
faq=[('Kan ik het alarm combineren met camera\'s?','Ja, veel systemen werken samen.'),
('Hoe lang gaan de batterijen van draadloze sensoren mee?','Vaak een paar jaar, afhankelijk van het systeem.'),
('Gaat het alarm af door mijn huisdier?','Er zijn huisdiervriendelijke bewegingsmelders. Geef bij de keuze aan dat u een hond of kat heeft.'),
('Werkt het alarm bij stroomuitval?','Een goed systeem heeft een accu in de centrale en blijft een tijd werken.')],
rel=[('beveiliging','Beveiliging','Alarm, camera en intercom'),('bedrijfsinstallaties','Bedrijfsinstallaties','Beveiliging voor bedrijven')])

A['verlichting-keuken']=dict(
lead='Goede keukenverlichting bestaat uit werklicht en sfeerlicht. Plan het mee met het voorwerk, dan zitten de lichtpunten op de juiste plek en hoeft er later niets meer te worden gehakt. Hier leest u hoe u dat aanpakt.',
secs=[('werklicht','Werklicht',P(f'Boven het werkblad en de kookplaat wilt u veel licht zonder schaduw. Inbouwspots in het plafond, iets voor de bovenkastjes, of ledstrips onder de bovenkastjes zijn daar ideaal voor. Kies een neutraal witte lichtkleur, zodat u goed ziet wat u snijdt en kookt. Zie {L("kennisbank-inbouwspots-plaatsen","inbouwspots plaatsen")}.')),
('boven-het-kookeiland','Boven het kookeiland',P('Hanglampen boven het eiland hebben een lichtpunt nodig op de juiste plek in het plafond. Bepaal de positie aan de hand van het keukenontwerp, niet aan de hand van de oude keuken. Bij een kolomafzuiging boven het eiland houden wij rekening met de plek van de afzuiging.')),
('sfeer-en-bediening','Sfeer en bediening',ul('Ledstrips in plinten, onder het eiland of in vitrinekasten.','Aparte schakelaars of dimmers voor werklicht en sfeerlicht.','Een schakelaar bij elke ingang van de keuken.','Slimme bediening als u dat wilt. Zie '+L('kennisbank-slimme-schakelaars','slimme schakelaars')+'.')),
('ledstrips','Ledstrips en drivers',P('Ledstrips werken op een eigen voeding, de driver of transformator. Die moet bereikbaar blijven, bijvoorbeeld in een bovenkastje of achter een plint die los kan. Plan de plek van de driver dus mee.')),
('dimmen','Dimmen',P(f'Dimbare spots maken de keuken \'s avonds gezelliger. Kies dimbare ledlampen en een dimmer die daarvoor geschikt is. Lees {L("kennisbank-led-dimmer-kiezen","een dimmer voor led kiezen")}.')),
('voorwerk','Meenemen in het voorwerk',P(f'Wij leggen de lichtpunten, schakelaars en voedingen aan tijdens de {L("keuken-voorbereiden","keukenvoorbereiding")}, samen met de stopcontacten en groepen. Na de montage sluiten wij de verlichting aan.'))],
faq=[('Hebben ledstrips een eigen voeding nodig?','Ja, een driver of transformator. Die moet bereikbaar blijven.'),
('Kan alles achteraf?','Deels, maar met het voorwerk meenemen is netter.'),
('Hoeveel spots heb ik nodig?','Dat hangt af van de grootte van de keuken en de plafondhoogte. Wij maken een voorstel op basis van uw keukenontwerp.'),
('Welke lichtkleur is goed in de keuken?','Voor werklicht neutraal wit, voor sfeer warm wit. Dimbare spots geven de beste combinatie.')],
rel=[('verlichting','Verlichting','Spots en ledverlichting'),('keuken-voorbereiden','Keuken voorbereiden','Alles klaar voor de montage')])

A['buitenverlichting']=dict(
lead='Goede buitenverlichting maakt uw huis veiliger en de tuin gezelliger. Buiten gelden wel andere eisen dan binnen, vanwege regen, vocht en vorst. Hier leest u waar u op let bij gevel- en tuinverlichting.',
secs=[('geschikt-voor-buiten','Geschikt voor buiten',P('Kies armaturen met een beschermingsklasse voor buiten. Aan de gevel minimaal IP44, voor grondspots en lampen die in het gras of in de border staan hoger, zoals IP65 of IP67. De bekabeling moet geschikt zijn voor buiten en, waar hij de grond in gaat, voor in de grond.')),
('waar-licht','Waar wilt u licht?',ul('Bij de voordeur en het huisnummer.','Langs de oprit en het tuinpad.','Op het terras of de veranda.','Bij de schuur, het tuinhuis of de fietsenberging.','Sfeerlicht in de border of tegen een boom.')),
('bediening','Bediening',ul('Een bewegingsmelder bij de voordeur of oprit. Zie '+L('kennisbank-bewegingsmelder','bewegingsmelder')+'.','Een schemerschakelaar die vanzelf aangaat als het donker wordt.','Een schakelaar binnen of een app voor de tuinverlichting.','Een tijdklok, zodat het licht om middernacht uitgaat.')),
('eigen-groep','Eigen groep',P(f'Buitenverlichting en tuinstopcontacten zetten wij bij voorkeur op een eigen groep met aardlekbeveiliging. Zo valt het licht binnen niet uit bij vocht buiten. Slaat uw aardlek nu al af bij regen, lees dan {L("kennisbank-aardlek-slaat-af-bij-regen","aardlek slaat af bij regen")}.')),
('230-of-12-volt','230 volt of 12 volt?',P('Laagspanningssystemen van 12 of 24 volt zijn eenvoudiger aan te leggen en veilig bij beschadiging. Ze werken met een transformator die u aansluit op een buitenstopcontact. Voor krachtige verlichting langs een lange oprit of aan de gevel is 230 volt vaak beter. Wij adviseren wat past.')),
('grondkabel','Grondkabel',P(f'Een grondkabel ligt diep genoeg om niet beschadigd te raken bij spitten, vaak rond de 60 centimeter, en liefst in een beschermbuis. Gaat er ook stroom naar het tuinhuis, combineer het dan. Zie {L("kennisbank-tuinhuis-stroom","stroom naar het tuinhuis")}.'))],
faq=[('Kan ik 12 volt tuinverlichting zelf aanleggen?','Laagspanningssystemen zijn eenvoudiger. De transformator sluit u veilig aan op een buitenstopcontact.'),
('Hoe diep moet een grondkabel?','Diep genoeg om niet beschadigd te raken bij spitten, vaak rond de 60 centimeter, en liefst in een beschermbuis.'),
('Welke lichtkleur is mooi buiten?','Warm wit voor sfeer in de tuin, neutraal wit voor veiligheid bij de oprit.'),
('Mag mijn buitenlamp op de straat schijnen?','Liever niet. Richt de lamp op uw eigen erf, zodat buren en verkeer er geen last van hebben.')],
rel=[('verlichting','Verlichting','Binnen- en buitenverlichting'),('stopcontacten','Stopcontacten en schakelaars','Buitenstopcontacten')])

A['buitenstopcontact']=dict(
lead='Een buitenstopcontact is handig voor de tuin, het terras of de hogedrukreiniger. Het moet wel tegen weer en vocht kunnen. Een verkeerd stopcontact laat de aardlek bij regen afslaan. Hier leest u waar u op let.',
secs=[('de-juiste-uitvoering','De juiste uitvoering',P('Kies een spatwaterdicht stopcontact met klapdeksel, minimaal IP44. Op een plek waar het veel regent of waar met water wordt gespoten, liefst een hogere beschermingsklasse. Let op: het deksel beschermt alleen als het dicht is. Kies een uitvoering waarbij het deksel ook met een stekker erin zo goed mogelijk sluit.')),
('plaats','Plaats',P('Op een plek die u makkelijk bereikt, niet direct boven de grond en niet waar regenwater blijft staan. Bij de achterdeur, het terras of de oprit. Hangt het onder een overkapping of luifel, dan blijft het droger.')),
('beveiliging','Beveiliging',P(f'Een buitenstopcontact hoort achter een aardlekbeveiliging. Een eigen groep voorkomt dat een vochtprobleem buiten de rest van het huis laat uitvallen. Slaat de aardlek nu al af bij regen, lees dan {L("kennisbank-aardlek-slaat-af-bij-regen","aardlek slaat af bij regen")}.')),
('schakelbaar','Schakelbaar',P('Een buitenstopcontact kan schakelbaar zijn, met een schakelaar binnen of een slimme module. Zo zet u het uit als u het niet gebruikt en kunnen anderen er geen stroom van afnemen.')),
('elektrische-auto','Voor de elektrische auto?',P('Een buitenstopcontact is niet bedoeld om een elektrische auto langdurig te laden. Daarvoor is een laadpaal veiliger en sneller. Laadpalen installeren wij via ons eigen merk Laadpuntsnel.')),
('tuin','Meer in de tuin',P(f'Gaat u ook buitenverlichting aanleggen of stroom naar het tuinhuis, combineer het dan. Zie {L("kennisbank-buitenverlichting","buitenverlichting")} en {L("kennisbank-tuinhuis-stroom","stroom naar het tuinhuis")}.'))],
faq=[('Kan een buitenstopcontact schakelbaar zijn?','Ja, met een schakelaar binnen of een slimme module.'),
('Mag ik een verlengsnoer van binnen gebruiken?','Liever niet structureel. Een vast buitenstopcontact is veiliger.'),
('Mag ik mijn auto laden op een buitenstopcontact?','Af en toe met de juiste kabel, maar niet als vaste oplossing. Een laadpaal is veiliger.'),
('Hoe hoog hangt een buitenstopcontact?','Meestal op een handige werkhoogte en altijd ruim boven de grond, zodat er geen water in kan spatten.')],
rel=[('stopcontacten','Stopcontacten en schakelaars','Spatwaterdichte stopcontacten'),('verlichting','Verlichting','Tuin- en gevelverlichting')])

A['schakelmateriaal-vervangen']=dict(
lead='Nieuw schakelmateriaal geeft een ruimte direct een frissere uitstraling. Vergeelde schakelaars en losse stopcontacten zijn bovendien niet altijd veilig. Het vervangen is snel gedaan als de inbouwdozen goed zijn.',
secs=[('keuze','Keuze',P('Er zijn series in wit, zwart, antraciet, rvs, messing en mat of glanzend. Kies één serie voor het hele huis of per verdieping, zodat alles bij elkaar past. Een serie bevat schakelaars, stopcontacten, dimmers, usb-stopcontacten en vaak ook slimme varianten.')),
('waar-let-u-op','Waar let u op?',ul('Passen de nieuwe onderdelen in de bestaande dozen? Oudere dozen zijn soms te ondiep.','Zijn de dimmers geschikt voor led? Zie '+L('kennisbank-led-dimmer-kiezen','een dimmer voor led kiezen')+'.','Wilt u later slimme schakelaars? Kies dan een serie die dat ondersteunt. Zie '+L('kennisbank-slimme-schakelaars','slimme schakelaars')+'.','Wilt u stopcontacten met usb? Zie '+L('kennisbank-usb-stopcontact','stopcontact met usb')+'.')),
('meteen-controleren','Meteen controleren',P('Bij het vervangen controleren wij de verbindingen in de dozen en of er aarde is. Losse draden, verkleurde contacten of stopcontacten zonder randaarde komen dan naar boven. Zo ontdekt u ook verborgen gebreken.')),
('wanneer-vervangen','Wanneer vervangen?',ul('Bij verkleurde, gescheurde of losse schakelaars en stopcontacten.','Als stekkers los zitten in het stopcontact.','Bij een opknapbeurt of nieuwe kleur van de muren.','Als u overstapt op led en de oude dimmers niet meer werken.')),
('opbouw-of-inbouw','Opbouw of inbouw?',P('In de woonkamer en slaapkamers is inbouw het netst. In een garage, schuur of meterkast is opbouw prima en vaak steviger. Wilt u een opbouwschakelaar vervangen door inbouw, dan moet er een doos in de muur worden gemaakt.')),
('hoe-lang','Hoe lang duurt het?',P(f'Een paar ruimtes is vaak in een dagdeel klaar, een heel huis in één tot enkele dagen. Wilt u meteen extra stopcontacten, dan nemen wij dat mee. Zie {L("kennisbank-stopcontact-verplaatsen","stopcontact verplaatsen of bijplaatsen")}.'))],
faq=[('Kan ik alleen de afdekramen vervangen?','Soms, als het dezelfde serie is.'),
('Hoe lang duurt een heel huis?','Afhankelijk van het aantal punten één tot enkele dagen.'),
('Kan ik zelf een schakelaar vervangen?','Wij raden het af. Bij twijfel is het veiliger om het door een elektricien te laten doen.'),
('Kunnen jullie meerdere kleuren in huis mixen?','Ja. Veel mensen kiezen bijvoorbeeld zwart in de woonkamer en wit op de slaapkamers.')],
rel=[('stopcontacten','Stopcontacten en schakelaars','Vervangen en bijplaatsen'),('verlichting','Verlichting','Dimmers en verlichting')])

A['vaatwasser-aansluiten']=dict(
lead='Een vaatwasser vraagt drie aansluitingen: stroom, water en afvoer. Die moeten op de goede plek zitten, anders past het apparaat niet of loopt het water niet goed weg. Hier leest u wat er nodig is.',
secs=[('stroom','Stroom',P('Een vaatwasser verwarmt water en verbruikt daarbij veel stroom. Een eigen groep is daarom aan te raden. Het stopcontact zit meestal in het kastje naast de vaatwasser, niet erachter. Zo blijft het bereikbaar en heeft het geen last van warmte of vocht.')),
('water','Water',P('Er is een kraan met slangaansluiting nodig, meestal in het spoelkastje naast de vaatwasser. De meeste vaatwassers worden op koud water aangesloten. Sommige kunnen op warm water, maar dat heeft alleen zin als het warme water snel bij de kraan is.')),
('afvoer','Afvoer',P('De afvoerslang gaat naar de afvoer van de spoelbak, via een aansluitstuk met terugslagklep of een sifon met extra aansluiting. De slang moet even omhoog lopen, zodat het afvalwater niet terug kan stromen. Zie ook '+L('kennisbank-keuken-water-afvoer-verleggen','water en afvoer verleggen')+'.')),
('hoogte-en-plek','Hoogte en plek',P('Bij een hoog geplaatste vaatwasser of een vaatwasser verder van de spoelbak gelden andere maten. Volg het leidingschema van de keukenzaak. Een vaatwasser direct naast de spoelbak is het handigst: korte slangen en minder kans op verstopping.')),
('waterstop','Lekbeveiliging',P('Veel vaatwassers hebben een waterstop: een beveiliging die de watertoevoer afsluit bij een lek. Laat de slang niet knikken en zet hem niet klem achter het apparaat.')),
('meenemen','Meenemen in het voorwerk',P(f'Wij leggen de groep, het stopcontact, de kraan en de afvoer aan tijdens de {L("keuken-voorbereiden","keukenvoorbereiding")}. Lees ook {L("kennisbank-hoeveel-groepen-keuken","hoeveel groepen heeft een keuken nodig?")}.'))],
faq=[('Mag het stopcontact achter de vaatwasser?','Liever niet. Het is dan niet bereikbaar en kan door warmte of vocht beschadigen.'),
('Kan de vaatwasser op warm water?','Sommige wel, maar de meeste worden op koud water aangesloten.'),
('Mag de vaatwasser op dezelfde groep als de oven?','Liever niet. Beide verbruiken veel. Een eigen groep voorkomt dat de groep afslaat.'),
('Slaat de groep af als de vaatwasser verwarmt?','Dan zit er te veel op die groep of is het verwarmingselement defect. Lees '+L('kennisbank-groep-valt-steeds-uit','groep valt steeds uit')+'.')],
rel=[('keuken-voorbereiden','Keuken voorbereiden','Elektra, water en afvoer'),('groepenkast-uitbreiden','Groepenkast uitbreiden','Eigen groep voor de vaatwasser')])

A['elektra-nieuwbouw-meerwerk']=dict(
lead='Bij nieuwbouw kunt u via de aannemer extra stopcontacten, lichtpunten en groepen kiezen. Dat heet meerwerk. Soms is later laten aanpassen een goed alternatief. Hier leest u wat u het beste vooraf regelt en wat ook later kan.',
secs=[('via-meerwerk','Via meerwerk',P('Extra punten in de vloer en in betonwanden kunt u het beste via de aannemer laten aanbrengen, voordat er gestort wordt. Achteraf is dat veel lastiger. Denk aan een stopcontact of kookgroep voor een kookeiland, leidingen naar de tuin of een extra groep voor een warmtepomp of laadpaal.')),
('na-de-oplevering','Na de oplevering',P('Extra stopcontacten in gipswanden, spots in een verlaagd plafond, buitenverlichting, een netwerkkabel en extra groepen kunnen vaak goed na de oplevering. Soms is dat zelfs voordeliger, omdat u kunt kiezen wat u echt nodig heeft als u er woont.')),
('wat-vooraf','Wat regelt u liefst vooraf?',ul('Elektra in de vloer, zoals voor een kookeiland.','Leidingen in betonwanden.','Een loze leiding naar de oprit voor een laadpaal.','Een loze leiding naar zolder of de technische ruimte.','Voldoende groepen en ruimte in de groepenkast.')),
('vergelijk','Vergelijk',P('Vraag de meerwerklijst op en vergelijk wat logisch is om vooraf te doen en wat later kan. Wij denken graag mee, ook voordat u uw keuzes bij de aannemer indient.')),
('keuken','De keuken',P(f'Kiest u een keuken van een andere keukenzaak dan de aannemer, dan moeten de aansluitingen passen bij uw nieuwe keuken. Soms is het handiger om de keukenaansluitingen niet via de aannemer te laten doen en ze na de oplevering te laten aanpassen. Zie {L("keuken-voorbereiden","keuken voorbereiden")}.')),
('duurzaam','Duurzaam',P(f'Een nieuwbouwwoning heeft vaak al zonnepanelen en een warmtepomp. Een {L("thuisbatterij","thuisbatterij")} of laadpaal kan er later bij. Zorg dan dat er ruimte is in de groepenkast en een loze leiding naar de juiste plek.'))],
faq=[('Mag ik zelf een installateur kiezen na oplevering?','Ja, na de oplevering mag u zelf een installateur inschakelen.'),
('Vervalt mijn garantie?','Lees de voorwaarden van de aannemer. Werk op de installatie door derden kan gevolgen hebben voor de garantie op dat deel.'),
('Is meerwerk duurder dan later?','Dat verschilt. Wat in beton of de vloer moet, is vooraf bijna altijd beter. Andere punten vergelijken wij graag met u.'),
('Kunnen jullie de meerwerklijst beoordelen?','Ja. Stuur hem mee met uw plattegrond, dan denken wij mee.')],
rel=[('nieuwbouw-renovatie','Nieuwbouw en renovatie','Elektra bij nieuwbouw'),('elektrotechnische-installaties','Elektra aanleggen','Extra punten en groepen')])

A['keuken-stucwerk-schilderen']=dict(
lead='Na de leidingen worden de wanden gestuct en geschilderd. Zo staat de keuken straks tegen een strakke, afgewerkte wand. Hier leest u waarom dat vóór de montage moet, hoe lang het droogt en welke verf geschikt is.',
secs=[('waarom-voor-de-montage','Waarom vóór de montage?',P('Achter en tussen de kasten kunt u later niet meer bij. Door vooraf te stucen en te schilderen, is alles netjes, ook rond de stopcontacten, de afzuigkap en de plek waar de bovenkastjes komen. Ook sleuven van nieuwe leidingen worden zo onzichtbaar.')),
('volgorde','De volgorde',ol('Slopen van de oude keuken.','Leidingen voor elektra, water en afvoer.','Sleuven dichtzetten en de wanden stucen.','Drogen.','Schilderen.','Montage van de nieuwe keuken.')+P(f'Lees ook {L("kennisbank-keuken-planning-weken","hoeveel weken voor de keuken begint u?")}')),
('droogtijd','Droogtijd',P('Stucwerk moet goed drogen voordat er geschilderd wordt. Hoe lang dat duurt, hangt af van de dikte, het seizoen en de ventilatie. Schilder niet te vroeg: vocht in de muur kan de verf laten bladderen. Zorg tijdens het drogen voor ventilatie, maar zet geen bouwdroger vlak tegen de wand.')),
('welke-verf','Welke verf?',P('In een keuken is een goed afwasbare muurverf of latex aan te raden, zeker rond het werkblad als er geen achterwand komt. Rond de kookplaat komt vaak een achterwand van glas, steen of tegels. Daar hoeft de verf alleen tot de rand.')),
('achter-de-kasten','Achter de kasten',P('Strak stucwerk is niet altijd nodig achter hoge kasten. Wel waar de wand zichtbaar blijft, zoals boven de bovenkastjes, naast de koelkast en rond het raam. Wij bespreken vooraf wat nodig is.')),
('een-partij','Alles door één partij',P(f'Wij doen het slopen, de leidingen, het stucwerk en het schilderwerk. Zo hoeft u niet zelf vier vakmensen te plannen en is alles op tijd klaar voor de keukenmonteur. Zie {L("keuken-voorbereiden","keuken voorbereiden")} en {L("kennisbank-keuken-voorbereiden-checklist","de checklist")}.'))],
faq=[('Hoeft de wand achter de kasten ook gestuct?','Strak stucwerk is niet altijd nodig achter hoge kasten, wel waar de wand zichtbaar blijft.'),
('Doen jullie ook het schilderwerk?','Ja, als onderdeel van de keukenvoorbereiding.'),
('Kan het plafond meteen mee?','Ja. Een nieuw plafond of nieuwe spots nemen wij graag mee in dezelfde ronde.'),
('Kan ik zelf schilderen om kosten te besparen?','Ja, dat kan. Wij stemmen af wanneer de wand klaar is om te schilderen.')],
rel=[('keuken-voorbereiden','Keuken voorbereiden','Sloop, elektra, water, stucwerk en schilderwerk')])

A['elektra-verzekering-schade']=dict(
lead='Na schade door een elektrische oorzaak, zoals brand of een doorgebrand apparaat, vraagt de verzekeraar vaak wat er is gebeurd en of de installatie in orde was. Hier leest u wat u kunt verwachten en hoe u het goed vastlegt.',
secs=[('eerst-veiligheid','Eerst veiligheid',P('Bij rook of vuur belt u 112. Zet de stroom uit als dat veilig kan en raak beschadigde onderdelen niet aan. Na een brand of waterschade moet de installatie worden gecontroleerd voordat u de stroom weer aanzet.')),
('wat-kan-de-verzekeraar-vragen','Wat kan de verzekeraar vragen?',ul('Wat de oorzaak was.','Of de installatie volgens de normen was aangelegd.','Wie het werk heeft gedaan.','Of er bij bedrijven inspecties zijn uitgevoerd, zoals NEN 3140 of Scope 10.')),
('vastleggen','Vastleggen',ul('Maak foto\'s van de schade voordat er iets wordt opgeruimd, als dat veilig kan.','Bewaar beschadigde onderdelen en apparaten.','Noteer wat er gebeurde: tijdstip, wat u rook of zag, welke groep afsloeg.','Meld de schade zo snel mogelijk bij uw verzekeraar.')),
('rapport-van-de-installateur','Rapport van de installateur',P('Wij leggen vast wat de oorzaak was, wat er beschadigd is en wat er is hersteld. Daarbij meten wij de installatie door, zodat u weet dat de rest in orde is. Dat helpt bij de afhandeling met de verzekeraar.')),
('herstel','Herstel',P(f'Na het vastleggen herstellen wij de schade, waar nodig direct. Bij spoed zijn wij ook buiten kantoortijd bereikbaar via onze {L("storingen","storingsdienst")}.')),
('voorkomen','Voorkomen',P(f'Laat een oudere installatie nakijken, vervang verouderde groepenkasten en laat bij bedrijven periodiek inspecteren. Zie {L("kennisbank-draaistoppen-vervangen","draaistoppen vervangen")}, {L("kennisbank-thermografie-elektra","thermografie")} en {L("nen-3140-inspectie","NEN 3140-inspectie")}.'))],
faq=[('Moet ik foto\'s maken?','Ja, maak foto\'s van de schade voordat er iets wordt opgeruimd, als dat veilig kan.'),
('Kunnen jullie snel herstellen?','Ja, bij spoed ook buiten kantoortijd.'),
('Vergoedt de verzekering een kapot apparaat door een piek?','Dat hangt af van uw polis. Vraag het na bij uw verzekeraar.'),
('Is mijn installatie na de schade nog veilig?','Laat hem altijd eerst doormeten voordat u alles weer gebruikt.')],
rel=[('storingen','Storingsdienst 24/7','Snel herstel na schade'),('nen-3140-inspectie','NEN 3140-inspectie','Voor bedrijven')])

A['kokendwaterkraan-aansluiten']=dict(
lead='Een kokendwaterkraan heeft een boiler of reservoir in het onderkastje. Daarvoor zijn stroom, water en soms een afvoer nodig. Hier leest u wat er moet gebeuren, zodat de kraan direct kan worden geplaatst.',
secs=[('stroom','Stroom',P('De boiler krijgt een stopcontact in het onderkastje. Een eigen groep is aan te raden, zeker in een keuken met veel apparaten. Het reservoir warmt af en toe bij om het water op temperatuur te houden, en dat vraagt even veel vermogen.')),
('water','Water',P('Er is een koudwateraansluiting nodig met een hoekstopkraan. Bij sommige systemen ook een warmwateraansluiting voor de mengkraan. Heeft u een waterontharder of filter, dan houden wij daar rekening mee.')),
('ruimte-en-afvoer','Ruimte en afvoer',P('Het reservoir staat in het spoelkastje en neemt daar ruimte in, naast de afvoer en eventueel een afvalbak. Bij sommige uitvoeringen komt er een overstortventiel met een aansluiting op de afvoer. Check de maten van het reservoir voordat u de kastindeling kiest.')),
('combineren','Combineren met bruisend of gekoeld water',P('Sommige kranen leveren ook gekoeld of bruisend water. Daarvoor staat er nog een apparaat in het kastje, dat ook een stopcontact nodig heeft. Plan dan twee stopcontacten in het spoelkastje.')),
('meenemen-in-het-voorwerk','Meenemen in het voorwerk',P(f'Wij nemen de aansluitingen mee in de {L("keuken-voorbereiden","keukenvoorbereiding")}, volgens het leidingschema. Lees ook {L("kennisbank-hoeveel-groepen-keuken","hoeveel groepen heeft een keuken nodig?")}.')),
('bestaande-keuken','In een bestaande keuken',P(f'Wilt u een kokendwaterkraan in een bestaande keuken, dan is er vaak geen stopcontact in het spoelkastje. Wij leggen er een aan, liefst op een eigen groep. Zie {L("kennisbank-stopcontact-verplaatsen","stopcontact bijplaatsen")}.'))],
faq=[('Kan de kraan op dezelfde groep als de vaatwasser?','Liever niet. Beide verbruiken veel stroom bij het opwarmen.'),
('Monteren jullie de kraan zelf?','Wij maken de aansluitingen klaar. De kraan wordt meestal door de keukenmonteur geplaatst.'),
('Verbruikt een kokendwaterkraan veel?','Hij houdt het water de hele dag heet. Veel modellen hebben een eco-stand of tijdschakeling.'),
('Kan het reservoir in een ander kastje?','Soms wel, als de leidingen niet te lang worden. Kijk in de handleiding van de fabrikant.')],
rel=[('keuken-voorbereiden','Keuken voorbereiden','Elektra en water in één keer'),('inductiekookplaat-aansluiten','Inductie aansluiten','Kookgroep en perilex')])

A['groepenkast-merk']=dict(
lead='Er zijn verschillende bekende merken groepenkasten. Belangrijker dan het merk zijn de opbouw, de beveiliging per groep en de ruimte voor de toekomst. Hier leest u waar u op let bij een nieuwe groepenkast.',
secs=[('bekende-merken','Bekende merken',P('Wij werken met A-merken zoals Hager, ABB en Schneider Electric. Deze merken zijn betrouwbaar, voldoen aan de normen en onderdelen zijn jaren later nog leverbaar. Dat is belangrijk als u de kast later wilt uitbreiden.')),
('waar-let-u-op','Waar let u op?',ul('Een aardlekautomaat per groep. Zie '+L('kennisbank-aardlekautomaat-of-aardlekschakelaar','aardlekautomaat of aardlekschakelaar')+'.','Genoeg groepen voor nu, plus reserve.','Een duidelijk groepenschema en gemerkte groepen.','Een hoofdschakelaar die past bij uw aansluiting.','Waar nodig overspanningsbeveiliging. Zie '+L('kennisbank-overspanningsbeveiliging','overspanningsbeveiliging')+'.')),
('ruimte-voor-later','Ruimte voor later',P(f'Een warmtepomp, inductiekookplaat, thuisbatterij of laadpaal vraagt elk een eigen groep. Plan daarom vrije plekken in, ook als u die apparaten nog niet heeft. Bij een 1-fase aansluiting kan het verstandig zijn de kast al voor te bereiden op 3-fase. Zie {L("kennisbank-1-fase-of-3-fase","1-fase of 3-fase")}.')),
('combineren','Merken combineren',P('Binnen één kast werken wij met één merk. Onderdelen van verschillende merken passen niet altijd goed op elkaar en dat kan de veiligheid en garantie beïnvloeden. Bij een uitbreiding van een bestaande kast kiezen wij hetzelfde merk als de kast.')),
('levensduur','Levensduur',P('Een goede kast gaat tientallen jaren mee. Test wel regelmatig de aardlekbeveiliging met de testknop. Zie '+L('kennisbank-aardlek-testknop','de testknop van uw aardlekschakelaar')+'.')),
('advies-op-maat','Advies op maat',P(f'Welke kast het beste past, hangt af van uw woning en plannen. In de offerte staat precies welke kast en hoeveel groepen u krijgt. Lees ook {L("kennisbank-groepenkast-vervangen-kosten","wat kost een groepenkast vervangen")}.'))],
faq=[('Kan ik onderdelen van verschillende merken combineren?','Liever niet. Binnen één kast werken wij met één merk.'),
('Hoe lang gaat een groepenkast mee?','Een goede kast gaat tientallen jaren mee.'),
('Mag ik zelf een merk kiezen?','Ja. Heeft u een voorkeur, geef die dan door bij de offerteaanvraag.'),
('Is een duurder merk beter?','Alle A-merken zijn goed. Het verschil zit vooral in de opbouw en de ruimte voor uitbreiding.')],
rel=[('groepenkast-vervangen','Groepenkast vervangen','A-merk met aardlekautomaten'),('groepenkast-uitbreiden','Groepenkast uitbreiden','Hetzelfde merk bijplaatsen')])
