# Batch G: kennisbank uitbreiden. U-vorm, geen prijzen, geen harde beloftes.
def L(s,t): return f'<a href="{{{{U}}}}/{s}/">{t}</a>'
def ul(*xs): return '<ul>'+''.join(f'<li>{x}</li>' for x in xs)+'</ul>'
def ol(*xs): return '<ol>'+''.join(f'<li>{x}</li>' for x in xs)+'</ol>'
def P(*xs): return ''.join(f'<p>{x}</p>' for x in xs)
A={}

A['koelkast-vriezer-groep']=dict(
lead='Een koelkast verbruikt weinig vermogen en heeft meestal geen eigen groep nodig. Toch is het slim om goed na te denken over waar hij op staat, vooral een vriezer. Hier leest u waarom en hoe u voorkomt dat uw vriezer ongemerkt uitvalt.',
secs=[('weinig-vermogen','Weinig vermogen',P('Een koelkast of vriezer gebruikt een paar honderd watt. Een gewone stopcontactgroep kan dat makkelijk aan. Een grote amerikaanse koelkast met ijsblokjesmaker gebruikt iets meer, maar ook die past meestal op een gewone groep.')),
('pas-op-voor-storingen','Pas op voor storingen',P('Staat een vriezer op dezelfde groep als buitenverlichting of een tuinstopcontact, dan kan een storing buiten ervoor zorgen dat de vriezer uitvalt zonder dat u het merkt. Zet hem liever op een groep met weinig storingsgevoelige apparaten. In een oudere kast met één aardlekschakelaar voor veel groepen is dat risico groter.')),
('aardlekautomaat','Aardlekautomaat per groep',P(f'Met een aardlekautomaat per groep blijft de vriezer werken bij een storing op een andere groep. Dat is een van de voordelen van een moderne groepenkast. Zie {L("kennisbank-aardlekautomaat-of-aardlekschakelaar","aardlekautomaat of aardlekschakelaar")}.')),
('vriezer-in-garage','Vriezer in de garage of schuur',P(f'Een vriezer in een koude schuur of garage moet daar geschikt voor zijn. Niet elk apparaat werkt goed bij lage temperaturen. Zorg voor een goed stopcontact met aarde, en liefst niet op dezelfde groep als buitenpunten. Zie {L("kennisbank-elektra-garage-oprit","elektra in de garage")}.')),
('inbouw','Inbouwkoelkast',P(f'Bij een inbouwkoelkast zit het stopcontact in een aangrenzend kastje of boven de koelkast, zodat het bereikbaar blijft. De plek staat in het leidingschema. Zie {L("kennisbank-stopcontacten-keuken-hoogte","stopcontacten in de keuken")}.')),
('alarm','Een alarm voor de vriezer',P('Wilt u zeker weten dat de vriezer blijft werken, bijvoorbeeld als u op vakantie gaat? Er zijn temperatuuralarmen en slimme stekkers die een melding sturen als de stroom wegvalt.'))],
faq=[('Mag een amerikaanse koelkast op een gewoon stopcontact?','Ja, meestal wel.'),
('Wat als de aardlek \'s nachts afslaat?','Met een aardlekautomaat per groep blijft de vriezer werken bij een storing op een andere groep.'),
('Mag een vriezer op een stekkerdoos?','Liever niet. Gebruik een vast stopcontact.'),
('Hoe lang blijft een vriezer koud zonder stroom?','Een volle vriezer met de deur dicht meestal een aantal uren tot een dag. Open hem zo min mogelijk.')],
rel=[('groepenkast-uitbreiden','Groepenkast uitbreiden','Groepen beter verdelen'),('keuken-voorbereiden','Keuken voorbereiden','Alles op de juiste plek')])

A['stopcontacten-keuken-hoogte']=dict(
lead='In de keuken heeft u eigenlijk altijd te weinig stopcontacten. Met een goed plan voorkomt u verlengsnoeren over het werkblad. Hier leest u hoeveel stopcontacten u nodig heeft en op welke hoogte ze komen.',
secs=[('hoeveel','Hoeveel?',P('Reken op ten minste twee dubbele stopcontacten boven het werkblad, en meer bij een lange keuken. Denk aan waterkoker, koffiemachine, broodrooster, airfryer, keukenmachine en opladers. Verdeel ze over het werkblad, zodat u overal kunt werken.')),
('op-welke-hoogte','Op welke hoogte?',P('Boven het werkblad komen stopcontacten meestal tussen het blad en de bovenkastjes, vaak rond 10 tot 20 centimeter boven het blad. De exacte hoogte staat in het leidingschema en hangt af van de achterwand. Bij een glazen of stenen achterwand komt het stopcontact soms in de achterwand, soms erboven of in een kastje.')),
('niet-vergeten','Niet vergeten',ul('Een stopcontact voor de koelkast in een aangrenzend kastje.','Een stopcontact voor de vaatwasser in het spoelkastje. Zie '+L('kennisbank-vaatwasser-aansluiten','vaatwasser aansluiten')+'.','Een stopcontact in een kastje voor de kokendwaterkraan. Zie '+L('kennisbank-kokendwaterkraan-aansluiten','kokendwaterkraan aansluiten')+'.','Een stopcontact op het kookeiland, als het ontwerp het toelaat. Zie '+L('kennisbank-keuken-stopcontact-eiland','stopcontact op het kookeiland')+'.','Een aansluiting voor de afzuigkap.','Stopcontacten voor de oven en magnetron in het hoge kastje.')),
('groepen','Groepen',P(f'De stopcontacten boven het werkblad komen op één of twee groepen, los van de groepen voor oven, vaatwasser en kookplaat. Zo slaat de groep niet af als de waterkoker en airfryer tegelijk aan staan. Zie {L("kennisbank-hoeveel-groepen-keuken","hoeveel groepen heeft een keuken nodig?")}.')),
('usb','Usb en slimme opties',P(f'Een stopcontact met usb is handig voor telefoon en tablet. Zie {L("kennisbank-usb-stopcontact","stopcontact met usb")}. Wilt u de verlichting onder de kastjes slim bedienen, plan dan ook daar een voeding voor. Zie {L("kennisbank-verlichting-keuken","verlichting in de keuken")}.')),
('afstand-spoelbak','Afstand tot de spoelbak',P('Stopcontacten mogen niet te dicht bij de spoelbak of kraan zitten, zodat er geen water in kan spatten. Wij houden ons aan de NEN 1010 en kijken samen met u naar de beste plek.'))],
faq=[('Mogen stopcontacten vlak naast de spoelbak?','Er moet voldoende afstand zijn tot de spoelbak. Wij houden ons aan de NEN 1010.'),
('Kan er een stopcontact met usb?','Ja, die zijn er in veel uitvoeringen.'),
('Kan ik stopcontacten in de achterwand laten maken?','Ja. De achterwand moet dan wel worden uitgezaagd of geboord op de juiste plek. Stem dat af met de keukenzaak.'),
('Hoeveel stopcontacten zijn te veel?','Bijna nooit. Een extra stopcontact is tijdens het voorwerk eenvoudig, achteraf lastig.')],
rel=[('keuken-voorbereiden','Keuken voorbereiden','Alles op de juiste plek'),('stopcontacten','Stopcontacten en schakelaars','Extra stopcontacten')])

A['wasmachine-droger-eigen-groep']=dict(
lead='Een wasmachine en een wasdroger trekken allebei veel stroom tijdens het opwarmen. Samen op één groep gaat dat vaak mis. Hier leest u waarom ze elk een eigen groep verdienen en hoe u het probleem herkent.',
secs=[('waarom-een-eigen-groep','Waarom een eigen groep?',P('Het verwarmingselement van een wasmachine en een droger vraagt veel vermogen, vaak rond de 2.000 watt of meer. Een groep kan ongeveer 3.500 watt aan. Staan ze samen op één groep, eventueel nog met andere apparaten, dan valt de groep uit of wordt de bedrading zwaar belast.')),
('hoe-herkent-u-het-probleem','Hoe herkent u het probleem?',ul('De groep valt uit als beide apparaten draaien.','De stekker of het stopcontact wordt warm.','Er hangen nog andere dingen op dezelfde groep, zoals de cv-ketel, verlichting of een vriezer.','U gebruikt een stekkerdoos voor de wasmachine en droger.')),
('warmtepompdroger','Warmtepompdroger',P('Een warmtepompdroger verbruikt minder vermogen dan een condensdroger of luchtafvoerdroger. Toch blijft een eigen groep verstandig, zeker als de wasmachine op dezelfde plek staat.')),
('de-oplossing','De oplossing',P(f'Wij leggen een of twee nieuwe groepen aan naar de wasplek. Vaak combineren wij dat met een dubbel stopcontact op de juiste hoogte. Is de groepenkast vol, dan breiden wij hem uit. Zie {L("kennisbank-groep-bijplaatsen","een groep bijplaatsen")}.')),
('wasplek-op-zolder','Wasplek op zolder of in de badkamer',P(f'Staat de wasmachine op zolder, dan trekken wij de groep door naar boven. Staat hij in de badkamer, dan komt het stopcontact buiten de zones. Zie {L("kennisbank-stopcontact-badkamer","stopcontact in de badkamer")} en {L("kennisbank-elektra-zolder","elektra op zolder")}.')),
('water-en-afvoer','Water en afvoer',P('Een wasmachine heeft ook een kraan en een afvoer nodig. Zet het stopcontact niet direct onder de kraan, zodat er bij lekkage geen water in komt.'))],
faq=[('Mag een warmtepompdroger op dezelfde groep?','Die verbruikt minder, maar een eigen groep blijft verstandig.'),
('Kan dit op zolder?','Ja, wij trekken de groep door naar zolder.'),
('Mag ik een wasmachine op een stekkerdoos zetten?','Liever niet. Een wasmachine hoort op een vast stopcontact.'),
('Hoe lang duurt het aanleggen van een extra groep?','Vaak een paar uur, afhankelijk van de afstand tot de wasplek.')],
rel=[('groepenkast-uitbreiden','Groepenkast uitbreiden','Extra groepen bijplaatsen'),('stopcontacten','Stopcontacten en schakelaars','Stopcontact voor de wasplek')])

A['afzuigkap-aansluiten']=dict(
lead='Bij een nieuwe keuken kiest u hoe kookdampen worden afgevoerd: naar buiten of met recirculatie. Dat heeft invloed op het voorwerk, de elektra en soms de gevel. Hier leest u de verschillen en wat er moet gebeuren.',
secs=[('afvoer-naar-buiten','Afvoer naar buiten',P('De lucht gaat via een kanaal naar buiten. Daarvoor is een doorvoer in de gevel of het dak nodig en soms een terugslagklep. In goed geïsoleerde woningen moet er ook voldoende luchttoevoer zijn, anders werkt de afzuigkap slecht of trekt hij lucht uit andere ruimtes.')),
('recirculatie','Recirculatie',P('De lucht wordt gefilterd en terug de keuken in geblazen. Er is geen kanaal naar buiten nodig. De filters moeten regelmatig worden vervangen of gereinigd. Recirculatie is vaak de keuze bij een kookeiland, een appartement of een woning met mechanische ventilatie.')),
('kookplaat-met-afzuiging','Kookplaat met afzuiging',P(f'De afzuiging zit in de kookplaat. Dat vraagt vaak een kookgroep met voldoende vermogen en ruimte in het onderkastje voor het kanaal of het filter. Zie {L("inductiekookplaat-aansluiten","inductiekookplaat aansluiten")}.')),
('elektra','Elektra',P('Een afzuigkap aan de muur of het plafond krijgt een aansluitpunt op de juiste hoogte, volgens het schema van de keukenzaak. Meestal een stopcontact of vaste aansluiting boven de afzuigkap, verborgen achter de schouw of in het bovenkastje.')),
('kookeiland','Boven het kookeiland',P(f'Een eilandkap of plafondunit boven het eiland vraagt een aansluitpunt in het plafond. Bij een kanaal naar buiten moet dat door het plafond lopen. Plan dat vroeg. Zie {L("kookeiland-aansluiten","kookeiland aansluiten")}.')),
('ventilatie','Mechanische ventilatie',P('Een afzuigkap mag u niet aansluiten op de mechanische ventilatie van de woning. Dat is meestal niet toegestaan en werkt niet goed: vet en vocht komen dan in het ventilatiesysteem. Kies dan voor recirculatie of een eigen kanaal.'))],
faq=[('Mag ik een afzuigkap op de mechanische ventilatie aansluiten?','Nee, dat is meestal niet toegestaan en werkt niet goed.'),
('Moet een afzuigkap op een eigen groep?','Meestal niet, tenzij het een zware uitvoering is.'),
('Kunnen jullie een gat in de gevel maken?','Ja, als onderdeel van de keukenvoorbereiding. Bij een monument of appartement overleggen wij eerst over de regels.'),
('Wat is beter: naar buiten of recirculatie?','Naar buiten voert vocht en geur het best af. Recirculatie is eenvoudiger en vaak de enige optie bij een eiland of appartement.')],
rel=[('keuken-voorbereiden','Keuken voorbereiden','Alle aansluitingen klaar'),('kookeiland-aansluiten','Kookeiland aansluiten','Elektra via vloer en plafond')])

A['water-en-elektra']=dict(
lead='Water en stroom gaan niet samen. Lekt er water in een plafondlamp, stopcontact of de meterkast, handel dan direct. Hier leest u wat u meteen doet, waarom u de stroom niet zomaar weer aanzet en hoe wij het oplossen.',
secs=[('direct-doen','Direct doen',ul('Raak natte elektrische onderdelen niet aan.','Zet de groep uit, of de hoofdschakelaar als u niet weet welke groep het is. Sta daarbij zelf droog.','Stop de lekkage als dat veilig kan, bijvoorbeeld door de hoofdkraan dicht te draaien.','Bel een elektricien voordat u de stroom weer aanzet.')),
('veelvoorkomende-situaties','Veelvoorkomende situaties',ul('Een lekkage van de bovenburen of de badkamer boven een lamp.','Een lekkende wasmachine of vaatwasser bij een stopcontact.','Water in de meterkast door een lekkende leiding of regenwater.','Vocht in buitenlampen en buitenstopcontacten. Zie '+L('kennisbank-aardlek-slaat-af-bij-regen','aardlek slaat af bij regen')+'.')),
('waarom-een-elektricien','Waarom een elektricien?',P('Ook als alles weer droog lijkt, kan er vocht in dozen, buizen of de lamp achterblijven. Dat kan later kortsluiting of corrosie geven. Wij meten de isolatie van de bedrading door voordat alles weer aangaat. Zo weet u zeker dat het veilig is.')),
('water-in-de-meterkast','Water in de meterkast',P('Komt er water in de meterkast, zet dan de hoofdschakelaar uit als u daar droog bij kunt. Kom niet aan de meter of de hoofdzekering: die zijn van de netbeheerder. Is de meter of aansluiting nat geworden, bel dan ook de netbeheerder.')),
('na-de-schade','Na de schade',P(f'Voor uw verzekering kunnen wij vastleggen wat er beschadigd is en wat is hersteld. Maak foto\'s voordat er iets wordt opgeruimd. Zie {L("kennisbank-elektra-verzekering-schade","schade door elektra en uw verzekering")}.')),
('voorkomen','Voorkomen',P(f'Gebruik spatwaterdichte stopcontacten in vochtige ruimtes en buiten, zet stopcontacten niet onder kranen en laat een moderne groepenkast met een aardlekautomaat per groep plaatsen. Dan valt bij water alleen die groep uit. Zie {L("groepenkast-vervangen","groepenkast vervangen")}.'))],
faq=[('Slaat de aardlek af door water?','Vaak wel, en dat is goed: hij beschermt u. Zet hem niet steeds opnieuw aan.'),
('Kan ik met een föhn drogen?','Liever niet. Laat het eerst nakijken.'),
('Hoe lang moet het drogen?','Dat hangt af van hoeveel water er is geweest. Na het meten weten wij of het veilig is.'),
('Komen jullie ook \'s nachts bij water in de meterkast?','Ja. Bij water bij de elektra zijn wij 24/7 bereikbaar.')],
rel=[('storingen','Storingsdienst 24/7','Bij water direct hulp'),('spoed-elektricien-amersfoort','Spoed elektricien Amersfoort','Snel ter plaatse')])

A['leidingschema-lezen']=dict(
lead='Een leidingschema of installatietekening laat zien waar stroom, water en afvoer precies moeten uitkomen. Het is de basis voor het voorwerk van uw keuken. Hier leest u wat erop staat, hoe u het controleert en wat u doet als iets niet klopt.',
secs=[('wat-staat-erop','Wat staat erop?',ul('Positie van stopcontacten en vaste aansluitingen, met hoogte en afstand tot een vast punt.','Welke apparaten een eigen groep nodig hebben.','Water- en afvoerpunten voor spoelbak, vaatwasser en kokendwaterkraan.','Aansluiting voor de afzuigkap of recirculatie.','Soms verlichting onder kastjes of in de plint.')),
('symbolen','Symbolen',P('Op een leidingschema staan symbolen voor stopcontacten, vaste aansluitingen, water en afvoer. Er staat meestal een legenda bij. Een stopcontact met een getal erbij geeft vaak de hoogte aan. Een perilex- of kookaansluiting staat er apart op.')),
('maten-controleren','Maten controleren',P('Maten worden meestal gemeten vanaf de afgewerkte vloer en een vaste muur. Controleer of de tekening uitgaat van de nieuwe vloerhoogte. Een paar centimeter verschil kan betekenen dat een stopcontact achter een kast verdwijnt.')),
('ikea-en-andere','IKEA en andere planners',P(f'Ook planners zoals die van IKEA maken een leidingschema. Wij werken daar net zo goed mee. Plaatst u de keuken zelf, lees dan {L("kennisbank-keuken-zelf-plaatsen-elektra","keuken zelf plaatsen")}.')),
('klopt-het-niet','Klopt het niet?',P('Wij controleren het schema voordat wij beginnen en overleggen met u of de keukenzaak als iets niet past. Bijvoorbeeld als er een leiding of balk zit waar een afvoer moet, of als de groepenkast niet genoeg ruimte heeft.')),
('daarna','Daarna',P(f'Na het leggen van de leidingen controleren wij alles nog een keer met het schema, voordat het stucwerk begint. Zie {L("kennisbank-keuken-voorbereiden-checklist","de checklist")} en {L("keuken-voorbereiden","keuken voorbereiden")}.'))],
faq=[('Wat als ik geen leidingschema heb?','Stuur dan foto\'s en een plattegrond. Wij maken een inschatting en stemmen af met de keukenzaak.'),
('Wie maakt het leidingschema?','Meestal de keukenzaak, op basis van uw keukenontwerp.'),
('Wat is het verschil met een groepenschema?','Een leidingschema laat zien waar aansluitingen komen. Een groepenschema laat zien welke groep in de meterkast waarbij hoort. Zie '+L('kennisbank-groepenschema','het groepenschema')+'.'),
('Kunnen jullie met de keukenzaak overleggen?','Ja. Wij werken vaak samen met keukenzaken. Zie onze pagina voor keukenzaken.')],
rel=[('keuken-voorbereiden','Keuken voorbereiden','Volgens het leidingschema'),('keukenzaken','Voor keukenzaken','Samenwerken met de keukenzaak')])

A['netbeheerder-midden-nederland']=dict(
lead='De netbeheerder beheert het elektriciteitsnet tot en met uw meter. Welke dat is, hangt af van waar u woont, niet van uw energieleverancier. Hier leest u welke netbeheerder u heeft, waarvoor u hen belt en wanneer u een installateur nodig heeft.',
secs=[('waarvoor-belt-u-de-netbeheerder','Waarvoor belt u de netbeheerder?',ul('Een storing in de straat of wijk.','Verzwaren van de aansluiting of overstappen naar 3-fase.','Een nieuwe aansluiting of het verplaatsen van de meter.','Problemen met de meter zelf of de hoofdzekering.')),
('welke-netbeheerder-heeft-u','Welke netbeheerder heeft u?',P(f'In de provincie Utrecht, met onder meer Amersfoort, Utrecht, Leusden, Soest, Zeist en Veenendaal, is dat Stedin. In Gelderland, zoals in Nijkerk, Barneveld en Scherpenzeel, is het meestal Liander. In het Gooi, zoals Hilversum, ook Liander. U vindt het zeker op mijnaansluiting.nl of op uw energierekening.')),
('en-de-installateur','En de installateur?',P('Alles ná de meter, zoals de groepenkast, bedrading en stopcontacten, is uw installatie. Daarvoor schakelt u een installateur in, zoals Van Asch. Bij verzwaren werken netbeheerder en installateur samen: de netbeheerder past de aansluiting aan, wij de groepenkast.')),
('verzwaren','Verzwaren aanvragen',P(f'Een zwaardere aansluiting vraagt u aan bij de netbeheerder. Wij helpen met de aanvraag en zorgen dat de groepenkast klaar is als de netbeheerder komt. Zie {L("kennisbank-aansluiting-verzwaren","aansluiting verzwaren")} en {L("3-fase-aansluiting","3-fase aansluiting")}.')),
('netcongestie','Netcongestie',P('In delen van Midden-Nederland is het stroomnet vol. Voor bedrijven kan dat wachttijd betekenen voor een zwaardere aansluiting. Voor woningen is verzwaren meestal nog goed mogelijk, maar het kan langer duren. Vraag het daarom op tijd aan.')),
('storing','Bij een storing',P(f'Hebben de buren ook geen stroom, dan is het een storing in het net. Kijk op de website van uw netbeheerder of de storing bekend is. Lees {L("kennisbank-stroomstoring-netbeheerder","stroomstoring in de wijk")}.'))],
faq=[('Kan ik kiezen welke netbeheerder ik heb?','Nee, dat ligt vast per gebied.'),
('Is de netbeheerder hetzelfde als mijn energieleverancier?','Nee. De leverancier levert de stroom, de netbeheerder beheert het net.'),
('Wie is de netbeheerder in Amersfoort?','Stedin.'),
('Regelen jullie de aanvraag bij de netbeheerder?','Wij helpen u met de aanvraag en stemmen de planning af.')],
rel=[('3-fase-aansluiting','3-fase aansluiting','Verzwaren en groepenkast'),('storingen','Storingsdienst 24/7','Storing in uw installatie')])

A['nen-3140-verplicht']=dict(
lead='Werkgevers moeten zorgen dat elektrische installaties en arbeidsmiddelen veilig zijn. Een NEN 3140-inspectie is de gangbare manier om dat aan te tonen. Hier leest u wat de wet zegt, hoe vaak een inspectie nodig is en wat het u oplevert.',
secs=[('wat-zegt-de-wet','Wat zegt de wet?',P('De Arbowet en het Arbobesluit verplichten werkgevers om installaties en arbeidsmiddelen veilig te houden en dat regelmatig te laten controleren. De wet noemt de NEN 3140 niet als enige optie, maar het is de norm waar inspecties in de praktijk op worden gebaseerd.')),
('wat-wordt-er-gekeurd','Wat wordt er gekeurd?',ul('De vaste installatie: verdeelkasten, bekabeling, stopcontacten en verlichting.','Arbeidsmiddelen: elektrisch gereedschap, verlengsnoeren, machines en apparaten.','De aarding en de werking van aardlekbeveiliging.','De documentatie: schema\'s en eerdere rapporten.')),
('hoe-vaak','Hoe vaak?',P('De frequentie hangt af van het risico. Een kantoor met weinig zware apparatuur vraagt minder vaak een inspectie dan een werkplaats, bouwplaats of een ruimte met vocht of stof. Wij adviseren een interval op basis van uw situatie.')),
('wat-levert-het-op','Wat levert het op?',ul('Een rapport met de staat van uw installatie.','Inzicht in gebreken, ingedeeld naar ernst.','Aantoonbare zorg richting Arbeidsinspectie en verzekeraar.','Minder kans op storingen, stilstand en brand.')),
('verzekeraar','De verzekeraar',P(f'Verzekeraars vragen soms om een Scios-inspectie, zoals Scope 8 of Scope 10. Die sluiten aan op de NEN 3140. Lees {L("kennisbank-scios-scope-8-10","Scios Scope 8 en 10")}.')),
('herstel','Herstel',P(f'Na de inspectie herstellen wij de gebreken, vaak direct of in overleg op een later moment. U krijgt vastgelegd wat er is gedaan. Zie {L("nen-3140-inspectie","NEN 3140-inspectie")} en {L("beheer-onderhoud","beheer en onderhoud")}.'))],
faq=[('Geldt dit ook voor een zzp\'er?','Werkt u zonder personeel, dan gelden niet alle verplichtingen. Veilig werken blijft natuurlijk belangrijk.'),
('Kunnen jullie gebreken direct herstellen?','Ja, vaak direct of in overleg op een later moment.'),
('Moet het bedrijf stil tijdens de inspectie?','Meestal niet volledig. Wij plannen het meten zo dat u er zo min mogelijk last van heeft.'),
('Wat is het verschil tussen NEN 1010 en NEN 3140?','NEN 1010 gaat over het aanleggen van een installatie, NEN 3140 over het veilig gebruiken en inspecteren ervan.')],
rel=[('nen-3140-inspectie','NEN 3140-inspectie','Keuring van uw installatie'),('bedrijfsinstallaties','Bedrijfsinstallaties','Zakelijke installaties')])

A['keuken-voorbereiden-checklist']=dict(
lead='Tussen de bestelling en de montage van uw keuken moet de ruimte klaar zijn. Met deze checklist weet u wat er moet gebeuren en in welke volgorde, zodat de keukenmonteur direct kan beginnen.',
secs=[('de-checklist','De checklist',ul('Leidingschema van de keukenzaak ontvangen en gecontroleerd.','Leverdatum van de keuken bekend.','Oude keuken gesloopt en leidingen afgedopt.','Groepenkast gecontroleerd: genoeg ruimte voor de nieuwe groepen?','Elektra en groepen aangelegd volgens het schema.','Water en afvoer verlegd, met hoekstopkranen.','Afzuiging: kanaal naar buiten of recirculatie geregeld.','Alles gecontroleerd vóór het stucwerk.','Wanden gestuct en geschilderd.','Schakelmateriaal afgemonteerd.')),
('de-planning','De planning',P(f'Reken terug vanaf de leverdatum. Het voorwerk start meestal één tot drie weken vóór de levering, zodat het stucwerk kan drogen voordat er geschilderd wordt. Met onze {L("keuken-check","keuken-check")} ziet u een planning op basis van uw leverdatum. Zie ook {L("kennisbank-keuken-planning-weken","hoe lang het voorbereiden duurt")}.')),
('de-groepenkast','De groepenkast',P(f'Een nieuwe keuken vraagt vaak meer groepen dan de oude. Controleer dat vroeg, zodat er tijd is om de kast uit te breiden. Zie {L("kennisbank-hoeveel-groepen-keuken","hoeveel groepen heeft een keuken nodig?")}.')),
('een-partij-of-losse-vakmensen','Eén partij of losse vakmensen?',P('Met losse vakmensen stemt u zelf de planning af tussen sloper, elektricien, loodgieter, stukadoor en schilder. Loopt één van hen uit, dan schuift de rest op. Bij Van Asch doet één team het hele voorwerk.')),
('op-de-dag-van-de-montage','Op de dag van de montage',ul('De ruimte is leeg en schoon.','Stroom en water zijn veilig afgesloten of beschikbaar, zoals de monteur vraagt.','Het leidingschema ligt klaar.','U weet wie de kookplaat en apparaten aansluit.')),
('meer-lezen','Meer lezen',P(f'Zie {L("kennisbank-keuken-slopen","oude keuken slopen")}, {L("kennisbank-keuken-water-afvoer-verleggen","water en afvoer verleggen")} en {L("kennisbank-keuken-stucwerk-schilderen","stucwerk en schilderwerk")}.'))],
faq=[('Wanneer moet ik het voorwerk inplannen?','Zodra u de leverdatum weet.'),
('Wat als ik nog geen leidingschema heb?','Stuur foto\'s en een plattegrond, dan maken wij een inschatting.'),
('Sluiten jullie ook de kookplaat aan na de montage?','Ja, als dat in de afspraak zit.'),
('Kan ik een deel zelf doen?','Ja, bijvoorbeeld slopen of schilderen. Stem dan de planning goed af.')],
rel=[('keuken-voorbereiden','Keuken voorbereiden','Het complete voorwerk'),('inductiekookplaat-aansluiten','Inductie aansluiten','Kookgroep en perilex'),('keuken-check','Keuken-check','Planning vanaf uw leverdatum')])

A['vermogen-berekenen']=dict(
lead='Uw aansluiting heeft een maximum. Gebruikt u meer, dan schakelt de hoofdzekering of een groep uit. Met een simpele berekening ziet u hoeveel ruimte u heeft, en of er ruimte is voor een warmtepomp, inductie of laadpaal.',
secs=[('de-rekensom','De rekensom',P('Vermogen is spanning maal stroom. Een groep van 16 ampère op 230 volt kan ongeveer 3.680 watt leveren. Een 1-fase aansluiting van 35 ampère ongeveer 8.000 watt. Bij 3-fase heeft u dat per fase: een 3x25 ampère aansluiting kan in totaal ongeveer 17.000 watt leveren.')),
('wat-verbruiken-apparaten','Wat verbruiken apparaten?',ul('Inductiekookplaat: tot ruim 7.000 watt als alle zones op vol staan.','Oven: rond de 3.000 watt.','Waterkoker: rond de 2.000 watt.','Wasmachine en vaatwasser: rond de 2.000 watt tijdens het opwarmen.','Wasdroger: 2.000 tot 3.000 watt, een warmtepompdroger minder.','Warmtepomp: afhankelijk van het type, vaak enkele duizenden watt.','Laadpaal: 3.700 watt op 1-fase of 11.000 watt op 3-fase.')),
('gelijktijdigheid','Gelijktijdigheid',P('Niet alles staat tegelijk aan. De kookplaat gebruikt zelden alle zones op vol, de wasmachine verwarmt maar een paar minuten. Daarom rekenen wij met wat er realistisch tegelijk aan staat, niet met de optelsom van alles.')),
('waar-ziet-u-het','Waar ziet u uw aansluitwaarde?',P(f'Op de meter of de hoofdzekering, of in de gegevens van uw netbeheerder. Lees {L("kennisbank-1-fase-of-3-fase","1-fase of 3-fase herkennen")}.')),
('wat-betekent-dit-voor-u','Wat betekent dit voor u?',P(f'Tellen de apparaten die tegelijk aan staan op tot meer dan uw aansluiting aankan, dan is slim verdelen, een extra groep of verzwaren nodig. Een laadpaal of thuisbatterij met slimme sturing kan het vermogen aanpassen aan wat er in huis wordt gebruikt. Wij kijken mee. Zie {L("kennisbank-aansluiting-verzwaren","aansluiting verzwaren")}.')),
('groep-of-aansluiting','Groep of aansluiting?',P(f'Slaat een groep af, dan zit er te veel op die groep. Valt het hele huis uit, dan kan de hoofdzekering zijn doorgeslagen. Zie {L("kennisbank-groep-valt-steeds-uit","groep valt steeds uit")} en {L("kennisbank-hoofdzekering-doorgeslagen","hoofdzekering doorgeslagen")}.'))],
faq=[('Waar zie ik mijn aansluitwaarde?','Op de meter of de hoofdzekering, of in de gegevens van uw netbeheerder.'),
('Gebruikt een kookplaat altijd het maximale vermogen?','Nee. Kookplaten verdelen het vermogen en gebruiken alleen het maximum als alles vol staat.'),
('Past een warmtepomp op mijn aansluiting?','Vaak wel. Wij rekenen het uit op basis van uw apparaten en de warmtepomp die u kiest.'),
('Is verzwaren duur?','De kosten bepaalt de netbeheerder. Soms is slim sturen een goed alternatief.')],
rel=[('3-fase-aansluiting','3-fase aansluiting','Meer vermogen in huis'),('groepenkast-uitbreiden','Groepenkast uitbreiden','Extra groepen')])

A['rookmelders-verplicht']=dict(
lead='Sinds 1 juli 2022 moet elke woning in Nederland rookmelders hebben, ook bestaande woningen. Een rookmelder waarschuwt u op tijd, ook als u slaapt. Hier leest u waar ze moeten hangen, welke soorten er zijn en wie verantwoordelijk is.',
secs=[('waar-moeten-ze-hangen','Waar moeten ze hangen?',P('Op elke verdieping met een verblijfsruimte, zoals een woonkamer, keuken of slaapkamer, moet een rookmelder hangen op de route die u bij brand neemt om naar buiten te gaan. Meestal is dat de gang, overloop of hal. Hang de melder aan het plafond, niet te dicht bij een wand of lamp.')),
('extra-aanbevolen','Extra aanbevolen',ul('In de slaapkamers, zeker als er elektrische apparaten zoals opladers staan.','In de woonkamer.','Op zolder en in de berging, als daar apparaten staan zoals een wasdroger.','Bij een thuisbatterij of omvormer in een technische ruimte.')),
('welke-soorten-zijn-er','Welke soorten zijn er?',ul('Losse melders op een batterij, bij voorkeur met een batterij die tien jaar meegaat.','Melders die op het lichtnet zijn aangesloten, met een back-upbatterij.','Gekoppelde melders: gaat er één af, dan gaan ze allemaal af. Dat is fijn in een groter huis.')),
('waar-niet','Waar hangt u ze liever niet?',P('Niet in de keuken of badkamer, waar damp en kookdampen vals alarm geven. Daar is een hittemelder een alternatief. Ook niet in een stoffige garage of vlak bij een ventilatierooster.')),
('koolmonoxide','Koolmonoxidemelder',P('Een koolmonoxidemelder is niet verplicht, maar bij een gasketel, geiser, houtkachel of open haard wel sterk aan te raden. Koolmonoxide ruikt u niet. Hang de melder in de ruimte met het toestel, volgens de handleiding.')),
('aanleggen','Aanleggen op het lichtnet',P(f'Bij een verbouwing of nieuwbouw is het slim om rookmelders op het lichtnet aan te sluiten en te koppelen. Dan hoeft u niet aan batterijen te denken. Wij nemen dat mee bij de {L("elektrotechnische-installaties","elektra")}. Zie ook {L("kennisbank-elektra-zolder","elektra op zolder")}.'))],
faq=[('Is de huurder of verhuurder verantwoordelijk?','Bij een huurwoning moet de verhuurder zorgen dat er rookmelders zijn.'),
('Is een koolmonoxidemelder ook verplicht?','Nee, maar bij een gasketel, geiser of houtkachel is het wel sterk aan te raden.'),
('Hoe vaak moet ik een rookmelder testen?','Druk regelmatig op de testknop, bijvoorbeeld eens per maand. Vervang de melder na de levensduur die de fabrikant opgeeft.'),
('Kunnen jullie gekoppelde rookmelders plaatsen?','Ja, draadloos gekoppeld of aangesloten op het lichtnet.')],
rel=[('elektrotechnische-installaties','Elektra aanleggen','Rookmelders op het lichtnet'),('beveiliging','Beveiliging','Alarm en melders')])

A['storing-buiten-kantoortijd']=dict(
lead='Niet elke storing hoeft midden in de nacht te worden opgelost. Maar sommige wel. Hier leest u wanneer u direct belt, wat kan wachten tot de volgende dag en wat u zelf al kunt doen.',
secs=[('direct-bellen','Direct bellen',ul('Brandlucht, rook, smeltende of verkleurde onderdelen.','Geen stroom in het hele huis terwijl de buren wel stroom hebben.','Een groep met koel- en vriesapparatuur, medische apparatuur of verwarming die niet meer werkt.','Water in de buurt van elektra.','Een bedrijf waar het werk stilligt.')),
('kan-vaak-wachten','Kan vaak wachten',ul('Eén stopcontact of lamp die het niet doet.','Een groep met alleen verlichting in een ruimte die u niet nodig heeft.','Een apparaat dat de aardlek laat afslaan: laat de stekker eruit.')),
('wat-kunt-u-zelf-doen','Wat kunt u zelf doen?',P(f'Kijk in de meterkast welke groep is afgeslagen en haal de stekkers eruit op die groep. Volg de stappen uit {L("kennisbank-aardlek-slaat-af","aardlek slaat af")} of {L("kennisbank-stroomstoring-wat-te-doen","stroomstoring in huis")}. Vindt u de oorzaak niet, of twijfelt u, bel dan.')),
('tijdelijk-oplossen','Tijdelijk oplossen',P('Valt alleen één groep uit en is die niet nodig, laat hem dan uit staan tot de volgende dag. Valt de groep met de vriezer uit, sluit de vriezer dan tijdelijk aan op een stopcontact van een andere groep met een geschikt verlengsnoer, helemaal afgerold. Doe dat alleen als het veilig kan.')),
('wat-geeft-u-door','Wat geeft u door als u belt?',ul('Uw adres en telefoonnummer.','Wat er aan de hand is en sinds wanneer.','Wat u al heeft geprobeerd.','Een foto van de meterkast, als dat lukt.')),
('bereikbaar','Bereikbaar',P(f'Onze {L("storingen","storingsdienst")} is 24/7 bereikbaar op 085 303 92 93. Ook voor bedrijven die vaste afspraken willen voor storingen buiten kantoortijd. Zie {L("kennisbank-storing-bedrijf-stilstand","stroomstoring in uw bedrijf")}.'))],
faq=[('Komen jullie ook \'s nachts?','Ja, bij spoed en calamiteiten zijn wij dag en nacht bereikbaar.'),
('Wat moet ik doorgeven als ik bel?','Uw adres, wat er aan de hand is en wat u al heeft geprobeerd. Een foto van de meterkast helpt.'),
('Kan ik ook in het weekend bellen?','Ja, ook in het weekend en op feestdagen.'),
('Wat als het aan het net ligt?','Hebben de buren ook geen stroom, dan is het een storing bij de netbeheerder. Kijk op hun website.')],
rel=[('storingen','Storingsdienst 24/7','Dag en nacht bereikbaar'),('spoed-elektricien-amersfoort','Spoed elektricien Amersfoort','Snel ter plaatse')])

A['verlengsnoer-en-stekkerdoos']=dict(
lead='Verlengsnoeren en stekkerdozen zijn handig, maar verkeerd gebruik is een bekende oorzaak van oververhitting en brand. Hier leest u wat u beter niet doet, hoe u ze veilig gebruikt en wanneer een extra stopcontact de betere oplossing is.',
secs=[('doe-dit-niet','Doe dit niet',ul('Stekkerdozen aan elkaar koppelen.','Een kabelhaspel opgerold gebruiken met een zwaar apparaat: de kabel kan dan heet worden.','Zware verbruikers zoals een kachel, airco, wasdroger of waterkoker op een stekkerdoos.','Snoeren onder vloerkleed of tussen deur en kozijn.','Een stekkerdoos op de grond in een vochtige ruimte.')),
('zo-gebruikt-u-ze-wel-veilig','Zo gebruikt u ze wel veilig',ul('Rol een haspel altijd helemaal af.','Let op het maximale vermogen dat op de stekkerdoos staat.','Vervang snoeren met beschadigingen of een losse stekker.','Gebruik buiten alleen spatwaterdichte snoeren.','Kies een stekkerdoos met randaarde en een keurmerk.')),
('waarom-het-misgaat','Waarom het misgaat',P('Een snoer of stekkerdoos is gemaakt voor een bepaald vermogen. Gaat er meer door, dan wordt hij warm. Bij een opgerolde haspel kan die warmte niet weg. De groep in de meterkast slaat niet altijd af, omdat de groep meer aankan dan het snoer.')),
('signalen','Signalen dat het mis is',ul('Een warme stekker of stekkerdoos.','Een verkleurde of gesmolten stekker.','Een brandlucht.','Een snoer dat stug of beschadigd is.')+P(f'Ruikt u brandlucht, lees dan {L("kennisbank-brandlucht-stopcontact-of-meterkast","brandlucht bij stopcontact of meterkast")}.')),
('liever-een-extra-stopcontact','Liever een extra stopcontact',P(f'Gebruikt u structureel stekkerdozen, bijvoorbeeld achter de tv of op een werkplek? Dan is een extra stopcontact of een extra groep veiliger en netter. Wij plaatsen het meestal binnen een dagdeel. Zie {L("kennisbank-stopcontact-verplaatsen","stopcontact bijplaatsen")}.'))],
faq=[('Hoeveel mag ik op een stekkerdoos aansluiten?','Kijk naar het maximale vermogen op de stekkerdoos en tel de vermogens van de apparaten op. Zware verbruikers horen er niet op.'),
('Is een stekkerdoos met schakelaar veiliger?','Het is handig om apparaten helemaal uit te zetten, maar het verandert niets aan de maximale belasting.'),
('Mag een wasmachine op een verlengsnoer?','Liever niet. Een wasmachine hoort op een vast stopcontact, liefst op een eigen groep.'),
('Hoe lang gaat een stekkerdoos mee?','Vervang hem als hij beschadigd, verkleurd of los is. Goedkope exemplaren gaan vaak minder lang mee.')],
rel=[('stopcontacten','Stopcontacten en schakelaars','Extra stopcontacten'),('groepenkast-uitbreiden','Groepenkast uitbreiden','Extra groep')])

A['stroomstoring-netbeheerder']=dict(
lead='Bij een stroomstoring wilt u snel weten wie u moet bellen. Ligt het aan het net, dan is de netbeheerder aan zet. Ligt het aan uw installatie, dan belt u een elektricien. Hier leest u hoe u het verschil ziet.',
secs=[('check-eerst-dit','Check eerst dit',ul('Hebben de buren of de straatverlichting ook geen stroom?','Staan in uw meterkast alle schakelaars omhoog?','Is er in de meterkast een hoofdschakelaar of groep die uit staat?')),
('ligt-het-aan-het-net','Ligt het aan het net?',P(f'Hebben de buren ook geen stroom, dan is het waarschijnlijk een storing bij de netbeheerder. In Midden-Nederland is dat meestal Stedin of Liander. Op hun website ziet u of de storing bekend is en hoe lang het naar verwachting duurt. Zie {L("kennisbank-netbeheerder-midden-nederland","wie is mijn netbeheerder?")}.')),
('ligt-het-aan-uw-installatie','Ligt het aan uw installatie?',P(f'Hebben de buren wel stroom en staat alles in uw meterkast aan, dan kan het aan de hoofdzekering of de aansluiting liggen. De hoofdzekering vóór de meter is van de netbeheerder. Na de meter begint uw installatie. Twijfelt u, bel ons: wij zoeken het uit. Lees ook {L("kennisbank-hoofdzekering-doorgeslagen","hoofdzekering doorgeslagen")}.')),
('half-huis','De helft van het huis werkt niet',P('Bij een 3-fase aansluiting kan één fase wegvallen. Dan werkt een deel van de groepen niet. Dat kan aan het net liggen of aan een losse verbinding in uw meterkast. Hebben de buren hetzelfde, dan ligt het aan het net.')),
('na-de-storing','Na de storing',P(f'Kijk of alle groepen weer werken, controleer de koelkast en vriezer en zet de klokken gelijk. Kwam de stroom met een piek terug en doet een apparaat het niet meer, dan kan een overspanningsbeveiliging dat in de toekomst voorkomen. Zie {L("kennisbank-overspanningsbeveiliging","overspanningsbeveiliging")}.'))],
faq=[('Mag ik de hoofdzekering zelf vervangen?','Nee. De hoofdzekering en de meter zijn van de netbeheerder.'),
('Wat doe ik met de koelkast tijdens een storing?','Houd de deur zo veel mogelijk dicht. Dan blijft het een aantal uren koud.'),
('Werken mijn zonnepanelen tijdens een storing?','Nee. De omvormer schakelt uit als het net wegvalt, voor de veiligheid van monteurs.'),
('Kan een thuisbatterij helpen bij een storing?','Alleen als het systeem een noodstroomfunctie heeft. Zie onze pagina over thuisbatterijen.')],
rel=[('storingen','Storingsdienst 24/7','Storing in uw installatie'),('thuisbatterij','Thuisbatterij','Met noodstroomfunctie')])
