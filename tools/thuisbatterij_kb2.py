# Thuisbatterij ronde 2 (8 dec 2026): merkpagina's, extra zoekvragen, subsidie regio. Zelfde vorm als thuisbatterij_kb.py.
from thuisbatterij_kb import L, ul, ol, P, TB, TBA, GU, F3
A={}
SL=('kennisbank-thuisbatterij-hoeveel-kwh','Welke thuisbatterij heb ik nodig?','5, 10 of 20 kWh')
MZ=('kennisbank-thuisbatterij-met-zonnepanelen','Thuisbatterij bij zonnepanelen','AC, DC of hybride omvormer')
def merk_slot(naam): return P(f'Wij installeren {naam} naast onder meer Sigenergy, Enphase, Dyness, Solis en Pylontech. Welk systeem het beste past, hangt af van uw zonnepanelen, uw omvormer, uw aansluiting en hoeveel u wilt opslaan. Wij adviseren eerlijk, geven een vaste prijs vooraf en u betaalt pas na de installatie. Lees meer over '+L('thuisbatterij','thuisbatterij installeren')+'.')

A['enphase-thuisbatterij']=dict(
title='Enphase thuisbatterij (IQ Battery 5P): wat is het?',
h1='Enphase thuisbatterij: de IQ Battery 5P',
desc='De Enphase IQ Battery 5P: AC-gekoppeld, 5 kWh per unit, uit te breiden en ideaal bij Enphase micro-omvormers. Werking, noodstroom en installatie.',
focus='enphase thuisbatterij',
lead='Enphase is bekend van de micro-omvormers onder zonnepanelen. Met de IQ Battery 5P heeft Enphase ook een eigen thuisbatterij. Hier leest u hoe hij werkt en voor wie hij het beste past.',
secs=[('wat-is-het','Wat is de IQ Battery 5P?',P('De IQ Battery 5P is een alles-in-één thuisbatterij die op wisselstroom wordt aangesloten (AC-gekoppeld). In de batterij zitten zes micro-omvormers. Eén unit heeft 5,0 kWh bruikbare capaciteit en kan continu ongeveer 3,8 kVA leveren.','Wilt u meer opslag, dan plaatst u meerdere units naast elkaar. Zo groeit de batterij mee met uw verbruik.')),
('voor-wie','Voor wie past Enphase?',P('Vooral als u al zonnepanelen met Enphase micro-omvormers heeft. De batterij werkt dan samen met hetzelfde systeem en dezelfde app. Omdat hij AC-gekoppeld is, hoeft u uw bestaande zonnepanelen niet om te bouwen.','Heeft u een gewone omvormer van een ander merk, dan kan Enphase ook, maar is een ander systeem soms logischer. Lees '+L('kennisbank-thuisbatterij-met-zonnepanelen','hoe een batterij op zonnepanelen aansluit')+'.')),
('techniek','Techniek in het kort',ul('Lithium-ijzerfosfaat (LFP) cellen.','Passieve koeling, zonder ventilatoren.','Enphase geeft 15 jaar garantie, tot 6.000 laadcycli.','Noodstroom is mogelijk in combinatie met de Enphase IQ System Controller.','Er is een uitvoering voor 1-fase en 3-fase aansluitingen (FlexPhase).','Volgen en instellen via de Enphase-app.')),
('installatie','Installatie',P('Enphase eist dat de installateur het systeem in gebruik neemt na een eigen certificering. Wij plaatsen de batterij, leggen een eigen groep aan in de groepenkast en stellen alles in volgens de voorschriften van Enphase en NEN 1010.')+merk_slot('Enphase'))],
faq=[('Hoeveel kWh is een Enphase thuisbatterij?','De IQ Battery 5P heeft 5,0 kWh bruikbare capaciteit per unit. U kunt meerdere units combineren.'),
 ('Werkt Enphase met mijn bestaande zonnepanelen?','Ja, de batterij is AC-gekoppeld. Met Enphase micro-omvormers werkt hij samen in hetzelfde systeem en dezelfde app.'),
 ('Heeft de Enphase thuisbatterij noodstroom?','Ja, in combinatie met de Enphase IQ System Controller.'),
 ('Hoeveel garantie geeft Enphase op de IQ Battery 5P?','Enphase geeft 15 jaar garantie, tot 6.000 laadcycli.')],
rel=[TB,MZ,SL])

A['dyness-thuisbatterij']=dict(
title='Dyness thuisbatterij: laag- en hoogspanning, modulair',
h1='Dyness thuisbatterij: wat zijn de mogelijkheden?',
desc='Dyness maakt LFP-thuisbatterijen in laagspanning en hoogspanning, stapelbaar en uit te breiden. Welke serie past bij welke omvormer en woning?',
focus='dyness thuisbatterij',
lead='Dyness maakt batterijen van lithium-ijzerfosfaat (LFP) voor woningen en bedrijven. De batterijen werken samen met een hybride omvormer van een ander merk. Hier leest u welke series er zijn en wanneer Dyness een goede keuze is.',
secs=[('twee-soorten','Laagspanning en hoogspanning',P('Dyness heeft twee soorten thuisbatterijen:')+ul('<b>Laagspanning (48 volt).</b> Bijvoorbeeld de Powerbox- en DL5.0-series, met modules van 5,12 kWh of 10,24 kWh. U schakelt meerdere modules naast elkaar.','<b>Hoogspanning.</b> De Tower-series, met modules die u op elkaar stapelt. Een Tower Pro-module heeft 3,84 kWh; per toren stapelt u twee tot zes modules.')+P('Welke soort u nodig heeft, hangt af van de omvormer. Een hybride omvormer werkt met laagspanning óf met hoogspanning.')),
('omvormer','Altijd met een hybride omvormer',P('Een Dyness-batterij heeft een omvormer nodig die geschikt is voor batterijen. Vaak is dat een hybride omvormer, bijvoorbeeld van '+L('kennisbank-solis-thuisbatterij','Solis')+'. Die omvormer zet de stroom van de zonnepanelen én van de batterij om. Wij kiezen een combinatie die door beide fabrikanten wordt ondersteund.')),
('stekker','Ook als stekkerbatterij',P('Dyness heeft met de AquaVolt ook een stekkerbatterij van 5,12 kWh. Lees '+L('kennisbank-stekkerbatterij-of-thuisbatterij','het verschil tussen een stekkerbatterij en een vaste thuisbatterij')+'.')),
('voor-wie','Voor wie past Dyness?',P('Dyness past goed als u een flexibel, uitbreidbaar systeem wilt met een hybride omvormer, bijvoorbeeld bij nieuwe zonnepanelen of als u uw oude omvormer toch vervangt. Ook voor bedrijven en grotere opslag zijn er oplossingen.')+merk_slot('Dyness'))],
faq=[('Hoeveel kWh is een Dyness thuisbatterij?','Dat hangt af van de serie. Laagspanningsmodules hebben 5,12 of 10,24 kWh; een Tower Pro-module heeft 3,84 kWh. U combineert meerdere modules.'),
 ('Welke omvormer past bij Dyness?','Een hybride omvormer die Dyness ondersteunt, bijvoorbeeld van Solis. Wij kiezen een combinatie die door beide fabrikanten is goedgekeurd.'),
 ('Is Dyness uit te breiden?','Ja. Bij laagspanning schakelt u modules naast elkaar, bij hoogspanning stapelt u modules in een toren.'),
 ('Uit welke cellen bestaat een Dyness-batterij?','Uit lithium-ijzerfosfaat (LFP).')],
rel=[TB,('kennisbank-solis-thuisbatterij','Solis omvormer en thuisbatterij','Hybride omvormer'),SL])

A['solis-thuisbatterij']=dict(
title='Solis hybride omvormer en thuisbatterij: zo werkt het',
h1='Solis: hybride omvormer en thuisbatterij',
desc='Solis maakt hybride omvormers voor thuisbatterijen en sinds 2026 ook eigen batterijen (SolisStorage). Hoe het werkt en met welke batterijen.',
focus='solis thuisbatterij',
lead='Solis is een bekende fabrikant van omvormers voor zonnepanelen. Voor een thuisbatterij is vooral de hybride omvormer van Solis interessant. Sinds 2026 heeft Solis ook eigen thuisbatterijen. Hier leest u hoe het zit.',
secs=[('hybride-omvormer','De hybride omvormer',P('Een hybride omvormer zet de stroom van de zonnepanelen en van de batterij om in stroom voor uw huis. Solis heeft hybride omvormers voor 1-fase en 3-fase aansluitingen, voor laagspannings- en hoogspanningsbatterijen. Er zijn ook AC-gekoppelde omvormers voor als u uw bestaande zonnepanelen-omvormer wilt houden.','U volgt opwek, verbruik en de batterij in de app SolisCloud.')),
('batterijen','Welke batterijen?',P('Een Solis hybride omvormer werkt met batterijen van verschillende merken, zoals '+L('kennisbank-pylontech-thuisbatterij','Pylontech')+' en '+L('kennisbank-dyness-thuisbatterij','Dyness')+'. Wij kiezen een combinatie die Solis officieel ondersteunt.','Sinds 2026 heeft Solis ook eigen thuisbatterijen onder de naam SolisStorage. De IntelliHome en FlexHome worden sinds het najaar van 2026 geleverd; een alles-in-één-versie, de FlexAIO, volgt in 2027.')),
('wanneer','Wanneer kiest u Solis?',ul('U neemt nieuwe zonnepanelen en wilt meteen batterij-klaar zijn.','Uw oude omvormer is aan vervanging toe.','U wilt vrij kunnen kiezen welke batterij u erbij zet.','U wilt later uitbreiden met meer batterijmodules.')+merk_slot('Solis'))],
faq=[('Maakt Solis ook thuisbatterijen?','Ja. Sinds 2026 levert Solis eigen thuisbatterijen onder de naam SolisStorage, naast de bekende hybride omvormers.'),
 ('Welke batterij past bij een Solis hybride omvormer?','Batterijen die Solis ondersteunt, bijvoorbeeld van Pylontech of Dyness, of de eigen SolisStorage-batterijen.'),
 ('Kan ik met Solis mijn bestaande omvormer houden?','Ja, met een AC-gekoppelde Solis-omvormer voor de batterij. Vaak is het slimmer om bij vervanging meteen een hybride omvormer te nemen.'),
 ('Heeft Solis een app?','Ja, SolisCloud. Daarin volgt u opwek, verbruik en de batterij.')],
rel=[TB,MZ,('kennisbank-pylontech-thuisbatterij','Pylontech thuisbatterij','Laag- en hoogspanning')])

A['pylontech-thuisbatterij']=dict(
title='Pylontech thuisbatterij: US, Force en Force H3X',
h1='Pylontech thuisbatterij: welke serie past bij u?',
desc='Pylontech maakt LFP-thuisbatterijen: de US-serie (48 V), de stapelbare Force-serie en de alles-in-één Force H3X. Verschillen en combinaties.',
focus='pylontech thuisbatterij',
lead='Pylontech is een grote fabrikant van thuisbatterijen met lithium-ijzerfosfaat (LFP) cellen. Er zijn verschillende series, van losse 48-volt-modules tot stapelbare torens en een alles-in-één-systeem. Hier ziet u de verschillen.',
secs=[('series','De series',ul('<b>US-serie (laagspanning, 48 volt).</b> Modules voor in een rek. Een US5000 heeft 4,8 kWh, waarvan ongeveer 4,56 kWh bruikbaar. U combineert meerdere modules.','<b>Force-serie (hoogspanning).</b> Modules die u op elkaar stapelt tot een toren. De Force H3 gaat tot ongeveer 35 kWh.','<b>Force H3X (alles-in-één).</b> Batterij en omvormer in één systeem, van 5 tot 35 kWh, voor 1-fase en 3-fase. Sinds 2026 in Nederland.')),
('omvormer','Welke omvormer?',P('De US- en Force-batterijen werken samen met een hybride omvormer van een ander merk, zoals '+L('kennisbank-solis-thuisbatterij','Solis')+'. De Force H3X heeft de omvormer al ingebouwd. Wij kiezen een combinatie die door beide fabrikanten wordt ondersteund.')),
('voor-wie','Voor wie past Pylontech?',P('Pylontech past als u een betrouwbare, uitbreidbare batterij zoekt bij een hybride omvormer, of een compleet alles-in-één-systeem met de Force H3X. Ook voor grotere opslag en bedrijven zijn er mogelijkheden.')+merk_slot('Pylontech'))],
faq=[('Hoeveel kWh is een Pylontech thuisbatterij?','Een US5000-module heeft 4,8 kWh. De stapelbare Force-serie en de Force H3X gaan tot ongeveer 35 kWh.'),
 ('Welke omvormer past bij Pylontech?','Een hybride omvormer die Pylontech ondersteunt, bijvoorbeeld van Solis. De Force H3X heeft de omvormer al ingebouwd.'),
 ('Is Pylontech uit te breiden?','Ja. U combineert extra modules of stapelt de toren hoger, binnen de grenzen van het systeem.'),
 ('Is Pylontech geschikt voor 3-fase?','De Force H3X is er in een 1-fase en een 3-fase uitvoering. Bij de andere series hangt het af van de omvormer.')],
rel=[TB,('kennisbank-solis-thuisbatterij','Solis omvormer en thuisbatterij','Hybride omvormer'),SL])

A['thuisbatterij-noodstroom']=dict(
title='Thuisbatterij met noodstroom: hoe werkt het?',
h1='Thuisbatterij met noodstroom: hoe werkt het?',
desc='Kan een thuisbatterij stroom leveren bij een stroomstoring? Wat noodstroom is, wat er in de meterkast nodig is en welke systemen het kunnen.',
focus='thuisbatterij noodstroom',
lead='Valt de stroom uit, dan valt een gewone thuisbatterij ook stil. Dat is een veiligheidseis. Met een noodstroomvoorziening kan de batterij uw huis, of een deel ervan, wel van stroom blijven voorzien. Hier leest u hoe dat werkt.',
secs=[('waarom-niet-standaard','Waarom niet standaard?',P('Bij een storing op het net moet uw installatie direct loskoppelen. Anders zou de batterij stroom terug het net op sturen, terwijl monteurs daar aan het werk kunnen zijn. Een batterij zonder noodstroomfunctie schakelt daarom uit.')),
('hoe-werkt-het','Hoe werkt noodstroom?',P('Een systeem met noodstroom heeft een omschakeling. Valt het net uit, dan koppelt die uw huis los van het net en neemt de batterij het over. Komt de stroom terug, dan schakelt alles automatisch weer om. Bij sommige systemen gaat dat zo snel dat u er niets van merkt.')+ul('Er is een omschakelkast of gateway nodig in of bij de meterkast.','Vaak kiest u een paar belangrijke groepen, zoals de koelkast, verlichting, internet en de cv-pomp.','Het hele huis kan ook, maar dan moet de batterij genoeg vermogen hebben.')),
('welke-systemen','Welke systemen kunnen het?',P('Niet elke thuisbatterij heeft noodstroom. Bij '+L('kennisbank-sigenergy-thuisbatterij','Sigenergy')+' kan het met de Sigen Gateway, bij '+L('kennisbank-enphase-thuisbatterij','Enphase')+' met de IQ System Controller. Ook veel hybride omvormers hebben een noodstroomuitgang. Een stekkerbatterij levert meestal alleen stroom via een eigen stopcontact.')),
('is-het-nodig','Is het nodig?',P('In Nederland valt de stroom gelukkig zelden lang uit. Noodstroom is vooral handig als u thuis werkt, medische apparatuur heeft, op een plek woont waar storingen vaker voorkomen, of gewoon zekerheid wilt. Wij vertellen u vooraf wat het systeem kan en wat het extra vraagt in de meterkast.'))],
faq=[('Werkt een thuisbatterij bij een stroomstoring?','Alleen als het systeem een noodstroomfunctie heeft. Een gewone thuisbatterij schakelt uit bij een storing.'),
 ('Kan een thuisbatterij mijn hele huis van stroom voorzien?','Dat kan, als het systeem genoeg vermogen heeft. Vaak kiest u een paar belangrijke groepen.'),
 ('Wat is er nodig voor noodstroom?','Een batterij of omvormer met noodstroomfunctie en een omschakeling in of bij de meterkast.'),
 ('Heeft een stekkerbatterij noodstroom?','Meestal alleen via een eigen stopcontact op de batterij, niet voor de groepen in huis.')],
rel=[TB,GU,('kennisbank-sigenergy-thuisbatterij','Sigenergy thuisbatterij','Met Sigen Gateway')])

A['thuisbatterij-dynamisch-contract']=dict(
title='Thuisbatterij met een dynamisch energiecontract',
h1='Thuisbatterij en een dynamisch energiecontract',
desc='Met een dynamisch energiecontract laadt uw thuisbatterij als stroom goedkoop is. Hoe slim laden werkt, wat het oplevert en waar u op let.',
focus='thuisbatterij dynamisch contract',
lead='Bij een dynamisch energiecontract verschilt de stroomprijs per uur. Een thuisbatterij kan daar slim op inspelen: laden als stroom goedkoop is, gebruiken als hij duur is. Hier leest u hoe dat werkt en waar u op let.',
secs=[('hoe-werkt-het','Hoe werkt het?',P('De stroomprijs is laag als er veel zon- en windstroom is, bijvoorbeeld op zonnige middagen of winderige nachten. In de ochtend en vroege avond is stroom vaak duur. Een energiebeheersysteem kijkt naar de prijzen van de komende uren en stuurt de batterij: laden op goedkope momenten, ontladen op dure momenten.')),
('met-zonnepanelen','Samen met zonnepanelen',P('Met zonnepanelen werkt het het best. In de zomer slaat u vooral uw eigen zonnestroom op. In de winter, als de panelen weinig leveren, laadt de batterij op goedkope uren van het net. Zo werkt de batterij het hele jaar voor u.')),
('let-op','Waar let u op?',ul('<b>Instellingen.</b> Laat de batterij niet blind handelen. De beste instelling hangt af van uw verbruik en contract.','<b>Dubbele energiebelasting.</b> Laadt u met netstroom en levert u die later terug, dan betaalt u nu nog twee keer energiebelasting. Zelf gebruiken is meestal slimmer. Lees '+L('kennisbank-thuisbatterij-subsidie','meer over energiebelasting')+'.','<b>Verlies bij laden.</b> Bij laden en ontladen gaat een klein deel van de stroom verloren. Het prijsverschil moet groter zijn dan dat verlies.','<b>Vaste kosten.</b> Vergelijk ook de vaste kosten en terugleverkosten van het contract.')),
('wat-wij-doen','Wat wij doen',P('Wij installeren de batterij met een energiebeheersysteem, koppelen het aan de slimme meter en stellen het in op uw situatie. Lees ook '+L('kennisbank-thuisbatterij-terugverdientijd','wanneer een thuisbatterij loont')+'.'))],
faq=[('Heb ik een dynamisch contract nodig voor een thuisbatterij?','Niet per se. Met zonnepanelen werkt een batterij ook met een vast contract. Met een dynamisch contract haalt u er vaak meer uit.'),
 ('Kan mijn thuisbatterij automatisch handelen in stroom?','Ja, met een energiebeheersysteem. Laat het wel goed instellen; terugleveren van netstroom kost nu nog dubbele energiebelasting.'),
 ('Werkt slim laden ook in de winter?','Ja. Dan laadt de batterij op goedkope uren van het net en gebruikt u die stroom op dure uren.')],
rel=[TB,('kennisbank-thuisbatterij-terugverdientijd','Terugverdientijd thuisbatterij','Wanneer loont het?'),('kennisbank-thuisbatterij-zonder-zonnepanelen','Thuisbatterij zonder zonnepanelen','Is dat zinvol?')])

A['thuisbatterij-voor-en-nadelen']=dict(
title='Thuisbatterij: de voor- en nadelen op een rij',
h1='Thuisbatterij: de voor- en nadelen',
desc='Wel of geen thuisbatterij? De voordelen en nadelen eerlijk op een rij, en voor wie een batterij het meest oplevert.',
focus='thuisbatterij voor en nadelen',
lead='Een thuisbatterij klinkt aantrekkelijk, zeker nu salderen stopt. Maar het is ook een flinke investering. Hier zetten wij de voor- en nadelen eerlijk op een rij.',
secs=[('voordelen','De voordelen',ul('U gebruikt meer van uw eigen zonnestroom, ook \'s avonds.','U levert minder terug en betaalt minder terugleverkosten.','Met een dynamisch contract laadt u op goedkope uren.','Met noodstroom heeft u stroom bij een storing, als het systeem dat kan.','U ontlast het stroomnet in uw wijk op drukke momenten.','Modulaire systemen groeien mee met een warmtepomp of elektrische auto.')),
('nadelen','De nadelen',ul('Het is een flinke investering, en er is geen landelijke subsidie.','Of hij loont, hangt sterk af van uw situatie.','Een batterij brengt geen zomerstroom naar de winter.','Bij laden en ontladen gaat een klein deel van de stroom verloren.','De batterij heeft een plek nodig en weegt vaak veel.','Laadt u met netstroom en levert u terug, dan betaalt u nu nog dubbele energiebelasting.')),
('voor-wie','Voor wie is het interessant?',P('Vooral voor huishoudens met veel zonnepanelen die overdag weinig thuis zijn, terugleverkosten betalen of een dynamisch contract hebben. Minder interessant als u weinig teruglevert of overdag veel thuis bent. Lees '+L('kennisbank-thuisbatterij-terugverdientijd','hoe u de terugverdientijd uitrekent')+'.')),
('ons-advies','Ons advies',P('Kijk niet alleen naar de prijs, maar ook naar het formaat, de garantie, de installatie en of u later kunt uitbreiden. Wij rekenen het vooraf eerlijk voor u uit, en zeggen het ook als een batterij voor u (nog) niet loont.'))],
faq=[('Thuisbatterij: wel of niet doen?','Doe het als u veel teruglevert, \'s avonds veel verbruikt of slim wilt laden. Twijfelt u, laat het dan eerst doorrekenen.'),
 ('Wat is het grootste nadeel van een thuisbatterij?','De investering. Of die loont, hangt sterk af van uw verbruik, zonnepanelen en contract.'),
 ('Is een thuisbatterij veilig?','Met LFP-cellen, een goede plek en een installatie volgens de voorschriften wel. Lees waar u een thuisbatterij plaatst.')],
rel=[TB,('kennisbank-thuisbatterij-terugverdientijd','Terugverdientijd thuisbatterij','Wanneer loont het?'),('kennisbank-thuisbatterij-waar-plaatsen','Waar plaatst u een thuisbatterij?','Plek en veiligheid')])

A['thuisbatterij-met-zonnepanelen']=dict(
title='Thuisbatterij bij zonnepanelen: AC, DC of hybride?',
h1='Thuisbatterij bij zonnepanelen: hoe sluit u hem aan?',
desc='Een thuisbatterij bij bestaande of nieuwe zonnepanelen: AC-gekoppeld, DC-gekoppeld of met een hybride omvormer. Wat past bij uw situatie?',
focus='thuisbatterij zonnepanelen',
lead='De meeste thuisbatterijen komen bij zonnepanelen. Hoe de batterij wordt aangesloten, hangt af van uw panelen en omvormer. Hier leest u de drie manieren en wat bij u past.',
secs=[('ac','AC-gekoppeld: naast uw bestaande omvormer',P('De batterij krijgt een eigen omvormer en wordt aangesloten op het stroomnet in huis, naast de omvormer van uw zonnepanelen. Uw bestaande installatie blijft zoals hij is. Dit is vaak het eenvoudigst als u al zonnepanelen heeft met een goed werkende omvormer.')),
('hybride','Hybride omvormer: alles in één',P('Een hybride omvormer zet de stroom van de zonnepanelen én van de batterij om. Dat is efficiënter, omdat zonnestroom direct in de batterij gaat zonder extra omzetting. Logisch bij nieuwe zonnepanelen, of als uw oude omvormer toch aan vervanging toe is. Voorbeelden zijn '+L('kennisbank-solis-thuisbatterij','Solis')+' en alles-in-één-systemen zoals '+L('kennisbank-sigenergy-thuisbatterij','Sigenergy')+'.')),
('micro','Met micro-omvormers',P('Heeft u micro-omvormers onder elk paneel, zoals bij Enphase, dan is een AC-gekoppelde batterij van hetzelfde merk vaak het handigst. Lees over de '+L('kennisbank-enphase-thuisbatterij','Enphase IQ Battery')+'.')),
('meterkast','En de meterkast?',P('Hoe u ook kiest: de batterij krijgt een eigen groep met de juiste beveiliging in de groepenkast. Is de kast vol of oud, dan '+L('groepenkast-uitbreiden','breiden wij hem uit')+'. Bij een batterij met veel vermogen kan '+L('3-fase-aansluiting','een 3-fase aansluiting')+' nodig zijn. Lees ook '+L('kennisbank-zonnepanelen-groepenkast','zonnepanelen en de groepenkast')+'.'))],
faq=[('Kan ik een thuisbatterij bij mijn bestaande zonnepanelen plaatsen?','Ja. Meestal met een AC-gekoppelde batterij, zodat uw bestaande omvormer kan blijven.'),
 ('Wat is een hybride omvormer?','Een omvormer die de stroom van zonnepanelen én van een batterij omzet. Handig bij nieuwe panelen of als uw oude omvormer vervangen moet worden.'),
 ('Wat is beter: AC of DC gekoppeld?','DC via een hybride omvormer is iets efficiënter, AC is eenvoudiger bij bestaande panelen. Wat beter is, hangt af van uw situatie.')],
rel=[TB,('kennisbank-zonnepanelen-groepenkast','Zonnepanelen en de groepenkast','Wat is er nodig?'),SL])

A['thuisbatterij-zelf-installeren']=dict(
title='Thuisbatterij zelf installeren: mag dat en is het slim?',
h1='Thuisbatterij zelf installeren: mag dat?',
desc='Mag u een thuisbatterij zelf installeren? Wat wel en niet kan, waarom een vakman verstandig is voor veiligheid, garantie en verzekering.',
focus='thuisbatterij zelf installeren',
lead='Het is niet verboden om zelf een thuisbatterij aan te sluiten. Toch is het voor een vaste thuisbatterij af te raden. Hier leest u waarom, en wat u zelf wel kunt doen.',
secs=[('mag-het','Mag het?',P('Er is geen wet die zegt dat alleen een erkend installateur een thuisbatterij mag aansluiten. Wel moet de installatie veilig zijn en voldoen aan NEN 1010, de norm voor elektrische installaties in woningen. En de batterij moet u aanmelden bij Energieleveren.nl.')),
('waarom-vakman','Waarom toch een vakman?',ul('<b>Veiligheid.</b> Een batterij levert veel stroom. Een verkeerde beveiliging of te dunne kabel kan brand veroorzaken.','<b>Garantie.</b> Veel fabrikanten eisen dat een gecertificeerde installateur het systeem in gebruik neemt. Bij Enphase is dat bijvoorbeeld een voorwaarde.','<b>Verzekering.</b> Uw verzekeraar kan vragen hoe en door wie de batterij is geïnstalleerd.','<b>De meterkast.</b> Er is een eigen groep met de juiste aardlekbeveiliging nodig. Werken in de groepenkast is niet zonder risico.')),
('wat-wel','Wat kunt u zelf wel doen?',ul('Een '+L('kennisbank-stekkerbatterij-of-thuisbatterij','stekkerbatterij')+' zelf neerzetten en aansluiten, op een geschikte groep.','De batterij zelf '+L('kennisbank-thuisbatterij-aanmelden','aanmelden bij Energieleveren.nl')+'.','Uw verbruik en teruglevering bijhouden, zodat u weet welk formaat past.')),
('wat-wij-doen','Wat wij doen',P('Wij plaatsen de batterij, leggen een eigen groep aan en sluiten alles aan volgens de voorschriften van de fabrikant en NEN 1010. U krijgt een vaste prijs vooraf en betaalt pas na de installatie.'))],
faq=[('Mag ik een thuisbatterij zelf installeren?','Het is niet verboden, maar de installatie moet veilig zijn en voldoen aan NEN 1010. Voor een vaste thuisbatterij is een vakman verstandig.'),
 ('Vervalt de garantie als ik zelf installeer?','Dat kan. Veel fabrikanten eisen dat een gecertificeerde installateur het systeem in gebruik neemt.'),
 ('Mag ik een stekkerbatterij zelf aansluiten?','Ja. Let wel op de groep waarop hij zit en meld hem aan bij Energieleveren.nl.')],
rel=[TB,GU,('kennisbank-thuisbatterij-aanmelden','Thuisbatterij aanmelden','Bij Energieleveren.nl')])

A['terugleverkosten-2027']=dict(
title='Terugleverkosten en terugleververgoeding vanaf 2027',
h1='Terugleverkosten en terugleververgoeding vanaf 2027',
desc='Wat verandert er per 1 januari 2027 voor uw teruggeleverde stroom? De minimale terugleververgoeding, terugleverkosten en wat een thuisbatterij doet.',
focus='terugleverkosten 2027',
lead='Per 1 januari 2027 stopt salderen. Voor stroom die u teruglevert, krijgt u dan een terugleververgoeding en betaalt u mogelijk terugleverkosten. Hier leest u hoe dat werkt en wat u eraan kunt doen.',
secs=[('wat-verandert','Wat verandert er?',P('Tot en met 2026 strepen uw teruglevering en uw verbruik tegen elkaar weg. Vanaf 2027 kan dat niet meer. U betaalt voor alle stroom die u van het net haalt, en u krijgt een vergoeding voor alle stroom die u teruglevert.')),
('vergoeding','De terugleververgoeding',P('De wet zegt dat de terugleververgoeding tot 1 januari 2030 minimaal 50% van het kale leveringstarief moet zijn. Dat is de stroomprijs zonder belastingen. Bij een dynamisch contract volgt de vergoeding meestal de marktprijs. In alle gevallen krijgt u minder voor teruggeleverde stroom dan u betaalt voor stroom van het net.')),
('kosten','Terugleverkosten',P('Veel leveranciers rekenen kosten voor stroom die u teruglevert. Vanaf 2027 moeten zij die kosten per kWh duidelijk op de factuur zetten. Zo ziet u wat teruglevering u netto oplevert: de vergoeding min de kosten. Vergelijk dat goed bij het kiezen van een contract.')),
('wat-kunt-u-doen','Wat kunt u doen?',ul('Gebruik stroom op zonnige uren: zet de wasmachine, vaatwasser of laadpaal overdag aan.','Kies een contract met een goede terugleververgoeding en lage terugleverkosten.','Sla uw overschot op in een '+L('thuisbatterij','thuisbatterij')+', zodat u minder teruglevert.')+P('Lees ook '+L('kennisbank-salderen-stopt-thuisbatterij','salderen stopt in 2027')+' en '+L('kennisbank-thuisbatterij-terugverdientijd','wanneer een thuisbatterij loont')+'.'))],
faq=[('Hoe hoog is de terugleververgoeding vanaf 2027?','Tot 1 januari 2030 minimaal 50% van het kale leveringstarief. Bij een dynamisch contract volgt de vergoeding meestal de marktprijs.'),
 ('Wat zijn terugleverkosten?','Kosten die een energieleverancier rekent voor stroom die u teruglevert. Vanaf 2027 staan die per kWh op de factuur.'),
 ('Helpt een thuisbatterij tegen terugleverkosten?','Ja. Met een batterij levert u minder terug, dus betaalt u minder terugleverkosten.')],
rel=[TB,('kennisbank-salderen-stopt-thuisbatterij','Salderen stopt in 2027','Wat betekent dat voor u?'),('kennisbank-thuisbatterij-dynamisch-contract','Thuisbatterij en dynamisch contract','Slim laden')])

A['subsidie-thuisbatterij-amersfoort-utrecht']=dict(
title='Subsidie thuisbatterij Amersfoort en provincie Utrecht',
h1='Subsidie voor een thuisbatterij in Amersfoort en de provincie Utrecht',
desc='Is er subsidie voor een thuisbatterij in Amersfoort, Utrecht of de omliggende gemeenten? Wat er is, welke leningen er zijn en waar u kijkt.',
focus='subsidie thuisbatterij amersfoort',
lead='Woont u in Amersfoort of elders in de provincie Utrecht en zoekt u subsidie voor een thuisbatterij? Hier leest u wat er op dit moment wel en niet is, en welke andere routes er zijn.',
secs=[('amersfoort','Gemeente Amersfoort',P('De gemeente Amersfoort heeft op dit moment, voor zover bekend, geen directe subsidie voor de aanschaf van een thuisbatterij. Wel heeft Amersfoort de Duurzaam Wonen Lening, een lening voor eigenaar-bewoners om hun woning te verduurzamen. Kijk op de website van de gemeente of een thuisbatterij daaronder valt en welke voorwaarden gelden.')),
('provincie','Provincie Utrecht',P('De provincie Utrecht heeft een subsidieregeling voor de energietransitie, maar die is vooral bedoeld voor projecten en initiatieven, zoals energiecoöperaties en collectieve energiehubs. Voor een losse thuisbatterij van een particulier is er bij de provincie geen regeling zoals Flevoland die in 2026 had.')),
('omliggend','Leusden, Soest, Zeist en andere gemeenten',P('Elke gemeente maakt eigen keuzes. Sommige gemeenten hebben een duurzaamheidslening of een klimaatfonds. Zoek op de website van uw gemeente naar "duurzaamheidslening" of "subsidie duurzaam wonen", of vraag het na bij het energieloket van uw gemeente.')),
('lening','Landelijke lening',P('Via het Nationaal Warmtefonds kunnen eigenaar-bewoners een Energiebespaarlening afsluiten. In sommige gevallen valt een thuisbatterij daaronder, bijvoorbeeld als u ook zonnepanelen heeft of laat plaatsen. Kijk bij het Warmtefonds wat voor u geldt.')),
('ons-advies','Ons advies',P('Wacht niet op subsidie die er misschien niet komt, maar reken uit of een batterij voor u loont. Wij kijken bij de offerte mee of er een regeling of lening voor u is. Lees ook '+L('kennisbank-thuisbatterij-subsidie','subsidie, btw en energiebelasting')+' en '+L('thuisbatterij-amersfoort','thuisbatterij in Amersfoort')+'.'))],
faq=[('Is er subsidie voor een thuisbatterij in Amersfoort?','Voor zover bekend heeft de gemeente Amersfoort geen directe subsidie voor een thuisbatterij. Wel is er de Duurzaam Wonen Lening; kijk bij de gemeente of een batterij daaronder valt.'),
 ('Heeft de provincie Utrecht subsidie voor een thuisbatterij?','Niet voor particulieren. De provinciale regeling is vooral voor projecten en collectieve initiatieven.'),
 ('Kan ik een thuisbatterij financieren met een lening?','Soms wel, bijvoorbeeld via een gemeentelijke duurzaamheidslening of de Energiebespaarlening van het Nationaal Warmtefonds.'),
 ('Wie kan mij helpen in Amersfoort?','Wij, Van Asch Elektrotechniek aan het Bitterkruid in Amersfoort. Wij adviseren, installeren en kijken mee naar regelingen.')],
rel=[TBA,TB,('kennisbank-thuisbatterij-subsidie','Subsidie thuisbatterij','Landelijk, btw en energiebelasting')])

# ---------- plaatspagina's thuisbatterij ----------
def nb(N,b): return f'In {N} is {b} de netbeheerder.'
T={
'utrecht':dict(N='Utrecht',nb='Stedin',lead='Een thuisbatterij in Utrecht laten plaatsen? Vanuit Amersfoort zijn wij snel in alle wijken van Utrecht, van Leidsche Rijn en Vleuten-De Meern tot Zuid, Oost en de binnenstad.',
 wijken=[('Leidsche Rijn en Vleuten-De Meern','Veel woningen zijn na 2000 gebouwd en hebben vaak al een 3-fase aansluiting. Daar past een batterij met meer vermogen meestal goed. Wij leggen een eigen groep aan en sluiten de batterij aan op uw zonnepanelen.'),
 ('Oudere wijken','In wijken als Lombok, Zuilen en Oost is de meterkast vaak klein en de groepenkast oud. Dan breiden wij de kast eerst uit of vervangen wij hem, zodat de batterij veilig kan worden aangesloten.'),
 ('Appartementen','Woont u in een appartement, dan is de ruimte beperkt en heeft de VvE soms regels. Een compacte batterij of een stekkerbatterij op een eigen groep kan dan een oplossing zijn. Wij denken mee.')],
 extra='Het stroomnet in de provincie Utrecht raakt op drukke momenten vol. Een thuisbatterij helpt uw eigen zonnestroom zelf te gebruiken, in plaats van die op de drukste momenten terug te leveren.'),
'leusden':dict(N='Leusden',nb='Stedin',lead='Een thuisbatterij in Leusden? Leusden grenst aan Amersfoort, waar wij gevestigd zijn. Wij zijn snel ter plaatse in Leusden-Centrum, Leusden-Zuid, Achterveld en Stoutenburg.',
 wijken=[('Leusden-Zuid en Centrum','Hier staan veel eengezinswoningen met zonnepanelen op het dak. De groepenkast is vaak nog origineel. Wij kijken of er ruimte is voor een eigen groep voor de batterij, en breiden de kast zo nodig uit.'),
 ('Achterveld en Stoutenburg','Rond vrijstaande woningen en boerderijen is vaak meer ruimte voor een batterij, bijvoorbeeld in een schuur of garage. Wij kijken of die plek droog, vorstvrij en goed bereikbaar is.'),
 ('Nieuwbouw','In nieuwere woningen is meestal een 3-fase aansluiting aanwezig. Dan past ook een batterij met meer vermogen, bijvoorbeeld als u een warmtepomp of laadpaal heeft.')],
 extra='Leusden heeft veel woningen met zonnepanelen. Nu salderen stopt, levert teruggeleverde stroom minder op. Een thuisbatterij helpt u meer van uw eigen stroom te gebruiken.'),
'soest':dict(N='Soest',nb='Stedin',lead='Een thuisbatterij in Soest of Soesterberg? Vanuit Amersfoort zijn wij er snel. Wij adviseren het juiste formaat en sluiten de batterij veilig aan op uw groepenkast en zonnepanelen.',
 wijken=[('Soest-Zuid, Overhees en Klaarwater','Veel woningen uit de jaren 60 tot 90 met een groepenkast die nog uit de bouwtijd stamt. Voor een batterij is vaak een extra groep nodig; wij breiden de kast uit of vervangen hem.'),
 ('Soesterberg','In de nieuwere wijken van Soesterberg is meestal een moderne meterkast. Daar is een batterij vaak eenvoudig aan te sluiten.'),
 ('Vrijstaande woningen','Rond de bossen en hei van Soest staan veel vrijstaande huizen met een garage of schuur. Dat is vaak een goede plek voor de batterij.')],
 extra='In Soest is de netbeheerder Stedin. Wilt u een batterij met veel vermogen en heeft u nog 1-fase, dan regelen wij de aanvraag voor 3-fase bij Stedin.'),
'zeist':dict(N='Zeist',nb='Stedin',lead='Een thuisbatterij in Zeist, Den Dolder, Huis ter Heide of Austerlitz? Vanuit Amersfoort zijn wij snel ter plaatse. Wij regelen advies, levering en installatie.',
 wijken=[('Kerckebosch en nieuwbouw','In de nieuwere wijken is de meterkast meestal modern en vaak 3-fase. Een batterij met meer vermogen past dan goed.'),
 ('Villawijken en oudere woningen','Rond het centrum en in de villawijken is de installatie vaak in delen uitgebreid. Wij meten eerst door en zorgen dat de groepenkast klaar is voor een batterij.'),
 ('Den Dolder, Huis ter Heide en Austerlitz','Rond vrijstaande woningen kijken wij samen naar de beste plek voor de batterij, bijvoorbeeld de garage of berging.')],
 extra='In Zeist is Stedin de netbeheerder. Ook hier raakt het stroomnet op drukke momenten vol; een batterij helpt uw eigen zonnestroom zelf te gebruiken.'),
'veenendaal':dict(N='Veenendaal',nb='Stedin (in het oosten deels Liander)',lead='Een thuisbatterij in Veenendaal? Vanuit Amersfoort zijn wij snel in Veenendaal. Wij adviseren eerlijk over formaat en merk en sluiten de batterij veilig aan.',
 wijken=[('Veenendaal-Oost en Dragonder','In de nieuwere wijken is een moderne meterkast, vaak met 3-fase. Dan is een batterij met meer vermogen goed mogelijk.'),
 ('Oudere wijken','In wijken als het Franse Gat, West en Petenbos is de groepenkast vaak ouder. Wij maken eerst ruimte voor een eigen groep voor de batterij.'),
 ('Bedrijven','Ook voor bedrijfspanden in Veenendaal installeren wij energieopslag, bijvoorbeeld om zonnestroom op het dak beter te benutten.')],
 extra='In Veenendaal is Stedin meestal de netbeheerder; in het oosten deels Liander. Op mijnaansluiting.nl ziet u het voor uw adres. Wij regelen een eventuele aanvraag voor u.'),
'nijkerk':dict(N='Nijkerk',nb='Liander',lead='Een thuisbatterij in Nijkerk of Hoevelaken? Nijkerk ligt vlak bij Amersfoort. Wij zijn er snel en regelen advies, levering en installatie.',
 wijken=[('Corlaer en nieuwbouw','In de nieuwere wijken is de meterkast meestal modern. Een batterij is daar vaak eenvoudig aan te sluiten, eventueel met meer vermogen op 3-fase.'),
 ('Het centrum en oudere wijken','In oudere woningen is de groepenkast vaak vol. Wij breiden hem uit of vervangen hem, zodat de batterij een eigen groep krijgt.'),
 ('Hoevelaken en het buitengebied','Rond vrijstaande woningen en boerderijen is vaak ruimte in een schuur of garage. Wij kijken of die plek geschikt is.')],
 extra='Nijkerk ligt in Gelderland; de netbeheerder is hier Liander, niet Stedin. Wij weten hoe een aanvraag voor 3-fase bij Liander loopt en regelen het voor u.'),
'baarn':dict(N='Baarn',nb='Stedin',lead='Een thuisbatterij in Baarn of Lage Vuursche? Baarn ligt naast Amersfoort. Wij zijn snel ter plaatse en sluiten uw batterij veilig aan op groepenkast en zonnepanelen.',
 wijken=[('Villa\'s en karakteristieke woningen','In oudere en grote woningen is de installatie vaak in stukken uitgebreid. Wij meten eerst door en maken de groepenkast klaar voor een batterij.'),
 ('Baarn-Noord en Eemdal','Veel eengezinswoningen met zonnepanelen en een groepenkast uit de bouwtijd. Voor een batterij breiden wij de kast meestal uit.'),
 ('Lage Vuursche en buitengebied','Rond vrijstaande huizen is vaak een geschikte plek in een garage of schuur. Wij kijken naar bereikbaarheid en temperatuur.')],
 extra='In Baarn is Stedin de netbeheerder. Heeft u voor een batterij met veel vermogen 3-fase nodig, dan helpen wij met de aanvraag.'),
'hilversum':dict(N='Hilversum',nb='Liander',lead='Een thuisbatterij in Hilversum? Vanuit Amersfoort zijn wij snel in Hilversum, van Trompenberg en de Hilversumse Meent tot Kerkelanden.',
 wijken=[('Villawijken','In de grote, oudere woningen van Trompenberg en Boomberg is vaak ruimte voor een batterij, maar de installatie is ook vaak verouderd. Wij meten door en maken de kast klaar.'),
 ('Kerkelanden en de Hilversumse Meent','Hier gaat het vaak om een extra groep in de groepenkast en een goede plek in de berging of garage.'),
 ('Appartementen en VvE\'s','Voor appartementen kijken wij naar compacte oplossingen en de regels van de VvE.')],
 extra='Hilversum ligt in Noord-Holland; de netbeheerder is hier Liander. Wij weten hoe een aanvraag bij Liander loopt en regelen het voor u.'),
}
