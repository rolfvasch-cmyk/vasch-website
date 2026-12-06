# Batch D: kennisbank uitbreiden. U-vorm, geen prijzen, geen harde beloftes.
def L(s,t): return f'<a href="{{{{U}}}}/{s}/">{t}</a>'
def ul(*xs): return '<ul>'+''.join(f'<li>{x}</li>' for x in xs)+'</ul>'
def ol(*xs): return '<ol>'+''.join(f'<li>{x}</li>' for x in xs)+'</ol>'
def P(*xs): return ''.join(f'<p>{x}</p>' for x in xs)
A={}

A['usb-stopcontact']=dict(
lead='Stopcontacten met usb besparen losse opladers en houden het netjes naast het bed, aan het bureau of in de keuken. Handig, als u een goede uitvoering kiest. Hier leest u waar u op let en hoe ze worden geplaatst.',
secs=[('voordelen','Voordelen',ul('Geen losse opladers meer nodig.','Netjes naast het bed, aan het bureau, op het kookeiland of in de woonkamer.','Het gewone stopcontact blijft vrij voor een lamp of ander apparaat.','Geen opladers meer die kwijtraken of door de kinderen worden meegenomen.')),
('usb-a-of-usb-c','Usb-A of usb-C?',P('De meeste nieuwe telefoons, tablets en laptops laden via usb-C. Kies daarom een stopcontact met minstens één usb-C-poort. Een combinatie van usb-A en usb-C is handig als u ook oudere apparaten heeft.')),
('laadvermogen','Laadvermogen',P('Goedkope usb-stopcontacten laden soms traag. Kijk naar het vermogen in watt. Voor een telefoon is 20 watt een goede waarde. Voor een tablet of laptop is meer nodig, voor een laptop vaak 45 watt of meer. Er zijn usb-stopcontacten die snelladen ondersteunen. Let op: het vermogen wordt soms verdeeld over alle poorten als u meerdere apparaten tegelijk laadt.')),
('schakelmateriaal','Passend bij uw schakelmateriaal',P(f'Een usb-stopcontact moet passen in het schakelmateriaal dat u al heeft, zoals de afdekramen van uw schakelaars. De meeste merken hebben een usb-variant in hun serie. Gaat u ook andere schakelaars vervangen, lees dan {L("kennisbank-schakelmateriaal-vervangen","schakelmateriaal vervangen")}.')),
('plaatsen','Plaatsen',P(f'Een usb-stopcontact vervangt een bestaand stopcontact in dezelfde inbouwdoos. Dat is snel gedaan. De doos moet wel diep genoeg zijn, omdat de usb-elektronica ruimte inneemt. Wilt u op een nieuwe plek een stopcontact, dan leggen wij een leiding aan. Zie {L("kennisbank-stopcontact-verplaatsen","stopcontact verplaatsen of bijplaatsen")}.')),
('waar-handig','Waar is het handig?',ul('Naast het bed in de slaapkamer en kinderkamer.','Bij het bureau of de thuiswerkplek.','Op het kookeiland of boven het werkblad. Zie '+L('kennisbank-keuken-stopcontact-eiland','stopcontact op het kookeiland')+'.','In de woonkamer naast de bank.'))],
faq=[('Verbruikt een usb-stopcontact stroom als er niets aan hangt?','Een heel klein beetje.'),
('Kan ik er een laptop mee laden?','Met een krachtige usb-C-uitvoering soms wel. Kijk naar het vermogen dat uw laptop nodig heeft.'),
('Is een usb-stopcontact veilig?','Ja, als u een kwaliteitsmerk kiest dat bij uw schakelmateriaal hoort. Vermijd goedkope losse varianten zonder keurmerk.'),
('Kan ik er zelf een plaatsen?','Wij raden het af. Bij twijfel is het veiliger om het door een elektricien te laten doen.')],
rel=[('stopcontacten','Stopcontacten en schakelaars','Vervangen en bijplaatsen')])

A['infraroodpanelen']=dict(
lead='Infraroodpanelen en elektrische radiatoren zijn populair als bijverwarming, of als vervanger van verwarming op gas in een enkele ruimte. Ze vragen wel om een goede elektrische voorziening. Hier leest u waar u op let.',
secs=[('hoe-werkt-het','Hoe werkt infrarood?',P('Een infraroodpaneel verwarmt geen lucht, maar voorwerpen en mensen in de ruimte, net als de zon. Daardoor voelt het snel warm aan. Het werkt het best in ruimtes waar u een tijdje zit, zoals een werkkamer, badkamer of serre.')),
('vermogen','Vermogen',P('Een paneel verbruikt vaak enkele honderden tot ruim duizend watt. Meerdere panelen tegelijk tellen snel op. Zet ze daarom niet allemaal op één groep met andere apparaten. Een groep kan een bepaald vermogen aan. Zitten er al een wasmachine of waterkoker op, dan slaat hij af.')),
('aansluiten','Aansluiten',P('Panelen aan het plafond of de muur sluiten wij vast aan, met een thermostaat of slimme bediening. Zo heeft u geen snoeren en stekkers in het zicht. Een thermostaat per ruimte voorkomt dat de panelen onnodig branden.')),
('groepen','Groepen',P(f'Bij meerdere panelen of een hele verdieping elektrisch verwarmen, zijn een of meer extra groepen nodig. Soms is de groepenkast te vol. Dan {L("groepenkast-uitbreiden","breiden wij hem uit")}. Bij veel elektrische verwarming kijken wij ook of uw aansluiting het totaal aankan. Zie {L("kennisbank-vermogen-berekenen","vermogen berekenen")}.')),
('badkamer','Infrarood in de badkamer',P(f'Een infraroodpaneel in de badkamer kan, met de juiste beschermingsklasse en op een plek die past bij de zones. Een paneel met spiegel of handdoekrek is een populaire keuze. Lees {L("kennisbank-stopcontact-badkamer","stopcontact in de badkamer: wat mag waar?")}.')),
('zonnepanelen','Met zonnepanelen',P(f'Verwarmen met stroom is aantrekkelijker als u zelf stroom opwekt. In de winter leveren zonnepanelen wel minder. Een {L("thuisbatterij","thuisbatterij")} of slim sturen helpt om meer eigen stroom te gebruiken.'))],
faq=[('Kan een infraroodpaneel in de badkamer?','Ja, met de juiste beschermingsklasse en op een plek die past bij de zones.'),
('Is infrarood zuinig?','Het verwarmt gericht, maar verbruikt wel stroom. Gebruik een thermostaat.'),
('Kan een paneel op een stopcontact?','Eén los paneel wel. Bij meerdere panelen of vaste montage raden wij een vaste aansluiting en eigen groep aan.'),
('Kan het hele huis op infrarood?','Dat kan, maar het vraagt veel vermogen. Wij rekenen eerst uit of uw aansluiting en groepenkast het aankunnen.')],
rel=[('groepenkast-uitbreiden','Groepenkast uitbreiden','Extra groepen voor verwarming'),('elektrotechnische-installaties','Elektra aanleggen','Vaste aansluiting')])

A['sluipverbruik']=dict(
lead='Veel apparaten gebruiken stroom, ook als ze uit lijken te staan. Dat heet sluipverbruik. Op een jaar kan dat flink oplopen. Hier leest u waar het vandaan komt, hoe u het meet en hoe u het verlaagt.',
secs=[('de-bekende-boosdoeners','De bekende boosdoeners',ul('Tv, settopbox, soundbar en spelcomputer in standby.','Oude koelkasten en vriezers.','Een tweede koelkast of vriezer in de garage of schuur.','Opladers die in het stopcontact blijven zitten.','Een pompje van een vijver of aquarium.','Een oude cv-pomp of een elektrische boiler die water op temperatuur houdt.','Computers, printers en netwerkapparatuur die altijd aan staan.')),
('meten','Meten',P('Zet \'s avonds alles uit wat u kunt en kijk op de slimme meter of in de app van uw energieleverancier wat het actuele verbruik is. Kijk ook naar het verbruik midden in de nacht: dat is uw basisverbruik. Met een losse energiemeter in het stopcontact meet u per apparaat.',f'Lees meer over het uitlezen van uw meter bij {L("kennisbank-slimme-meter","de slimme meter")}.')),
('besparen','Besparen',ul('Gebruik een stekkerdoos met schakelaar voor de tv-hoek en het bureau.','Vervang oude koel- en vriesapparatuur.','Zet een tweede vriezer uit als hij half leeg is.','Haal opladers uit het stopcontact als u ze niet gebruikt.','Zet apparaten op een tijdklok of slimme stekker.')),
('slim-schakelen','Slim schakelen',P(f'Met slimme stekkers of slimme schakelaars zet u groepen apparaten automatisch uit, bijvoorbeeld \'s nachts of als u van huis gaat. Zie {L("kennisbank-slimme-schakelaars","slimme schakelaars")}.')),
('waarom-nu','Waarom het nu belangrijker is',P(f'Nu {L("kennisbank-salderen-stopt-thuisbatterij","salderen stopt per 1 januari 2027")}, telt elke kilowattuur die u \'s nachts verbruikt zwaarder mee. Een laag basisverbruik maakt ook een {L("thuisbatterij","thuisbatterij")} effectiever: de batterij hoeft dan minder te leveren om de nacht door te komen.'))],
faq=[('Wat is normaal sluipverbruik?','Dat verschilt per huishouden. Meten is weten.'),
('Verbruikt een lege lader stroom?','Een klein beetje.'),
('Is mijn nachtverbruik hoog?','Vergelijk het met andere momenten waarop u weinig gebruikt. Valt het op, zoek dan per apparaat met een energiemeter.'),
('Kan een fout in de installatie sluipverbruik geven?','Zelden. Een defect apparaat of een boiler is vaker de oorzaak. Twijfelt u, laat het meten.')],
rel=[('thuisbatterij','Thuisbatterij','Meer eigen stroom gebruiken'),('verlichting','Verlichting','Zuinige ledverlichting')])

A['vve-elektra-verantwoordelijk']=dict(
lead='In een appartementencomplex is de elektra verdeeld over de VvE en de eigenaren. Dat is niet altijd duidelijk, zeker niet bij een storing. Hier leest u wat meestal van wie is en hoe u goede afspraken maakt.',
secs=[('meestal-van-de-vve','Meestal van de VvE',ul('Verlichting in trappenhuizen, gangen, bergingen en de parkeergarage.','De meterruimte en de hoofdverdeling.','Lift, deuropeners, intercom en noodverlichting.','Gezamenlijke laadpalen of zonnepanelen.','Buitenverlichting rond het gebouw.')),
('meestal-van-de-eigenaar','Meestal van de eigenaar',P('Alles na de eigen meter: de groepenkast, bedrading, stopcontacten en lampen in het appartement. Ook de berging kan van de eigenaar zijn als die op de eigen groepenkast is aangesloten.')),
('kijk-in-de-splitsingsakte','Kijk in de splitsingsakte',P('Wat precies van wie is, staat in de splitsingsakte en het reglement. Bij twijfel helpt de beheerder of het bestuur van de VvE. Leg het vast, dan is het bij een storing duidelijk wie er belt en wie er betaalt.')),
('onderhoud','Onderhoud en keuring',P(f'Voor de gezamenlijke installatie is regelmatig onderhoud verstandig: noodverlichting testen, verlichting vervangen en de verdeelkast inspecteren. Zie {L("kennisbank-noodverlichting","noodverlichting")} en {L("kennisbank-nen-3140-verplicht","NEN 3140")}.')),
('laadpalen-en-zonnepanelen','Laadpalen en zonnepanelen',P('Steeds meer VvE\'s kiezen voor gezamenlijke laadpalen of zonnepanelen. Dat vraagt om een goed plan voor de aansluiting, de verdeling van kosten en het beheer. Laadpalen voor VvE\'s doen wij via ons eigen merk Laadpuntsnel; de rest van de installatie doen wij zelf.')),
('vaste-afspraken','Vaste afspraken',P(f'Met een onderhoudscontract heeft de VvE één aanspreekpunt voor onderhoud en storingen. Wij kennen dan de installatie en weten waar alles zit. Zie {L("beheer-onderhoud","beheer en onderhoud")}.'))],
faq=[('Kan de VvE een onderhoudscontract afsluiten?','Ja, wij werken met vaste afspraken voor onderhoud en storingen.'),
('Wie betaalt bij een storing in het trappenhuis?','Meestal de VvE.'),
('Wie belt er bij een storing?','Spreek af wie dat is, bijvoorbeeld de beheerder of een bestuurslid. Bewoners kunnen bij spoed ook zelf onze storingsdienst bellen.'),
('Mag een eigenaar zelf een laadpaal in de parkeergarage plaatsen?','Dat moet de VvE goedkeuren. Een gezamenlijk plan is vaak beter.')],
rel=[('beheer-onderhoud','Beheer en onderhoud','Vaste afspraken voor uw VvE'),('storingen','Storingsdienst 24/7','Bij storing in algemene ruimtes'),('nen-3140-inspectie','NEN 3140-inspectie','Keuring van de installatie')])

A['video-intercom']=dict(
lead='Zien wie er aanbelt, ook als u niet thuis bent. Dat kan met een slimme deurbel of een video-intercom. Hier leest u het verschil, wat er voor de aansluiting nodig is en wat past bij een woning of complex.',
secs=[('slimme-deurbel','Slimme deurbel',P('Een slimme deurbel stuurt beeld en geluid naar uw telefoon. U ziet wie er aanbelt en kunt praten met de bezoeker, ook als u niet thuis bent. Hij werkt op wifi en wordt vaak aangesloten op de bestaande beltransformator, zodat er geen batterij hoeft te worden opgeladen.')),
('video-intercom','Video-intercom',P('Een video-intercom heeft een buitenpost met camera en een binnenpost met scherm. Hij is geschikt voor een woning, maar ook voor meerdere woningen of een bedrijfsingang. Vaak kan de deur ermee worden geopend. Veel systemen kunnen ook naar de telefoon doorschakelen.')),
('wat-past','Wat past bij u?',ul('<b>Eengezinswoning:</b> een slimme deurbel is vaak genoeg.','<b>Woning met hek of oprit:</b> een video-intercom met deuropener bij het hek.','<b>Appartementencomplex:</b> een video-intercom met een buitenpost bij de hoofdingang en een binnenpost per woning.','<b>Bedrijf:</b> een video-intercom met deuropener en eventueel toegangscontrole.')),
('wat-is-er-nodig','Wat is er nodig?',P(f'Een geschikte voeding, een goede wifi- of netwerkverbinding en bij een complex bekabeling naar alle woningen. Een netwerkkabel naar de buitenpost is betrouwbaarder dan wifi. Zie {L("kennisbank-netwerkkabel-aanleggen","netwerkkabel aanleggen")}.')),
('beltransformator','De beltransformator',P('Veel slimme deurbellen hebben meer vermogen nodig dan een oude beltransformator levert. Dan valt de bel uit of start hij steeds opnieuw. Wij vervangen de transformator in de groepenkast door een geschikte.')),
('privacy','Privacy',P(f'Een camera bij de voordeur mag uw eigen erf filmen, maar niet de openbare weg of het huis van de buren. Richt de camera dus goed. Lees {L("kennisbank-camera-ophangen-regels","camera ophangen: wat mag?")}.'))],
faq=[('Werkt mijn oude beltransformator?','Niet altijd. Een slimme deurbel vraagt soms een sterkere transformator.'),
('Kan de intercom op mijn telefoon?','Bij veel systemen wel.'),
('Kan een oude intercom in een complex worden vervangen?','Ja. Vaak kunnen de bestaande kabels worden hergebruikt. Wij kijken wat mogelijk is.'),
('Doen jullie ook camera\'s en alarm?','Ja. Zie onze pagina over beveiliging.')],
rel=[('beveiliging','Beveiliging','Camera, alarm en intercom'),('beheer-onderhoud','Beheer en onderhoud','Voor VvE\'s en bedrijven')])

A['meterkast-opruimen-verplaatsen']=dict(
lead='Bij een grote verbouwing zit de meterkast soms in de weg. Verplaatsen kan, maar vraagt goede afstemming met de netbeheerder. Hier leest u wie wat doet, hoe lang het duurt en welke alternatieven er zijn.',
secs=[('wie-doet-wat','Wie doet wat?',ul('<b>De netbeheerder</b> verplaatst de aansluiting en de meter. Daar vraagt u een aanpassing van de aansluiting voor aan.','<b>Gas en water</b> worden door de betreffende netbeheerders en het waterbedrijf verplaatst.','<b>Glasvezel, kabel of telefoon</b> verplaatst uw internetprovider.','<b>Wij</b> verplaatsen of vernieuwen de groepenkast en sluiten alle groepen opnieuw aan.')),
('plan-het-vroeg','Plan het vroeg',P('Netbeheerders hebben vaak een levertijd van weken tot maanden. Vraag het daarom aan zodra uw verbouwplannen vastliggen. Stem de datum af met de aannemer, zodat de nieuwe meterkast klaar is als de netbeheerder komt.')),
('de-nieuwe-meterkast','De nieuwe meterkast',P(f'Een nieuwe meterkast moet voldoen aan de eisen van de netbeheerder en de NEN 1010: voldoende ruimte, goed bereikbaar en droog. Lees {L("kennisbank-meterkast-eisen","eisen aan de meterkast")}. Het is een goed moment om meteen een {L("groepenkast-vervangen","nieuwe groepenkast")} te plaatsen met ruimte voor later.')),
('alternatief','Alternatief: een tweede verdeelkast',P('Soms is het eenvoudiger om de meterkast te laten staan en een tweede verdeelkast te plaatsen, bijvoorbeeld in de aanbouw, garage of op zolder. Die krijgt één voedingskabel vanuit de meterkast. Dat scheelt de aanvraag bij de netbeheerder en is vaak sneller.')),
('opruimen','Meterkast opruimen',P(f'Een volle meterkast met oude apparaten, losse kabels en adapters is onoverzichtelijk. Wij ruimen op: oude onderdelen eruit, kabels netjes weggewerkt en een duidelijk {L("kennisbank-groepenschema","groepenschema")}. Zit er mogelijk asbest in de meterkast, lees dan {L("kennisbank-asbest-in-meterkast","asbest in de meterkast")}.'))],
faq=[('Kan ik de meterkast zelf verplaatsen?','Nee. De aansluiting en meter zijn van de netbeheerder.'),
('Wordt de groepenkast dan ook vervangen?','Dat is vaak een logisch moment.'),
('Hoe lang zit ik zonder stroom?','Meestal een deel van de dag, als de netbeheerder de aansluiting omzet. Daarna sluiten wij de groepen aan.'),
('Wat kost verplaatsen bij de netbeheerder?','Dat bepaalt de netbeheerder. U vraagt de kosten bij hen op. Wij geven een vaste prijs voor ons deel.')],
rel=[('nieuwbouw-renovatie','Nieuwbouw en renovatie','Elektra bij een verbouwing'),('groepenkast-vervangen','Groepenkast vervangen','Nieuwe kast in de nieuwe meterkast')])

A['slimme-schakelaars']=dict(
lead='Slimme verlichting maakt het makkelijk om licht te bedienen met uw telefoon, een schema of uw stem. Maar waar begint u? Met slimme lampen, slimme schakelaars of inbouwmodules? Hier leest u de verschillen en wat er technisch nodig is.',
secs=[('slimme-lampen-of-slimme-schakelaars','Slimme lampen of slimme schakelaars',P('Met slimme lampen maakt u de lamp zelf slim. Handig voor een paar losse lampen, en u kunt vaak de kleur en lichttemperatuur aanpassen. Nadeel: als iemand de gewone schakelaar uitzet, is de lamp niet meer bereikbaar.','Met een slimme schakelaar of inbouwmodule maakt u een bestaande lichtgroep slim, ongeacht de lamp. De gewone schakelaar blijft werken. Dat is vaak de betere keuze voor vaste verlichting.')),
('wat-is-er-nodig','Wat is er nodig?',P('Veel slimme schakelaars hebben een nuldraad in de inbouwdoos nodig. In oudere woningen zit daar vaak alleen de geschakelde draad. Dan kiezen wij een module die zonder nuldraad werkt, of trekken wij een nuldraad bij. Ook moet de inbouwdoos diep genoeg zijn voor de module.')),
('systemen','Welk systeem?',P('Er zijn systemen die werken via wifi, Zigbee, Z-Wave of Matter. Kies een systeem dat past bij uw andere apparaten, zoals uw slimme speaker of thermostaat, en dat ook werkt als het internet even uitvalt. Een systeem met een eigen centrale is vaak betrouwbaarder dan losse wifi-apparaten.')),
('wat-kan-er','Wat kunt u ermee?',ul('Licht aan en uit met uw telefoon of stem.','Schema\'s, bijvoorbeeld de buitenlamp aan bij zonsondergang.','Scènes, zoals \'film kijken\' of \'naar bed\'.','Aanwezigheid nabootsen als u op vakantie bent.','Koppelen aan een bewegingsmelder. Zie '+L('kennisbank-bewegingsmelder','bewegingsmelder')+'.')),
('dimmen','Slim dimmen',P(f'Slimme dimmers werken net als gewone dimmers: ze moeten geschikt zijn voor de ledlampen die u gebruikt. Lees {L("kennisbank-led-dimmer-kiezen","een dimmer voor led kiezen")}.')),
('nagloeien','Nagloeien van ledlampen',P(f'Sommige slimme schakelaars zonder nuldraad laten een klein stroompje door de lamp lopen. Ledlampen kunnen dan zwak nagloeien of knipperen. Een kleine aanpassing lost dat op. Zie {L("kennisbank-lampen-flikkeren","lampen flikkeren")}.'))],
faq=[('Kan ik de gewone schakelaar blijven gebruiken?','Bij de meeste systemen wel.'),
('Moet de bedrading worden aangepast?','Soms, als er geen nuldraad in de doos zit.'),
('Werkt het ook als het internet uitvalt?','Bij systemen met een eigen centrale meestal wel lokaal. Losse wifi-apparaten soms niet.'),
('Kunnen jullie het hele huis slim maken?','Wij leggen de elektra aan en plaatsen de schakelaars en modules. Het instellen van de app kunt u zelf of samen met ons doen.')],
rel=[('verlichting','Verlichting','Slimme en dimbare verlichting'),('stopcontacten','Stopcontacten en schakelaars','Schakelaars vervangen')])

A['stopcontact-verplaatsen']=dict(
lead='Een stopcontact op de verkeerde plek, of te weinig stopcontacten: een kleine ergernis met een eenvoudige oplossing. Hier leest u hoe verplaatsen en bijplaatsen gaat, wanneer een extra groep nodig is en hoe het netjes wordt afgewerkt.',
secs=[('verplaatsen','Verplaatsen',P('Vanuit een bestaande doos trekken wij een nieuwe leiding naar de gewenste plek. In een gipswand gaat dat makkelijk. In steen wordt er gefreesd, of gebruiken wij een opbouwgoot of de plint. De oude doos wordt afgedekt of gebruikt als doorverbinding.')),
('bijplaatsen','Bijplaatsen',P(f'Een extra stopcontact kan vaak worden aangesloten op een bestaande groep. Staan er al veel zware apparaten op die groep, dan is een extra groep beter. Denk aan een thuiswerkplek met computer en printer, of een keuken met veel apparaten. Zie {L("kennisbank-groep-valt-steeds-uit","groep valt steeds uit")}.')),
('waar-veel-nodig','Waar zijn vaak te weinig stopcontacten?',ul('Naast het bed en bij het bureau.','In de woonkamer achter de tv en bij de bank.','Boven het werkblad in de keuken.','In de garage, schuur en zolder.','Buiten voor de tuin of een elektrische auto. Zie '+L('kennisbank-buitenstopcontact','buitenstopcontact')+'.')),
('afwerking','Afwerking',P('Na het frezen moet de muur worden gestuct of geplamuurd. Bij een verbouwing doen wij dit vóór het stucwerk, zodat het niet zichtbaar is. In een bestaande woning herstellen wij de sleuf, zodat u alleen nog hoeft te schilderen.')),
('usb-en-randaarde','Meteen goed',P(f'Kies bij een nieuw stopcontact meteen voor randaarde en eventueel usb. Zie {L("kennisbank-usb-stopcontact","stopcontact met usb")}. Heeft u nog geen aarde in huis, lees dan {L("kennisbank-geen-aarding","geen aarding in huis")}.'))],
faq=[('Hoe lang duurt het?','Een paar stopcontacten verplaatsen is meestal binnen een dagdeel klaar.'),
('Kan het zonder hakken?','Met een opbouwgoot of via de plint vaak wel.'),
('Mag ik zelf een stopcontact verplaatsen?','Wij raden het af. Een verkeerde verbinding kan warm worden.'),
('Hoeveel stopcontacten mogen op één groep?','Er is geen vast aantal. Het gaat om wat u er tegelijk op aansluit. Wij adviseren per situatie.')],
rel=[('stopcontacten','Stopcontacten en schakelaars','Vervangen en bijplaatsen'),('elektrotechnische-installaties','Elektra aanleggen','Nieuwe groepen en leidingen')])

A['bedrijfspand-elektra-huren']=dict(
lead='Een bedrijfspand moet passen bij uw activiteiten, ook elektrisch. Een werkplaats zonder krachtstroom of een kantoor met te weinig groepen kost achteraf veel tijd en geld. Kijk daarom vooraf goed naar de installatie.',
secs=[('checklist','Checklist',ul('Is de aansluiting zwaar genoeg voor uw machines, koeling of laadpalen?','Is er krachtstroom (3-fase) aanwezig?','Zijn er genoeg groepen en is er ruimte voor uitbreiding in de verdeelkast?','Is er een recent NEN 3140-inspectierapport?','Is er noodverlichting en vluchtrouteaanduiding waar dat nodig is?','Wie is verantwoordelijk voor de installatie: huurder of verhuurder?')),
('de-aansluiting','De aansluiting',P(f'De aansluiting bepaalt hoeveel vermogen u tegelijk kunt gebruiken. Een kleine aansluiting is snel te weinig voor een werkplaats, horeca of laadpleinen. Verzwaren kan, maar de netbeheerder heeft daar tijd voor nodig en op sommige plekken is er netcongestie. Vraag het dus vroeg aan. Zie {L("kennisbank-aansluiting-verzwaren","aansluiting verzwaren")}.')),
('inspectie','Inspectie en rapporten',P(f'Vraag naar het laatste NEN 3140-inspectierapport en eventuele herstelpunten. Zijn die niet opgelost, dan neemt u ze mee als u het pand overneemt. Lees {L("kennisbank-nen-3140-verplicht","is NEN 3140 verplicht?")} en {L("kennisbank-scios-scope-8-10","Scios Scope 8 en 10")}.')),
('aanpassen','Aanpassen',P('Moet er iets worden aangepast, zoals extra groepen, krachtstroom of verlichting, maak dan afspraken met de verhuurder over wie wat doet en betaalt. Leg dat vast in het huurcontract. Bij koop neemt u het mee in de onderhandeling.')),
('tussenmeters','Tussenmeters',P(f'Deelt u een pand met andere huurders, dan is een tussenmeter handig om het verbruik eerlijk te verdelen. Zie {L("kennisbank-tussenmeter","tussenmeter")}.')),
('advies','Advies voordat u tekent',P(f'Wij kunnen meekijken voordat u tekent, zodat u weet wat u huurt of koopt en wat het kost om het geschikt te maken. Zie {L("bedrijfsinstallaties","bedrijfsinstallaties")}.'))],
faq=[('Wie betaalt de NEN 3140-inspectie bij huur?','Dat hangt af van de afspraken in het huurcontract.'),
('Kan de aansluiting worden verzwaard?','Meestal wel, via de netbeheerder. Op sommige plekken is er een wachttijd door netcongestie.'),
('Kunnen jullie een pand beoordelen voordat ik teken?','Ja. Wij bekijken de installatie en geven aan wat er nodig is voor uw gebruik.'),
('Doen jullie ook de inrichting van een nieuw bedrijfspand?','Ja: verlichting, groepen, krachtstroom, netwerk en beveiliging.')],
rel=[('bedrijfsinstallaties','Bedrijfsinstallaties','Zakelijke installaties'),('nen-3140-inspectie','NEN 3140-inspectie','Keuring van de installatie'),('elektricien-bedrijven-amersfoort','Elektricien voor bedrijven','In Amersfoort en omgeving')])

A['keuken-stopcontact-eiland']=dict(
lead='Een stopcontact op het kookeiland is handig voor een staafmixer, keukenmachine of laptop. Er zijn verschillende oplossingen. Het belangrijkste: plan het voordat de vloer wordt gelegd.',
secs=[('de-mogelijkheden','De mogelijkheden',ul('<b>Een stopcontact in de zijkant</b> van het eiland of het kastje.','<b>Een inbouwstopcontact</b> dat verzonken in het werkblad zit en omhoog klapt.','<b>Een uitschuifbare stopcontacttoren</b> die u omhoog trekt als u hem nodig heeft.','<b>Een stopcontact met usb</b> voor telefoon en tablet. Zie '+L('kennisbank-usb-stopcontact','stopcontact met usb')+'.')),
('hoe-komt-de-stroom-er','Hoe komt de stroom er?',P('Via de vloer, vóór de nieuwe vloer wordt gelegd. Of via het plafond, bij een kolomafzuiging boven het eiland. Plan het dus vóór de vloer klaar is. Bij een betonvloer gaat de leiding in een sleuf of door een boring, bij een houten vloer via de kruipruimte.')),
('kookplaat-op-het-eiland','Kookplaat op het eiland',P(f'Komt ook de kookplaat op het eiland, dan moet daar een zware kookgroep heen. Die gaat ook via de vloer. Combineer het met het stopcontact, zodat er maar één keer een sleuf nodig is. Zie {L("kookeiland-aansluiten","kookeiland aansluiten")} en {L("inductiekookplaat-aansluiten","inductiekookplaat aansluiten")}.')),
('veiligheid','Veiligheid',P('Houd voldoende afstand tot de spoelbak en de kookzone en kies een uitvoering die geschikt is voor gebruik in de keuken. Een inbouwstopcontact in het werkblad moet zo zijn gemaakt dat er geen water in kan lopen als hij is ingeklapt.')),
('groep','Op welke groep?',P(f'Een stopcontact op het eiland komt op een groep voor de werkbladstopcontacten, niet op de groep van de kookplaat of oven. Lees {L("kennisbank-hoeveel-groepen-keuken","hoeveel groepen heeft een keuken nodig?")}.'))],
faq=[('Kan het achteraf?','Lastig als de vloer er al ligt. Soms kan het via een kastje of de plint.'),
('Mag het stopcontact naast de kookplaat?','Met voldoende afstand en een geschikte uitvoering.'),
('Welke oplossing is het mooist?','Een verzonken of uitschuifbaar stopcontact valt het minst op. Een stopcontact in de zijkant is het eenvoudigst.'),
('Wie regelt het met de keukenzaak?','Wij werken met het leidingschema van de keukenzaak en stemmen de plek af.')],
rel=[('kookeiland-aansluiten','Kookeiland aansluiten','Elektra en water via de vloer'),('keuken-voorbereiden','Keuken voorbereiden','Alles klaar voor de montage')])

A['led-dimmer-kiezen']=dict(
lead='Een oude dimmer is gemaakt voor gloeilampen en halogeen. Met ledlampen werkt dat vaak niet goed: de lampen flikkeren, zoemen of dimmen niet ver genoeg. Hier leest u waarom en hoe u de juiste leddimmer kiest.',
secs=[('waarom-gaat-het-mis','Waarom gaat het mis?',P('Ledlampen gebruiken veel minder vermogen dan gloeilampen. Een oude dimmer heeft een minimale belasting nodig die ledlampen samen vaak niet halen. Het gevolg: flikkeren, zoemen, nagloeien of niet ver genoeg kunnen dimmen.')),
('waar-let-u-op','Waar let u op?',ul('Kies een dimmer die geschikt is voor led.','Let op de minimale en maximale belasting. Tel het vermogen van alle lampen op die u dimt.','Gebruik dimbare ledlampen. Op de verpakking staat of de lamp dimbaar is.','Combineer liefst lampen van hetzelfde merk en type op één dimmer.')),
('fase-aan-of-af','Fase-aansnijding of fase-afsnijding',P('Dimmers werken op verschillende manieren. Voor ledlampen is fase-afsnijding meestal de beste keuze, omdat die rustiger dimt. Veel moderne leddimmers stellen dit automatisch in of hebben een instelknop. Wij kiezen de dimmer die past bij uw lampen.')),
('rekenvoorbeeld','Rekenvoorbeeld',P('U wilt zes ledspots van 5 watt dimmen. Dat is samen 30 watt. Een oude dimmer met een minimum van 40 watt werkt dan niet goed. Een leddimmer met een minimum van 3 watt wel.')),
('slim-dimmen','Slim dimmen',P(f'Er zijn ook dimmers die u met een app of spraakassistent bedient. Wij adviseren wat bij uw schakelmateriaal past. Zie {L("kennisbank-slimme-schakelaars","slimme schakelaars")}.')),
('verlichtingsplan','Meteen een goed verlichtingsplan',P(f'Gaat u spots plaatsen of de verlichting vernieuwen, denk dan meteen na over welke lampen samen worden gedimd. Zie {L("kennisbank-inbouwspots-plaatsen","inbouwspots plaatsen")} en {L("verlichting","verlichting")}.'))],
faq=[('Kan een leddimmer in een bestaande inbouwdoos?','Meestal wel.'),
('Werken alle ledlampen op elke leddimmer?','Nee. Raadpleeg de lijst van de fabrikant of laat u adviseren.'),
('Mijn dimmer zoemt. Is dat gevaarlijk?','Meestal niet, maar het wijst op een dimmer die niet bij de lampen past. Vervang hem door een leddimmer.'),
('Kan ik een ledstrip dimmen?','Ja, maar een ledstrip werkt vaak met een eigen voeding. Dan moet de dimmer bij die voeding passen.')],
rel=[('verlichting','Verlichting','Dimbare ledverlichting'),('stopcontacten','Stopcontacten en schakelaars','Dimmers en schakelaars')])

A['thermografie-elektra']=dict(
lead='Een losse of overbelaste verbinding wordt warm voordat hij faalt. Met een warmtebeeldcamera ziet u dat van buitenaf, zonder de installatie uit te zetten. Zo voorkomt u storingen en brand.',
secs=[('hoe-werkt-het','Hoe werkt het?',P('Een warmtebeeldcamera toont temperatuurverschillen. Een verbinding die warmer is dan de rest, valt direct op. Dat gebeurt tijdens normaal gebruik, zonder dat de installatie uit hoeft. De meting is het betrouwbaarst als de installatie goed belast is, dus tijdens werktijd.')),
('wat-vindt-u','Wat vindt u ermee?',ul('Losse verbindingen in de verdeelkast.','Overbelaste groepen of kabels.','Een ongelijke belasting van de fasen.','Defecte automaten, schakelaars of zekeringen.','Problemen in de hoofdverdeling of bij zware machines.')),
('wanneer-zinvol','Wanneer zinvol?',ul('Bedrijfspanden met zware belasting, zoals werkplaatsen, horeca en koelinstallaties.','Als de verzekeraar erom vraagt, bijvoorbeeld bij een Scope 10-inspectie.','Als onderdeel van periodiek onderhoud.','Bij een vermoeden van een warme verbinding, zoals een brandlucht. Zie '+L('kennisbank-brandlucht-stopcontact-of-meterkast','brandlucht')+'.')),
('en-dan','En dan?',P('Gevonden hotspots worden onderzocht en hersteld, bijvoorbeeld door verbindingen na te trekken of onderdelen te vervangen. U krijgt een rapport met de warmtebeelden, de bevindingen en wat er is gedaan.')),
('combineren','Combineren met NEN 3140',P(f'Thermografie is een goede aanvulling op de {L("nen-3140-inspectie","NEN 3140-inspectie")}. Bij de inspectie wordt de installatie gemeten en beoordeeld, met thermografie ziet u direct waar het warm wordt. Zie ook {L("kennisbank-scios-scope-8-10","Scios Scope 8 en 10")}.')),
('thuis','Ook voor thuis?',P('Thuis is thermografie minder gebruikelijk, maar het kan zinvol zijn bij een oude installatie, een zware belasting door een warmtepomp of laadpaal, of een vermoeden van een warme verbinding.'))],
faq=[('Moet het bedrijf stilgelegd worden?','Nee, de meting gebeurt tijdens normaal gebruik.'),
('Hoe vaak is thermografie verstandig?','Afhankelijk van het risico, vaak jaarlijks of samen met de NEN 3140-inspectie.'),
('Krijg ik een rapport?','Ja, met de warmtebeelden, de bevindingen en de herstelpunten.'),
('Vraagt mijn verzekeraar om thermografie?','Steeds vaker, zeker bij bedrijven met een hoger brandrisico. Kijk in uw polis of vraag het na.')],
rel=[('nen-3140-inspectie','NEN 3140-inspectie','Keuring van uw installatie'),('beheer-onderhoud','Beheer en onderhoud','Periodiek onderhoud'),('bedrijfsinstallaties','Bedrijfsinstallaties','Zakelijke installaties')])
