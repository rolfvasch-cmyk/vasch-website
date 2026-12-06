# Batch F: kennisbank uitbreiden. U-vorm, geen prijzen, geen harde beloftes.
def L(s,t): return f'<a href="{{{{U}}}}/{s}/">{t}</a>'
def ul(*xs): return '<ul>'+''.join(f'<li>{x}</li>' for x in xs)+'</ul>'
def ol(*xs): return '<ol>'+''.join(f'<li>{x}</li>' for x in xs)+'</ol>'
def P(*xs): return ''.join(f'<p>{x}</p>' for x in xs)
A={}

A['elektra-aanbouw']=dict(
lead='Bij een aanbouw of uitbouw wordt de elektra vaak pas laat bedacht. Wie vroeg plant, krijgt een strakker resultaat zonder opbouwleidingen en zonder hakwerk achteraf. Hier leest u waar u aan denkt en wanneer de elektricien komt.',
secs=[('wat-moet-u-plannen','Wat moet u plannen?',ul('Lichtpunten in het plafond en eventueel spots.','Stopcontacten, ook voor tv, internet en een bureau.','Elektrische vloerverwarming of een groep voor een warmtepomp.','Buitenverlichting en een buitenstopcontact.','Een of meer extra groepen.','Eventueel een netwerkkabel. Zie '+L('kennisbank-netwerkkabel-aanleggen','netwerkkabel aanleggen')+'.')+P('Een simpele schets met de plek van de bank, tafel, tv en keuken helpt al veel.')),
('wanneer-komt-de-elektricien','Wanneer komt de elektricien?',ol('Bij een nieuwe vloer: vóór het storten, voor leidingen in de vloer.','Bij wanden en plafond: vóór het afwerken met gips of stucwerk.','Na het stucwerk en schilderwerk: de afmontage van lampen, stopcontacten en schakelaars.')+P('Stem de planning vroeg af met de aannemer. Een gemiste leiding in een betonvloer is achteraf lastig.')),
('verlichting','Verlichting',P(f'Een aanbouw heeft vaak grote ramen of een lichtstraat. Overdag is er veel licht, \'s avonds wilt u sfeer. Combineer spots met een paar lichtpunten voor hanglampen. Zie {L("kennisbank-inbouwspots-plaatsen","inbouwspots plaatsen")} en {L("verlichting","verlichting")}.')),
('keuken-in-de-aanbouw','Een keuken in de aanbouw',P(f'Komt de keuken in de aanbouw, dan zijn er meer groepen nodig, plus water en afvoer. Bij een kookeiland moet alles via de vloer, dus vóór het storten. Zie {L("kookeiland-aansluiten","kookeiland aansluiten")} en {L("keuken-voorbereiden","keuken voorbereiden")}.')),
('groepenkast','Groepenkast',P(f'Een aanbouw vraagt vaak extra groepen. Controleer op tijd of de groepenkast ruimte heeft. Is hij vol, dan {L("groepenkast-uitbreiden","breiden wij hem uit")}. Is de aanbouw groot, dan kan een eigen verdeelkast in de aanbouw handig zijn. Zie {L("kennisbank-meterkast-vol","meterkast vol")}.'))],
faq=[('Moet ik een tekening hebben?','Een simpele schets met de plek van meubels helpt al veel.'),
('Werken jullie samen met de aannemer?','Ja, wij stemmen de planning af met de aannemer.'),
('Kan de bestaande achtergevel open zonder problemen met de elektra?','Vaak lopen er leidingen in de oude gevel. Wij verleggen die voordat de muur eruit gaat.'),
('Hoeveel extra groepen heb ik nodig?','Dat hangt af van wat er in de aanbouw komt. Voor alleen licht en stopcontacten vaak één of twee, met keuken of vloerverwarming meer.')],
rel=[('nieuwbouw-renovatie','Nieuwbouw en renovatie','Elektra bij een verbouwing'),('elektrotechnische-installaties','Elektra aanleggen','Nieuwe groepen en leidingen')])

A['keuken-planning-weken']=dict(
lead='Hoe lang het voorwerk voor een nieuwe keuken duurt, hangt af van de omvang. Een realistische planning voorkomt stress rond de leverdatum. Hier ziet u een globale planning en hoe u terugrekent vanaf de dag dat de keuken komt.',
secs=[('een-globale-planning','Een globale planning',ul('<b>Sloop en afvoer:</b> meestal één dag.','<b>Elektra, water en afvoer:</b> één tot een paar dagen.','<b>Stucwerk:</b> één tot twee dagen, plus droogtijd.','<b>Schilderwerk:</b> één of twee dagen na het drogen.')+P('Bij een eenvoudige vervanging op dezelfde plek gaat het sneller. Bij een nieuwe indeling, een kookeiland of een nieuwe vloer duurt het langer.')),
('droogtijd','Droogtijd',P('Stucwerk moet drogen voordat er geschilderd en gemonteerd wordt. Afhankelijk van de dikte en het seizoen kan dat enkele dagen tot een week duren. Komt er ook een nieuwe dekvloer, dan moet die eerst drogen voordat de vloer en keuken erop kunnen. Dat duurt vaak langer.')),
('terugrekenen','Terugrekenen vanaf de leverdatum',P(f'Begin het voorwerk ruim op tijd vóór de levering van de keuken. Reken terug: wanneer komt de keuken, hoe lang moet het stucwerk drogen en wanneer moeten de leidingen klaar zijn? Met onze {L("keuken-check","keuken-check")} ziet u een planning op basis van uw leverdatum.')),
('voorbeeld','Voorbeeld',P('De keuken wordt op een maandag geleverd. Dan is het schilderwerk de week ervoor klaar, het stucwerk een week eerder en de leidingen daarvoor. De sloop begint dan ongeveer drie weken voor de levering. Zo is er ruimte voor droogtijd en onverwachte zaken.')),
('zonder-keuken','Tijdelijk zonder keuken',P('Richt een tijdelijke keuken in, bijvoorbeeld met een magnetron, een losse kookplaat en een waterkoker op een ander stopcontact. Spreek af wanneer de stroom en het water uit zijn, zodat u daar rekening mee kunt houden.')),
('checklist','Checklist',P(f'Lees ook {L("kennisbank-keuken-voorbereiden-checklist","de checklist voor het voorbereiden van uw keuken")} en {L("kennisbank-keuken-slopen","oude keuken slopen")}.'))],
faq=[('Kan ik in de tussentijd koken?','Met een tijdelijke kookplaat of magnetron op een ander stopcontact vaak wel.'),
('Wat als de levering uitloopt?','Dan schuiven wij mee waar dat kan.'),
('Hoe ver van tevoren moet ik jullie inplannen?','Zo vroeg mogelijk, het liefst zodra de leverdatum van de keuken bekend is.'),
('Kan het voorwerk in één week?','Bij een eenvoudige keuken soms wel. Met droogtijd voor stucwerk is twee tot drie weken realistischer.')],
rel=[('keuken-voorbereiden','Keuken voorbereiden','Alles klaar voor de montage'),('keuken-check','Keuken-check','Planning vanaf uw leverdatum')])

A['scios-scope-8-10']=dict(
lead='Verzekeraars vragen bedrijven steeds vaker om een Scios-inspectie van de elektrische installatie. Er zijn verschillende scopes, elk met een eigen doel. Hier leest u het verschil tussen Scope 8, Scope 10 en Scope 12, en wat u na de inspectie doet.',
secs=[('wat-is-scios','Wat is Scios?',P('Scios is een certificatieschema voor inspecties van technische installaties. Een inspectie volgens Scios wordt uitgevoerd door een gecertificeerd inspectiebedrijf. Het rapport wordt door verzekeraars en gemeenten erkend.')),
('scope-10','Scope 10',P('Scope 10 is een inspectie gericht op het brandrisico van de elektrische installatie. De inspecteur kijkt naar oververhitting, overbelasting en brandgevaarlijke situaties, vaak met een warmtebeeldcamera. Verzekeraars vragen hier vaak naar om brand door elektrische oorzaken te voorkomen.')),
('scope-8','Scope 8',P('Scope 8 gaat breder in op de veiligheid van de elektrische installatie, voor mensen en gebouw. De installatie wordt gemeten en beoordeeld op basis van de normen. Het sluit aan bij de eisen uit de Arbowetgeving en bij de periodieke inspectie volgens NEN 3140.')),
('scope-12','Scope 12',P('Scope 12 is een inspectie van zonnepanelen-installaties: de panelen, bekabeling, omvormers en de aansluiting op de installatie. Ook hier gaat het vooral om brandrisico. Heeft uw bedrijf zonnepanelen op het dak, dan kan de verzekeraar ernaar vragen.')),
('na-de-inspectie','Na de inspectie',P('Het rapport noemt gebreken, vaak met een termijn waarbinnen ze hersteld moeten worden. Wij kunnen die gebreken voor u herstellen en vastleggen wat er is gedaan, zodat u het herstel kunt aantonen aan uw verzekeraar.')),
('voorbereiden','Voorbereiden',P(f'Een goed bijgehouden installatie scheelt herstelpunten. Laat regelmatig onderhoud doen, houd het installatieschema actueel en los kleine gebreken direct op. Zie {L("kennisbank-thermografie-elektra","thermografie")} en {L("kennisbank-nen-3140-verplicht","is NEN 3140 verplicht?")}.'))],
faq=[('Wie mag een Scios-inspectie uitvoeren?','Een gecertificeerd inspectiebedrijf met een gecertificeerde inspecteur.'),
('Doen jullie herstel na een inspectie?','Ja. Wij herstellen gebreken en leggen vast wat er is gedaan.'),
('Hoe vaak moet een Scope 10-inspectie?','Dat bepaalt meestal de verzekeraar, vaak eens in de paar jaar. Kijk in uw polis.'),
('Is Scope 8 hetzelfde als NEN 3140?','Ze sluiten op elkaar aan. Scope 8 is een gecertificeerde inspectie die aantoont dat de installatie veilig is, in lijn met NEN 3140.')],
rel=[('nen-3140-inspectie','NEN 3140-inspectie','Keuring van uw installatie'),('bedrijfsinstallaties','Bedrijfsinstallaties','Zakelijke installaties'),('beheer-onderhoud','Beheer en onderhoud','Vaste afspraken')])

A['keuken-slopen']=dict(
lead='De sloop is de eerste stap naar een nieuwe keuken. Met een goede voorbereiding gaat het veilig en snel, en kan daarna direct het leidingwerk beginnen. Hier leest u waar u op let.',
secs=[('veilig-afsluiten','Veilig afsluiten',ul('Zet de groepen van de keuken uit en controleer dat er geen spanning meer op staat.','Sluit het water af en dop de leidingen af.','Laat een gasleiding altijd door een erkend installateur afsluiten en afdoppen.','Koppel apparaten met een vaste aansluiting, zoals een kookplaat of close-in boiler, veilig los.')),
('wat-gaat-eruit','Wat gaat eruit?',ul('Kasten, werkblad en apparaten.','Tegels op de wand, als er een nieuwe achterwand komt.','Eventueel de vloer, als die wordt vervangen.','Oude leidingen die niet meer nodig zijn.')),
('tegels-en-wanden','Tegels en wanden',P('Bij het verwijderen van tegels kan er pleisterwerk mee loskomen. Dat wordt later hersteld met nieuw stucwerk. Zie '+L('kennisbank-keuken-stucwerk-schilderen','stucwerk en schilderwerk')+'.')),
('verrassingen','Verrassingen',P('Achter een oude keuken komen soms dingen tevoorschijn: een vochtplek, een oude gasleiding of een lasdoos die niet meer klopt. Wij lossen dat op voordat de nieuwe leidingen erin gaan. Is uw woning van vóór 1994, let dan op mogelijk asbest, bijvoorbeeld in oude vloerbedekking of plaatmateriaal.')),
('afvoer-van-het-afval','Afvoer van het afval',P('Regel vooraf hoe het afval wordt afgevoerd, bijvoorbeeld met een container of aanhanger. Bij een complete keukenvoorbereiding nemen wij de sloop en afvoer mee in de offerte.')),
('daarna','Daarna',P(f'Na de sloop volgen de leidingen voor elektra, water en afvoer. Lees {L("kennisbank-keuken-planning-weken","hoe lang het voorbereiden duurt")} en {L("keuken-voorbereiden","keuken voorbereiden")}.'))],
faq=[('Kan ik zelf slopen en de rest laten doen?','Ja. Stem dan wel de planning goed af.'),
('Wat gebeurt er met de oude leidingen?','Die worden verwijderd of veilig afgedopt.'),
('Kan ik de oude keuken verkopen?','Ja. Haal hem dan voorzichtig uit elkaar. Laat de aansluitingen wel door een vakman loskoppelen.'),
('Hoe lang duurt de sloop?','Meestal één dag, inclusief afvoer.')],
rel=[('keuken-voorbereiden','Keuken voorbereiden','Sloop, elektra, water en stucwerk')])

A['oven-eigen-groep']=dict(
lead='Een oven trekt veel stroom tijdens het opwarmen. Daarom krijgt hij bij voorkeur een eigen groep. Hier leest u waarom, wat er geldt voor een combimagnetron of stoomoven, en wat u doet als de groepenkast vol is.',
secs=[('waarom-een-eigen-groep','Waarom een eigen groep?',P('Een oven gebruikt vaak rond de 3.000 watt. Een gewone groep kan ongeveer 3.500 watt aan. Staat de oven op dezelfde groep als de waterkoker of vaatwasser, dan valt de groep uit of wordt de bedrading zwaar belast. Met een eigen groep kunt u alles tegelijk gebruiken.')),
('combimagnetron-en-stoomoven','Combimagnetron en stoomoven',P('Een combimagnetron of stoomoven met hetelucht verbruikt vergelijkbaar vermogen. Ook die krijgt bij voorkeur een eigen groep. Een gewone magnetron zonder hetelucht kan vaak op de werkbladgroep, als die niet te zwaar wordt belast.')),
('twee-ovens','Twee ovens boven elkaar',P('Bij twee inbouwovens boven elkaar komen er twee groepen. Dat staat meestal ook zo in het leidingschema. Het stopcontact komt in het kastje boven of onder de ovens, zodat het bereikbaar blijft.')),
('stopcontact','Het stopcontact',P('De meeste ovens hebben een gewone stekker. Het stopcontact zit in een aangrenzend kastje of achter een la, niet direct achter de oven. Zo blijft het bereikbaar en heeft het geen last van warmte.')),
('ruimte-in-de-kast','Ruimte in de groepenkast?',P(f'Wat als er geen ruimte in de groepenkast is? Dan {L("groepenkast-uitbreiden","breiden wij de kast uit")} of {L("groepenkast-vervangen","vervangen wij hem")}. Zie {L("kennisbank-hoeveel-groepen-keuken","hoeveel groepen heeft een keuken nodig?")} of doe de {L("keuken-check","keuken-check")}.')),
('valt-uit','Groep valt uit bij het voorverwarmen?',P(f'Dan zit er te veel op die groep, of is het verwarmingselement van de oven defect. Slaat de aardlek af, dan kan het element lekken. Lees {L("kennisbank-groep-valt-steeds-uit","groep valt steeds uit")}.'))],
faq=[('Kan een oven op een gewoon stopcontact?','De meeste ovens hebben een gewone stekker, maar het stopcontact hoort op een eigen groep.'),
('Wat als er geen ruimte in de groepenkast is?','Dan breiden wij de kast uit of vervangen wij hem.'),
('Mag de oven op dezelfde groep als de kookplaat?','Nee. De kookplaat heeft een eigen kookgroep.'),
('Heeft een pyrolyse-oven een zwaardere groep nodig?','Meestal niet, maar kijk op het typeplaatje of in de handleiding.')],
rel=[('keuken-voorbereiden','Keuken voorbereiden','Groepen voor alle apparaten'),('groepenkast-uitbreiden','Groepenkast uitbreiden','Extra groep voor de oven')])

A['keuken-groepen-1-fase']=dict(
lead='Veel woningen hebben nog een 1-fase aansluiting. Inductie koken kan daar prima, mits de groepen goed zijn verdeeld en u niet alles tegelijk op vol vermogen gebruikt. Hier leest u hoe het werkt en wanneer 3-fase beter is.',
secs=[('inductie-op-1-fase','Inductie op 1-fase',P(f'Een inductiekookplaat wordt op 1-fase meestal op twee groepen aangesloten, via een perilex-aansluiting of een vaste aansluiting. De kookplaat verdeelt het vermogen over de zones. Voor normaal gebruik is dat ruim voldoende. Zie {L("kennisbank-krachtstroom-perilex","krachtstroom en perilex")}.')),
('waar-ligt-de-grens','Waar ligt de grens?',P('Gebruikt u tegelijk inductie op vol vermogen, de oven, de vaatwasser en de wasdroger, dan kan de hoofdaansluiting de grens bereiken. Met een 1x35A of 1x40A aansluiting gaat het meestal goed als u niet alles tegelijk gebruikt. Bij een 1x25A aansluiting is het krapper.')),
('wat-heeft-u','Welke aansluiting heeft u?',P(f'Op de hoofdzekering of het typeplaatje van de meter staat hoeveel ampère uw aansluiting is. Lees {L("kennisbank-1-fase-of-3-fase","1-fase of 3-fase herkennen")}.')),
('begrenzen','Het vermogen begrenzen',P('Veel kookplaten hebben een instelling om het maximale vermogen te beperken. Dat is handig op een krappe aansluiting. Het koken duurt dan op de hoogste stand iets langer, maar de groep of hoofdzekering slaat niet af.')),
('wanneer-3-fase','Wanneer 3-fase?',P(f'Komen er ook een warmtepomp, een laadpaal of een thuisbatterij bij, dan is 3-fase vaak de betere keuze voor de toekomst. Dan verdeelt u de belasting over drie fasen. Zie {L("3-fase-aansluiting","3-fase aansluiting")} en {L("kennisbank-aansluiting-verzwaren","aansluiting verzwaren")}.')),
('groepen-verdelen','Groepen goed verdelen',P(f'Geef zware apparaten elk een eigen groep, zodat geen enkele groep overbelast raakt. Zie {L("kennisbank-hoeveel-groepen-keuken","hoeveel groepen heeft een keuken nodig?")}.'))],
faq=[('Kan ik de kookplaat begrenzen?','Veel kookplaten hebben een instelling om het maximale vermogen te beperken.'),
('Hoe weet ik wat ik heb?','Lees ons artikel over 1-fase of 3-fase herkennen.'),
('Is inductie op 1-fase langzamer?','Voor normaal koken merkt u er weinig van. Alleen als u alle zones tegelijk op de hoogste stand zet.'),
('Wat kost overstappen naar 3-fase?','Dat bepaalt de netbeheerder voor de aansluiting. Wij geven een vaste prijs voor het aanpassen van de groepenkast.')],
rel=[('inductiekookplaat-aansluiten','Inductie aansluiten','Kookgroep en perilex'),('3-fase-aansluiting','3-fase aansluiting','Meer vermogen in huis')])

A['inbouwspots-plaatsen']=dict(
lead='Inbouwspots geven strak, egaal licht. Met een goede planning voorkomt u donkere hoeken, verblinding en flikkerende lampen. Hier leest u hoeveel spots u nodig heeft, welke lichtkleur past en waar u op let bij het plafond.',
secs=[('afstand-en-aantal','Afstand en aantal',P('Een vuistregel is een spot per één à twee vierkante meter, afhankelijk van het vermogen en de stralingshoek. In een keuken of badkamer is meer licht nodig dan in een gang of slaapkamer. Houd zo\'n 50 tot 60 centimeter afstand tot de wand, anders krijgt u harde lichtvlekken op de muur.')),
('lichtkleur','Lichtkleur',P('Warm wit, rond 2.700 kelvin, is prettig in woonruimtes. In een werkruimte, keuken of badkamer kiezen veel mensen iets koeler licht, rond 3.000 tot 4.000 kelvin. Kies binnen één ruimte één lichtkleur, dan ziet het er rustig uit.')),
('plafond','Plafond',ul('<b>Gipsplaten of verlaagd plafond:</b> goed te doen, ook achteraf.','<b>Betonplafond:</b> vooraf plannen, of een verlaagd plafond maken.','<b>Geïsoleerd plafond:</b> kies spots die geschikt zijn om afgedekt te worden met isolatie.','<b>Houten balkenplafond:</b> vaak is opbouw of een tussenplafond de beste oplossing.')),
('dimmen','Dimmen',P(f'Kies dimbare spots en een dimmer die bij led past. Zo voorkomt u flikkeren of zoemen. Zie {L("kennisbank-led-dimmer-kiezen","een dimmer voor led kiezen")} en {L("kennisbank-lampen-flikkeren","lampen flikkeren")}.')),
('groepen-en-schakelaars','Groepen en schakelaars',P('Verdeel de spots in groepen die u apart kunt schakelen of dimmen, bijvoorbeeld boven het werkblad en boven de eettafel. Zo kiest u per moment het licht dat u wilt.')),
('badkamer-en-keuken','Badkamer en keuken',P(f'In de badkamer zijn spatwaterdichte spots nodig, afhankelijk van de zone. Zie {L("kennisbank-stopcontact-badkamer","de zones in de badkamer")}. In de keuken zet u spots iets voor de bovenkastjes, zodat u niet in uw eigen schaduw werkt. Zie {L("kennisbank-verlichting-keuken","verlichting in de keuken")}.'))],
faq=[('Kunnen spots in een badkamer?','Ja, met de juiste spatwaterdichte uitvoering voor de zone.'),
('Hoe warm worden ledspots?','Veel minder dan halogeen, maar ze hebben wel ventilatieruimte nodig.'),
('Kan ik halogeenspots vervangen door led?','Ja. Let op of de transformator of dimmer geschikt is voor led.'),
('Kunnen jullie spots in mijn betonplafond plaatsen?','Soms via bestaande leidingen, vaak met een verlaagd plafond. Wij kijken wat mogelijk is.')],
rel=[('verlichting','Verlichting','Spots en ledverlichting'),('nieuwbouw-renovatie','Nieuwbouw en renovatie','Verlichting bij een verbouwing')])

A['kabelkleuren']=dict(
lead='Aan de kleur van een draad ziet u wat de functie is: fase, nul of aarde. In oudere woningen kunnen de kleuren afwijken. Hier leest u wat de kleuren betekenen en waarom een kleur nooit een garantie is.',
secs=[('de-huidige-kleuren','De huidige kleuren',ul('<b>Bruin:</b> fase, de draad die onder spanning staat.','<b>Blauw:</b> nul.','<b>Geel-groen:</b> aarde.','<b>Zwart en grijs:</b> extra fasen bij 3-fase, of een schakeldraad.')),
('oudere-installaties','Oudere installaties',P('In oudere woningen kunt u andere kleuren tegenkomen, zoals rood of zwart voor de fase en grijs voor de nul. Soms ontbreekt de aarde helemaal. Ga er dus nooit van uit dat een kleur zegt wat hij doet. Bij een oude installatie zonder aarde, lees '+L('kennisbank-geen-aarding','geen aarding in huis')+'.')),
('schakeldraad','De schakeldraad',P('De draad van de schakelaar naar de lamp heet de schakeldraad. Die staat alleen onder spanning als de schakelaar aan staat. Hij heeft vaak dezelfde kleur als de fase, of zwart. Daarom is een lamp met de schakelaar uit nog niet spanningsloos: de fase kan nog in de doos aanwezig zijn.')),
('3-fase','Bij 3-fase',P(f'Bij een 3-fase aansluiting zijn er drie fasen: bruin, zwart en grijs. Een krachtstroomgroep of 3-fase kookgroep gebruikt ze alle drie. Zie {L("kennisbank-1-fase-of-3-fase","1-fase of 3-fase")}.')),
('veilig-werken','Veilig werken',P('Kleur is een hulpmiddel, geen garantie. Een installateur meet altijd of een draad spanningsloos is voordat hij eraan werkt. Zet bij elke klus de juiste groep uit en controleer met een spanningzoeker of meter. Twijfelt u, laat het dan over aan een vakman.')),
('lamp-ophangen','Een lamp ophangen',P(f'Bij een nieuwe lamp sluit u de bruine of zwarte schakeldraad aan op de L, de blauwe op de N en geel-groen op de aarde, als die er is. Zet altijd eerst de groep uit. Zie ook {L("kennisbank-hoofdschakelaar-meterkast","de hoofdschakelaar")}.'))],
faq=[('Wat is een schakeldraad?','De draad van de schakelaar naar de lamp. Die staat alleen onder spanning als de schakelaar aan staat.'),
('Mag geel-groen voor iets anders worden gebruikt?','Nee, geel-groen is altijd aarde.'),
('Ik zie alleen twee draden aan het plafond. Is dat erg?','Dan is er geen aarde bij dat lichtpunt. Voor een lamp met een kunststof behuizing is dat vaak geen probleem. Voor een metalen lamp wel.'),
('Waarom zijn er verschillende kleuren bij mij door elkaar?','Waarschijnlijk is de installatie in de loop der jaren aangepast. Laat hem doormeten bij twijfel.')],
rel=[('elektrotechnische-installaties','Elektra aanleggen','Nieuwe bedrading'),('verlichting','Verlichting','Lampen ophangen en aansluiten')])

A['tussenmeter']=dict(
lead='Een tussenmeter meet het verbruik van een deel van de installatie. Handig als u stroom wilt doorberekenen aan een werkgever, huurder of bedrijf, of als u wilt weten wat een apparaat echt verbruikt.',
secs=[('wanneer-handig','Wanneer handig?',ul('Een laadpaal van de zaak thuis, waarvan de werkgever het verbruik vergoedt.','Een bedrijfsruimte of praktijk aan huis.','Een tuinhuis, studio of mantelzorgwoning die u verhuurt.','Meerdere units of appartementen achter één aansluiting.','Inzicht in het verbruik van bijvoorbeeld een warmtepomp.')),
('hoe-gaat-het','Hoe gaat het?',P('De tussenmeter komt in of naast de groepenkast en meet de groep of groepen die u apart wilt volgen. Er zijn meters die u op afstand kunt uitlezen, via een app of een systeem voor het doorberekenen. Bij 3-fase is een 3-fase meter nodig.')),
('geijkt-of-niet','Geijkt of niet?',P('Wilt u verbruik officieel doorberekenen, kies dan een geijkte meter (MID). Die is betrouwbaar genoeg om op af te rekenen. Voor alleen inzicht is dat niet nodig.')),
('laadpaal','Laadpaal van de zaak',P('Veel laadpalen hebben zelf al een geijkte meter en kunnen het verbruik doorgeven aan de werkgever of het laadpasbedrijf. Dan is een aparte tussenmeter niet nodig. Laadpalen installeren wij via ons eigen merk Laadpuntsnel.')),
('bijgebouw','Bijgebouw of schuur',P(f'Een tussenmeter voor een bijgebouw combineren wij vaak met de aanleg van een grondkabel en een eigen verdeelkast. Zie {L("kennisbank-tuinhuis-stroom","stroom naar het tuinhuis of de schuur")}.')),
('vve-en-bedrijf','VvE en bedrijf',P(f'Bij een VvE of bedrijfsverzamelgebouw maken tussenmeters het eerlijk verdelen van kosten mogelijk, bijvoorbeeld voor gezamenlijke laadpalen of ruimtes. Zie {L("kennisbank-vve-elektra-verantwoordelijk","VvE en elektra")} en {L("kennisbank-bedrijfspand-elektra-huren","bedrijfspand huren")}.'))],
faq=[('Is een tussenmeter van de netbeheerder?','Nee, die is van u. De hoofdmeter is van de netbeheerder.'),
('Kan het bij een VvE?','Ja, bijvoorbeeld voor gezamenlijke laadpalen of ruimtes.'),
('Kan ik een tussenmeter zelf uitlezen?','Ja. Veel meters hebben een display, en sommige kunt u op afstand uitlezen.'),
('Past er een tussenmeter in mijn groepenkast?','Vaak wel, als er ruimte is. Anders komt hij in een klein kastje ernaast.')],
rel=[('groepenkast-uitbreiden','Groepenkast uitbreiden','Ruimte voor een tussenmeter'),('beheer-onderhoud','Beheer en onderhoud','Voor VvE\'s en bedrijven')])

A['keuken-zelf-plaatsen-elektra']=dict(
lead='Veel mensen plaatsen hun keuken zelf. Prima, maar het elektrische voorwerk laat u beter aan een vakman over. Hier leest u wat u zelf kunt doen, wat u beter laat doen en hoe u de volgorde goed plant.',
secs=[('wat-u-zelf-kunt-doen','Wat u zelf kunt doen',P('Kasten in elkaar zetten en plaatsen, het werkblad monteren en fronten afstellen. Ook de keuken slopen kunt u vaak zelf. Zie '+L('kennisbank-keuken-slopen','oude keuken slopen')+'.')),
('wat-u-beter-laat-doen','Wat u beter laat doen',ul('Nieuwe groepen in de groepenkast.','De kookgroep voor inductie.','Stopcontacten en aansluitpunten op de juiste hoogte.','Het aansluiten van de kookplaat op een vaste aansluiting.','Water en afvoer verleggen, als u daar geen ervaring mee heeft.')),
('waarom','Waarom?',P('Een kookplaat vraagt veel vermogen. Een verkeerd aangesloten kookgroep of te dunne kabel wordt warm. Bovendien moeten de punten precies op de plek zitten die het leidingschema aangeeft. Zit een stopcontact achter een zijwand of te hoog, dan past de kast niet.')),
('de-goede-volgorde','De goede volgorde',ol('Slopen.','Elektra, water en afvoer.','Stucwerk en schilderwerk.','Vloer, als die wordt vervangen.','Kasten, werkblad en apparaten.','Aansluiten van de kookplaat en apparaten.')+P('Zo zitten de punten op de goede plek en hoeft er later niets meer open.')),
('leidingschema','Het leidingschema',P(f'Keukenzaken en planners zoals die van IKEA leveren een leidingschema met de plek en hoogte van alle aansluitingen. Daar werken wij mee. Zie {L("kennisbank-leidingschema-lezen","een leidingschema lezen")}.')),
('alleen-de-elektra','Alleen de elektra of alles',P(f'Wij kunnen alleen de elektra doen, of het complete voorwerk: slopen, elektra, water, stucwerk en schilderwerk. Zie {L("keuken-voorbereiden","keuken voorbereiden")}.'))],
faq=[('Kunnen jullie alleen de elektra doen?','Ja. Wij kunnen ook het complete voorwerk doen, als u dat wilt.'),
('Werken jullie met een IKEA-planning?','Ja, wij werken met het schema uit de IKEA-planner.'),
('Kunnen jullie de kookplaat aansluiten als de keuken staat?','Ja. Dat is de laatste stap na de montage.'),
('Mag ik zelf de oven inschuiven en aansluiten?','Een oven met stekker wel, als het stopcontact op de juiste groep zit.')],
rel=[('keuken-voorbereiden','Keuken voorbereiden','Het complete voorwerk'),('inductiekookplaat-aansluiten','Inductie aansluiten','Kookgroep en perilex')])

A['slimme-meter']=dict(
lead='Bijna elke woning heeft inmiddels een slimme meter. Die laat meer zien dan alleen uw verbruik. Hier leest u wat er op het display staat, wat u met de P1-poort kunt en hoe u ziet of u 1-fase of 3-fase heeft.',
secs=[('wat-staat-erop','Wat staat erop?',P('Op het display ziet u de meterstanden voor stroom die u afneemt en eventueel teruglevert, vaak in een normaal en een dal-tarief. Ook ziet u het actuele vermogen dat u op dat moment gebruikt of teruglevert. Met een knop of door te wachten wisselt het display tussen de waarden.')),
('meterstanden','Meterstanden begrijpen',ul('<b>Tarief 1 en 2:</b> afname in dal- en normaal tarief.','<b>Teruglevering 1 en 2:</b> stroom die u teruglevert, bijvoorbeeld van zonnepanelen.','<b>Actueel vermogen:</b> wat u op dit moment gebruikt of teruglevert.')),
('de-p1-poort','De P1-poort',P(f'Aan de slimme meter zit een P1-poort. Daar kunt u een kastje of dongle op aansluiten dat uw verbruik in een app laat zien. Ook een {L("thuisbatterij","thuisbatterij")} of energiebeheersysteem gebruikt die gegevens om slim te laden en ontladen. Zit de meter ver van de plek waar u het kastje wilt, dan kan een kabel of draadloze verbinding helpen.')),
('fase-aflezen','1-fase of 3-fase aflezen',P(f'Op het typeplaatje van de meter staat of u 1-fase of 3-fase heeft. Lees ook {L("kennisbank-1-fase-of-3-fase","1-fase of 3-fase herkennen")}.')),
('sluipverbruik','Sluipverbruik ontdekken',P(f'Kijk midden in de nacht naar het actuele vermogen. Dat is uw basisverbruik. Is dat hoog, dan staat er ergens iets onnodig aan. Zie {L("kennisbank-sluipverbruik","sluipverbruik")}.')),
('van-wie','Van wie is de meter?',P('De slimme meter is van de netbeheerder en verzegeld. Kom er niet aan, behalve aan de P1-poort. Bij een storing aan de meter belt u de netbeheerder.'))],
faq=[('Is de slimme meter verplicht?','Nee, u mag hem weigeren. Maar de meeste woningen hebben er inmiddels één.'),
('Mag ik zelf iets op de P1-poort aansluiten?','Ja, de P1-poort is bedoeld voor eigen gebruik.'),
('Mijn meter geeft een foutmelding. Wat nu?','Neem contact op met de netbeheerder. De meter is van hen.'),
('Heb ik een slimme meter nodig voor een thuisbatterij?','Voor slim laden en ontladen meestal wel, via de P1-poort.')],
rel=[('thuisbatterij','Thuisbatterij','Slim laden via de P1-poort'),('3-fase-aansluiting','3-fase aansluiting','Meer vermogen in huis')])

A['camera-ophangen-regels']=dict(
lead='Een beveiligingscamera geeft een veilig gevoel en helpt bij inbraak. Maar u mag niet zomaar alles filmen. Hier leest u wat wel en niet mag, thuis en bij een bedrijf, en hoe u de camera goed plaatst.',
secs=[('thuis','Thuis',P('Bij uw woning mag u uw eigen terrein filmen. Richt de camera zo dat de openbare weg en het terrein van de buren zo min mogelijk in beeld komen. Soms kan dat met privacymaskering in de camera: een stukje beeld dat zwart wordt gemaakt.')),
('bij-een-bedrijf','Bij een bedrijf',P('Voor bedrijven gelden de regels van de AVG. Er moet een goede reden zijn, u moet melden dat er camera\'s hangen, bijvoorbeeld met een bordje, en beelden mogen niet langer worden bewaard dan nodig. Volgens de Autoriteit Persoonsgegevens is dat in de regel maximaal vier weken, tenzij er een incident is.')),
('personeel','Camera\'s en personeel',P('Wilt u camera\'s gebruiken op de werkvloer, dan gelden extra regels. Personeel moet worden geïnformeerd en heimelijk filmen mag alleen in uitzonderlijke situaties. Laat u bij twijfel adviseren.')),
('plaatsing','Plaatsing',P(f'Hang camera\'s buiten bereik, met een goed zicht op toegangen zoals de voordeur, achterdeur en oprit. Zorg voor stroom en een stabiele verbinding, liefst bekabeld. Een camera die op wifi werkt, kan wegvallen. Zie {L("kennisbank-netwerkkabel-aanleggen","netwerkkabel aanleggen")}.')),
('beelden-opslaan','Beelden opslaan',P('Beelden worden opgeslagen op een recorder, een geheugenkaart in de camera of in de cloud. Kies een oplossing die past bij hoe lang u beelden wilt bewaren en of u ze op afstand wilt bekijken. Beveilig de toegang met een sterk wachtwoord.')),
('combineren','Combineren met alarm en intercom',P(f'Camera\'s werken goed samen met een alarmsysteem en video-intercom. Zie {L("kennisbank-alarmsysteem-kiezen","alarmsysteem kiezen")} en {L("kennisbank-video-intercom","video-intercom")}.'))],
faq=[('Mag ik de stoep filmen?','Een klein stukje als dat niet anders kan, maar niet bewust en structureel de openbare weg.'),
('Hoe lang mag ik beelden bewaren?','Niet langer dan nodig. Voor bedrijven in de regel maximaal vier weken, tenzij er een incident is.'),
('Mag ik een nepcamera ophangen?','Ja, maar het afschrikkende effect is beperkt.'),
('Plaatsen jullie camera\'s?','Ja. Wij adviseren, leggen de bekabeling aan en hangen de camera\'s op. Zie onze pagina over beveiliging.')],
rel=[('beveiliging','Beveiliging','Camera, alarm en intercom'),('bedrijfsinstallaties','Bedrijfsinstallaties','Beveiliging voor bedrijven')])
