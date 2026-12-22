"""Inhoud Amersfoort-landingspagina's (21 dec). Alleen feiten die al op de site staan of algemeen bekend zijn
(Stedin netbeheerder, wijken en bouwperiodes bij benadering). Geen prijzen, geen nieuwe garanties of reactietijden."""

# Volgorde = volgorde in de 'Ook in Amersfoort'-chips
AMS = [
 ('', 'Elektricien Amersfoort'),
 ('groepenkast-vervangen-amersfoort', 'Groepenkast vervangen'),
 ('elektra-aanleggen-amersfoort', 'Elektra aanleggen'),
 ('krachtstroom-amersfoort', 'Krachtstroom'),
 ('inductiekookplaat-aansluiten-amersfoort', 'Inductie aansluiten'),
 ('warmtepomp-aansluiten-amersfoort', 'Warmtepomp aansluiten'),
 ('keuken-voorbereiden-amersfoort', 'Keuken voorbereiden'),
 ('spoed-elektricien-amersfoort', 'Spoed elektricien'),
 ('elektricien-bedrijven-amersfoort', 'Elektricien voor bedrijven'),
 ('nen-3140-inspectie-amersfoort', 'NEN 3140-inspectie'),
 ('thuisbatterij-amersfoort', 'Thuisbatterij'),
]

# Google-zoekresultaat: titel <= 60 tekens, één scheidingsteken; omschrijving 120-155 tekens
META = {
 '': ('Elektricien Amersfoort met 24/7 storingsdienst | Van Asch',
      'Elektricien Amersfoort nodig? Van Asch Elektrotechniek: groepenkast, elektra, keuken en bedrijfspand. Vaste prijs vooraf en een 24/7 storingsdienst.'),
 'groepenkast-vervangen-amersfoort': ('Groepenkast of meterkast vervangen Amersfoort | Van Asch',
      'Groepenkast of meterkast vervangen Amersfoort? Meestal in één dag klaar, volgens NEN 1010 en met een vaste prijs vooraf. Stuur een foto voor een prijs.'),
 'elektra-aanleggen-amersfoort': ('Elektra aanleggen Amersfoort, ook bij verbouwing | Van Asch',
      'Elektra aanleggen Amersfoort: bij een verbouwing, aanbouw, zolder of oude bedrading. Eigen monteurs, volgens NEN 1010 en een vaste prijs vooraf.'),
 'krachtstroom-amersfoort': ('Krachtstroom aanleggen Amersfoort: 3-fase | Van Asch',
      'Krachtstroom aanleggen Amersfoort voor inductie, warmtepomp of werkplaats? Wij maken uw groepenkast 3-fase klaar en stemmen af met Stedin.'),
 'spoed-elektricien-amersfoort': ('Spoed elektricien Amersfoort bij storing elektra | Van Asch',
      'Storing elektra in Amersfoort? Spoed elektricien Amersfoort 24/7 via 033 202 24 55. Stroom uit, aardlek of brandlucht: lees wat u zelf kunt doen.'),
 'elektricien-bedrijven-amersfoort': ('Elektricien voor bedrijven Amersfoort | Van Asch',
      'Elektricien voor bedrijven Amersfoort: aanleg, onderhoud, NEN 3140-inspectie en storingen in bedrijfspanden, winkels en kantoren. Vaste prijs vooraf.'),
 'keuken-voorbereiden-amersfoort': ('Keuken voorbereiden Amersfoort: elektra en water | Van Asch',
      'Keuken voorbereiden Amersfoort: wij leggen groepen, perilex, water en afvoer aan volgens het leidingschema van uw keukenzaak. Eén partij, vaste prijs.'),
 'thuisbatterij-amersfoort': ('Thuisbatterij Amersfoort: lokale installateur | Van Asch', None),
}

ICON = {}

# ---------- extra secties voor bestaande pagina's: (id, label, titel, [alinea's of ('ul', [...])]) ----------
EXTRA = {
'groepenkast-vervangen-amersfoort': [
 ('groepenkast-vervangen-per-wijk', 'Werkgebied', 'Groepenkast vervangen in uw wijk in Amersfoort', [
  'Welke kast u heeft, hangt vaak af van het bouwjaar van uw huis. In Amersfoort zien wij steeds hetzelfde beeld per wijk:',
  ('ul', ['<b>Binnenstad, Bergkwartier en Leusderkwartier.</b> Oudere huizen, soms nog met draaistoppen, een houten plank of geen aarding. Hier vervangen wij de kast en kijken wij ook naar de bedrading.',
          '<b>Soesterkwartier, Rustenburg, Randenbroek en Liendert.</b> Veel huizen uit de jaren dertig tot zeventig. Vaak te weinig groepen en geen aardlekschakelaar per groep.',
          '<b>Schothorst, Zielhorst en Schuilenburg.</b> Kasten uit de jaren zeventig en tachtig met twee aardlekschakelaars. Een nieuwe kast met een aardlekautomaat per groep voorkomt dat de halve woning uitvalt.',
          '<b>Kattenbroek, Nieuwland en Vathorst.</b> Nieuwere kasten, maar vaak vol. Voor inductie, een warmtepomp of thuisbatterij is uitbreiden of een grotere kast nodig.',
          '<b>Hoogland en Hooglanderveen.</b> Van dorpswoningen tot nieuwbouw: wij bekijken per huis wat er nodig is.']),
 ]),
 ('hoe-lang-zonder-stroom', 'Op de dag zelf', 'Hoe lang zit u zonder stroom?', [
  'Op de afgesproken dag schakelen wij de stroom uit en vervangen wij de kast. U zit een deel van de dag zonder stroom. Meestal is alles in één werkdag klaar, zodat u \'s avonds weer licht, verwarming en internet heeft.',
  'Tip: laat de koelkast en vriezer dicht en zet een laptop of telefoon van tevoren aan de lader. Werkt u thuis? Plan de vervanging dan op een dag dat u niet hoeft te bellen of te vergaderen.',
 ]),
 ('oude-meterkast-amersfoort', 'Regels en veiligheid', 'Draaistoppen, geen aarding of asbest in de meterkast', [
  'In oudere Amersfoortse huizen vinden wij nog draaistoppen, kasten zonder aardlekschakelaar en soms een plaat waar asbest in kan zitten. Ziet u een grijze, harde plaat achter de oude kast? Haal hem dan niet zelf weg. Wij vertellen u wat er nodig is voordat wij beginnen.',
  'Heeft uw huis geen aarding, dan leggen wij die aan, bijvoorbeeld met een aardpen. Zonder aarding werkt een aardlekschakelaar minder goed en bent u minder beschermd.',
 ]),
 ('uitbreiden-of-vervangen', 'Advies', 'Uitbreiden of vervangen?', [
  'Is uw kast nog goed maar vol, dan kan uitbreiden genoeg zijn: een extra groep voor de kookplaat, de wasdroger of de laadpaal. Is de kast oud, zonder aardlekschakelaar per groep of met losse stoppen, dan is vervangen verstandiger.',
  'Wij geven eerlijk advies. Stuur een foto van uw open meterkast mee met uw aanvraag, dan zeggen wij vaak al wat het beste past en wat het kost.',
 ]),
],
'elektra-aanleggen-amersfoort': [
 ('elektra-per-woningtype', 'Werkgebied', 'Elektra aanleggen in elk type Amersfoorts huis', [
  'Een jaren-dertigwoning in het Soesterkwartier vraagt om ander werk dan een nieuwbouwhuis in Vathorst. Daarom kijken wij eerst hoe uw huis is gebouwd.',
  ('ul', ['<b>Vooroorlogse huizen.</b> Houten vloeren en steenachtige muren. Leidingen gaan vaak via de kruipruimte of onder de vloer. Oude draden zonder aarding vervangen wij meteen.',
          '<b>Huizen uit de jaren vijftig tot tachtig.</b> Betonvloeren en dunne buizen. Bij een verbouwing trekken wij nieuwe draden door bestaande buizen waar dat kan, en frezen wij alleen waar het moet.',
          '<b>Nieuwbouw in Vathorst, Nieuwland en Hoogland.</b> Meestal genoeg buizen, maar te weinig stopcontacten op de plekken waar u ze nodig heeft. Wij breiden uit zonder veel breekwerk.']),
 ]),
 ('werken-in-bewoond-huis', 'Werkwijze', 'Werken in een bewoond huis', [
  'Woont u in het huis terwijl wij werken? Dan spreken wij per dag af welke ruimtes wij doen en wanneer de stroom eraf moet. Wij dekken vloeren af, werken met stofafzuiging bij het frezen en ruimen elke dag op.',
  'Na het werk krijgt u een groepenschema in de meterkast, zodat u weet welke groep bij welke ruimte hoort.',
 ]),
 ('elektra-en-verduurzamen', 'Advies', 'Meteen klaar voor inductie, warmtepomp en laadpaal', [
  'Gaat u verbouwen, denk dan ook aan later. Leg bij een nieuwe keuken meteen een kookgroep aan, en houd ruimte in de groepenkast voor een warmtepomp, thuisbatterij of laadpaal. Later bijleggen kost meestal meer.',
  'Wij kijken met u naar de aansluiting van Stedin: is 1-fase genoeg, of is 3-fase slimmer voor wat u van plan bent?',
 ]),
],
'krachtstroom-amersfoort': [
 ('netcongestie-amersfoort', 'Werkgebied', 'Vol stroomnet in Amersfoort: wat betekent dat voor u?', [
  'In de regio Amersfoort is het stroomnet op veel plekken druk. Voor woningen kunt u een 3-fase aansluiting meestal gewoon aanvragen bij Stedin. Voor bedrijven die veel extra vermogen willen, kan er een wachttijd zijn.',
  'Daarom kijken wij altijd eerst of u met slimmer verdelen al genoeg heeft. Een goed verdeelde groepenkast, een laadpaal die zijn vermogen aanpast of een thuisbatterij die pieken opvangt, kan een zwaardere aansluiting soms overbodig maken.',
 ]),
 ('van-perilex-naar-3-fase', 'Uitleg', 'Van perilex naar 3-fase', [
  'Veel keukens hebben een perilex-aansluiting op twee fasen, ook in huizen met 1-fase. Krachtstroom is iets anders: dan komt de hele aansluiting op drie fasen binnen.',
  'Stapt u over op 3-fase, dan sluiten wij de kookplaat opnieuw aan, verdelen wij de groepen over de fasen en controleren wij of alles in balans is.',
 ]),
 ('krachtstroom-laadpaal', 'Advies', 'Krachtstroom voor een laadpaal', [
  'Met 3-fase laadt een elektrische auto sneller, als de auto dat ondersteunt. Voor de laadpaal zelf werken wij samen met ons zusterbedrijf Laadpuntsnel. Wij zorgen dat de groepenkast er klaar voor is.',
 ]),
],
'spoed-elektricien-amersfoort': [
 ('stroom-uit-straat-of-huis', 'Eerst kijken', 'Stroom uit in de straat of alleen bij u?', [
  'Kijk eerst of de buren ook geen stroom hebben. Is de stroom in de hele straat of wijk uit, dan ligt de storing bij het net. Bel dan het landelijke storingsnummer 0800 9009; u wordt doorverbonden met Stedin.',
  'Hebben de buren wel stroom, dan zit het probleem bij u in huis. Kijk in de meterkast welke schakelaar naar beneden staat. Lukt het niet om hem omhoog te zetten, of slaat hij meteen weer af, bel ons dan.',
 ]),
 ('na-sluitingstijd', 'Bereikbaarheid', 'Na sluitingstijd bellen', [
  'Belt u buiten kantooruren naar 033 202 24 55? Blijf dan na het bandje aan de lijn. U wordt doorverbonden met onze storingsdienst.',
  'Vertel ons aan de telefoon wat er aan de hand is: welke groep uitvalt, of u brandlucht ruikt en of er water bij de elektra is gekomen. Dan weten wij wat wij moeten meenemen.',
 ]),
 ('storingen-amersfoortse-woningen', 'Veel gezien', 'Storingen die wij in Amersfoort vaak zien', [
  ('ul', ['<b>Aardlek slaat af bij regen.</b> Vaak door vocht in buitenverlichting, een tuinstopcontact of een kabel naar de schuur.',
          '<b>Groep valt uit bij koken.</b> De kookplaat, oven en vaatwasser staan op één groep. Een eigen groep lost het op.',
          '<b>Hoofdzekering slaat af.</b> Te veel verbruik tegelijk, bijvoorbeeld een warmtepomp, inductie en een laadpaal.',
          '<b>Brandlucht of warme stekker.</b> Zet de groep uit en bel direct. Ga niet zelf zoeken.']),
 ]),
],
'elektricien-bedrijven-amersfoort': [
 ('bedrijventerreinen-amersfoort', 'Werkgebied', 'Op bedrijventerreinen in heel Amersfoort', [
  'Wij werken voor bedrijven op De Hoef, De Isselt, Calveen en in Vathorst, en ook in winkels en kantoren in de binnenstad. Van een kleine unit tot een bedrijfspand met meerdere huurders.',
  'Omdat wij in Amersfoort zitten, zijn wij snel bij u. Dat scheelt bij een storing en bij onderhoud dat buiten werktijd moet gebeuren.',
 ]),
 ('netcongestie-bedrijven', 'Advies', 'Meer vermogen nodig? Eerst slimmer verdelen', [
  'Wilt u meer vermogen voor machines, laadpalen of een warmtepomp, dan kan een zwaardere aansluiting bij Stedin in de regio Amersfoort tijd kosten. Wij kijken eerst wat er met uw huidige aansluiting kan.',
  'Denk aan het verdelen van groepen, laadpalen die samen binnen een grens blijven en een batterij die pieken opvangt. Zo kunt u vaak verder zonder te wachten.',
 ]),
 ('huurwissel-opleveren', 'Vastgoed', 'Huurwissel en oplevering', [
  'Komt er een nieuwe huurder, dan passen wij de installatie aan: extra groepen, stopcontacten, verlichting of een tussenmeter. Bij oplevering krijgt u een actueel groepenschema.',
  'Moet de installatie aantoonbaar veilig zijn, dan voeren wij een NEN 3140-inspectie uit en leggen wij de bevindingen vast in een rapport.',
 ]),
],
'keuken-voorbereiden-amersfoort': [
 ('van-gas-naar-inductie-amersfoort', 'Advies', 'Van gas naar inductie in Amersfoort', [
  'Stapt u bij de nieuwe keuken over van gas naar inductie, dan leggen wij een kookgroep en perilex-aansluiting aan. De gasleiding naar het fornuis sluiten wij veilig af. Wilt u helemaal van het gas af, dan vraagt u bij Stedin aan dat de gasaansluiting wordt verwijderd.',
 ]),
 ('oudere-keuken-amersfoort', 'Werkgebied', 'Een nieuwe keuken in een ouder huis', [
  'In vooroorlogse huizen en huizen uit de jaren zestig en zeventig is de groepenkast vaak te klein voor een moderne keuken. Wij kijken dan meteen of de kast moet worden uitgebreid of vervangen, zodat alles in één keer klaar is voor de montage.',
 ]),
],
'': [],
}

FAQ_EXTRA = {
'groepenkast-vervangen-amersfoort': [
 ('Heb ik een vergunning nodig om de groepenkast te vervangen?', 'Nee, voor het vervangen van een groepenkast in een bestaande woning is geen vergunning nodig. Het werk moet wel volgens NEN 1010 gebeuren.'),
 ('Moet Stedin erbij komen?', 'Alleen als de aansluiting zwaarder moet of de meter verplaatst wordt. Voor alleen een nieuwe groepenkast is dat niet nodig.'),
 ('Kan ik eerst een foto sturen?', 'Ja. Stuur een foto van uw open meterkast mee met uw aanvraag. Dan kunnen wij vaak al een prijs geven zonder langs te komen.'),
],
'elektra-aanleggen-amersfoort': [
 ('Moet ik thuis blijven tijdens het werk?', 'Dat hoeft niet. Wij spreken vooraf af hoe wij binnenkomen en welke ruimtes wij per dag doen.'),
 ('Krijg ik een groepenschema?', 'Ja. Na het werk hangt er een actueel groepenschema in de meterkast.'),
 ('Werken jullie ook samen met mijn aannemer?', 'Ja. Wij stemmen de planning af met uw aannemer, timmerman of stukadoor, zodat de elektra op tijd klaar is.'),
],
'krachtstroom-amersfoort': [
 ('Is het stroomnet in Amersfoort vol?', 'Op veel plekken is het druk. Voor woningen kan een 3-fase aansluiting meestal gewoon worden aangevraagd bij Stedin. Voor bedrijven met veel extra vermogen kan er een wachttijd zijn.'),
 ('Is perilex hetzelfde als krachtstroom?', 'Nee. Perilex is een aansluiting voor de kookplaat, vaak op twee fasen. Krachtstroom betekent dat de hele aansluiting op drie fasen binnenkomt.'),
],
'spoed-elektricien-amersfoort': [
 ('Wat doe ik als de hele straat zonder stroom zit?', 'Dan ligt de storing bij het net. Bel het landelijke storingsnummer 0800 9009; u wordt doorverbonden met Stedin.'),
 ('Ik bel na sluitingstijd. Wat nu?', 'Blijf na het bandje aan de lijn. U wordt doorverbonden met onze storingsdienst.'),
 ('Mijn aardlek slaat af als het regent. Is dat spoed?', 'Vaak zit er vocht in buitenverlichting of een tuinstopcontact. Zet die groep uit en bel ons. Valt de hele woning uit, bel dan direct.'),
],
'elektricien-bedrijven-amersfoort': [
 ('Werken jullie ook buiten openingstijden?', 'Ja, onderhoud en aanpassingen kunnen wij buiten werktijd plannen, zodat uw bedrijf doorloopt. Bij een storing is onze storingsdienst 24/7 bereikbaar.'),
 ('Kunnen jullie een tussenmeter plaatsen voor een huurder?', 'Ja. Een tussenmeter laat zien hoeveel stroom een huurder of ruimte gebruikt.'),
],
'keuken-voorbereiden-amersfoort': [
 ('Sluiten jullie ook de gasleiding af?', 'Ja, wij sluiten de gasleiding naar het fornuis veilig af. Wilt u helemaal van het gas af, dan vraagt u bij Stedin aan dat de gasaansluiting wordt verwijderd.'),
],
}

# ---------- nieuwe Amersfoort-landingspagina's ----------
NEW = {
'inductiekookplaat-aansluiten-amersfoort': dict(
 crumb='Inductie aansluiten', h1='Inductiekookplaat aansluiten Amersfoort',
 title='Inductiekookplaat aansluiten Amersfoort | Van Asch',
 desc='Inductiekookplaat aansluiten Amersfoort? Wij leggen de kookgroep en perilex-aansluiting aan, op 1-fase of 2-fase. Vaak binnen een dagdeel. Vaste prijs.',
 focus='inductiekookplaat aansluiten Amersfoort', service='Inductiekookplaat aansluiten', dienst='keuken',
 lead='Inductiekookplaat aansluiten in Amersfoort? Wij leggen een eigen kookgroep en perilex-aansluiting aan en sluiten de kookplaat aan. Ook als u overstapt van gas naar inductie.',
 img=('p/keuken-nieuw-kookplaat.webp', 900, 1200),
 when=('Wanneer heeft u ons nodig?', 'Een inductiekookplaat vraagt veel vermogen.', ['U stapt over van gas naar inductie', 'Er komt een nieuwe keuken met een kookeiland', 'De groep slaat af als u kookt', 'Er is nog geen perilex-aansluiting', 'De groepenkast is vol']),
 pics=[('p/keuken-nieuw-kookplaat.webp', 900, 1200, 'Kookplaat aangesloten', 'Op een eigen kookgroep.'), ('p/keuken-wcd-voorbereid.webp', 900, 1200, 'Aansluitpunten klaar', 'Voor de keukenmontage.'), ('p/groepenkast-abb-krachtgroep.webp', 900, 1200, 'Kookgroep in de kast', 'Op twee fasen verdeeld.')],
 sec=[
  ('wat-is-nodig', 'Uitleg', 'Wat is er nodig voor een inductiekookplaat?', ['Een inductiekookplaat heeft een eigen groep nodig, de kookgroep. Die loopt van de groepenkast naar een perilex-aansluiting achter de kast, of naar een aansluitdoos voor een vaste aansluiting.', 'Veel kookplaten werken het best op twee fasen. Dat kan ook in een huis met een 1-fase aansluiting, met een aangepaste kookgroep. Wij kijken wat uw kookplaat vraagt en wat uw meterkast aankan.']),
  ('van-gas-naar-inductie', 'Advies', 'Van gas naar inductie in Amersfoort', ['Veel Amersfoorters stappen over op inductie, vaak samen met een nieuwe keuken of een warmtepomp. Wij leggen de kookgroep aan en sluiten de gasleiding naar het fornuis veilig af.', 'Wilt u helemaal van het gas af, dan vraagt u bij Stedin aan dat de gasaansluiting wordt verwijderd. Wij vertellen u wat er dan nog meer nodig is, bijvoorbeeld voor warm water.']),
  ('inductie-per-wijk', 'Werkgebied', 'Inductie in oudere en nieuwere Amersfoortse huizen', [('ul', ['<b>Binnenstad, Soesterkwartier en Bergkwartier.</b> De groepenkast is vaak oud of vol. Soms is vervangen nodig voordat er een kookgroep bij kan.', '<b>Schothorst, Liendert, Zielhorst en Kattenbroek.</b> Meestal kan er een kookgroep bij in de bestaande kast, of breiden wij de kast uit.', '<b>Vathorst, Nieuwland en Hoogland.</b> Vaak is er al een perilex-aansluiting. Dan sluiten wij de kookplaat aan en controleren wij de groep.'])]),
  ('zo-werken-wij', 'Werkwijze', 'Zo gaat het aansluiten', ['Stuur ons het type kookplaat of een foto van het typeplaatje, en een foto van uw meterkast. Dan weten wij of er al een kookgroep is en hoeveel werk het is.', 'Het aanleggen van een kookgroep is vaak binnen een dagdeel klaar, afhankelijk van de afstand tussen meterkast en keuken. Moet de groepenkast worden uitgebreid of vervangen, dan is het vaak in één werkdag klaar.']),
  ('zelf-aansluiten', 'Regels en veiligheid', 'Kan ik de kookplaat zelf aansluiten?', ['Het aanleggen van een kookgroep is werk voor een erkend installateur. Een verkeerde aansluiting kan de kookplaat beschadigen of brand veroorzaken, en kan gevolgen hebben voor uw garantie. Wij werken volgens NEN 1010.']),
 ],
 extra=('Kookeiland in Amersfoort?', 'Ook een kookplaat in een eiland sluiten wij aan.', 'Bij een kookeiland loopt de kookgroep door de vloer naar het eiland. In een nieuwbouwhuis met een betonvloer frezen of boren wij een route; in een ouder huis met een kruipruimte gaat het vaak onder de vloer door. Wij plannen dat vóór de keuken komt.'),
 faq=[('Kan inductie op 1-fase?', 'Vaak wel, met een goede kookgroep. Gebruikt u ook een warmtepomp of laadpaal, dan kan 3-fase beter zijn.'), ('Hoe lang duurt het aansluiten?', 'Een kookgroep aanleggen is vaak binnen een dagdeel klaar. Moet de groepenkast worden aangepast, dan vaak in één werkdag.'), ('Wat is perilex?', 'Perilex is een stekker en wandcontactdoos voor de kookplaat, geschikt voor meer vermogen dan een gewoon stopcontact.'), ('Wat moet ik opsturen voor een prijs?', 'Het type kookplaat of een foto van het typeplaatje, een foto van uw meterkast en van de plek van de kookplaat.')],
 more=[('inductiekookplaat-aansluiten', 'Inductiekookplaat aansluiten: alles over de werkwijze'), ('kookgroep-aanleggen', 'Kookgroep aanleggen of perilex aansluiten'), ('kennisbank-van-gas-naar-inductie-stappen', 'Van gas naar inductie: de stappen')],
),
'warmtepomp-aansluiten-amersfoort': dict(
 crumb='Warmtepomp aansluiten', h1='Warmtepomp aansluiten Amersfoort',
 title='Warmtepomp aansluiten Amersfoort: de elektra | Van Asch',
 desc='Warmtepomp aansluiten Amersfoort? Wij verzorgen de elektra: eigen groep, kabel naar de buitenunit en advies over 1-fase of 3-fase. Vaste prijs vooraf.',
 focus='warmtepomp aansluiten Amersfoort', service='Warmtepomp aansluiten (elektra)', dienst='groepenkast',
 lead='Warmtepomp aansluiten in Amersfoort? Wij verzorgen de elektrische kant: een eigen groep, de kabel naar de buitenunit en zo nodig een grotere groepenkast. De warmtepomp zelf plaatst uw warmtepompinstallateur.',
 img=('p/groepenkast-uitgebreid.webp', 900, 1200),
 when=('Wat wij doen', 'De elektra rond uw warmtepomp, netjes en veilig.', ['Eigen groep voor de buitenunit en binnenunit', 'Kabel naar de buitenunit, met werkschakelaar', 'Groep voor een boiler of bijverwarming', 'Groepenkast uitbreiden of vervangen', 'Advies over 1-fase, 3-fase en verzwaren']),
 pics=[('p/groepenkast-uitgebreid.webp', 900, 1200, 'Kast uitgebreid', 'Met ruimte voor de warmtepomp.'), ('p/groepenkast-nieuw-3fase.webp', 1050, 1400, '3-fase groepenkast', 'Verdeeld over drie fasen.'), ('p/groepenkast-abb-detail.webp', 900, 1200, 'Eigen groep', 'Met aardlekautomaat.')],
 sec=[
  ('elektra-voor-warmtepomp', 'Uitleg', 'Wat moet er in de meterkast gebeuren?', ['Een warmtepomp draait vaak uren achter elkaar en gebruikt op koude dagen veel stroom. Daarom krijgt hij een eigen groep met de juiste beveiliging. Een hybride warmtepomp vraagt minder dan een volledig elektrische.', 'Is uw groepenkast vol of oud, dan breiden wij hem uit of vervangen wij hem. Zo is er ook ruimte voor later, bijvoorbeeld een thuisbatterij of laadpaal.']),
  ('1-fase-of-3-fase', 'Advies', '1-fase of 3-fase voor uw warmtepomp?', ['Veel woningen in Amersfoort hebben een 1-fase aansluiting. Voor een hybride warmtepomp is dat vaak genoeg. Komen er een volledig elektrische warmtepomp, inductie en een laadpaal bij, dan is 3-fase vaak verstandiger.', 'De 3-fase aansluiting vraagt u aan bij Stedin. Wij zorgen dat de groepenkast er klaar voor is en verdelen de groepen over de fasen.']),
  ('warmtepomp-per-wijk', 'Werkgebied', 'Warmtepompen in Amersfoortse wijken', [('ul', ['<b>Vathorst en Nieuwland.</b> Goed geïsoleerde huizen, vaak geschikt voor een volledig elektrische warmtepomp. Let op de plek van de buitenunit en de route van de kabel.', '<b>Kattenbroek, Schothorst en Zielhorst.</b> Vaak een hybride warmtepomp naast de cv-ketel. Meestal past er een eigen groep bij in de kast.', '<b>Oudere wijken rond de binnenstad.</b> Eerst isoleren loont vaak. Wij kijken of de groepenkast en de aarding goed genoeg zijn.'])]),
  ('samenwerken', 'Werkwijze', 'Samen met uw warmtepompinstallateur', ['Wij stemmen af met uw warmtepompinstallateur: waar komt de buitenunit, welke groep is nodig en wanneer moet de elektra klaar zijn. De elektra is meestal binnen een dag klaar.', 'Stuur ons foto\'s van uw meterkast en de plek van de buitenunit, of laat ons komen kijken. Dan krijgt u een vaste prijs vooraf.']),
 ],
 extra=('Met zonnepanelen of een thuisbatterij?', 'Alles in één goed verdeelde groepenkast.', 'Heeft u zonnepanelen of wilt u een thuisbatterij, dan verdelen wij de groepen zo dat alles samen goed werkt. Een batterij kan stroom van overdag bewaren voor de warmtepomp in de avond.'),
 faq=[('Plaatsen jullie ook de warmtepomp zelf?', 'Nee, de warmtepomp plaatst uw warmtepompinstallateur. Wij verzorgen de elektra.'), ('Heb ik 3-fase nodig voor een warmtepomp?', 'Niet altijd. Een hybride warmtepomp kan vaak op 1-fase. Komen er meer grote verbruikers bij, dan is 3-fase vaak beter.'), ('Hoe lang duurt het aansluiten?', 'De elektra is meestal binnen een dag klaar.'), ('Moet mijn groepenkast vervangen worden?', 'Soms kan er een groep bij, soms is een grotere kast nodig. Wij bekijken dat aan de hand van foto\'s of bij een opname.')],
 more=[('warmtepomp-aansluiten', 'Warmtepomp aansluiten: alles over de werkwijze'), ('kennisbank-groepenkast-warmtepomp', 'Groepenkast en warmtepomp'), ('krachtstroom-amersfoort', 'Krachtstroom aanleggen in Amersfoort')],
),
'nen-3140-inspectie-amersfoort': dict(
 crumb='NEN 3140-inspectie', h1='NEN 3140-inspectie Amersfoort',
 title='NEN 3140-inspectie Amersfoort voor bedrijven | Van Asch',
 desc='NEN 3140-inspectie Amersfoort voor kantoor, winkel, werkplaats of bedrijfspand. Met rapport, metingen en herstel van gebreken. Vaste prijs vooraf.',
 focus='NEN 3140-inspectie Amersfoort', service='NEN 3140-inspectie', dienst='zakelijk', zk=True,
 lead='NEN 3140-inspectie in Amersfoort? Wij inspecteren de elektrische installatie van uw bedrijf, leggen alles vast in een rapport en herstellen de gebreken. Zo laat u zien dat uw installatie veilig is.',
 img=('p/verdeelkast-bedrijf.webp', 774, 1200),
 when=('Voor wie?', 'Voor iedere werkgever en beheerder van een bedrijfspand.', ['Kantoren en praktijken', 'Winkels en horeca', 'Werkplaatsen en productieruimtes', 'Bedrijfspanden met huurders', 'Scholen en verenigingen']),
 pics=[('p/verdeelkast-bedrijf.webp', 774, 1200, 'Verdeelkast bedrijf', 'Geïnspecteerd en gemeten.'), ('p/verdeelkast-vve.webp', 900, 1200, 'Verdeelkast VvE', 'Algemene ruimtes.'), ('p/meterruimte-vve.webp', 900, 1200, 'Meterruimte', 'Overzichtelijk en veilig.')],
 sec=[
  ('wat-is-nen-3140', 'Uitleg', 'Wat is een NEN 3140-inspectie?', ['NEN 3140 is de norm voor het veilig gebruiken en beheren van elektrische installaties en arbeidsmiddelen in bedrijven. Bij een inspectie controleren wij de installatie visueel en met metingen.', 'De Arbowet verplicht werkgevers te zorgen voor een veilige werkomgeving. Een NEN 3140-inspectie is een gangbare manier om aan te tonen dat de elektrische installatie veilig is. Ook verzekeraars vragen er vaak naar.']),
  ('hoe-gaat-de-inspectie', 'Werkwijze', 'Hoe gaat de inspectie?', [('ul', ['<b>Afspraak.</b> Wij plannen de inspectie zo dat uw bedrijf zo min mogelijk last heeft, zo nodig buiten werktijd.', '<b>Visuele controle.</b> Verdeelkasten, kabels, stopcontacten en verlichting.', '<b>Metingen.</b> Onder meer isolatieweerstand, aarding en de werking van de aardlekschakelaars.', '<b>Rapport en herstel.</b> U krijgt een rapport met de bevindingen, ingedeeld naar ernst, en een voorstel om gebreken te herstellen.'])]),
  ('bedrijven-amersfoort', 'Werkgebied', 'Voor bedrijven in heel Amersfoort', ['Wij inspecteren voor bedrijven op De Hoef, De Isselt, Calveen en in Vathorst, en voor winkels, kantoren en praktijken in de binnenstad. Ook voor VvE\'s en vastgoedbeheerders met meerdere panden.', 'Omdat wij in Amersfoort zitten, kunnen wij gebreken vaak snel herstellen, zonder lange reistijd.']),
  ('na-de-inspectie', 'Na de inspectie', 'Gebreken herstellen en opnieuw plannen', ['Na de inspectie herstellen wij de gebreken, als u dat wilt. Daarna plannen wij samen de volgende inspectie. Hoe vaak dat nodig is, hangt af van het soort bedrijf en de risico\'s; dat staat in het rapport.']),
 ],
 extra=('Ook storingen en onderhoud', 'Eén aanspreekpunt voor de elektra van uw pand.', 'Naast de inspectie doen wij ook het onderhoud, uitbreidingen en storingen. Bij een storing is onze storingsdienst 24/7 bereikbaar via 033 202 24 55.'),
 faq=[('Is een NEN 3140-inspectie verplicht?', 'De Arbowet verplicht werkgevers te zorgen voor een veilige werkomgeving. Een NEN 3140-inspectie is een gangbare manier om dat aan te tonen. Ook verzekeraars vragen er vaak naar.'), ('Krijg ik een rapport?', 'Ja, met alle bevindingen, metingen en een voorstel voor herstel.'), ('Kunnen jullie buiten werktijd inspecteren?', 'Ja, wij plannen de inspectie zo dat uw bedrijf zo min mogelijk last heeft.'), ('Herstellen jullie ook de gebreken?', 'Ja, als u dat wilt herstellen wij de gebreken na de inspectie.')],
 more=[('nen-3140-inspectie', 'NEN 3140-inspectie: alles over de werkwijze'), ('kennisbank-nen-3140-verplicht', 'Is een NEN 3140-inspectie verplicht?'), ('elektricien-bedrijven-amersfoort', 'Elektricien voor bedrijven in Amersfoort')],
),
}

# ---------- aanvulling: meer diepgang (concurrenten in Amersfoort: 1.300-2.900 woorden per pagina) ----------
MORE = {
'groepenkast-vervangen-amersfoort': [
 ('wanneer-vervangen-signalen', 'Herken het', 'Vijf signalen dat uw groepenkast aan vervanging toe is', [
  ('ul', ['<b>Er zitten nog draaistoppen of smeltzekeringen in.</b> Die beveiligen wel tegen overbelasting, maar niet tegen een lekstroom door uw lichaam.',
          '<b>Er is geen aardlekschakelaar, of maar één voor de hele woning.</b> Bij een fout valt dan alles uit, of juist niets.',
          '<b>Groepen vallen vaak uit</b> als u kookt, wast en droogt tegelijk.',
          '<b>De kast is warm, verkleurd of ruikt naar brand.</b> Zet de hoofdschakelaar uit en bel ons direct.',
          '<b>Er is geen plek meer</b> voor een kookgroep, warmtepomp, thuisbatterij of laadpaal.']),
  'Herkent u een of meer van deze punten? Dan is het verstandig om de kast te laten nakijken. Wij zeggen eerlijk of uitbreiden genoeg is of dat vervangen beter is.',
 ]),
 ('nieuwe-groepenkast-opbouw', 'Uitleg', 'Hoe is een nieuwe groepenkast opgebouwd?', [
  'Een moderne groepenkast heeft een hoofdschakelaar en een aardlekautomaat per groep. Valt er één groep uit, dan blijft de rest van het huis gewoon werken. Wij verdelen de groepen logisch: verlichting, stopcontacten per verdieping, de keuken en zware apparaten apart.',
  'Wij laten bewust ruimte over voor later. Zo kunt u over een paar jaar een laadpaal, thuisbatterij of extra keukengroep laten bijplaatsen zonder dat de hele kast weer open moet.',
  'Na het plaatsen meten wij de installatie door en hangen wij een duidelijk groepenschema in de meterkast.',
 ]),
],
'elektra-aanleggen-amersfoort': [
 ('stopcontacten-en-verlichting', 'Wat wij aanleggen', 'Stopcontacten, verlichting en data op de juiste plek', [
  'Bij een verbouwing bespreken wij eerst hoe u de ruimte gaat gebruiken. Waar komt de bank, het bureau, de tv en het bed? Zo komen de stopcontacten, schakelaars en lichtpunten op plekken waar u ze echt nodig heeft, zonder verlengsnoeren.',
  'Wij leggen ook netwerkkabels aan voor een stabiele internetverbinding, bijvoorbeeld naar een werkplek of de tv. Wilt u slimme verlichting of dimmers, dan houden wij daar rekening mee in de bedrading.',
 ]),
 ('aanbouw-zolder-amersfoort', 'Werkgebied', 'Aanbouw, uitbouw of zolder in Amersfoort', [
  'In Amersfoort worden veel woningen uitgebreid met een aanbouw aan de achterkant of een slaapkamer op zolder. Daar is vaak een eigen groep nodig, extra stopcontacten en verlichting, en soms een groep voor vloerverwarming of airco.',
  'Wij stemmen de planning af met uw aannemer. Eerst de leidingen in de ruwbouw, daarna de afmontage als de wanden klaar zijn. Zo hoeft er niets opnieuw open.',
 ]),
],
'krachtstroom-amersfoort': [
 ('zo-gaat-krachtstroom', 'Werkwijze', 'Zo gaat het van aanvraag tot aansluiting', [
  ('ul', ['<b>Opname.</b> Wij bekijken uw meterkast en wat u wilt aansluiten, of u stuurt ons foto\'s.',
          '<b>Aanvraag bij Stedin.</b> U vraagt de 3-fase aansluiting aan. Wij vertellen u welk vermogen past.',
          '<b>Groepenkast klaarmaken.</b> Wij passen de kast aan of plaatsen een nieuwe 3-fase kast.',
          '<b>Aansluiten.</b> Na het werk van Stedin sluiten wij de krachtgroepen aan en verdelen wij de belasting.',
          '<b>Controle.</b> Wij meten de installatie door en werken het groepenschema bij.']),
 ]),
 ('krachtstroom-wijken', 'Werkgebied', 'Krachtstroom per wijk', [
  'In de oudere wijken rond de binnenstad, zoals het Bergkwartier en het Soesterkwartier, is de meterkast vaak klein. Een 3-fase kast past er soms alleen in als de kast wordt aangepast. In wijken als Schothorst, Liendert en Kattenbroek is er meestal genoeg ruimte. In Vathorst en Nieuwland is 3-fase vaker al aanwezig en gaat het vooral om extra krachtgroepen.',
 ]),
],
'spoed-elektricien-amersfoort': [
 ('veilig-wachten', 'Regels en veiligheid', 'Wat doet u terwijl u wacht?', [
  ('ul', ['Ruikt u brand of ziet u rook bij de meterkast? Zet de hoofdschakelaar uit als dat veilig kan en bel bij vuur 112.',
          'Is er water bij de elektra gekomen? Raak niets aan en zet de groep of de hoofdschakelaar uit.',
          'Haal stekkers van apparaten uit het stopcontact op de groep die uitvalt. Zo ziet u of een apparaat de oorzaak is.',
          'Zet de koelkast en vriezer niet open, dan blijven ze langer koud.']),
 ]),
 ('spoed-voor-bedrijven', 'Zakelijk', 'Spoed voor bedrijven en winkels in Amersfoort', [
  'Valt de stroom uit in uw winkel, kantoor of werkplaats, dan kost elke minuut geld. Onze storingsdienst is ook voor bedrijven 24/7 bereikbaar. Wij zoeken de oorzaak en zorgen dat u zo snel mogelijk weer kunt werken.',
 ]),
],
'elektricien-bedrijven-amersfoort': [
 ('wat-wij-doen-bedrijven', 'Diensten', 'Wat wij voor Amersfoortse bedrijven doen', [
  ('ul', ['Nieuwe installaties en verbouwingen van kantoren, winkels en werkplaatsen',
          'Krachtstroom en verdeelkasten voor machines',
          'Verlichting, ook led-verlichting en noodverlichting',
          'Datanetwerk en stopcontacten voor werkplekken',
          'NEN 3140-inspectie, onderhoud en storingen',
          'Tussenmeters en laadvoorzieningen voor huurders en medewerkers']),
  'U heeft één aanspreekpunt voor alle elektra in uw pand. Wij kennen de installatie, zodat storingen en uitbreidingen sneller gaan.',
 ]),
],
'keuken-voorbereiden-amersfoort': [
 ('keuken-planning-amersfoort', 'Planning', 'Zo plannen wij uw keuken in Amersfoort', [
  'Wij plannen terug vanaf de leverdatum van uw keuken. Eerst de oude keuken eruit, dan elektra, water en afvoer op de plekken uit het leidingschema, daarna het stucwerk. Zo staat alles klaar als de keukenmonteur komt.',
 ]),
],
}
for _s, _x in MORE.items(): EXTRA.setdefault(_s, []).extend(_x)

NEW['inductiekookplaat-aansluiten-amersfoort']['sec'] += [
 ('kookplaat-kiezen', 'Advies', 'Waar let u op bij het kiezen van een kookplaat?', [
  'Kijk naar het aansluitvermogen op het typeplaatje of in de handleiding. Veel inductiekookplaten vragen tussen de 7 en 11 kilowatt als alle zones vol aan staan. In de praktijk gebruikt u dat zelden, maar de groep moet het wel aankunnen.',
  'Sommige kookplaten kunt u instellen op een lager vermogen. Dat helpt in een huis met een 1-fase aansluiting. Wij kijken met u welke instelling past bij uw aansluiting en uw andere apparaten.',
 ]),
 ('oven-en-vaatwasser', 'Keuken', 'Ook een eigen groep voor oven en vaatwasser', [
  'Een nieuwe keuken heeft vaak meer zware apparaten: een oven, een combimagnetron, een vaatwasser en een kokendwaterkraan. Die horen niet allemaal op één groep. Wij rekenen uit hoeveel groepen u nodig heeft en leggen ze in één keer aan.',
  'Wilt u het zelf alvast uitrekenen? Doe dan de gratis <a href="{{U}}/keuken-check/">keuken-check</a>: u ziet meteen hoeveel groepen uw nieuwe keuken nodig heeft.',
 ]),
]
NEW['warmtepomp-aansluiten-amersfoort']['sec'] += [
 ('buitenunit-kabel', 'Uitvoering', 'De kabel naar de buitenunit', [
  'De buitenunit staat meestal in de tuin, op een plat dak of tegen de gevel. Wij leggen een kabel vanaf de groepenkast naar de buitenunit, zo veel mogelijk uit het zicht: door de kruipruimte, via de garage of in een nette buis langs de gevel.',
  'Bij de buitenunit plaatsen wij een werkschakelaar. Daarmee kan de monteur de unit veilig spanningsloos maken bij onderhoud.',
 ]),
 ('stroomverbruik-warmtepomp', 'Uitleg', 'Hoeveel stroom gebruikt een warmtepomp?', [
  'Een warmtepomp gebruikt vooral stroom als het koud is. Op een koude winterdag kan hij uren achter elkaar draaien. Daarom is een eigen groep belangrijk: zo valt er niets anders uit als de warmtepomp veel vraagt.',
  'Gebruikt u ook inductie, een wasdroger en een laadpaal, dan kan het totaal te veel worden voor een 1-fase aansluiting. Wij rekenen dat voor u door voordat de warmtepomp wordt geplaatst.',
 ]),
 ('elektrische-boiler', 'Warm water', 'Boiler of bijverwarming', [
  'Bij een volledig elektrische warmtepomp hoort vaak een boilervat voor warm water, soms met een elektrisch element. Ook daarvoor leggen wij een eigen groep aan als dat nodig is.',
 ]),
]
NEW['nen-3140-inspectie-amersfoort']['sec'] += [
 ('wat-wordt-gecontroleerd', 'Uitleg', 'Wat controleren wij?', [
  ('ul', ['Verdeelkasten: beveiliging, aansluitingen, opschriften en of de kast dicht en schoon is',
          'Kabels en leidingen: beschadigingen, bevestiging en of ze geschikt zijn voor de belasting',
          'Aarding en potentiaalvereffening',
          'Aardlekschakelaars: schakelen ze op tijd af',
          'Stopcontacten, schakelaars en verlichting in de werkruimtes',
          'Vaste machines en installaties die op de elektrische installatie zijn aangesloten']),
  'Draagbare apparaten, zoals verlengsnoeren en gereedschap, vallen onder een aparte keuring. Vraag ons gerust wat voor uw bedrijf nodig is.',
 ]),
 ('rapport-uitleg', 'Rapport', 'Wat staat er in het rapport?', [
  'In het rapport staan alle bevindingen, ingedeeld naar ernst. Zo ziet u meteen wat direct moet worden opgelost en wat kan wachten tot de volgende onderhoudsbeurt. Ook de metingen staan erin.',
  'Het rapport kunt u laten zien aan uw verzekeraar, de Arbodienst of een huurder. Bewaar het bij de installatiedocumenten van het pand.',
 ]),
 ('huurders-vve', 'Vastgoed', 'Voor eigenaren, huurders en VvE\'s', [
  'Bent u eigenaar van een bedrijfspand met huurders, dan is het goed om af te spreken wie verantwoordelijk is voor welk deel van de installatie. Wij inspecteren het deel dat u beheert, en op verzoek ook de ruimtes van huurders. Ook voor VvE\'s inspecteren wij de algemene ruimtes, zoals de meterruimte, trappenhuis en parkeergarage.',
 ]),
]

NEW['inductiekookplaat-aansluiten-amersfoort']['sec'] += [
 ('afzuigkap-en-kookeiland', 'Keuken', 'Afzuigkap, kookeiland en stopcontacten', [
  'Bij een nieuwe kookplaat hoort vaak een nieuwe afzuigkap. Een recirculatiekap of een kookplaat met ingebouwde afzuiging heeft een eigen stopcontact of aansluitpunt nodig. Wij zetten dat op de goede hoogte, volgens de tekening van de keukenzaak.',
  'Komt de kookplaat in een kookeiland, dan plannen wij de route van de kabel door de vloer. Vaak komen er ook stopcontacten in het eiland. Wij zorgen dat alles veilig is weggewerkt voordat het werkblad erop gaat.',
 ]),
]
NEW['warmtepomp-aansluiten-amersfoort']['sec'] += [
 ('subsidie-en-planning', 'Planning', 'Planning met de warmtepompinstallateur', [
  'De warmtepompinstallateur vraagt meestal de subsidie aan en plant de plaatsing. Laat ons vroeg weten wanneer de warmtepomp komt. Dan is de groepenkast op tijd klaar en hoeft de installateur niet te wachten.',
  'Moet de aansluiting bij Stedin zwaarder, houd dan rekening met de tijd die Stedin daarvoor nodig heeft. Vraag dat ruim van tevoren aan.',
 ]),
]
NEW['nen-3140-inspectie-amersfoort']['sec'] += [
 ('scios-en-nen-3140', 'Uitleg', 'NEN 3140 of Scios: wat is het verschil?', [
  'NEN 3140 gaat over het veilig gebruik en beheer van de elektrische installatie in uw bedrijf. Een Scios-inspectie (Scope 10) richt zich op brandrisico\'s in de elektrische installatie en wordt vaak gevraagd door verzekeraars. Welke u nodig heeft, hangt af van uw bedrijf en uw verzekering.',
 ]),
]
