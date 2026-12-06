# Batch C: kennisbank uitbreiden. U-vorm, geen prijzen, geen harde beloftes.
def L(s,t): return f'<a href="{{{{U}}}}/{s}/">{t}</a>'
def ul(*xs): return '<ul>'+''.join(f'<li>{x}</li>' for x in xs)+'</ul>'
def ol(*xs): return '<ol>'+''.join(f'<li>{x}</li>' for x in xs)+'</ol>'
def P(*xs): return ''.join(f'<p>{x}</p>' for x in xs)
A={}

A['bewegingsmelder']=dict(
lead='Een bewegingsmelder doet het licht aan als er iemand is en weer uit als er niemand meer is. Handig, veilig en zuinig. Hier leest u waar een melder van pas komt, welke soorten er zijn en hoe u voorkomt dat het licht steeds onnodig aangaat.',
secs=[('waar-handig','Waar is een bewegingsmelder handig?',ul('Bij de voordeur, oprit en het tuinpad.','In de gang, trapkast, berging en garage.','In het toilet of de bijkeuken.','In gemeenschappelijke ruimtes van een appartementengebouw, zoals een trappenhuis of fietsenberging.')+P('Overal waar u met volle handen binnenkomt of waar het licht vaak blijft branden, scheelt een melder gedoe en stroom.')),
('soorten','Welke soorten zijn er?',ul('<b>In de lamp of het armatuur:</b> een buitenlamp met ingebouwde melder.','<b>Losse melder aan muur of plafond:</b> handig om meerdere lampen te schakelen.','<b>Melder in plaats van de lichtschakelaar:</b> voor gang, toilet of trapkast.','<b>Aanwezigheidsmelder:</b> gevoeliger dan een gewone bewegingsmelder. Ziet ook kleine bewegingen, bijvoorbeeld van iemand die aan een bureau zit. Vaak gebruikt in kantoren.')+P('Buiten heeft een melder meestal ook een schemerschakelaar: hij schakelt alleen als het donker is.')),
('afstellen','Goed afstellen',P('Stel de gevoeligheid, het bereik en de brandtijd goed af. Zo voorkomt u dat het licht aangaat door een kat, voorbijrijdende auto\'s of de wind in de struiken. Richt een buitenmelder liever op uw eigen pad dan op de stoep of de straat.','De brandtijd is de tijd dat het licht aan blijft na de laatste beweging. In een gang is een minuut vaak genoeg, op een oprit wat langer.')),
('led','Bewegingsmelder en led',P(f'Niet elke melder werkt goed met ledlampen. Oudere melders zijn gemaakt voor gloeilampen. Met led kan het licht dan nagloeien of knipperen. Kies een melder die geschikt is voor led. Zie ook {L("kennisbank-lampen-flikkeren","lampen flikkeren of knipperen")}.')),
('aanleggen','Aanleggen',P(f'Een melder in plaats van een schakelaar is meestal snel geplaatst. Voor een melder buiten of op een nieuwe plek leggen wij een leiding aan. Gaat u de buitenverlichting vernieuwen, neem de melders dan meteen mee. Lees ook {L("kennisbank-buitenverlichting","buitenverlichting")}.'))],
faq=[('Werkt een bewegingsmelder met ledlampen?','Ja, als de melder geschikt is voor led.'),
('Kan ik het licht ook handmatig aanzetten?','Veel melders hebben een stand voor altijd aan, of werken samen met een gewone schakelaar.'),
('Waarom gaat het licht aan terwijl er niemand is?','Vaak door de wind in planten, warmte van een ventilatieopening of verkeer op straat. Pas de gevoeligheid of de richting aan.'),
('Kan een melder samen met een slimme lamp?','Ja. Er zijn ook slimme melders die met een app of slim huis-systeem werken. Zie '+L('kennisbank-slimme-schakelaars','slimme schakelaars')+'.')],
rel=[('verlichting','Verlichting','Binnen- en buitenverlichting'),('stopcontacten','Stopcontacten en schakelaars','Schakelaars vervangen')])

A['elektra-badkamer-verbouwen']=dict(
lead='Bij een badkamerverbouwing gaan muren en vloeren open. Dat is het ideale moment om de elektra goed te regelen. Hier ziet u wat u vooraf moet plannen, welke regels er gelden en wanneer de elektricien in de planning komt.',
secs=[('wat-plannen','Wat moet u plannen?',ul('Plafondverlichting of spots, geschikt voor de badkamer.','Spiegelverlichting of een spiegelkast met licht en stopcontact.','Stopcontacten buiten de zones, bijvoorbeeld voor de föhn en tandenborstel.','Een ventilator, eventueel met vochtsensor of nalooptijd.','Elektrische vloerverwarming of een handdoekradiator.','Aardlekbeveiliging en bij voorkeur een eigen groep.')+P('Maak een plattegrond met de plek van het bad, de douche, de wastafel en het toilet. Daarop tekenen wij waar de elektra kan komen.')),
('zones','De zones',P(f'De NEN 1010 bepaalt wat waar mag in de badkamer. Rond het bad en de douche gelden zones waarin geen gewone stopcontacten mogen en waar verlichting spatwaterdicht moet zijn. Bij een inloopdouche zonder bak gelden de zones vanaf de douchekop en de afvoer. Lees meer bij {L("kennisbank-stopcontact-badkamer","stopcontact in de badkamer: wat mag waar?")}.')),
('verlichting','Verlichting',P(f'Een combinatie werkt het best: algemene verlichting aan het plafond en goed licht bij de spiegel. Spots boven de douche moeten een hoge beschermingsklasse hebben. Dimbare verlichting is prettig voor \'s avonds. Zie ook {L("verlichting","verlichting")}.')),
('verwarming','Vloerverwarming en handdoekradiator',P('Elektrische vloerverwarming is comfortabel, maar verbruikt stroom. Een thermostaat met klok helpt om alleen te verwarmen als het nodig is. Een elektrische handdoekradiator krijgt bij voorkeur een eigen groep of in elk geval een vaste aansluiting.')),
('timing','Timing',ol('Ontwerp en plattegrond klaar.','Sloopwerk.','De elektricien legt leidingen en dozen aan, samen met de loodgieter.','Tegelwerk en stucwerk.','De elektricien komt terug voor de afmontage: lampen, stopcontacten, ventilator en verwarming.')+P('Plan de elektricien dus vóór het tegelwerk. Achteraf een leiding wegwerken in nieuwe tegels is lastig.')),
('groepenkast','Past het in de groepenkast?',P(f'Een nieuwe badkamer met vloerverwarming, handdoekradiator en misschien een wasmachine vraagt meer van de groepenkast. Is er geen ruimte, dan {L("groepenkast-uitbreiden","breiden wij de kast uit")}.'))],
faq=[('Is elektrische vloerverwarming zuinig?','Het is comfortabel, maar het verbruikt stroom. Een thermostaat met klok helpt.'),
('Moet een handdoekradiator op een eigen groep?','Een elektrische bij voorkeur wel, of in elk geval op een groep zonder andere zware verbruikers.'),
('Doen jullie ook het tegelwerk?','Nee, wij doen de elektra. Wij stemmen de planning af met uw tegelzetter of aannemer.'),
('Kan de lichtschakelaar in de badkamer?','Liever buiten de badkamer of buiten de zones. Wij kijken wat bij uw indeling past.')],
rel=[('elektrotechnische-installaties','Elektra aanleggen','Leidingen en groepen'),('verlichting','Verlichting','Badkamerverlichting'),('nieuwbouw-renovatie','Nieuwbouw en renovatie','Elektra bij een verbouwing')])

A['elektra-garage-oprit']=dict(
lead='De garage is vaak meer dan een plek voor de auto. Met de juiste elektra wordt het een fijne werkplaats, hobbyruimte of bergruimte. Hier leest u wat u nodig heeft, van goede verlichting tot krachtstroom.',
secs=[('basis','De basis',ul('Goede ledverlichting, eventueel met bewegingsmelder.','Voldoende stopcontacten op werkhoogte, bijvoorbeeld boven de werkbank.','Een eigen groep met aardlekbeveiliging.','Een lichtschakelaar bij elke deur.')),
('werkplaats','Werkplaats of hobbyruimte',P(f'Gebruikt u elektrisch gereedschap, een compressor of een lasapparaat? Dan zijn meer stopcontacten en soms meerdere groepen nodig. Voor zware machines, zoals een zaagtafel of grote compressor, kan krachtstroom nodig zijn. Lees {L("kennisbank-krachtstroom-werkplaats","krachtstroom in de werkplaats")}.')),
('vriezer-en-wasmachine','Vriezer, wasmachine en droger',P(f'Staat er een vriezer, wasmachine of droger in de garage, geef die dan een eigen stopcontact. Een wasmachine en droger krijgen bij voorkeur ieder een eigen groep. Zie {L("kennisbank-wasmachine-droger-eigen-groep","wasmachine en droger op een eigen groep")}.')),
('laadpaal','Een laadpaal',P('Wilt u in of bij de garage elektrisch laden, dan is een laadpaal veiliger en sneller dan een gewoon stopcontact. Laadpalen installeren wij via ons eigen merk Laadpuntsnel. Wij zorgen dat de groepenkast er klaar voor is.')),
('vocht','Een vochtige ruimte',P('Een garage kan vochtig en koud zijn. Kies spatwaterdichte stopcontacten en armaturen. Leg kabels in buizen of goten, zodat ze niet beschadigen.')),
('oprit','Verlichting op de oprit',P(f'Verlichting langs de oprit en bij de garagedeur maakt thuiskomen veiliger. Met een bewegingsmelder of schemerschakelaar brandt het alleen als het nodig is. Zie {L("kennisbank-buitenverlichting","buitenverlichting")} en {L("kennisbank-bewegingsmelder","bewegingsmelder")}.')),
('verdeelkast','Een eigen verdeelkast',P(f'Bij veel groepen in de garage is een kleine verdeelkast handig. Die krijgt één voedingskabel vanuit de meterkast. Een losstaande garage sluiten wij aan met een grondkabel. Zie ook {L("kennisbank-tuinhuis-stroom","stroom naar het tuinhuis of de schuur")}.'))],
faq=[('Kan de garage een eigen verdeelkast krijgen?','Ja, bij veel groepen is een onderverdeelkast handig.'),
('Kan er een laadpaal in de garage?','Ja, via ons eigen merk Laadpuntsnel.'),
('Heb ik krachtstroom nodig voor mijn gereedschap?','Voor gewoon gereedschap niet. Voor zware machines soms wel. Kijk op het typeplaatje van de machine of vraag het ons.'),
('Mag een vriezer op een gewoon stopcontact?','Ja. Kies wel een vaste plek en geen stekkerdoos.')],
rel=[('elektrotechnische-installaties','Elektra aanleggen','Nieuwe groepen en stopcontacten'),('3-fase-aansluiting','3-fase aansluiting','Krachtstroom thuis'),('verlichting','Verlichting','Garage- en opritverlichting')])

A['elektra-renovatie-bewoond']=dict(
lead='De elektra vervangen hoeft niet te betekenen dat u uw huis uit moet. Met een goede aanpak gaat het in fases, terwijl u er gewoon blijft wonen. Hier leest u hoe wij dat doen en wat u kunt verwachten.',
secs=[('eerst-meten','Eerst meten en plannen',P('Wij beginnen met het doormeten van de bestaande installatie. Dan weet u wat goed is, wat moet en wat kan wachten. Daarna maken wij samen een plan: welke ruimtes eerst, waar extra stopcontacten en lampen komen en wanneer de groepenkast aan de beurt is.')),
('in-fases','In fases',P('Wij werken per verdieping of per ruimte. Elke avond is er weer stroom in de ruimtes waar u die nodig heeft. Vaak beginnen wij met de groepenkast, zodat de nieuwe leidingen direct goed beveiligd zijn.')),
('stof-en-rommel','Stof en rommel',P('Waar gefreesd moet worden, beschermen wij vloeren en meubels en zuigen wij het stof direct af. Waar het kan, gebruiken wij bestaande buizen, of leggen wij leidingen in plafonds, vloeren en kokers. Zo blijft het hak- en breekwerk beperkt.')),
('wat-u-kunt-doen','Wat u kunt doen',ul('Maak de ruimtes waar wij werken zo leeg mogelijk.','Zet breekbare spullen weg en dek de vloer af waar u dat zelf wilt doen.','Denk vooraf na over extra stopcontacten, netwerkpunten en verlichting.','Spreek af wie het stucwerk en schilderwerk na het frezen doet.')),
('afronding','Afronding',P('Na het werk wordt de installatie doorgemeten en krijgt u een nieuw groepenschema. Waar gefreesd is, wordt plaatselijk hersteld, zodat de wanden klaar zijn voor het schilderwerk.')),
('combineren','Combineren met een verbouwing',P(f'Gaat u ook de keuken of badkamer vernieuwen, plan het elektrawerk dan in dezelfde periode. Dat scheelt dubbel werk. Zie {L("keuken-voorbereiden","keuken voorbereiden")}, {L("kennisbank-elektra-badkamer-verbouwen","badkamer verbouwen")} en {L("kennisbank-elektra-oud-huis","elektra in een oud huis")}.'))],
faq=[('Hoe lang duurt een complete woning?','Afhankelijk van de grootte een aantal dagen tot een paar weken.'),
('Moet al het stucwerk opnieuw?','Meestal alleen plaatselijk herstel waar gefreesd is.'),
('Zit ik dagen zonder stroom?','Nee. Wij werken per ruimte of verdieping. De stroom is meestal alleen overdag een deel van de tijd uit.'),
('Kan het ook in delen, verspreid over een langere tijd?','Ja. Wij maken een plan dat u stap voor stap kunt uitvoeren.')],
rel=[('elektrotechnische-installaties','Elektra aanleggen','Nieuwe bedrading'),('nieuwbouw-renovatie','Nieuwbouw en renovatie','Elektra bij een verbouwing'),('groepenkast-vervangen','Groepenkast vervangen','De basis op orde')])

A['elektra-zolder']=dict(
lead='Een zolder die een echte kamer wordt, heeft meer nodig dan één lamp en een stopcontact. Of het nu een slaapkamer, werkplek of hobbyruimte wordt: met de juiste elektra wordt het een volwaardige kamer.',
secs=[('basis','De basis',ul('Een eigen groep voor de zolder.','Voldoende stopcontacten, ook bij het bureau en naast het bed.','Verlichting met een schakelaar bij de trap, zodat u het licht aan kunt doen voordat u naar boven loopt.','Een rookmelder als het een slaapkamer wordt. Zie '+L('kennisbank-rookmelders-verplicht','rookmelders')+'.')),
('werkplek','Een werkplek',P(f'Werkt u thuis op zolder, zorg dan voor genoeg stopcontacten bij het bureau en een netwerkaansluiting. Een kabel is stabieler dan wifi, zeker voor videobellen. Lees {L("kennisbank-netwerkkabel-aanleggen","netwerkkabel aanleggen")}.')),
('comfort','Comfort: koelen en verwarmen',P(f'Een zolder wordt in de zomer warm en in de winter koud. Een airco of elektrische verwarming heeft meestal een eigen groep nodig. Zie {L("kennisbank-airco-aansluiten","airco aansluiten")} en {L("kennisbank-infraroodpanelen","infraroodpanelen")}.')),
('met-de-isolatie-mee','Met de isolatie mee',P('Plan de leidingen voordat de dakisolatie en het plaatwerk erin gaan. Dan verdwijnt alles netjes in de wand. Achteraf moeten leidingen in opbouw of in een goot.')),
('vanaf-de-meterkast','Vanaf de meterkast naar boven',P(f'De nieuwe groep loopt vanaf de groepenkast naar zolder, vaak via de trapkast, een bestaande leidingkoker of langs de cv-leidingen. Zit de groepenkast vol, dan breiden wij hem uit. Komen er veel groepen op zolder, dan kan een kleine verdeelkast op zolder handig zijn. Zie {L("kennisbank-meterkast-vol","meterkast vol")}.')),
('dakkapel','Dakkapel of dakraam',P('Komt er een dakkapel of dakraam bij, dan is dat een goed moment om ook verlichting en stopcontacten mee te nemen. Wij stemmen af met de aannemer.'))],
faq=[('Moet een airco op een eigen groep?','Ja, in de meeste gevallen.'),
('Kan de groep naar zolder via de trapkast?','Vaak wel, of via een bestaande leidingkoker.'),
('Hoeveel stopcontacten heb ik nodig op zolder?','Reken op minstens twee dubbele stopcontacten per wand die u gebruikt, plus extra bij het bureau.'),
('Is een rookmelder verplicht op zolder?','Als het een slaapkamer of verblijfsruimte wordt, ja. Ook de vluchtroute naar beneden moet rookmelders hebben.')],
rel=[('elektrotechnische-installaties','Elektra aanleggen','Nieuwe groepen en leidingen'),('groepenkast-uitbreiden','Groepenkast uitbreiden','Extra groep voor zolder')])

A['elektrische-boiler']=dict(
lead='Een elektrische boiler verwarmt water met een element dat flink wat stroom vraagt. Een goede aansluiting voorkomt dat de groep steeds afslaat. Hier leest u het verschil tussen een close-in boiler en een grote boiler, en wat er voor de aansluiting nodig is.',
secs=[('close-in-boiler','Close-in boiler',P('Een close-in boiler is een klein boilertje onder het aanrecht, voor warm water in de keuken. Hij werkt op een stopcontact in het kastje. Omdat het verwarmingselement veel vermogen vraagt, zet u hem liefst op een groep zonder andere zware verbruikers, zoals de vaatwasser of oven.')),
('grotere-boiler','Grotere boiler',P('Een boiler voor warm water in de hele woning, bijvoorbeeld 80 of 120 liter, heeft een eigen groep nodig. Vaak wordt hij vast aangesloten. Bij grote boilers is soms een zwaardere groep of 3-fase nodig. Wij kijken naar het vermogen op het typeplaatje.')),
('kokendwaterkraan','Kokendwaterkraan',P(f'Een kokendwaterkraan heeft ook een eigen reservoir onder het aanrecht. Die krijgt bij voorkeur een eigen groep. Lees {L("kennisbank-kokendwaterkraan-aansluiten","kokendwaterkraan aansluiten")}.')),
('water','Water en veiligheid',P('Een boiler wordt ook aangesloten op de waterleiding, met een inlaatcombinatie en een overstort naar de afvoer. Zo kan de druk in de boiler niet te hoog oplopen. Boiler en elektra moeten goed gescheiden en droog zijn. Wij doen de elektra en, als onderdeel van de keukenvoorbereiding, ook de wateraansluiting.')),
('zonnepanelen','Combineren met zonnepanelen',P(f'Een boiler kan slim worden geschakeld, zodat hij warmt als uw zonnepanelen veel opwekken. Zo gebruikt u meer van uw eigen zonnestroom. Nu {L("kennisbank-salderen-stopt-thuisbatterij","salderen stopt")}, wordt dat interessanter.')),
('valt-uit','Groep slaat af bij de boiler?',P(f'Slaat de groep af als de boiler aanslaat, dan zit er te veel op die groep of is het element defect. Slaat de aardlek af, dan kan het element lekken. Lees {L("kennisbank-groep-valt-steeds-uit","groep valt steeds uit")}.'))],
faq=[('Kan een close-in boiler op dezelfde groep als de vaatwasser?','Liever niet.'),
('Plaatsen jullie de boiler ook?','Wij verzorgen de elektra en de wateraansluiting.'),
('Kan een boiler op een stopcontact?','Een close-in boiler wel. Een grote boiler wordt meestal vast aangesloten op een eigen groep.'),
('Verbruikt een boiler veel stroom?','Hij houdt het water op temperatuur en verbruikt daardoor ook als u niets tapt. Een tijdschakeling of slimme sturing helpt.')],
rel=[('groepenkast-uitbreiden','Groepenkast uitbreiden','Eigen groep voor de boiler'),('keuken-voorbereiden','Keuken voorbereiden','Elektra en water in één keer')])

A['keuken-water-afvoer-verleggen']=dict(
lead='Komt de spoelbak, vaatwasser of kokendwaterkraan op een andere plek, dan moeten water en afvoer mee. Hier leest u wat er komt kijken bij het verleggen, waar u op let bij een kookeiland en hoe wij het combineren met de elektra.',
secs=[('water','Water',P('De koud- en eventueel warmwaterleidingen worden verlegd naar de nieuwe plek. In het spoelkastje komen hoekstopkranen, zodat u de kraan, vaatwasser of kokendwaterkraan apart kunt afsluiten. Krijgt u een koelkast met waterdispenser of ijsblokjesmaker, dan komt daar ook een aansluiting voor.')),
('afvoer','Afvoer',P('Een afvoer moet afschot hebben, zodat het water goed wegloopt. Reken op ongeveer een centimeter per meter. Hoe verder de spoelbak van de bestaande afvoer ligt, hoe belangrijker dat wordt. Soms gaat de afvoer via de vloer, soms langs de wand achter de kastjes.')),
('kookeiland','Spoelbak in het kookeiland',P(f'Een spoelbak in een kookeiland kan, maar dan moet de afvoer via de vloer. Bij een betonvloer betekent dat sleuven of boren, bij een houten vloer of kruipruimte gaat het vaak makkelijker. Ook de elektra voor het eiland moet via de vloer. Zie {L("kookeiland-aansluiten","kookeiland aansluiten")} en {L("kennisbank-keuken-stopcontact-eiland","stopcontact in het kookeiland")}.')),
('leidingschema','Volgens het leidingschema',P(f'De keukenzaak levert een leidingschema met de exacte plek en hoogte van water, afvoer en stopcontacten. Daar werken wij mee. Klopt iets niet of past het niet bij de bestaande situatie, dan overleggen wij met u en de keukenzaak. Zie {L("kennisbank-leidingschema-lezen","een leidingschema lezen")}.')),
('in-een-ronde','In één ronde',P(f'Wij leggen water, afvoer en elektra in dezelfde ronde aan, zodat alles klaar is voor het stucwerk. Daarna doen wij het stucwerk en schilderwerk, zodat de keukenmonteur direct kan beginnen. Zie {L("keuken-voorbereiden","keuken voorbereiden")}.'))],
faq=[('Kan de spoelbak in het kookeiland?','Ja, mits de afvoer via de vloer kan.'),
('Doen jullie ook het loodgieterswerk?','Ja, als onderdeel van de keukenvoorbereiding.'),
('Hoeveel afschot heeft een afvoer nodig?','Ongeveer een centimeter per meter. Bij een lange afvoer letten wij daar extra op.'),
('Kan de vaatwasser ver van de spoelbak?','Liever niet. Een vaatwasser naast de spoelbak voorkomt lange afvoerslangen.')],
rel=[('keuken-voorbereiden','Keuken voorbereiden','Sloop, elektra, water en stucwerk'),('kookeiland-aansluiten','Kookeiland aansluiten','Elektra en water via de vloer')])

A['krachtstroom-werkplaats']=dict(
lead='Zware machines draaien op krachtstroom. Een goede aanleg voorkomt storingen en gevaarlijke situaties. Hier leest u wat krachtstroom is, welke stopcontacten er zijn en wat er nodig is in een werkplaats, schuur of garage.',
secs=[('wat-is-krachtstroom','Wat is krachtstroom?',P(f'Krachtstroom is stroom over drie fasen, met 400 volt tussen de fasen. Daarmee draaien zware machines soepeler en met meer vermogen dan op een gewoon stopcontact. Voor krachtstroom is een 3-fase aansluiting nodig. Lees {L("kennisbank-1-fase-of-3-fase","1-fase of 3-fase")}.')),
('cee-stopcontacten','CEE-stopcontacten',P('Voor krachtstroom worden rode CEE-stopcontacten gebruikt, in verschillende stroomsterktes, zoals 16 en 32 ampère. De machine bepaalt welke u nodig heeft. Blauwe CEE-stopcontacten zijn voor 230 volt, bijvoorbeeld voor buitengebruik of een bouwplaats.')),
('eigen-groepen','Eigen groepen',P('Elke zware machine krijgt een eigen groep, met de juiste beveiliging. Zo valt niet de hele werkplaats uit als één machine een storing heeft. Bij motoren die hard aanlopen, zoals een compressor, kiezen wij een beveiliging die daar tegen kan.')),
('verdeelkast','Een verdeelkast in de werkplaats',P(f'Staat de werkplaats los van het huis of bedrijfspand, dan komt er een eigen verdeelkast. Die wordt gevoed met een grondkabel vanaf de hoofdverdeler. In de verdeelkast zitten de groepen voor licht, stopcontacten en machines. Zie ook {L("kennisbank-tuinhuis-stroom","stroom naar de schuur")}.')),
('aansluiting','De aansluiting',P(f'Heeft het pand nog geen 3-fase, dan vraagt u die aan bij de netbeheerder. Wij helpen met de aanvraag en passen de verdeelkast aan. Lees {L("kennisbank-aansluiting-verzwaren","aansluiting verzwaren")}.')),
('veiligheid','Veiligheid in de werkplaats',ul('Een noodstop bij machines waar dat nodig is.','Goede verlichting boven de werkplekken.','Kabels in goten of buizen, niet over de vloer.','Bij bedrijven: periodieke keuring volgens NEN 3140. Zie '+L('nen-3140-inspectie','NEN 3140-inspectie')+'.'))],
faq=[('Kan krachtstroom thuis in de garage?','Ja, als u een 3-fase aansluiting heeft of laat aanleggen.'),
('Wat is het verschil tussen een blauw en een rood CEE-stopcontact?','Blauw is 230 volt, rood is 400 volt 3-fase.'),
('Welk CEE-stopcontact heb ik nodig?','Dat staat op de stekker of het typeplaatje van de machine, bijvoorbeeld 16 of 32 ampère.'),
('Kan een laadpaal op dezelfde verdeelkast?','Ja, met een eigen groep. Laadpalen doen wij via Laadpuntsnel.')],
rel=[('3-fase-aansluiting','3-fase aansluiting','Krachtstroom aanleggen'),('krachtstroom-amersfoort','Krachtstroom in Amersfoort','Voor werkplaats en garage'),('bedrijfsinstallaties','Bedrijfsinstallaties','Zakelijke installaties')])

A['netwerkkabel-aanleggen']=dict(
lead='Wifi is handig, maar een netwerkkabel is stabieler en sneller. Zeker voor een vaste werkplek, de tv of een wifi-accesspoint op een andere verdieping. Hier leest u wanneer een kabel beter is en hoe die netjes wordt aangelegd.',
secs=[('wanneer-een-kabel','Wanneer een kabel?',ul('Een vaste werkplek of bureau, zeker voor videobellen.','Tv, mediaspeler of spelcomputer.','Een wifi-accesspoint op een andere verdieping, voor beter bereik in het hele huis.','Een camera of intercom die betrouwbaar moet werken. Zie '+L('beveiliging','beveiliging')+'.')),
('waarom-kabel','Waarom een kabel beter is',P('Wifi deelt de snelheid met alle apparaten in huis en wordt zwakker door muren en vloeren. Een kabel heeft daar geen last van. U krijgt een stabiele verbinding met een vaste snelheid, zonder haperingen.')),
('welke-kabel','Welke kabel?',P('Voor thuis is een Cat6-kabel een goede keuze. Die is snel genoeg voor de komende jaren. In een kantoor of bij lange afstanden kiezen wij soms Cat6a. De kabel eindigt in een netwerkcontactdoos in de wand, net als een stopcontact.')),
('meterkast','Vanaf de meterkast',P('De meeste kabels lopen vanaf de meterkast, waar de router of het modem zit. Daar komt een kleine switch of patchpaneel. Zo heeft elke kamer een eigen aansluiting.')),
('netjes-aanleggen','Netjes aanleggen',P(f'Bij een verbouwing gaan kabels in de wand. In een bestaande woning gebruiken wij bestaande leidingen, kokers of een nette goot. Een netwerkkabel krijgt bij voorkeur een eigen buis, los van de stroomkabels. Gaat u verbouwen, neem het dan mee met de rest van de {L("elektrotechnische-installaties","elektra")}.')),
('combineren','Combineren met de zolder of werkplek',P(f'Gaat u de zolder of een werkkamer inrichten, plan de netwerkpunten dan meteen in. Zie {L("kennisbank-elektra-zolder","elektra op zolder")}.'))],
faq=[('Kan de kabel in dezelfde buis als stroom?','Liever een eigen buis.'),
('Kunnen jullie wifi-accesspoints plaatsen?','Wij leggen de bekabeling en aansluitpunten aan. De accesspoints kunt u daarna zelf aansluiten.'),
('Hoeveel netwerkpunten heb ik nodig?','Reken op een punt bij elke vaste werkplek, bij de tv en op elke verdieping voor een accesspoint.'),
('Werkt een kabel ook voor glasvezel?','Ja. Het glasvezelkastje staat meestal in de meterkast. Vanaf de router lopen de netwerkkabels naar de kamers.')],
rel=[('elektrotechnische-installaties','Elektra aanleggen','Leidingen en aansluitpunten'),('beveiliging','Beveiliging','Camera en intercom')])

A['noodverlichting']=dict(
lead='Noodverlichting zorgt dat mensen bij stroomuitval veilig de weg naar buiten vinden. In bedrijfspanden, winkels en gemeenschappelijke ruimtes is het vaak verplicht. Hier leest u wanneer het nodig is, welke soorten er zijn en hoe het onderhoud werkt.',
secs=[('wanneer-verplicht','Wanneer verplicht?',P('Voor veel gebouwen waar mensen werken of verblijven, zoals kantoren, winkels, horeca en gemeenschappelijke ruimtes van appartementen, vragen de bouwregels om vluchtrouteaanduiding en noodverlichting. Die regels staan in het Besluit bouwwerken leefomgeving. Wat precies nodig is, hangt af van het gebruik, de omvang en het aantal mensen.')),
('soorten','Soorten',ul('<b>Vluchtrouteaanduiding:</b> de groene bordjes met een pijl en een rennend poppetje.','<b>Noodverlichting:</b> armaturen die bij stroomuitval de vluchtroute verlichten.','<b>Decentrale systemen:</b> elk armatuur heeft een eigen accu.','<b>Centrale systemen:</b> één centrale accu voedt alle armaturen. Vaak in grote gebouwen.')),
('onderhoud','Onderhoud',P('De accu\'s verouderen. Noodverlichting moet daarom periodiek worden getest en onderhouden, en dat moet worden vastgelegd in een logboek. Volgens de norm (NEN-EN 50172) is er onder meer een regelmatige functietest en een jaarlijkse duurtest, waarbij de verlichting de volledige tijd op de accu moet branden.')),
('zelftest','Armaturen met zelftest',P('Er zijn armaturen die zichzelf automatisch testen en een storing melden met een lampje of via een systeem. Dat scheelt werk, maar de resultaten moeten nog steeds worden bekeken en vastgelegd.')),
('vve','Noodverlichting bij een VvE',P(f'In trappenhuizen, gangen en bergingen van appartementencomplexen is noodverlichting vaak aanwezig. Het onderhoud is de verantwoordelijkheid van de VvE. Zie {L("kennisbank-vve-elektra-verantwoordelijk","wie is verantwoordelijk voor de elektra bij een VvE?")}.')),
('wat-wij-doen','Wat wij doen',P(f'Wij plaatsen en vervangen noodverlichting en vluchtrouteaanduiding, voeren de periodieke testen uit en houden het logboek bij. Dat kan als onderdeel van {L("beheer-onderhoud","technisch beheer en onderhoud")}, samen met de {L("nen-3140-inspectie","NEN 3140-inspectie")}.'))],
faq=[('Kan noodverlichting zichzelf testen?','Er zijn armaturen met een automatische test, maar periodieke controle en vastlegging blijven nodig.'),
('Doen jullie onderhoud aan noodverlichting?','Ja, als onderdeel van technisch beheer.'),
('Hoe lang moet noodverlichting branden?','Dat hangt af van het gebouw. Vaak is het minimaal een uur. Wij kijken wat voor uw gebouw geldt.'),
('Hoe lang gaan de accu\'s mee?','Vaak een aantal jaren. Bij de jaarlijkse duurtest zien wij of ze nog genoeg capaciteit hebben.')],
rel=[('beheer-onderhoud','Beheer en onderhoud','Periodiek testen en logboek'),('bedrijfsinstallaties','Bedrijfsinstallaties','Zakelijke installaties'),('nen-3140-inspectie','NEN 3140-inspectie','Keuring van uw installatie')])

A['storing-bedrijf-stilstand']=dict(
lead='Bij een storing in een bedrijf telt elk uur. Een kassa die niet werkt, een machine die stilstaat of een koelcel die warm wordt: het kost direct geld. Met een paar maatregelen beperkt u de kans op een storing en de duur ervan.',
secs=[('voorkomen','Voorkomen',ul('Periodieke inspectie volgens NEN 3140.','Thermografie: warme verbindingen opsporen voordat ze problemen geven. Zie '+L('kennisbank-thermografie-elektra','thermografie')+'.','Belangrijke apparatuur op eigen groepen.','Overspanningsbeveiliging voor gevoelige elektronica. Zie '+L('kennisbank-overspanningsbeveiliging','overspanningsbeveiliging')+'.','Een actueel installatieschema en duidelijk gelabelde groepen.')),
('kritieke-systemen','Kritieke systemen',P('Bekijk welke systemen echt niet uit mogen vallen: kassa, server, koeling, alarm of een productielijn. Voor die systemen kan een UPS of een aggregaat zinvol zijn. Een UPS overbrugt korte onderbrekingen en geeft tijd om systemen netjes af te sluiten.')),
('bij-een-storing','Bij een storing',ol('Kijk in de verdeelkast welke groep of aardlekschakelaar is afgeslagen.','Zet niet steeds opnieuw aan als hij direct terugslaat.','Kijk of de buren of het hele bedrijventerrein ook zonder stroom zitten. Dan ligt het aan het net.','Bel onze storingsdienst. Een duidelijk schema helpt de monteur om snel de oorzaak te vinden.')+P(f'Onze {L("storingen","storingsdienst")} is 24/7 bereikbaar op 085 303 92 93.')),
('vaste-afspraken','Vaste afspraken',P(f'Met een onderhoudscontract maakt u vooraf afspraken over inspecties, onderhoud en de afhandeling van storingen. Wij kennen dan uw installatie en weten waar alles zit. Zie {L("beheer-onderhoud","beheer en onderhoud")}.')),
('verzekering','Verzekering',P(f'Verzekeraars vragen steeds vaker om een periodieke inspectie, bijvoorbeeld volgens NEN 3140 of Scope 10. Een goed bijgehouden installatie verkleint de kans op schade en discussie. Zie {L("kennisbank-nen-3140-verplicht","is NEN 3140 verplicht?")}.'))],
faq=[('Hebben jullie voorrang voor contractklanten?','Wij maken vooraf afspraken die passen bij uw bedrijf.'),
('Kan een noodstroomvoorziening helpen?','Voor kritieke systemen kan een UPS of aggregaat zinvol zijn.'),
('Hoe snel zijn jullie er bij een storing?','Dat hangt af van de plaats en het moment. Bel 085 303 92 93, dan spreken wij direct af wanneer wij er zijn.'),
('Werken jullie ook buiten openingstijden?','Ja. Bij storingen zijn wij 24/7 bereikbaar, en werk dat de bedrijfsvoering stillegt plannen wij in overleg buiten uw openingstijden.')],
rel=[('storingen','Storingsdienst 24/7','Dag en nacht bereikbaar'),('beheer-onderhoud','Beheer en onderhoud','Vaste afspraken'),('bedrijfsinstallaties','Bedrijfsinstallaties','Zakelijke installaties')])

A['tuinhuis-stroom']=dict(
lead='Een tuinhuis of schuur met stroom is handig voor licht, gereedschap, een vriezer of een werkplek. Het moet wel veilig en weerbestendig worden aangelegd. Hier leest u hoe dat gaat, van grondkabel tot stopcontact.',
secs=[('de-grondkabel','De grondkabel',P('Vanaf de groepenkast loopt een grondkabel naar het tuinhuis. Die ligt op voldoende diepte, vaak rond de 60 centimeter, en liefst in een beschermbuis. Zo raakt hij niet beschadigd bij tuinwerk. Waar de kabel het huis uit gaat, wordt de doorvoer waterdicht gemaakt.')),
('kabeldikte','De juiste kabeldikte',P('Hoe verder het tuinhuis van de meterkast ligt en hoe meer u er gebruikt, hoe dikker de kabel moet zijn. Wilt u later een zwaar apparaat aansluiten, zoals een sauna, warmtepomp of laadpaal, kies dan nu een dikkere kabel. Een kabel opnieuw ingraven is veel meer werk.')),
('in-het-tuinhuis','In het tuinhuis',P(f'Een klein verdeelkastje of rechtstreeks aangesloten stopcontacten en verlichting, met spatwaterdichte uitvoeringen. Buiten bij de deur kan een lamp met {L("kennisbank-bewegingsmelder","bewegingsmelder")} handig zijn.')),
('beveiliging','Beveiliging',P('Het tuinhuis krijgt een eigen groep met aardlekbeveiliging in de groepenkast. Valt er in het tuinhuis iets uit, dan blijft de rest van het huis werken.')),
('tussenmeter','Een tussenmeter',P(f'Verhuurt u het tuinhuis of wilt u weten wat het verbruikt, dan kan er een tussenmeter in. Zie {L("kennisbank-tussenmeter","tussenmeter")}.')),
('mee-met-de-tuin','Mee met de tuinaanleg',P(f'Wordt de tuin opnieuw aangelegd, laat de kabel dan meteen meegaan. Neem ook tuinverlichting en een buitenstopcontact mee. Zie {L("kennisbank-buitenverlichting","buitenverlichting")} en {L("kennisbank-buitenstopcontact","buitenstopcontact")}.'))],
faq=[('Kan ik een verlengsnoer naar het tuinhuis leggen?','Tijdelijk misschien, maar niet als vaste oplossing.'),
('Kan een laadpaal bij het tuinhuis?','Met de juiste kabeldikte wel. Laadpalen doen wij via Laadpuntsnel.'),
('Hoe diep moet de kabel?','Vaak rond de 60 centimeter, in een beschermbuis. Zo is hij veilig bij spitten en tuinwerk.'),
('Kan ik zelf de sleuf graven?','Ja, dat kan in overleg. Wij vertellen u vooraf hoe diep en waar.')],
rel=[('elektrotechnische-installaties','Elektra aanleggen','Grondkabel en groep'),('verlichting','Verlichting','Tuinverlichting'),('krachtstroom-amersfoort','Krachtstroom','Voor werkplaats of schuur')])
