"""Nieuwe, compacte dienstpagina's (gaten t.o.v. concurrenten). Kort formaat: hero, wanneer, stappen,
uitleg + FAQ naast elkaar (uitklapbaar), links, CTA. Idempotent. Draai na de andere bouwscripts."""
import os, re, json
os.chdir('/home/claude/vasch-website/vasch-site')
U = '{{U}}'; T = '{{T}}'
TEL = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'
TOWNS = [('amersfoort', 'Amersfoort'), ('hoogland', 'Hoogland'), ('leusden', 'Leusden'), ('soest', 'Soest'), ('baarn', 'Baarn'),
         ('bunschoten-spakenburg', 'Bunschoten-Spakenburg'), ('woudenberg', 'Woudenberg'), ('nijkerk', 'Nijkerk'), ('utrecht', 'Utrecht'),
         ('zeist', 'Zeist'), ('de-bilt', 'De Bilt'), ('houten', 'Houten'), ('veenendaal', 'Veenendaal'), ('barneveld', 'Barneveld')]
AREA = [t for _, t in TOWNS]

P = {}
def page(slug, **k): P[slug] = k

page('kookgroep-aanleggen',
 title='Kookgroep aanleggen of perilex aansluiten | Van Asch', focus='kookgroep aanleggen', dienst='keuken',
 desc='Kookgroep aanleggen voor een inductiekookplaat: perilex of vaste aansluiting op 2 fasen, met de juiste kabel en beveiliging. Vaste prijs vooraf.',
 crumb='Kookgroep aanleggen', h1='Kookgroep aanleggen of perilex aansluiten', img='keuken-nieuw-kookplaat.webp', service='Kookgroep aanleggen',
 lead='Een inductiekookplaat heeft een eigen kookgroep nodig, meestal op twee fasen. Wij leggen de groep aan, plaatsen een perilexcontactdoos of sluiten de kookplaat vast aan.',
 when_h='Wanneer heeft u een kookgroep nodig?', when_l='Een volwaardige inductiekookplaat vraagt ongeveer 7 kW. Dat kan niet op een gewone groep.',
 when=['U stapt over van gas op inductie', 'Er komt een nieuwe keuken of kookeiland', 'De kookplaat schakelt terug of de groep slaat af', 'Er zit nog een oude perilexdoos zonder aardlek', 'U heeft alleen een 1-fase aansluiting', 'Er komt een tweede oven of een kookplaat met afzuiging'],
 steps=[('Check', 'Foto van de meterkast en het typeplaatje van de kookplaat.'), ('Advies', '2 fasen, 3 fasen of eerst verzwaren: u hoort wat nodig is.'), ('Aanleggen', 'Kabel 5x2,5 mm², eigen beveiliging en perilex of vaste aansluiting.'), ('Doormeten', 'Getest, groepenschema bijgewerkt en de kookplaat werkt.')],
 info=[('Perilex of vaste aansluiting?', '<p>Een perilexcontactdoos is een stopcontact voor de kookplaat: handig als de kookplaat ooit wordt vervangen. Een vaste aansluiting in een aansluitdoos achter de kast is net zo veilig. Wij kijken wat de fabrikant van uw kookplaat voorschrijft.</p>'),
       ('Kan inductie op 1 fase?', '<p>Er zijn kookplaten die op één groep van 16 ampère werken, maar die schakelen terug als u meerdere zones op vol vermogen gebruikt. Wilt u een volwaardige kookplaat en heeft u een 1-fase aansluiting, dan vraagt u bij de netbeheerder een 3-fase aansluiting aan. Wij helpen daarbij en passen daarna de groepenkast aan.</p>'),
       ('Wat moet er in de meterkast?', '<p>De kookgroep krijgt een eigen beveiliging over twee (of drie) fasen met een aardlekbeveiliging van 30 mA. Is de kast vol of verouderd, dan breiden wij hem uit of vervangen wij hem. Zie ook <a href="{U}/groepenkast-uitbreiden/">groepenkast uitbreiden</a>.</p>'),
       ('Wat bepaalt de prijs?', '<p>De afstand van meterkast tot keuken, de route van de kabel (vloer, plafond of kruipruimte), of de kast ruimte heeft en of er verzwaard moet worden. U krijgt vooraf een vaste prijs.</p>')],
 faq=[('Hoeveel groepen heeft een inductiekookplaat nodig?', 'Een volwaardige inductiekookplaat gebruikt meestal twee groepen van 16 ampère op twee fasen, samen ongeveer 7,4 kW.'),
      ('Wat is een perilex aansluiting?', 'Een speciale contactdoos en stekker voor kookplaten op twee of drie fasen. De vijf polige stekker past niet in een gewoon stopcontact.'),
      ('Mag ik zelf een kookplaat aansluiten?', 'Een kookplaat met perilexstekker kunt u zelf in de bestaande perilexdoos steken. Een nieuwe kookgroep aanleggen in de meterkast laat u door een erkend installateur doen.'),
      ('Heb ik 3-fase nodig voor inductie?', 'Voor een volwaardige kookplaat heeft u minimaal twee fasen nodig. Bij een 1-fase aansluiting is verzwaren naar 3x25A meestal de beste oplossing.'),
      ('Hoe lang duurt het aanleggen?', 'Meestal is een kookgroep binnen een dagdeel aangelegd, als de kabel goed naar de keuken kan.')],
 related=[('inductiekookplaat-aansluiten', 'Inductiekookplaat aansluiten'), ('keuken-elektra-aanleggen', 'Elektra keuken aanleggen'), ('3-fase-aansluiting', '3-fase aansluiting')])

page('aardpen-slaan',
 title='Aardpen slaan en aarding aanleggen | Van Asch', focus='aardpen slaan', dienst='groepenkast',
 desc='Geen of slechte aarding? Wij slaan een aardpen, meten de aardverspreidingsweerstand en sluiten de aarding goed aan op uw meterkast.',
 crumb='Aardpen slaan', h1='Aardpen slaan en aarding aanleggen', img='groepenkast-nieuw-3fase.webp', service='Aardpen slaan',
 lead='Goede aarding zorgt dat een aardlekschakelaar afschakelt bij een fout en dat metalen delen niet onder spanning komen. Ontbreekt die of is hij te slecht, dan slaan wij een nieuwe aardpen.',
 when_h='Wanneer is een aardpen nodig?', when_l='Vooral in oudere woningen ontbreekt de aarding of is de oude pen verroest.',
 when=['Uw woning heeft geen aarde of alleen een oude waterleiding-aarde', 'De netbeheerder levert geen aarde mee (TT-stelsel)', 'Bij een meting is de weerstand te hoog', 'U vervangt de groepenkast', 'Er komt een laadpaal, thuisbatterij of zonnepanelen', 'Stopcontacten zonder randaarde worden vervangen'],
 steps=[('Meten', 'Wij meten of er aarde is en hoe goed die is.'), ('Aardpen slaan', 'Koperen staven worden de grond in geslagen tot de waarde goed is.'), ('Aansluiten', 'Aardleiding naar de hoofdaardklem in de meterkast.'), ('Doormeten', 'Aardverspreidingsweerstand gemeten en vastgelegd.')],
 info=[('Hoe diep gaat een aardpen?', '<p>Dat hangt af van de grond. In vochtige klei is een paar meter vaak genoeg, in droog zand moet de pen dieper. Wij slaan verlengbare staven en meten tussendoor, tot de waarde goed is.</p>'),
       ('Welke waarde moet de aarding halen?', '<p>Als alle groepen achter een aardlekschakelaar van 30 mA zitten, hanteren wij als bovengrens 166 ohm, en liefst veel lager. Hoe lager, hoe betrouwbaarder. Wij leggen de gemeten waarde voor u vast.</p>'),
       ('Waar komt de aardpen?', '<p>Zo dicht mogelijk bij de meterkast, meestal buiten tegen de gevel of in de kruipruimte. De aardleiding loopt naar de hoofdaardklem in de meterkast, waarop ook de waterleiding en cv worden vereffend.</p>'),
       ('Wat bepaalt de prijs?', '<p>De bereikbaarheid van de plek, de grondsoort en hoe diep de pen moet. Combineert u het met het <a href="{U}/groepenkast-vervangen/">vervangen van de groepenkast</a>, dan doen wij het in één keer. U krijgt een vaste prijs vooraf.</p>')],
 faq=[('Hoe weet ik of mijn huis geaard is?', 'Stopcontacten met randaarde zeggen niet alles: de aarding moet ook echt verbonden en goed zijn. Alleen een meting geeft zekerheid.'),
      ('Mag ik zelf een aardpen slaan?', 'De pen zelf slaan kan, maar aansluiten en doormeten hoort bij de elektrische installatie. Laat dat door een erkend installateur doen.'),
      ('Is een waterleiding een goede aarde?', 'Nee. Waterleidingen zijn vaak van kunststof of onderbroken. Ze worden wel vereffend, maar zijn geen aardelektrode.'),
      ('Hoe lang duurt het?', 'Meestal is een aardpen in een paar uur geslagen, aangesloten en doorgemeten.'),
      ('Heb ik aarding nodig voor zonnepanelen of een laadpaal?', 'Ja. Deze installaties moeten goed geaard zijn. Wij controleren de aarding als wij ze aansluiten.')],
 related=[('groepenkast-vervangen', 'Groepenkast vervangen'), ('kennisbank-geen-aarding', 'Geen aarding in huis?'), ('stopcontacten', 'Stopcontacten en schakelaars')])

page('aardlekschakelaar-vervangen',
 title='Aardlekschakelaar vervangen | Elektricien | Van Asch', focus='aardlekschakelaar vervangen', dienst='groepenkast',
 desc='Aardlekschakelaar kapot, slaat steeds af of reageert niet op de testknop? Wij vervangen hem of plaatsen aardlekautomaten per groep. Vaste prijs vooraf.',
 crumb='Aardlekschakelaar vervangen', h1='Aardlekschakelaar vervangen', img='groepenkast-abb-detail.webp', service='Aardlekschakelaar vervangen',
 lead='De aardlekschakelaar schakelt de stroom uit als er stroom weglekt, bijvoorbeeld via een mens. Werkt hij niet goed of slaat hij steeds af, dan vervangen wij hem of maken wij de kast beter verdeeld.',
 when_h='Wanneer vervangen?', when_l='Een aardlekschakelaar is een veiligheidsonderdeel. Twijfelt u, laat hem controleren.',
 when=['Hij reageert niet als u op de testknop drukt', 'Hij slaat steeds af, ook zonder duidelijke oorzaak', 'Hij gaat niet meer omhoog of blijft hangen', 'Er zitten meer dan vier groepen achter één aardlek', 'Er zijn verkleuring, brandlucht of warme plekken', 'U breidt uit met laadpaal, zonnepanelen of batterij'],
 steps=[('Storing zoeken', 'Eerst kijken of de schakelaar stuk is of dat een apparaat of groep lekt.'), ('Advies', 'Nieuwe aardlekschakelaar of aardlekautomaten per groep.'), ('Vervangen', 'Spanningsloos gewerkt en netjes vervangen.'), ('Testen', 'Afschakeltijd gemeten en groepenschema bijgewerkt.')],
 info=[('Is de schakelaar stuk, of lekt er iets?', '<p>Een aardlekschakelaar die afslaat doet meestal zijn werk: er lekt ergens stroom weg, bijvoorbeeld door een oud apparaat, een buitenlamp of vocht. Wij zoeken eerst de oorzaak. Zie ook <a href="{U}/kennisbank-aardlek-slaat-af/">aardlek slaat af</a>.</p>'),
       ('Aardlekschakelaar of aardlekautomaat?', '<p>Een aardlekschakelaar beveiligt een aantal groepen samen: lekt er één, dan valt alles achter die schakelaar uit. Een aardlekautomaat beveiligt één groep, zodat de rest blijft werken. Bij nieuwe of gewijzigde installaties mogen er maximaal vier eindgroepen achter één aardlekschakelaar.</p>'),
       ('Welk type heeft u nodig?', '<p>In woningen is 30 mA de norm. Voor sommige laadpalen, omvormers of warmtepompen schrijft de fabrikant een ander type voor. Wij kiezen het type dat bij uw apparatuur past.</p>'),
       ('Wat bepaalt de prijs?', '<p>Het aantal aardlekschakelaars of automaten, de staat van de kast en of er storing gezocht moet worden. Is de kast verouderd, dan adviseren wij eerlijk over <a href="{U}/groepenkast-vervangen/">vervangen</a>. U krijgt een vaste prijs vooraf.</p>')],
 faq=[('Hoe vaak moet ik de testknop gebruiken?', 'Fabrikanten adviseren ongeveer twee keer per jaar. Schakelt hij niet direct uit, laat hem dan controleren.'),
      ('Kan een aardlekschakelaar slijten?', 'Ja, het mechaniek kan vastlopen of trager worden. Daarom is regelmatig testen belangrijk.'),
      ('Waarom slaat mijn aardlek af als het regent?', 'Meestal door vocht in een buitenlamp, buitenstopcontact of tuinkabel. Zie ons artikel over aardlek die afslaat bij regen.'),
      ('Mag ik zelf een aardlekschakelaar vervangen?', 'Werken in de groepenkast laat u door een erkend installateur doen. Een fout kan levensgevaarlijk zijn.'),
      ('Hoe snel kunnen jullie komen?', 'Bij een storing zijn wij 24/7 bereikbaar. Een geplande vervanging kan meestal binnen korte tijd.')],
 related=[('storingen', 'Storingsdienst 24/7'), ('kennisbank-aardlek-slaat-af', 'Aardlek slaat af'), ('groepenkast-vervangen', 'Groepenkast vervangen')])

page('meterkast-verplaatsen',
 title='Meterkast verplaatsen bij verbouwing | Van Asch', focus='meterkast verplaatsen', dienst='groepenkast',
 desc='Meterkast verplaatsen bij een verbouwing? Wij regelen de groepenkast en alle leidingen en stemmen af met de netbeheerder voor de aansluiting en meter.',
 crumb='Meterkast verplaatsen', h1='Meterkast verplaatsen', img='renovatie-wand.webp', service='Meterkast verplaatsen',
 lead='Bij een verbouwing staat de meterkast vaak op de verkeerde plek. De netbeheerder verplaatst de aansluiting en de meter, wij verplaatsen de groepenkast en sluiten alle leidingen opnieuw aan.',
 when_h='Wanneer verplaatsen?', when_l='Meestal gaat het om ruimte winnen of een andere indeling.',
 when=['U verbouwt de hal, keuken of uitbouw', 'De meterkast zit in de weg van een nieuwe indeling', 'De kast is te klein voor groepenkast en apparatuur', 'U wilt de kast naar de garage of bijkeuken', 'U vervangt meteen de groepenkast', 'Er komen laadpaal, batterij of zonnepanelen bij'],
 steps=[('Plan', 'Nieuwe plek en route van de leidingen bepalen.'), ('Aanvraag', 'U vraagt de verplaatsing aan bij de netbeheerder via mijnaansluiting.nl; wij helpen met de gegevens.'), ('Verplaatsen', 'Netbeheerder verplaatst aansluiting en meter, wij de groepenkast en leidingen.'), ('Opleveren', 'Alles doorgemeten en een nieuw groepenschema.')],
 info=[('Wie doet wat?', '<p>De hoofdaansluiting en de meters zijn van de netbeheerder (in onze regio meestal Stedin of Liander). Die verplaats je dus niet zelf. Wij doen alles na de meter: de groepenkast, de leidingen naar de groepen en het opnieuw aansluiten.</p>'),
       ('Hoe vraag ik het aan?', '<p>Via mijnaansluiting.nl vraagt u de verplaatsing aan voor stroom, en zo nodig ook gas en water. De netbeheerder maakt een offerte en plant een datum. Wij stemmen onze werkzaamheden daarop af, zodat u zo kort mogelijk zonder stroom zit.</p>'),
       ('Eisen aan de nieuwe plek', '<p>De nieuwe meterkast moet groot genoeg zijn, goed bereikbaar en droog. Bij een verbouwing denken wij mee over de afmetingen, de ruimte voor een grotere groepenkast en voor toekomstige uitbreiding. Zie ook <a href="{U}/kennisbank-meterkast-eisen/">eisen aan de meterkast</a>.</p>'),
       ('Wat bepaalt de prijs?', '<p>Onze prijs hangt af van de afstand, het aantal groepen dat moet worden verlengd en of de groepenkast meteen wordt vervangen. De kosten van de netbeheerder komen apart. U krijgt van ons een vaste prijs vooraf.</p>')],
 faq=[('Mag ik mijn meterkast zelf verplaatsen?', 'Nee. De aansluiting en meter zijn van de netbeheerder. De groepenkast en leidingen laat u door een erkend installateur verplaatsen.'),
      ('Hoe lang zit ik zonder stroom?', 'Meestal een dag of minder. Wij plannen ons werk direct na dat van de netbeheerder.'),
      ('Moet gas ook mee?', 'Als de gasmeter ook in de kast zit, ja. Gaat u van het gas af, dan kunt u de gasaansluiting laten verwijderen.'),
      ('Is dit een goed moment om te verzwaren?', 'Ja. Een verplaatsing combineert u slim met verzwaren naar 3x25A of een nieuwe groepenkast.'),
      ('Hoe lang duurt de aanvraag?', 'Dat verschilt per netbeheerder. Vraag het ruim voor uw verbouwing aan.')],
 related=[('groepenkast-vervangen', 'Groepenkast vervangen'), ('nieuwbouw-renovatie', 'Nieuwbouw en renovatie'), ('3-fase-aansluiting', '3-fase aansluiting')])

page('tuinverlichting-aanleggen',
 title='Tuinverlichting en buitenstopcontact aanleggen | Van Asch', focus='tuinverlichting aanleggen', dienst='verlichting',
 desc='Tuinverlichting, buitenstopcontacten en stroom naar de schuur, veilig aangelegd met grondkabel, eigen groep en aardlek. Vaste prijs vooraf.',
 crumb='Tuinverlichting aanleggen', h1='Tuinverlichting en buitenstopcontacten aanleggen', img='verlichting-wandlampen.webp', service='Tuinverlichting aanleggen',
 lead='Sfeer en veiligheid in de tuin, en stroom waar u die nodig heeft. Wij leggen tuinverlichting, buitenstopcontacten en stroom naar schuur of tuinhuis aan, waterdicht en veilig.',
 when_h='Wat wij buiten aanleggen', when_l='Alles op een eigen groep met aardlekbeveiliging, geschikt voor buiten.',
 when=['Tuinverlichting op 230 volt of 12/24 volt', 'Buitenstopcontacten bij terras en oprit', 'Stroom naar schuur, tuinhuis of overkapping', 'Verlichting op bewegingsmelder of schemerschakelaar', 'Slim schakelen met app of tijdklok', 'Laadpunt of stroom voor een tuinhuis-werkplek'],
 steps=[('Lichtplan', 'Samen bepalen waar lampen en stopcontacten komen.'), ('Graafwerk', 'Grondkabel op ongeveer 60 cm diepte, onder paden dieper of in buis.'), ('Aansluiten', 'Eigen groep met aardlek en waterdichte verbindingen.'), ('Testen', 'Alles werkt, inclusief sensoren en schakelaars.')],
 info=[('230 volt of 12 volt?', '<p>230 volt is geschikt voor wandlampen, sterkere spots en buitenstopcontacten. Een 12 of 24 volt systeem met een trafo is handig voor veel kleine tuinspots en zelf uit te breiden. Vaak combineren wij beide.</p>'),
       ('Hoe diep moet een grondkabel?', '<p>Wij leggen een gepantserde grondkabel op ongeveer 60 centimeter diepte, onder een oprit of pad dieper of in een beschermbuis. Bewaar het lichtplan, zodat u later weet waar de kabels lopen.</p>'),
       ('Veilig buiten', '<p>Buitenmateriaal moet spatwaterdicht zijn en de groep krijgt een aardlekbeveiliging van 30 mA. Slaat uw aardlek nu af bij regen, dan lekt er waarschijnlijk vocht in een buitenpunt. Zie <a href="{U}/kennisbank-aardlek-slaat-af-bij-regen/">aardlek slaat af bij regen</a>.</p>'),
       ('Wat bepaalt de prijs?', '<p>Het aantal lichtpunten en stopcontacten, de lengte van de kabel, het graafwerk en of de groepenkast ruimte heeft. U krijgt een vaste prijs vooraf.</p>')],
 faq=[('Kan ik zelf de sleuf graven?', 'Ja, dat scheelt kosten. Wij geven aan hoe diep en waar, en leggen en sluiten de kabel daarna aan.'),
      ('Heeft tuinverlichting een eigen groep nodig?', 'Dat is wel zo veilig: bij een lek valt dan alleen de buitengroep uit en niet de rest van het huis.'),
      ('Welke kabel gebruiken jullie in de grond?', 'Een gepantserde grondkabel die geschikt is om in te graven, met waterdichte verbindingen.'),
      ('Kan de verlichting automatisch aan?', 'Ja, met een schemerschakelaar, bewegingsmelder, tijdklok of slimme schakelaar.'),
      ('Leggen jullie ook stroom naar de schuur?', 'Ja, met een eigen groep en zo nodig een klein groepenkastje in de schuur.')],
 related=[('verlichting', 'Verlichting'), ('kennisbank-buitenverlichting', 'Buitenverlichting'), ('kennisbank-tuinhuis-stroom', 'Stroom naar het tuinhuis')])

page('elektrische-vloerverwarming-aanleggen',
 title='Elektrische vloerverwarming aanleggen | Van Asch', focus='elektrische vloerverwarming aanleggen', dienst='elektra',
 desc='Elektrische vloerverwarming in badkamer, keuken of uitbouw: wij sluiten de matten aan op een eigen groep met thermostaat en aardlek. Vaste prijs vooraf.',
 crumb='Elektrische vloerverwarming', h1='Elektrische vloerverwarming aanleggen', img='renovatie-vloer-leidingen.webp', service='Elektrische vloerverwarming aanleggen',
 lead='Een warme vloer in de badkamer, keuken of uitbouw, zonder cv-leidingen. Wij leggen de groep aan, sluiten de verwarmingsmatten en thermostaat aan en meten alles door.',
 when_h='Waar is het handig?', when_l='Vooral als bijverwarming in kleinere ruimtes of bij een verbouwing.',
 when=['Badkamer of toilet', 'Keuken met tegelvloer', 'Uitbouw of serre zonder cv', 'Zolderkamer', 'Als bijverwarming naast een warmtepomp', 'Bij een complete renovatie'],
 steps=[('Advies', 'Vermogen, type mat en thermostaat bepalen per ruimte.'), ('Groep', 'Eigen groep met aardlekbeveiliging vanuit de meterkast.'), ('Aansluiten', 'Matten en vloervoeler aangesloten voordat de tegelzetter begint.'), ('Testen', 'Isolatieweerstand gemeten, voor en na het tegelen.')],
 info=[('Hoeveel vermogen?', '<p>Verwarmingsmatten hebben meestal ongeveer 100 tot 150 watt per vierkante meter. Een badkamer van 6 m² vraagt dus zo\'n 600 tot 900 watt. Grotere oppervlakken zetten wij op een eigen groep, zodat er niets afslaat.</p>'),
       ('Thermostaat en voeler', '<p>Een thermostaat met vloervoeler regelt de temperatuur en voorkomt dat de vloer te warm wordt. Met een slimme thermostaat stelt u tijden in, zodat de vloer alleen warm is als u hem gebruikt.</p>'),
       ('Samenwerking met de tegelzetter', '<p>De matten liggen onder de tegels. Wij meten ze door voor en na het tegelen, zodat een beschadiging direct wordt gezien. Wij stemmen de planning af met uw tegelzetter of aannemer.</p>'),
       ('Wat bepaalt de prijs?', '<p>Het oppervlak, het type mat en thermostaat, de afstand tot de meterkast en of er een groep bij moet. U krijgt een vaste prijs vooraf.</p>')],
 faq=[('Is elektrische vloerverwarming duur in gebruik?', 'Als bijverwarming in een badkamer valt het mee. Als hoofdverwarming voor een heel huis is het duur; dan is een warmtepomp zuiniger.'),
      ('Mag vloerverwarming in de badkamer?', 'Ja, met de juiste materialen en een aardlekbeveiliging van 30 mA. Wij houden rekening met de zones in de badkamer.'),
      ('Kan het op een bestaande groep?', 'Kleine oppervlakken soms wel. Meestal adviseren wij een eigen groep.'),
      ('Kan ik zelf de matten leggen?', 'Leggen kan, het aansluiten en doormeten laat u door ons doen. Wij geven aan waar de voeler moet komen.'),
      ('Wanneer moeten jullie langskomen?', 'Voor het tegelen (aansluiten en meten) en na het tegelen (thermostaat en eindmeting).')],
 related=[('elektrotechnische-installaties', 'Elektra aanleggen'), ('kennisbank-stopcontact-badkamer', 'Stopcontact in de badkamer'), ('nieuwbouw-renovatie', 'Nieuwbouw en renovatie')])

page('warmtepomp-aansluiten',
 title='Warmtepomp aansluiten op de meterkast | Van Asch', focus='warmtepomp aansluiten', dienst='groepenkast',
 desc='Warmtepomp aansluiten: eigen groep, juiste kabel en beveiliging, en advies over 1-fase of 3-fase en verzwaren. Wij doen de elektra, vaste prijs vooraf.',
 crumb='Warmtepomp aansluiten', h1='Warmtepomp aansluiten op de meterkast', img='groepenkast-abb-krachtgroep.webp', service='Warmtepomp aansluiten',
 lead='Een warmtepomp heeft een eigen groep nodig, en bij een all-electric pomp vaak een zwaardere aansluiting. Wij leggen de elektra aan en stemmen af met de installateur van de warmtepomp.',
 when_h='Wat wij doen', when_l='Wij verzorgen de elektrische kant; de warmtepomp zelf plaatst uw warmtepompinstallateur.',
 when=['Eigen groep voor de buitenunit en binnenunit', 'Kabel naar de buitenunit, met werkschakelaar', 'Groep voor een boiler of elektrisch bijverwarmingselement', 'Groepenkast uitbreiden of vervangen', 'Advies over 1-fase, 3-fase en verzwaren', 'Combineren met zonnepanelen of thuisbatterij'],
 steps=[('Gegevens', 'Typeplaatje of installatievoorschrift van de warmtepomp.'), ('Advies', 'Welke groep, kabel en of de aansluiting volstaat.'), ('Aanleggen', 'Groep, kabel en werkschakelaar, klaar voor de installateur.'), ('Opleveren', 'Doorgemeten en groepenschema bijgewerkt.')],
 info=[('Hybride of all-electric?', '<p>Een hybride warmtepomp werkt samen met de cv-ketel en kan doorgaans op een eigen groep van 16 ampère. Een all-electric warmtepomp vraagt vaak meer: soms een zwaardere 1-fase groep, vaak een 3-fase aansluiting. Wij volgen het voorschrift van de fabrikant.</p>'),
       ('Moet ik verzwaren?', '<p>Komt er naast de warmtepomp ook inductie, een laadpaal of zonnepanelen, dan is een 3x25A aansluiting meestal nodig. Die vraagt u aan bij de netbeheerder via mijnaansluiting.nl. In gebieden met een vol stroomnet kan dat langer duren, dus vraag het op tijd aan.</p>'),
       ('Werkschakelaar en kabel', '<p>Bij de buitenunit komt een werkschakelaar, zodat de monteur veilig kan werken. Wij gebruiken een kabel die geschikt is voor buiten en zwaar genoeg voor het vermogen en de afstand.</p>'),
       ('Wat bepaalt de prijs?', '<p>De afstand tot de buitenunit, het aantal groepen, of de groepenkast ruimte heeft en of er verzwaard moet worden. U krijgt een vaste prijs vooraf. Zie ook <a href="{U}/kennisbank-groepenkast-warmtepomp/">groepenkast en warmtepomp</a>.</p>')],
 faq=[('Heeft een warmtepomp een eigen groep nodig?', 'Ja, fabrikanten schrijven een eigen groep voor, vaak met een bepaald type automaat.'),
      ('Kan een warmtepomp op 1-fase?', 'Hybride warmtepompen meestal wel. Veel all-electric warmtepompen vragen een zwaardere of 3-fase aansluiting.'),
      ('Wie sluit de warmtepomp aan?', 'De warmtepompinstallateur plaatst de pomp en het leidingwerk, wij verzorgen de elektra in de meterkast en naar de units.'),
      ('Hoe lang duurt het?', 'De elektra is meestal binnen een dag klaar. Verzwaren door de netbeheerder kan langer duren.'),
      ('Kan het samen met zonnepanelen en een batterij?', 'Ja. Wij kijken naar de hele meterkast, zodat alles samen goed werkt.')],
 related=[('3-fase-aansluiting', '3-fase aansluiting'), ('groepenkast-uitbreiden', 'Groepenkast uitbreiden'), ('thuisbatterij', 'Thuisbatterij')])

page('zonnepanelen-aansluiten',
 title='Zonnepanelen aansluiten op de meterkast | Van Asch', focus='zonnepanelen aansluiten meterkast', dienst='duurzaam',
 desc='Zonnepanelen aansluiten op de meterkast: eigen groep voor de omvormer, juiste beveiliging, 1-fase of 3-fase en aanmelden. Ook met thuisbatterij.',
 crumb='Zonnepanelen aansluiten', h1='Zonnepanelen aansluiten op de meterkast', img='groepenkast-nieuw-3fase.webp', service='Zonnepanelen aansluiten',
 lead='De omvormer van uw zonnepanelen hoort op een eigen groep in de meterkast. Wij sluiten hem veilig aan, controleren de groepenkast en denken mee over een thuisbatterij.',
 when_h='Wanneer schakelt u ons in?', when_l='Voor de elektrische aansluiting, of als er na plaatsing iets niet klopt.',
 when=['Nieuwe zonnepanelen die moeten worden aangesloten', 'Omvormer zit nu op een groep met andere apparaten', 'De groep van de omvormer slaat af', 'Uitbreiden met meer panelen of een tweede omvormer', 'Een thuisbatterij erbij plaatsen', 'Controle na een inspectie of keuring'],
 steps=[('Check', 'Foto van de meterkast en gegevens van de omvormer.'), ('Advies', 'Eigen groep, 1-fase of 3-fase, en ruimte in de kast.'), ('Aansluiten', 'Omvormer op een eigen groep met de juiste beveiliging.'), ('Aanmelden', 'Doorgemeten; u meldt de installatie aan op energieleveren.nl.')],
 info=[('Waarom een eigen groep?', '<p>Een omvormer levert stroom terug naar de meterkast. Staan er ook apparaten op die groep, dan kan de leiding overbelast raken zonder dat de automaat het merkt. Daarom krijgt de omvormer een eigen groep, zonder stopcontacten of andere apparaten.</p>'),
       ('1-fase of 3-fase omvormer?', '<p>Kleinere installaties sluiten wij aan op één fase. Bij grotere installaties adviseren wij een 3-fase omvormer, zodat de belasting over de fasen wordt verdeeld. Daarvoor heeft u een 3-fase aansluiting nodig.</p>'),
       ('Aanmelden en salderen', '<p>Zonnepanelen meldt u aan op energieleveren.nl. Per 1 januari 2027 stopt salderen; dan levert teruggeleverde stroom veel minder op. Een <a href="{U}/thuisbatterij/">thuisbatterij</a> of slim verbruik wordt dan interessanter. Reken het uit met de <a href="{U}/salderen-stopt-berekenen/">salderen-rekentool</a>.</p>'),
       ('Wat bepaalt de prijs?', '<p>Of er ruimte is in de groepenkast, de afstand tot de omvormer en of er een 3-fase groep nodig is. U krijgt een vaste prijs vooraf.</p>')],
 faq=[('Mag een omvormer op een bestaande groep?', 'Nee, een omvormer hoort op een eigen groep. Dat voorkomt overbelasting van de leiding.'),
      ('Kan ik zonnepanelen op een 1-fase aansluiting zetten?', 'Bij een kleinere installatie wel. Voor grotere installaties is een 3-fase aansluiting beter.'),
      ('Moet ik mijn zonnepanelen aanmelden?', 'Ja, op energieleveren.nl. Uw netbeheerder en energieleverancier weten dan dat u teruglevert.'),
      ('Kan ik later een thuisbatterij toevoegen?', 'Ja. Wij kijken bij het aansluiten al of de meterkast daar ruimte voor heeft.'),
      ('Plaatsen jullie ook de panelen?', 'Neem contact op, dan bespreken wij wat wij voor u kunnen doen en wat een dakdekker of legger doet.')],
 related=[('thuisbatterij', 'Thuisbatterij'), ('kennisbank-zonnepanelen-groepenkast', 'Zonnepanelen en de groepenkast'), ('salderen-stopt-berekenen', 'Salderen 2027 berekenen')])

SHORT = {'kookgroep-aanleggen': 'Perilex of vast, voor inductie', 'aardpen-slaan': 'Aarding aanleggen en doormeten',
 'aardlekschakelaar-vervangen': 'Defect, slaat af of te veel groepen', 'meterkast-verplaatsen': 'Bij verbouwing, met de netbeheerder',
 'tuinverlichting-aanleggen': 'Tuinlampen, buitenstopcontact, schuur', 'elektrische-vloerverwarming-aanleggen': 'Badkamer, keuken of uitbouw',
 'warmtepomp-aansluiten': 'Eigen groep, 1- of 3-fase', 'zonnepanelen-aansluiten': 'Omvormer op een eigen groep'}

def html(slug, d):
    ticks = '<ul class="x-ticks"><li>Vaste prijs vooraf</li><li>Meestal binnen 1 werkdag reactie</li><li>Volgens NEN 1010</li></ul>'
    when = ''.join(f'<li>{w}</li>' for w in d['when'])
    steps = ''.join(f'<li><span>{i + 1}</span><b>{a}</b><p>{b}</p></li>' for i, (a, b) in enumerate(d['steps']))
    info = ''.join(f'<details><summary><h3>{q}</h3></summary><div class="tbx-b">{a.replace("{U}", U)}</div></details>' for q, a in d['info'])
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in d['faq'])
    rel = ''.join(f'<a class="x-row" href="{U}/{s}/"><b>{t}</b><span></span><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>' for s, t in d['related'])
    towns = ''.join(f'<a href="{U}/elektricien-{s}/">{t}</a>' for s, t in TOWNS)
    q = f'{U}/offerte/?dienst={d["dienst"]}'
    return f'''<section class="x-hero"><div class="c x-hg"> <div><nav class="crumb" aria-label="Kruimelpad"><a href="{U}/">Home</a> / <a href="{U}/diensten/">Diensten</a> / <span>{d['crumb']}</span></nav> <h1>{d['h1']}</h1> <p class="x-lead">{d['lead']}</p> <div class="x-act"><a class="btn btn-cta" href="{q}">Offerte aanvragen</a><a class="btn btn-line" href="tel:+31332022455">{TEL} 033 202 24 55</a></div> {ticks}</div> <div class="x-img"><img src="{T}/img/p/{d['img']}" alt="{d['h1']} door Van Asch Elektrotechniek" fetchpriority="high"></div> </div></section>
<section class="x-sec"><div class="c x-split"> <div><h2>{d['when_h']}</h2><p class="x-lead">{d['when_l']}</p></div> <div><ul class="x-ticklist">{when}</ul></div> </div></section>
<section class="x-sec x-sec--stone"><div class="c"> <div class="x-split"><div><h2>Zo werken wij</h2></div><p class="x-lead">Van aanvraag tot oplevering, met één aanspreekpunt.</p></div> <ol class="sd-st x-steps">{steps}</ol> </div></section>
<section class="x-sec tbx-sec tbx-faq"><div class="c"><div class="tbt-head"><p class="eyebrow">Meer weten</p><h2>Uitleg en veelgestelde vragen</h2></div><div class="tbx-2"><div><h3 class="tbx-h">Uitleg</h3><div class="tbx-acc">{info}</div></div><div><h3 class="tbx-h">Veelgestelde vragen</h3><div class="x-faq">{faq}</div></div></div>
<div class="tbx-links tbx-rel"><div><h3>Ook interessant</h3><div class="x-rows x-rows--1">{rel}</div></div><div class="x-near"><b>{d['crumb']} in</b><div class="x-chips">{towns}</div></div></div></div></section>
<section class="x-cta"><div class="c"><h2>{d['crumb']} nodig?</h2><div class="x-cta-b"><a class="btn btn-cta" href="{q}">Offerte aanvragen</a><a class="x-cta-tel" href="tel:+31332022455">{TEL} 033 202 24 55</a></div></div></section>
'''

def ld(slug, d):
    return json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": d['service'], "serviceType": d['service'], "provider": {"@id": f"{U}/#org"}, "areaServed": AREA, "url": f"{U}/{slug}/"},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d['faq']]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{U}/"},
            {"@type": "ListItem", "position": 2, "name": "Diensten", "item": f"{U}/diensten/"},
            {"@type": "ListItem", "position": 3, "name": d['crumb'], "item": f"{U}/{slug}/"}]}]}, ensure_ascii=False)

def put():
    mp = 'content/manifest.json'; m = json.load(open(mp))
    for slug, d in P.items():
        for s, _ in d['related']:
            assert os.path.exists(f'content/{s}.html'), (slug, s)
        assert os.path.exists(f'assets/img/p/{d["img"]}'), d['img']
        open(f'content/{slug}.html', 'w').write(html(slug, d))
        e = m.get(slug, {}); e.update({"title": d['title'], "desc": d['desc'], "ld": ld(slug, d), "bodycls": "page-ds2", "scripts": [], "focus": d['focus']}); m[slug] = e
    open(mp, 'w').write(json.dumps(m, ensure_ascii=False, indent=1))
    # header Particulier-menu en footer
    h = 'content/_header.html'; s = open(h).read()
    add = [('kookgroep-aanleggen', 'Kookgroep en perilex'), ('warmtepomp-aansluiten', 'Warmtepomp aansluiten'), ('zonnepanelen-aansluiten', 'Zonnepanelen aansluiten'),
           ('aardlekschakelaar-vervangen', 'Aardlekschakelaar vervangen'), ('aardpen-slaan', 'Aardpen en aarding'), ('meterkast-verplaatsen', 'Meterkast verplaatsen'),
           ('tuinverlichting-aanleggen', 'Tuinverlichting en buiten'), ('elektrische-vloerverwarming-aanleggen', 'Elektrische vloerverwarming')]
    s = re.sub(r'<li data-dp><a[^>]*>[^<]*</a></li>', '', s)
    k = s.find('<li><a href="{{U}}/beveiliging/">Beveiliging</a></li>'); assert k > 0
    s = s[:k] + ''.join(f'<li data-dp><a href="{U}/{a}/">{t}</a></li>' for a, t in add) + s[k:]
    open(h, 'w').write(s)
    # interne links vanaf bestaande pagina's
    for src, slug, txt in [('inductiekookplaat-aansluiten', 'kookgroep-aanleggen', 'Kookgroep aanleggen of perilex aansluiten'),
                           ('groepenkast-vervangen', 'aardpen-slaan', 'Aardpen slaan en aarding'), ('groepenkast-vervangen', 'aardlekschakelaar-vervangen', 'Aardlekschakelaar vervangen'),
                           ('groepenkast-uitbreiden', 'warmtepomp-aansluiten', 'Warmtepomp aansluiten'), ('groepenkast-uitbreiden', 'zonnepanelen-aansluiten', 'Zonnepanelen aansluiten'),
                           ('verlichting', 'tuinverlichting-aanleggen', 'Tuinverlichting aanleggen'), ('nieuwbouw-renovatie', 'meterkast-verplaatsen', 'Meterkast verplaatsen'),
                           ('nieuwbouw-renovatie', 'elektrische-vloerverwarming-aanleggen', 'Elektrische vloerverwarming'), ('3-fase-aansluiting', 'warmtepomp-aansluiten', 'Warmtepomp aansluiten')]:
        p = f'content/{src}.html'; t = open(p).read()
        t = re.sub(rf'<a class="x-row" data-dp href="{{{{U}}}}/{slug}/">.*?</a>', '', t, flags=re.S)
        k = t.find('<div class="x-rows x-rows--1">', t.find('Ook interessant'))
        if k < 0:
            print('geen Ook interessant in', src); open(p, 'w').write(t); continue
        k += len('<div class="x-rows x-rows--1">')
        t = t[:k] + f'<a class="x-row" data-dp href="{U}/{slug}/"><b>{txt}</b><span></span><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>' + t[k:]
        open(p, 'w').write(t)
    # dienstenoverzicht
    dp = 'content/diensten.html'; t = open(dp).read()
    t = re.sub(r'<a class="ad-t" data-dp href=.*?</a>(?=<a class="ad-t")', '', t, flags=re.S)
    k = t.find('<a class="ad-t" href="{{U}}/stopcontacten/"'); e = t.find('</a>', k) + 4
    tpl = t[k:e]
    cards = ''
    for slug, d in P.items():
        c2 = re.sub(r'href="[^"]+"', f'href="{U}/{slug}/"', tpl, count=1).replace('<a class="ad-t"', '<a class="ad-t" data-dp', 1)
        c2 = re.sub(r'data-k="[^"]*"', 'data-k="' + d['focus'] + ' ' + d['crumb'].lower() + '"', c2)
        c2 = re.sub(r'<b>.*?</b><small>.*?</small>', f'<b>{d["crumb"]}</b><small>{SHORT[slug]}</small>', c2)
        cards += c2
    t = t[:e] + cards + t[e:]
    open(dp, 'w').write(t)
    c = 'assets/style.css'; t = open(c).read()
    css = '/* ===== dienstpagina kort (dp) ===== */\n.tbx-rel{margin-top:44px;align-items:start}.tbx-rel .x-near b{display:block;font-weight:800;margin-bottom:10px}\n@media (min-width:1281px){.h2-nav>.h2-it:first-child .dd2{width:600px}.h2-nav>.h2-it:first-child .dd2 ul{columns:2;column-gap:10px}.h2-nav>.h2-it:first-child .dd2 li{break-inside:avoid}}\n/* ===== /dp ===== */'
    t = re.sub(r'\n?/\* ===== dienstpagina kort \(dp\) ===== \*/.*?/\* ===== /dp ===== \*/', '', t, flags=re.S)
    open(c, 'w').write(t.rstrip('\n') + '\n' + css + '\n')
    print('dp ok', len(P))

if __name__ == '__main__':
    put()
