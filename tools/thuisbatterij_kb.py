# Thuisbatterij: nieuwe kennisbankartikelen (zoekvragen uit Google-suggesties en concurrentieonderzoek, 8 dec 2026).
# U-vorm, geen prijzen, geen harde beloftes. Feiten gecheckt (zie STATUS.md).
def L(s,t): return f'<a href="{{{{U}}}}/{s}/">{t}</a>'
def ul(*xs): return '<ul>'+''.join(f'<li>{x}</li>' for x in xs)+'</ul>'
def ol(*xs): return '<ol>'+''.join(f'<li>{x}</li>' for x in xs)+'</ol>'
def P(*xs): return ''.join(f'<p>{x}</p>' for x in xs)
TB=('thuisbatterij','Thuisbatterij installeren','Advies, levering en installatie')
TBA=('thuisbatterij-amersfoort','Thuisbatterij in Amersfoort','Wij installeren in Amersfoort en omgeving')
GU=('groepenkast-uitbreiden','Groepenkast uitbreiden','Ruimte maken voor de batterij')
F3=('3-fase-aansluiting','Krachtstroom en 3-fase','Voor een batterij met meer vermogen')
A={}

A['thuisbatterij-subsidie']=dict(
title='Subsidie thuisbatterij 2026-2027: wat is er wel en niet?',
h1='Subsidie voor een thuisbatterij: wat is er wel en niet?',
desc='Is er subsidie voor een thuisbatterij? Wat er landelijk en regionaal is, hoe het zit met de btw en de dubbele energiebelasting.',
focus='subsidie thuisbatterij',
lead='Veel mensen zoeken naar subsidie voor een thuisbatterij, zeker nu salderen per 1 januari 2027 stopt. Het korte antwoord: er is geen landelijke subsidie. Hier leest u wat er wel is, hoe het zit met de btw en waar u verder op let.',
secs=[('landelijk','Is er een landelijke subsidie?',P('Nee. Voor particulieren is er in Nederland geen landelijke subsidie voor een thuisbatterij. Het kabinet heeft in 2026 laten weten daar ook geen plannen voor te hebben.','Ook een lager btw-tarief is er niet. Voor zonnepanelen op een woning geldt een btw-nultarief, maar een thuisbatterij valt onder het gewone tarief van 21%. In het najaar van 2026 heeft het kabinet besloten dat zo te laten.')),
('regionaal','Regionale regelingen',P('Soms heeft een provincie of gemeente wel een eigen regeling. In 2026 had bijvoorbeeld de provincie Flevoland een subsidie voor thuisbatterijen, met een vast budget: op is op. Zulke regelingen zijn er vaak maar kort en hebben eigen voorwaarden.','Woont u in Amersfoort, Leusden, Soest of elders in de regio? Kijk dan op de website van uw gemeente en provincie of er iets loopt. Wij denken graag mee en kijken bij de offerte of een regeling op uw situatie past.')),
('btw','Kunt u de btw terugvragen?',P('In sommige situaties wel, maar niet zomaar. De Belastingdienst kijkt naar hoe u de batterij gebruikt. Gebruikt u hem alleen om uw eigen stroom op te slaan en zelf te gebruiken, dan is terugvragen meestal niet mogelijk. Handelt u met de batterij in stroom, dan kan het soms wel, met verplichtingen als btw-ondernemer.','Twijfelt u? Lees de informatie van de Belastingdienst over de thuisbatterij en btw, of vraag het na bij een belastingadviseur. Wij geven daar geen fiscaal advies over.')),
('dubbele-belasting','Hoe zit het met de dubbele energiebelasting?',P('Over stroom die u van het net haalt, betaalt u energiebelasting. Laadt u uw batterij met netstroom en levert u die stroom later terug, dan krijgt u die belasting niet terug. Daarom heet dit de dubbele energiebelasting.','Belangrijk om te weten: slaat u uw eigen zonnestroom op en gebruikt u die zelf, dan betaalt u daar helemaal geen energiebelasting over. Het speelt dus vooral als u met netstroom gaat handelen. Het kabinet werkt aan een oplossing en noemde eind 2026 een kansrijke route vanaf 2027. Dat is nog niet definitief.')),
('wat-wel','Wat helpt wel om de kosten laag te houden?',ul('<b>Het juiste formaat.</b> Een te grote batterij is zonde van het geld. Lees '+L('kennisbank-thuisbatterij-hoeveel-kwh','welke thuisbatterij u nodig heeft')+'.',
 '<b>Combineren met ander werk.</b> Moet de groepenkast toch worden uitgebreid, of komen er zonnepanelen bij? Dan is alles in één keer vaak voordeliger.',
 '<b>Slim laden.</b> Met een dynamisch energiecontract laadt de batterij als stroom goedkoop is.',
 '<b>Eerlijk rekenen.</b> Laat vooraf uitrekenen wat de batterij u oplevert. Lees '+L('kennisbank-thuisbatterij-terugverdientijd','hoe de terugverdientijd werkt')+'.'))],
faq=[('Is er subsidie voor een thuisbatterij in 2026?','Er is geen landelijke subsidie voor particulieren. Soms heeft een provincie of gemeente een eigen regeling met een beperkt budget.'),
 ('Komt er in 2027 subsidie voor een thuisbatterij?','Daar zijn geen plannen voor. Het kabinet heeft in 2026 laten weten geen landelijke subsidie in te voeren.'),
 ('Is er subsidie voor een thuisbatterij in Amersfoort?','Kijk op de website van de gemeente Amersfoort en de provincie Utrecht of er op dit moment een regeling loopt. Wij kijken bij de offerte graag met u mee.'),
 ('Welk btw-tarief geldt voor een thuisbatterij?','Het gewone tarief van 21%. Het btw-nultarief geldt alleen voor zonnepanelen op een woning.'),
 ('Kan ik de btw van mijn thuisbatterij terugvragen?','Alleen in bepaalde situaties, bijvoorbeeld als u met de batterij in stroom handelt. Bij gewoon eigen gebruik meestal niet. Kijk bij de Belastingdienst wat voor u geldt.')],
rel=[TB,TBA,('kennisbank-salderen-stopt-thuisbatterij','Salderen stopt in 2027','Wat betekent dat voor u?')])

A['thuisbatterij-terugverdientijd']=dict(
title='Terugverdientijd thuisbatterij: wanneer is hij rendabel?',
h1='Terugverdientijd van een thuisbatterij: wanneer loont het?',
desc='Hoe snel verdient een thuisbatterij zich terug? Waar de besparing vandaan komt, wanneer het loont en hoe u het eerlijk uitrekent.',
focus='terugverdientijd thuisbatterij',
lead='Over de terugverdientijd van een thuisbatterij lopen de verhalen ver uiteen. Aanbieders noemen vaak korte termijnen, onafhankelijke rekensites zijn voorzichtiger. Hier leest u waar de besparing vandaan komt, wanneer een batterij loont en hoe u het voor uw eigen situatie uitrekent.',
secs=[('waarom-geen-vast-getal','Waarom er geen vast getal is',P('De terugverdientijd hangt af van uw eigen situatie: hoeveel zonnestroom u overhoudt, hoeveel u \'s avonds gebruikt, welk energiecontract u heeft en wat de batterij kost. Een gemiddelde zegt daarom weinig. Wat voor de buren loont, hoeft voor u niet te lonen.','Kijk ook naar de levensduur. Veel fabrikanten geven ongeveer tien jaar garantie. Een batterij die zich pas na vijftien jaar terugverdient, is dus geen goede koop.')),
('waar-komt-de-besparing-vandaan','Waar komt de besparing vandaan?',P('Een thuisbatterij bespaart op drie manieren:')+ul('<b>Zelf gebruiken in plaats van terugleveren.</b> Na het einde van salderen per 1 januari 2027 krijgt u voor teruggeleverde stroom alleen een terugleververgoeding. Die is lager dan wat u voor stroom betaalt. Elke kWh die u opslaat en zelf gebruikt, levert het verschil op.',
 '<b>Minder terugleverkosten.</b> Veel energieleveranciers rekenen kosten voor stroom die u teruglevert. Met een batterij levert u minder terug.',
 '<b>Slim laden met een dynamisch contract.</b> De batterij laadt als stroom goedkoop is en ontlaadt als die duur is. Dat werkt ook in de winter, als de zonnepanelen weinig leveren.')),
('zo-rekent-u-het-uit','Zo rekent u het grof uit',P('Een eenvoudige rekensom om een gevoel te krijgen:')+ol('Zoek op hoeveel stroom u per jaar teruglevert. Dat staat op uw jaarafrekening of in de app van uw slimme meter.',
 'Schat hoeveel daarvan de batterij kan opvangen. Een batterij laadt en ontlaadt hooguit één keer per dag, en in de winter is er weinig overschot.',
 'Vermenigvuldig dat met het verschil tussen uw stroomprijs en de terugleververgoeding, plus eventuele terugleverkosten.',
 'Deel de prijs van de batterij met de jaarlijkse besparing. Dan heeft u een grove terugverdientijd.')+P('Reken met wat een batterij echt kan. Hij brengt zonnestroom van overdag naar de avond, maar neemt geen stroom van de zomer mee naar de winter.')),
('wanneer-loont-het','Wanneer loont een thuisbatterij meer?',ul('U heeft veel zonnepanelen en levert veel terug.','U bent overdag weinig thuis en verbruikt vooral \'s avonds.','U betaalt terugleverkosten.','U heeft of neemt een dynamisch energiecontract.','Er komt een warmtepomp of elektrische auto, waardoor u meer stroom gebruikt.')+P('Minder snel loont het als u weinig teruglevert, overdag veel thuis bent of geen zonnepanelen heeft. Lees ook '+L('kennisbank-thuisbatterij-zonder-zonnepanelen','een thuisbatterij zonder zonnepanelen')+'.')),
('hoe-wij-rekenen','Hoe wij het voor u uitrekenen',P('Wij kijken naar uw verbruik en teruglevering, het aantal zonnepanelen en uw contract. Daarna adviseren wij een batterij die past, of zeggen wij eerlijk dat het voor u (nog) niet loont. U krijgt een vaste prijs vooraf en betaalt pas na de installatie.'))],
faq=[('Wat is de terugverdientijd van een thuisbatterij?','Dat verschilt sterk per huishouden. Het hangt af van uw teruglevering, avondverbruik, energiecontract en de prijs van de batterij. Laat het voor uw situatie uitrekenen.'),
 ('Is een thuisbatterij rendabel na het einde van salderen?','Voor huishoudens met veel teruglevering wordt een batterij interessanter, omdat teruggeleverde stroom vanaf 2027 minder oplevert. Of het voor u loont, hangt af van uw situatie.'),
 ('Hoe lang gaat een thuisbatterij mee?','Veel fabrikanten geven ongeveer tien jaar garantie. Reken de terugverdientijd daarom altijd af tegen die levensduur.'),
 ('Kan een thuisbatterij zomerstroom bewaren voor de winter?','Nee. Een thuisbatterij verschuift stroom binnen een dag of een paar dagen, niet van seizoen naar seizoen.'),
 ('Thuisbatterij: wel of niet doen?','Doe het als u veel teruglevert, \'s avonds veel verbruikt of slim wilt laden met een dynamisch contract. Twijfelt u, laat het dan eerst eerlijk doorrekenen.')],
rel=[TB,('kennisbank-salderen-stopt-thuisbatterij','Salderen stopt in 2027','Wat betekent dat voor u?'),('kennisbank-thuisbatterij-hoeveel-kwh','Welke thuisbatterij heb ik nodig?','5, 10 of 20 kWh')])

A['thuisbatterij-aanmelden']=dict(
title='Thuisbatterij aanmelden bij Energieleveren.nl: zo werkt het',
h1='Thuisbatterij aanmelden: zo werkt het',
desc='Een thuisbatterij moet u aanmelden bij Energieleveren.nl. Wanneer dat verplicht is, welke gegevens u nodig heeft en waar u nog meer aan denkt.',
focus='thuisbatterij aanmelden',
lead='Een thuisbatterij moet u aanmelden bij uw netbeheerder. Dat gaat via Energieleveren.nl, dezelfde website waar u ook zonnepanelen aanmeldt. Veel mensen weten dat niet. Hier leest u wanneer het verplicht is, hoe het werkt en wat u nodig heeft.',
secs=[('wanneer-verplicht','Wanneer is aanmelden verplicht?',P('Aanmelden is verplicht voor een batterij met een vermogen van 0,8 kW of meer die op het stroomnet is aangesloten. Dat geldt voor vrijwel elke vaste thuisbatterij, en ook voor veel stekkerbatterijen.','U meldt de batterij aan nadat hij is geïnstalleerd en werkt. Een batterij die volledig los van het net werkt, valt er meestal niet onder.')),
('waarom','Waarom moet u hem aanmelden?',P('De netbeheerder wil weten waar batterijen en zonnepanelen zitten. Zo kan hij het stroomnet beter beheren, zeker nu het net op drukke momenten vol raakt. Volgens Netbeheer Nederland is lang niet elke thuisbatterij aangemeld, terwijl het wel verplicht is.')),
('zo-meldt-u-aan','Zo meldt u uw batterij aan',ol('Ga naar Energieleveren.nl en maak een account aan met uw adres en de gegevens van uw aansluiting.','Bevestig uw e-mailadres.','Kies voor het registreren van een batterij en vul de gegevens van het systeem in.','Controleer of uw zonnepanelen er ook goed in staan. Die meldt u op dezelfde plek aan.')+P('Na de aanmelding krijgt u een bevestiging.')),
('welke-gegevens','Welke gegevens heeft u nodig?',ul('Uw adres en de gegevens van uw elektriciteitsaansluiting, zoals het meternummer.','Het merk en type van de batterij en de omvormer.','Het vermogen (kW) en de opslagcapaciteit (kWh).','De datum waarop de batterij in gebruik is genomen.')+P('Na de installatie geven wij u alle gegevens die u nodig heeft, zodat het aanmelden snel klaar is.')),
('verzekering','Denk ook aan uw verzekering',P('Meld een nieuwe thuisbatterij ook bij uw opstal- of inboedelverzekeraar. Sommige verzekeraars stellen eisen aan de plek en de installatie. Een installatie door een vakman, volgens de voorschriften van de fabrikant en NEN 1010, helpt daarbij. Lees ook '+L('kennisbank-thuisbatterij-waar-plaatsen','waar u een thuisbatterij plaatst')+'.'))],
faq=[('Moet ik mijn thuisbatterij aanmelden?','Ja, als de batterij een vermogen van 0,8 kW of meer heeft en op het stroomnet is aangesloten. U meldt hem aan via Energieleveren.nl.'),
 ('Moet ik een stekkerbatterij ook aanmelden?','In de meeste gevallen wel. Ook een stekkerbatterij is op het stroomnet aangesloten en moet via Energieleveren.nl worden aangemeld.'),
 ('Wanneer meld ik de batterij aan?','Nadat de batterij is geïnstalleerd en in gebruik is genomen.'),
 ('Kost aanmelden geld?','Nee, aanmelden via Energieleveren.nl is gratis.'),
 ('Helpen jullie met aanmelden?','Ja. Na de installatie geven wij u alle gegevens van de batterij en de omvormer die u nodig heeft.')],
rel=[TB,('kennisbank-stekkerbatterij-of-thuisbatterij','Stekkerbatterij of vaste batterij?','Wat past bij u?'),('kennisbank-thuisbatterij-waar-plaatsen','Waar plaatst u een thuisbatterij?','Plek, veiligheid en verzekering')])

A['stekkerbatterij-of-thuisbatterij']=dict(
title='Stekkerbatterij of vaste thuisbatterij: wat past bij u?',
h1='Stekkerbatterij of vaste thuisbatterij: wat past bij u?',
desc='Een thuisbatterij met stekker of een vaste thuisbatterij? De verschillen in vermogen, veiligheid en aansluiten, en wanneer u welke kiest.',
focus='thuisbatterij met stekker',
lead='Naast de vaste thuisbatterij is er ook de stekkerbatterij: een batterij die u zelf in het stopcontact steekt. Die is goedkoper en eenvoudiger, maar kan ook minder. Hier leest u de verschillen en waar u op let.',
secs=[('het-verschil','Wat is het verschil?',P('Een <b>stekkerbatterij</b> sluit u zelf aan op een stopcontact. Er komt geen installateur aan te pas. Een <b>vaste thuisbatterij</b> krijgt een eigen groep in de groepenkast en wordt door een vakman aangesloten, vaak samen met een (hybride) omvormer.')+ul('<b>Vermogen.</b> Via een stopcontact kan maar beperkt vermogen. Een vaste batterij kan veel meer leveren, zeker op een 3-fase aansluiting.',
 '<b>Capaciteit.</b> Stekkerbatterijen zijn meestal kleiner. Vaste systemen zijn vaak modulair en later uit te breiden.',
 '<b>Noodstroom.</b> Bij een vaste batterij is noodstroom bij een stroomstoring soms mogelijk. Bij een stekkerbatterij meestal niet voor het hele huis.',
 '<b>Aanmelden.</b> Beide moet u in de meeste gevallen aanmelden. Lees '+L('kennisbank-thuisbatterij-aanmelden','hoe aanmelden werkt')+'.')),
('veiligheid','Let op de veiligheid',P('Een stekkerbatterij lijkt eenvoudig, maar de groep waarop hij zit moet het wel aankunnen. Zit er al veel op dezelfde groep, zoals een wasmachine of een kachel, dan kan die overbelast raken. De brandweer heeft in 2026 ook zorgen geuit over stekkerbatterijen die op een ongeschikte plek of groep staan.')+ul('Zet de batterij op een droge plek, niet in een slaapkamer of vluchtroute.','Zorg voor een werkende rookmelder in de buurt.','Gebruik geen verlengsnoer of stekkerdoos.','Laat een elektricien de groep controleren als u twijfelt.')),
('wanneer-stekker','Wanneer is een stekkerbatterij genoeg?',P('Een stekkerbatterij kan passen als u een klein overschot aan zonnestroom heeft, huurt, of eerst wilt proberen wat opslag u oplevert. Wilt u meer opslaan, een warmtepomp of laadpaal laten meedraaien of noodstroom, dan is een vaste batterij beter.')),
('wat-wij-doen','Wat wij voor u kunnen doen',ul('Een vaste thuisbatterij adviseren, leveren en '+L('thuisbatterij','installeren')+'.','Een eigen groep aanleggen voor uw stekkerbatterij, zodat die veilig is aangesloten.','Uw groepenkast nakijken en zo nodig '+L('groepenkast-uitbreiden','uitbreiden')+'.'))],
faq=[('Mag ik een stekkerbatterij zelf aansluiten?','Ja, daar is hij voor gemaakt. Controleer wel of de groep het aankan en meld de batterij aan bij Energieleveren.nl.'),
 ('Is een stekkerbatterij veilig?','Als hij op een geschikte plek en een geschikte groep staat. Zet hem niet in een slaapkamer of vluchtroute en gebruik geen verlengsnoer.'),
 ('Wat is beter: een stekkerbatterij of een vaste thuisbatterij?','Een stekkerbatterij is eenvoudiger en kleiner. Een vaste batterij kan meer vermogen leveren, is uit te breiden en heeft soms noodstroom.'),
 ('Kan een elektricien een eigen groep voor mijn stekkerbatterij maken?','Ja. Met een eigen groep deelt de batterij de groep niet met andere zware apparaten. Dat doen wij voor u.')],
rel=[TB,GU,('kennisbank-thuisbatterij-aanmelden','Thuisbatterij aanmelden','Bij Energieleveren.nl')])

A['thuisbatterij-zonder-zonnepanelen']=dict(
title='Thuisbatterij zonder zonnepanelen: is dat zinvol?',
h1='Thuisbatterij zonder zonnepanelen: is dat zinvol?',
desc='Kan een thuisbatterij zonder zonnepanelen? Hoe het werkt met een dynamisch contract, wanneer het loont en waar u op let.',
focus='thuisbatterij zonder zonnepanelen',
lead='Een thuisbatterij hoort meestal bij zonnepanelen. Maar het kan ook zonder: dan laadt u de batterij met stroom van het net. Of dat zinvol is, hangt sterk af van uw contract en verbruik.',
secs=[('hoe-werkt-het','Hoe werkt het zonder zonnepanelen?',P('Zonder zonnepanelen heeft u geen eigen stroom om op te slaan. De batterij laadt dan stroom van het net op momenten dat die goedkoop is, bijvoorbeeld \'s nachts of als er veel wind- en zonnestroom is. Op dure momenten gebruikt u de stroom uit de batterij.','Dat werkt alleen met een dynamisch energiecontract, waarbij de prijs per uur verschilt. Met een vast contract is de stroom altijd even duur en levert de batterij vrijwel niets op.')),
('wanneer-zinvol','Wanneer kan het zinvol zijn?',ul('U heeft een dynamisch contract en verbruikt veel stroom op dure uren.','Er komt een warmtepomp of elektrische auto, waardoor uw verbruik stijgt.','U wilt noodstroom bij een stroomstoring, als het systeem dat ondersteunt.','U wilt later zonnepanelen nemen en de batterij nu al voorbereiden.')),
('nadelen','De nadelen',P('Zonder zonnepanelen verdient een thuisbatterij zich in de meeste gevallen lastig terug. Het prijsverschil tussen goedkope en dure uren moet groot genoeg zijn om de investering en het verlies bij laden en ontladen goed te maken.','Laadt u de batterij met netstroom en levert u die later terug, dan betaalt u nu nog dubbele energiebelasting. Lees meer in '+L('kennisbank-thuisbatterij-subsidie','subsidie, btw en energiebelasting')+'.')),
('ons-advies','Ons advies',P('Heeft u geen zonnepanelen, kijk dan eerst of zonnepanelen op uw dak kunnen. Samen met een batterij haalt u daar meestal het meeste uit. Wilt u toch alleen een batterij, dan rekenen wij eerlijk voor u uit of het loont. Lees ook '+L('kennisbank-thuisbatterij-terugverdientijd','hoe de terugverdientijd werkt')+'.'))],
faq=[('Kan een thuisbatterij zonder zonnepanelen?','Ja. De batterij laadt dan stroom van het net op goedkope momenten. Dat werkt alleen goed met een dynamisch energiecontract.'),
 ('Loont een thuisbatterij zonder zonnepanelen?','Meestal is dat lastig. Het prijsverschil tussen goedkope en dure uren moet groot genoeg zijn. Met zonnepanelen erbij loont een batterij vaker.'),
 ('Heb ik een dynamisch contract nodig?','Zonder zonnepanelen wel. Met een vast tarief levert een batterij zonder panelen vrijwel niets op.'),
 ('Kan ik later zonnepanelen toevoegen?','Ja, als het systeem daarvoor geschikt is. Bij een hybride omvormer houden wij daar bij de installatie rekening mee.')],
rel=[TB,('kennisbank-thuisbatterij-terugverdientijd','Terugverdientijd thuisbatterij','Wanneer loont het?'),('kennisbank-zonnepanelen-groepenkast','Zonnepanelen en de groepenkast','Wat is er nodig?')])

A['thuisbatterij-waar-plaatsen']=dict(
title='Thuisbatterij plaatsen: waar mag hij staan?',
h1='Waar plaatst u een thuisbatterij?',
desc='Garage, berging of buiten? Waar een thuisbatterij mag staan, waar u op let voor de brandveiligheid en wat uw verzekeraar wil weten.',
focus='thuisbatterij waar plaatsen',
lead='Een thuisbatterij is een flink apparaat dat jarenlang meegaat. De plek bepaalt mee hoe veilig en goed hij werkt. Hier leest u waar een thuisbatterij kan staan, waar u op let en wat uw verzekeraar wil weten.',
secs=[('goede-plek','Wat is een goede plek?',P('Kijk altijd eerst naar de voorschriften van de fabrikant. In het algemeen is een goede plek:')+ul('droog en vorstvrij, en niet te warm;','goed bereikbaar voor onderhoud;','niet te ver van de groepenkast, zodat de bekabeling kort blijft;','stevig genoeg: sommige systemen wegen meer dan honderd kilo.')+P('In de praktijk is dat vaak de garage, de berging, de zolder of een technische ruimte.')),
('niet-hier','Waar liever niet?',ul('Niet in een slaapkamer.','Niet in een vluchtroute, zoals de gang naar de voordeur of een trappenhuis.','Niet in een vochtige ruimte of vlak bij een warmtebron.','Niet op een plek waar kinderen er makkelijk bij kunnen.')),
('buiten','Kan een thuisbatterij buiten staan?',P('Sommige systemen zijn gemaakt voor buiten en hebben een hoge beschermingsgraad tegen water en stof, zoals IP65 of IP66. Ook dan geldt: liefst uit de volle zon, beschut tegen regen en binnen de temperaturen die de fabrikant noemt. Wij kijken per systeem of buiten plaatsen kan.')),
('brandveiligheid','Brandveiligheid',P('Thuisbatterijen met lithium-ijzerfosfaat (LFP) gelden als stabieler dan veel andere batterijsoorten. Toch blijft een goede installatie belangrijk:')+ul('een eigen groep met de juiste beveiliging in de groepenkast;','bekabeling van de juiste dikte, netjes en kort aangelegd;','een werkende rookmelder in de buurt;','aansluiten volgens de voorschriften van de fabrikant en NEN 1010.')),
('verzekering','Uw verzekering',P('Meld de thuisbatterij bij uw opstal- of inboedelverzekeraar. Vraag na of zij eisen stellen aan de plek of de installatie. Vergeet ook niet de '+L('kennisbank-thuisbatterij-aanmelden','verplichte aanmelding bij Energieleveren.nl')+'.')),
('wat-wij-doen','Wat wij doen',P('Bij de opname kijken wij samen met u naar de beste plek. Wij plaatsen de batterij, leggen een eigen groep aan en sluiten alles netjes aan. Is de groepenkast vol, dan '+L('groepenkast-uitbreiden','breiden wij hem uit')+'.'))],
faq=[('Waar kan ik een thuisbatterij het beste plaatsen?','Op een droge, vorstvrije en goed bereikbare plek, niet te ver van de groepenkast. Vaak is dat de garage, berging of zolder.'),
 ('Mag een thuisbatterij in de meterkast?','Meestal is daar te weinig ruimte. De batterij komt vaak in de buurt van de meterkast te hangen of te staan, met een eigen groep in de groepenkast.'),
 ('Mag een thuisbatterij in huis staan?','Ja, maar niet in een slaapkamer of vluchtroute. Zorg voor een rookmelder in de buurt.'),
 ('Kan een thuisbatterij buiten hangen?','Sommige systemen zijn geschikt voor buiten. Kijk naar de beschermingsgraad en de voorschriften van de fabrikant.'),
 ('Moet ik mijn thuisbatterij bij de verzekering melden?','Dat is verstandig. Vraag uw verzekeraar of er eisen gelden voor de plek of de installatie.')],
rel=[TB,GU,('kennisbank-stekkerbatterij-of-thuisbatterij','Stekkerbatterij of vaste batterij?','Wat past bij u?')])

A['thuisbatterij-hoeveel-kwh']=dict(
title='Welke thuisbatterij heb ik nodig? 5, 10 of 20 kWh',
h1='Welke thuisbatterij heb ik nodig: 5, 10 of 20 kWh?',
desc='Hoeveel kWh moet uw thuisbatterij zijn? Het verschil tussen capaciteit en vermogen, 1-fase of 3-fase en hoe u het juiste formaat kiest.',
focus='welke thuisbatterij heb ik nodig',
lead='Thuisbatterijen zijn er van een paar kWh tot meer dan 20 kWh. Groter is niet altijd beter: een te grote batterij staat vaak half leeg. Hier leest u hoe u het juiste formaat kiest.',
secs=[('capaciteit-en-vermogen','Capaciteit en vermogen',P('Bij een thuisbatterij zijn twee getallen belangrijk:')+ul('<b>Capaciteit in kWh:</b> hoeveel stroom de batterij kan bewaren.','<b>Vermogen in kW:</b> hoeveel stroom de batterij tegelijk kan leveren of opnemen.')+P('Let ook op de bruikbare capaciteit. Een batterij wordt niet helemaal leeg gemaakt. Een module van 8,06 kWh heeft bijvoorbeeld ongeveer 7,8 kWh bruikbaar.')),
('zo-kiest-u','Zo kiest u het juiste formaat',ol('Kijk hoeveel stroom u \'s avonds en \'s nachts gebruikt. Dat wilt u uit de batterij halen.','Kijk hoeveel zonnestroom u op een gewone dag overhoudt. Meer opslaan dan u overhoudt, heeft weinig zin.','Kies een capaciteit die tussen die twee in past.')+P('Als grove richtlijn: een klein huishouden met een paar zonnepanelen komt vaak uit rond 5 kWh. Een gezin met veel panelen zit vaker rond 10 kWh. Met een warmtepomp of elektrische auto, of als u slim wilt laden met een dynamisch contract, kan meer zinvol zijn. Uw eigen verbruik is altijd leidend.')),
('fase','1-fase of 3-fase?',P('De batterij moet passen bij uw aansluiting. Op een 1-fase aansluiting is het vermogen beperkt. Wilt u een batterij met veel vermogen, bijvoorbeeld 10 kW laden en ontladen, dan is meestal een 3-fase aansluiting nodig. Lees '+L('kennisbank-1-fase-of-3-fase','hoe u ziet wat u heeft')+' of lees over '+L('3-fase-aansluiting','een 3-fase aansluiting')+'.')),
('uitbreiden','Liever later uitbreiden',P('Twijfelt u tussen twee formaten? Kies dan een modulair systeem. U begint met de capaciteit die u nu nodig heeft en plaatst later modules bij, bijvoorbeeld als er een warmtepomp of laadpaal komt. Bij '+L('kennisbank-sigenergy-thuisbatterij','Sigenergy')+' kan dat met modules die u op elkaar stapelt.')),
('advies','Advies op maat',P('Wij kijken naar uw verbruik, uw zonnepanelen en uw aansluiting, en adviseren een formaat dat past. Zonder te groot te kopen.'))],
faq=[('Hoeveel kWh thuisbatterij heb ik nodig?','Ongeveer wat u \'s avonds en \'s nachts verbruikt, en niet meer dan u op een gewone dag aan zonnestroom overhoudt. Voor veel huishoudens ligt dat tussen 5 en 10 kWh.'),
 ('Is een thuisbatterij van 10 kWh genoeg?','Voor een gemiddeld gezin met zonnepanelen vaak wel. Met een warmtepomp, elektrische auto of slim laden kan meer zinvol zijn.'),
 ('Wat is het verschil tussen kWh en kW?','kWh is hoeveel stroom de batterij kan bewaren. kW is hoeveel stroom hij tegelijk kan leveren of opnemen.'),
 ('Heb ik 3-fase nodig voor een thuisbatterij?','Niet altijd. Voor een batterij met veel vermogen, zoals 10 kW, is 3-fase meestal wel nodig.'),
 ('Kan ik mijn thuisbatterij later uitbreiden?','Bij een modulair systeem wel. Dan plaatst u later extra modules bij.')],
rel=[TB,F3,('kennisbank-thuisbatterij-terugverdientijd','Terugverdientijd thuisbatterij','Wanneer loont het?')])

A['sigenergy-thuisbatterij']=dict(
title='Sigenergy thuisbatterij (SigenStor): wat is het en voor wie?',
h1='Sigenergy thuisbatterij: wat is de SigenStor?',
desc='De Sigenergy SigenStor: omvormer, batterij en energiebeheer in één modulair systeem. Hoe het werkt, uitbreiden, noodstroom en installatie.',
focus='sigenergy thuisbatterij',
lead='Sigenergy is een van de merken thuisbatterijen die wij installeren. Hun SigenStor combineert omvormer, batterij en energiebeheer in één systeem dat u later kunt uitbreiden. Hier leest u hoe het werkt en voor wie het past.',
secs=[('wat-is-het','Wat is de SigenStor?',P('De SigenStor is een zogenoemd 5-in-1-systeem. In één toestel zitten de omvormer voor de zonnepanelen, de omvormer voor de batterij, het batterijpakket en het energiebeheer. Er is ook een DC-lader voor de elektrische auto als optie. Daardoor heeft u minder losse kastjes aan de muur.')),
('modulair','Modulair uit te breiden',P('De batterij bestaat uit modules die u op elkaar stapelt. Er zijn modules van ongeveer 5 en 8 kWh; een module van 8 kWh heeft 8,06 kWh capaciteit, waarvan ongeveer 7,8 kWh bruikbaar. Per stapel kunnen tot zes modules. Zo begint u met wat u nu nodig heeft en breidt u later uit. Lees ook '+L('kennisbank-thuisbatterij-hoeveel-kwh','welke capaciteit u nodig heeft')+'.')),
('techniek','Techniek in het kort',ul('Batterijcellen van lithium-ijzerfosfaat (LFP).','Slim energiebeheer dat laden en ontladen afstemt op uw verbruik, zonnestroom en eventueel een dynamisch contract.','Met de Sigen Gateway kan het systeem noodstroom leveren bij een stroomstoring.','Uitvoeringen voor 1-fase en 3-fase aansluitingen.','Een app waarin u opwek, verbruik en de batterij volgt.')),
('voor-wie','Voor wie past Sigenergy?',P('Sigenergy past goed als u nieuwe zonnepanelen en een batterij tegelijk neemt, als u wilt kunnen uitbreiden, of als er later een elektrische auto bij komt. Heeft u al zonnepanelen met een eigen omvormer, dan kijken wij of de SigenStor of een ander systeem het beste aansluit.','Naast Sigenergy installeren wij onder meer Bliq. Wij adviseren het systeem dat bij uw woning past.')),
('installatie','Installatie door Van Asch',P('Wij plaatsen het systeem op een geschikte plek, leggen een eigen groep aan in de groepenkast en sluiten alles aan volgens de voorschriften van Sigenergy en NEN 1010. Daarna stellen wij de app in en leggen wij uit hoe het werkt. U betaalt pas na de installatie. Meer over '+L('thuisbatterij','thuisbatterij installeren')+'.'))],
faq=[('Wat is een Sigenergy SigenStor?','Een thuisbatterijsysteem waarin omvormer, batterij en energiebeheer zijn gecombineerd, met stapelbare modules.'),
 ('Hoeveel kWh is een Sigenergy-module?','Er zijn modules van ongeveer 5 en 8 kWh. Een module van 8 kWh heeft 8,06 kWh capaciteit, waarvan ongeveer 7,8 kWh bruikbaar.'),
 ('Kan ik de Sigenergy thuisbatterij uitbreiden?','Ja. U stapelt later extra modules bij, tot zes per stapel.'),
 ('Heeft Sigenergy noodstroom?','Met de Sigen Gateway kan het systeem bij een stroomstoring noodstroom leveren.'),
 ('Installeren jullie Sigenergy in Amersfoort?','Ja, in Amersfoort en heel Midden-Nederland.')],
rel=[TB,TBA,('kennisbank-thuisbatterij-hoeveel-kwh','Welke thuisbatterij heb ik nodig?','5, 10 of 20 kWh')])
