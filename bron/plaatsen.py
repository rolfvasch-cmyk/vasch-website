"""Lokale landingspagina's per plaats (Amersfoort, regio en Utrecht)."""
import json

def slug(p): return "elektricien-" + p.lower().replace(" ", "-")

# naam, regio, netbeheerder, kernen/wijken, intro(2 alinea's), woningen-tekst, veel gevraagd [(icoon,titel,tekst,url)], lokale FAQ [(v,a)], buren, foto, foto-positie
CITIES = [
 dict(n="Amersfoort", reg="Regio Amersfoort", nb="Stedin",
  kern=["Binnenstad","Bergkwartier","Leusderkwartier","Vermeerkwartier","Soesterkwartier","Schothorst","Zielhorst","Kattenbroek","Nieuwland","Vathorst","Liendert","Rustenburg","Randenbroek","Schuilenburg","Kruiskamp","Hooglanderveen"],
  intro=["Van Asch Elektrotechniek is gevestigd aan het Bitterkruid in Amersfoort. Amersfoort is onze thuisbasis: hier zijn wij het vaakst aan het werk en het snelst ter plaatse, ook bij een storing buiten kantoortijd.",
         "Wij werken in alle wijken, van de binnenstad tot Vathorst. Particulieren schakelen ons in voor een nieuwe groepenkast, een kookgroep of een complete keukeninstallatie. Bedrijven op de bedrijventerreinen in de stad kennen ons van installaties, storingen en NEN 3140-inspecties."],
  woon="Amersfoort heeft woningen uit elke periode. In het Bergkwartier, Leusderkwartier en Soesterkwartier staan veel vooroorlogse woningen en jaren-30-huizen; daar komen wij nog regelmatig groepenkasten met draaistoppen of te weinig aardlekschakelaars tegen. Nieuwland is tussen 1995 en 2001 gebouwd en Vathorst is de nieuwste wijk: daar gaat het vaker om uitbreiden voor inductie, een warmtepomp of een thuisbatterij.",
  faq=[("Hoe snel kunnen jullie in Amersfoort zijn bij een storing?","Amersfoort is onze thuisbasis, dus wij zijn hier meestal het snelst ter plaatse. Bel ons dag en nacht op 085 303 92 93; wij spreken direct af wanneer er een monteur komt."),
       ("Werken jullie ook in de binnenstad van Amersfoort?","Ja. In de binnenstad werken wij vaak in oudere panden en monumenten, waar de installatie netjes moet worden weggewerkt. Wij denken vooraf mee over het leidingverloop.")],
  buren=["Hoogland","Leusden","Soest","Baarn","Nijkerk","Bunschoten-Spakenburg"], img="groepenkast-abb.jpg", pos="50% 30%"),
 dict(n="Hoogland", reg="Regio Amersfoort", nb="Stedin",
  kern=["Hoogland","Hoogland-West","Hooglanderveen","De Hoef"],
  intro=["Hoogland ligt aan de noordkant van de gemeente Amersfoort, op een paar minuten van ons bedrijf aan het Bitterkruid. Wij werken hier veel voor particulieren in het dorp, in Hoogland-West en in Hooglanderveen.",
         "Een groot deel van onze klussen in Hoogland gaat over het uitbreiden van de groepenkast: een extra groep voor de wasmachine of droger, een kookgroep voor inductie of een aparte groep voor de schuur of tuin. Ook voor storingen zijn wij snel in het dorp."],
  woon="In het oude dorp staan oudere woningen en boerderijen, vaak met een installatie die in de loop der jaren is uitgebreid. In Hooglanderveen is een groot deel van de woningen na 2000 gebouwd. Bij vrijstaande woningen en boerderijen leggen wij geregeld een grondkabel aan naar een schuur, tuinhuis of werkplaats.",
  faq=[("Leggen jullie ook een kabel naar de schuur of het tuinhuis?","Ja. Wij graven de kabel in, plaatsen in de schuur een kleine verdeelkast met aardlekbeveiliging en sluiten hem aan op een eigen groep in de meterkast."),
       ("Valt Hoogland onder Amersfoort?","Ja, Hoogland en Hooglanderveen horen bij de gemeente Amersfoort. Netbeheerder is Stedin.")],
  buren=["Amersfoort","Bunschoten-Spakenburg","Nijkerk","Baarn"], img="graafwerk.jpg", pos="50% 50%"),
 dict(n="Leusden", reg="Regio Amersfoort", nb="Stedin",
  kern=["Leusden-Centrum","Leusden-Zuid","Achterveld","Stoutenburg"],
  intro=["Leusden grenst direct aan Amersfoort. Wij werken hier voor particulieren in Leusden-Centrum, Leusden-Zuid en Achterveld, en voor bedrijven in de regio.",
         "In Leusden doen wij veel keukeninstallaties en meterkastwerk. Bij een nieuwe keuken komt er bijna altijd een kookgroep voor inductie bij, en vaak ook groepen voor oven, vaatwasser en kokendwaterkraan. Wij zorgen dat de groepenkast dat aankan."],
  woon="In Leusden-Centrum is ongeveer 9 op de 10 woningen gebouwd vóór 2000. De groepenkast is daar vaak nog origineel: met één of twee aardlekschakelaars en weinig ruimte voor extra groepen. In Leusden-Zuid is juist ruim de helft van de woningen nieuwer. Rond Achterveld en Stoutenburg staan meer vrijstaande woningen en boerderijen.",
  faq=[("Is mijn groepenkast uit de jaren 70 of 80 nog goed?","Vaak werkt hij nog, maar hij heeft meestal te weinig aardlekbeveiliging en geen ruimte voor nieuwe groepen. Doe de gratis meterkast-check of stuur ons een foto, dan kijken wij mee."),
       ("Doen jullie ook keukeninstallaties in Leusden?","Ja. Wij maken de keuken klaar voor montage: slopen, elektra, waterleiding, stucwerk en schilderwerk, volgens de tekening van uw keukenleverancier.")],
  buren=["Amersfoort","Woudenberg","Soest","Zeist"], img="meterkast-installatie.jpg", pos="50% 40%"),
 dict(n="Soest", reg="Regio Amersfoort", nb="Stedin",
  kern=["Soest","Soest-Zuid","Soesterberg","Soestduinen"],
  intro=["In Soest en Soesterberg werken wij voor particulieren en bedrijven. Vanuit Amersfoort rijden wij zo de Amersfoortseweg op, dus wij zijn snel ter plaatse.",
         "Soest heeft veel vrijstaande en twee-onder-een-kapwoningen met een tuin. Naast groepenkasten en storingen leggen wij hier geregeld tuin- en gevelverlichting aan, buitenstopcontacten en een kabel naar het tuinhuis."],
  woon="Rond Soestduinen en de bosrijke delen van Soest staan veel oudere villa's en vrijstaande huizen, met een installatie die vaak in stukken is uitgebreid. In zulke woningen loont het om de hele installatie eens door te meten.",
  faq=[("Leggen jullie ook tuinverlichting aan?","Ja. Wij leggen grondkabel aan, plaatsen buitenstopcontacten en sluiten tuin- en gevelverlichting aan op een eigen groep met schakelaar, tijdklok of bewegingsmelder."),
       ("Werken jullie ook in Soesterberg?","Ja, Soesterberg hoort bij de gemeente Soest en valt binnen ons vaste werkgebied.")],
  buren=["Amersfoort","Baarn","Zeist","Leusden"], img="woning-avond.jpg", pos="50% 60%"),
 dict(n="Baarn", reg="Regio Amersfoort", nb="Stedin",
  kern=["Baarn","Lage Vuursche","Eembrugge"],
  intro=["Baarn ligt tussen Amersfoort en het Gooi. Wij werken hier vooral voor particulieren, vaak in grotere en oudere woningen waar de elektrische installatie in de loop der jaren is aangepast.",
         "In Baarn vragen klanten ons vaak om de installatie te moderniseren zonder dat het huis een bouwplaats wordt. Wij werken netjes, leggen leidingen zoveel mogelijk weg en bespreken vooraf waar de nieuwe groepen en lichtpunten komen."],
  woon="Baarn heeft veel villa's en karakteristieke woningen uit het begin van de vorige eeuw. In die huizen treffen wij nog oude bedrading, installaties zonder randaarde en groepenkasten met draaistoppen. Herbedraden of een nieuwe groepenkast maakt zo'n woning weer veilig.",
  faq=[("Moet de bedrading in een oude woning vervangen worden?","Niet altijd. Wij meten de installatie eerst door. Is de isolatie van de draden versleten of ontbreekt aarding, dan adviseren wij om (een deel van) de woning te herbedraden."),
       ("Werken jullie ook in monumentale panden?","Ja. Wij stemmen vooraf af waar leidingen mogen lopen en werken zo onzichtbaar mogelijk.")],
  buren=["Soest","Amersfoort","Hoogland","Bunschoten-Spakenburg"], img="groepenkast-abb.jpg", pos="50% 20%"),
 dict(n="Bunschoten-Spakenburg", reg="Regio Amersfoort", nb="Stedin",
  kern=["Bunschoten","Spakenburg","Eemdijk"],
  intro=["Bunschoten-Spakenburg ligt net boven Amersfoort. Wij werken hier voor particulieren en voor bedrijven, van een extra groep tot een complete installatie voor een bedrijfspand.",
         "Veel klanten in Bunschoten en Spakenburg bellen ons voor een nieuwe keuken, een kookgroep of een groepenkast die vol zit. Bij bedrijven doen wij aanleg, storingen en periodieke NEN 3140-inspecties."],
  woon="In het oude centrum van Spakenburg staan veel oudere en karakteristieke woningen met een beperkte meterkast. In de nieuwere wijken van Bunschoten is meer ruimte, maar ook daar zit de groepenkast vaak vol zodra er inductie, een warmtepomp of een laadpaal bij komt.",
  faq=[("Mijn groepenkast zit vol. Wat nu?","Soms kan er een uitbreidingskast naast. Is de kast oud of te klein, dan is vervangen vaak voordeliger. Wij komen kijken en adviseren eerlijk."),
       ("Doen jullie NEN 3140-inspecties voor bedrijven in Bunschoten?","Ja. Wij inspecteren uw installatie en arbeidsmiddelen, leveren een rapport en herstellen eventuele gebreken.")],
  buren=["Amersfoort","Hoogland","Nijkerk","Baarn"], img="meterkast-installatie.jpg", pos="50% 30%"),
 dict(n="Woudenberg", reg="Regio Amersfoort", nb="Stedin",
  kern=["Woudenberg","Buitengebied Woudenberg"],
  intro=["Woudenberg ligt ten zuidoosten van Amersfoort, op een kwartier rijden. Wij werken hier voor particulieren in het dorp en in het buitengebied.",
         "In Woudenberg doen wij veel werk aan vrijstaande woningen en boerderijen: groepenkasten vervangen, krachtstroom voor een werkplaats, grondkabels naar schuren en buitenverlichting."],
  woon="In het buitengebied van Woudenberg staan veel vrijstaande woningen, boerderijen en schuren. De installatie is daar vaak in de loop der jaren uitgebreid, met lange kabels naar bijgebouwen. Wij zorgen dat elke groep goed beveiligd is en dat de verdeling klopt.",
  faq=[("Kunnen jullie krachtstroom aanleggen in mijn schuur of werkplaats?","Ja. Wij leggen een 3-fase groep aan met krachtstroomcontactdozen voor machines, compressor of lasapparaat, mits uw aansluiting dat toelaat."),
       ("Werken jullie ook in het buitengebied van Woudenberg?","Ja, ook buiten de bebouwde kom.")],
  buren=["Leusden","Amersfoort","Zeist"], img="graafwerk.jpg", pos="50% 50%"),
 dict(n="Nijkerk", reg="Regio Amersfoort", nb="Liander",
  kern=["Nijkerk","Hoevelaken","Nijkerkerveen"],
  intro=["Nijkerk en Hoevelaken liggen net over de provinciegrens in Gelderland, direct naast Amersfoort. Wij werken hier voor particulieren en bedrijven.",
         "In Nijkerk en Hoevelaken doen wij veel aan groepenkasten, kookgroepen en keukeninstallaties. Voor bedrijven op de bedrijventerreinen doen wij aanleg, onderhoud en storingen."],
  woon="Let op: in Nijkerk is Liander de netbeheerder, niet Stedin zoals in Amersfoort. Moet uw aansluiting worden verzwaard, bijvoorbeeld naar 3-fase voor inductie of een warmtepomp, dan loopt die aanvraag via Liander. Wij vertellen u wat er nodig is en wat u moet aanvragen.",
  faq=[("Wie is de netbeheerder in Nijkerk?","In de gemeente Nijkerk is dat Liander. Voor het verzwaren van uw aansluiting vraagt u bij Liander aan; wij adviseren over welke aansluiting u nodig heeft."),
       ("Werken jullie ook in Hoevelaken?","Ja, Hoevelaken en Nijkerkerveen vallen binnen ons werkgebied.")],
  buren=["Amersfoort","Hoogland","Bunschoten-Spakenburg"], img="groepenkast-abb.jpg", pos="50% 40%"),
 dict(n="Utrecht", reg="Utrecht en de Heuvelrug", nb="Stedin",
  kern=["Binnenstad","Oost","Noordoost","Noordwest","West","Zuidwest","Zuid","Overvecht","Leidsche Rijn","Vleuten-De Meern"],
  intro=["Ook in de stad Utrecht werken wij voor particulieren, VvE's en bedrijven. Vanuit Amersfoort zijn wij via de A28 snel in Utrecht.",
         "In Utrecht doen wij veel werk in appartementen en bovenwoningen, waar de meterkast klein is en de installatie vaak meerdere keren is aangepast. Voor VvE's doen wij de algemene ruimtes, verlichting en storingen."],
  woon="Utrecht heeft veel oude stadswijken, zoals in Oost, Zuid en West, met woningen van rond 1900 tot 1940. Daar komen wij geregeld oude bedrading en groepenkasten met draaistoppen tegen. In Leidsche Rijn en Vleuten-De Meern zijn de woningen nieuw en gaat het vaker om uitbreiden voor inductie, een warmtepomp of laadpaal.",
  faq=[("Werken jullie ook voor VvE's in Utrecht?","Ja. Wij doen verlichting en installaties in algemene ruimtes, storingen en periodieke controles. Voor laadpalen in de parkeergarage werken wij samen met ons zusterbedrijf Laadpuntsnel."),
       ("Kan een groepenkast in een kleine meterkast worden vervangen?","Meestal wel. Wij kiezen een compacte kast die past en houden rekening met ruimte voor toekomstige groepen.")],
  buren=["Zeist","De Bilt","Amersfoort"], img="meterkast-installatie.jpg", pos="50% 30%"),
 dict(n="Zeist", reg="Utrecht en de Heuvelrug", nb="Stedin",
  kern=["Zeist","Austerlitz","Den Dolder","Bosch en Duin","Huis ter Heide"],
  intro=["Zeist ligt op de Utrechtse Heuvelrug, tussen Utrecht en Amersfoort. Wij werken hier voor particulieren in Zeist, Den Dolder, Austerlitz, Bosch en Duin en Huis ter Heide.",
         "In Zeist vragen klanten ons vaak om de installatie van een oudere woning te moderniseren, een keuken klaar te maken of verlichting in huis en tuin aan te leggen."],
  woon="Zeist en Bosch en Duin hebben veel grotere en oudere woningen in een bosrijke omgeving. Daar is de installatie vaak in delen uitgebreid. Wij meten alles door en brengen het terug naar één overzichtelijke, veilige groepenkast.",
  faq=[("Doen jullie ook verlichting in en rond grotere woningen?","Ja: inbouwspots, dimmers, gevel- en tuinverlichting en slimme schakelaars. Wij adviseren over plaatsing en lichtkleur."),
       ("Werken jullie in Den Dolder en Austerlitz?","Ja, beide vallen binnen ons werkgebied.")],
  buren=["Utrecht","De Bilt","Soest","Leusden"], img="woning-avond.jpg", pos="50% 60%"),
 dict(n="De Bilt", reg="Utrecht en de Heuvelrug", nb="Stedin",
  kern=["Bilthoven","De Bilt","Maartensdijk","Groenekan","Westbroek","Hollandsche Rading"],
  intro=["In de gemeente De Bilt werken wij in Bilthoven, De Bilt, Maartensdijk, Groenekan, Westbroek en Hollandsche Rading.",
         "Veel van ons werk hier gaat over het vervangen of uitbreiden van de groepenkast, keukeninstallaties en verlichting. Bij vrijstaande woningen leggen wij ook kabels naar bijgebouwen en tuin."],
  woon="Bilthoven heeft veel vrijstaande woningen en villa's uit de eerste helft van de vorige eeuw. In zulke huizen is de installatie vaak verouderd of in delen aangepast. In de dorpen rond De Bilt staan meer boerderijen en woningen met schuren.",
  faq=[("Werken jullie ook in Maartensdijk en Westbroek?","Ja, de hele gemeente De Bilt valt binnen ons werkgebied."),
       ("Kunnen jullie de hele woning herbedraden?","Ja. Wij doen dat in fases als u in het huis blijft wonen, of in één keer tijdens een verbouwing.")],
  buren=["Utrecht","Zeist","Soest"], img="groepenkast-abb.jpg", pos="50% 25%"),
]

CITIES += [
 dict(n="Veenendaal", reg="Gelderse Vallei", nb="",
  kern=["Centrum","Noordoost","Zuidoost","Zuidwest","Noordwest","West"],
  intro=["Van Asch Elektrotechniek werkt in heel Veenendaal, voor woningen en bedrijven. Vanuit Amersfoort zijn wij via de A12 en Woudenberg snel ter plaatse, ook bij een storing.",""],
  woon="In Veenendaal-West, Zuidoost en Zuidwest is het grootste deel van de woningen gebouwd vóór 2000. Daar is de groepenkast vaak aan vervanging toe, zeker bij een nieuwe keuken of inductiekookplaat. In Noordoost staan juist veel nieuwere woningen, waar het meestal om uitbreiden gaat.",
  faq=[("Komen jullie ook voor kleine klussen in Veenendaal?","Ja. Ook voor een extra stopcontact, een groep bijplaatsen of een storing komen wij naar Veenendaal."),
       ("Doen jullie ook keukenvoorbereiding in Veenendaal?","Ja. Wij maken de ruimte klaar voor montage: sloop, elektra, water en afvoer, stucwerk en schilderwerk, volgens het leidingschema van uw keukenzaak.")],
  buren=["Woudenberg","Utrechtse Heuvelrug","Scherpenzeel","Barneveld"], img="meterkast-installatie.jpg", pos="50% 40%"),
 dict(n="Barneveld", reg="Gelderse Vallei", nb="",
  kern=["Barneveld","Voorthuizen","Kootwijkerbroek","Garderen","Terschuur","Stroe","Zwartebroek","De Glind"],
  intro=["In Barneveld, Voorthuizen en de dorpen eromheen werken wij voor particulieren, agrarische bedrijven en ondernemers. Vanuit Amersfoort rijden wij zo via de A1.",""],
  woon="Rond Barneveld staan veel vrijstaande woningen en boerderijen, vaak met een installatie die in de loop der jaren is uitgebreid. Bij zulke woningen leggen wij geregeld een grondkabel naar schuur of bijgebouw en brengen wij de groepenkast weer op orde.",
  faq=[("Werken jullie ook in Voorthuizen en Kootwijkerbroek?","Ja. Alle kernen van de gemeente Barneveld vallen binnen ons werkgebied."),
       ("Leggen jullie ook stroom naar een schuur of bijgebouw?","Ja. Wij leggen de grondkabel aan, plaatsen een kleine verdeelkast met aardlekbeveiliging en sluiten alles aan op een eigen groep.")],
  buren=["Nijkerk","Scherpenzeel","Veenendaal","Woudenberg"], img="graafwerk.jpg", pos="50% 50%"),
 dict(n="Nieuwegein", reg="Utrecht en de Heuvelrug", nb="",
  kern=["Jutphaas","Zuilenstein","Batau","Doorslag","Galecop","Fokkesteeg","Hoogzandveld","Vreeswijk"],
  intro=["In Nieuwegein werken wij in alle wijken, van Galecop en Batau tot Vreeswijk. Particulieren bellen ons voor een nieuwe groepenkast, een kookgroep of een complete keukenvoorbereiding.",""],
  woon="Een groot deel van Nieuwegein is gebouwd in de jaren 70 en 80. In wijken als Batau, Doorslag en Galecop is de groepenkast vaak nog origineel, met weinig aardlekbeveiliging en geen ruimte voor extra groepen.",
  faq=[("Is mijn groepenkast uit de jaren 70 of 80 nog goed?","Vaak werkt hij nog, maar hij heeft meestal te weinig aardlekbeveiliging. Doe de gratis meterkast-check of stuur ons een foto."),
       ("Werken jullie ook in Vreeswijk?","Ja, ook in het oude centrum van Vreeswijk. Bij oudere panden denken wij vooraf mee over het leidingverloop.")],
  buren=["Utrecht","Houten","Zeist","Bunnik"], img="groepenkast-abb.jpg", pos="50% 30%"),
 dict(n="Houten", reg="Utrecht en de Heuvelrug", nb="",
  kern=["Houten","'t Goy","Tull en 't Waal","Schalkwijk"],
  intro=["In Houten en de kernen 't Goy, Tull en 't Waal en Schalkwijk werken wij voor woningen en bedrijven. Van een extra groep tot een complete keukenvoorbereiding.",""],
  woon="In Houten-Noord is bijna alles gebouwd vóór 2000; daar komen wij nog veel groepenkasten tegen die te klein zijn voor inductie of een warmtepomp. In Houten-Zuid zijn de woningen nieuwer en gaat het vaker om uitbreiden voor een thuisbatterij of extra groepen.",
  faq=[("Kunnen jullie mijn groepenkast uitbreiden voor inductie?","Ja. Is er ruimte, dan plaatsen wij een kookgroep. Zo niet, dan breiden wij de kast uit of vervangen wij hem."),
       ("Werken jullie ook in Schalkwijk en 't Goy?","Ja, alle kernen van de gemeente Houten vallen binnen ons werkgebied.")],
  buren=["Nieuwegein","Bunnik","Utrecht","Zeist"], img="meterkast-nieuw.jpg", pos="50% 40%"),
 dict(n="Bunnik", reg="Utrecht en de Heuvelrug", nb="",
  kern=["Bunnik","Odijk","Werkhoven"],
  intro=["In Bunnik, Odijk en Werkhoven werken wij voor particulieren en bedrijven. Vanuit Amersfoort zijn wij via de A28 en Zeist snel in de gemeente.",""],
  woon="Het grootste deel van de woningen in Bunnik en Odijk is gebouwd vóór 2000. Bij een verbouwing of nieuwe keuken blijkt de groepenkast dan vaak te klein, en soms is vervangen de beste keuze.",
  faq=[("Werken jullie ook in Werkhoven?","Ja. Bunnik, Odijk en Werkhoven vallen allemaal binnen ons werkgebied."),
       ("Kan ik eerst een foto van mijn meterkast sturen?","Ja. Met een foto kunnen wij vaak al een vaste prijs maken. Stuur hem mee met uw offerteaanvraag of via WhatsApp.")],
  buren=["Zeist","Houten","Utrecht","Utrechtse Heuvelrug"], img="woning-avond.jpg", pos="50% 60%"),
 dict(n="Utrechtse Heuvelrug", reg="Utrecht en de Heuvelrug", nb="",
  kern=["Driebergen","Doorn","Maarn","Leersum","Amerongen"],
  intro=["In Driebergen, Doorn, Maarn, Leersum en Amerongen werken wij voor woningen en bedrijven. Ook in oudere villa's en vrijstaande huizen, waar de installatie netjes moet worden weggewerkt.",""],
  woon="Op de Heuvelrug is het merendeel van de woningen gebouwd vóór 2000, met veel vrijstaande huizen en villa's. De installatie is daar vaak in stukken uitgebreid; dan loont het om alles door te meten en de groepenkast te vernieuwen.",
  faq=[("Werken jullie ook in oudere villa's?","Ja. Wij denken vooraf mee over het leidingverloop, zodat nieuwe leidingen netjes worden weggewerkt."),
       ("Leggen jullie ook tuin- en buitenverlichting aan?","Ja. Grondkabel, buitenstopcontacten en verlichting op een eigen groep met schakelaar of bewegingsmelder.")],
  buren=["Zeist","Woudenberg","Veenendaal","Bunnik"], img="woning-avond.jpg", pos="50% 50%"),
 dict(n="Eemnes", reg="Regio Amersfoort", nb="",
  kern=["Eemnes","Noordbuurt","Zuidbuurt"],
  intro=["Eemnes ligt vlak bij Baarn en Amersfoort. Wij werken hier voor particulieren in Noordbuurt en Zuidbuurt en voor bedrijven op het bedrijventerrein.",""],
  woon="Een groot deel van de woningen in Noordbuurt en Zuidbuurt is gebouwd vóór 2000. Bij een nieuwe keuken, inductie of een thuisbatterij is de groepenkast dan vaak te klein.",
  faq=[("Hoe snel zijn jullie in Eemnes?","Eemnes ligt vlak bij Amersfoort, dus wij zijn meestal snel ter plaatse. Bij een storing bent u 24/7 welkom om te bellen."),
       ("Doen jullie ook bedrijfspanden in Eemnes?","Ja. Voor bedrijven doen wij aanleg, onderhoud, storingen en NEN 3140-inspecties.")],
  buren=["Baarn","Soest","Bunschoten-Spakenburg","Amersfoort"], img="team-bus.jpg", pos="50% 50%"),
 dict(n="Scherpenzeel", reg="Gelderse Vallei", nb="",
  kern=["Scherpenzeel"],
  intro=["In Scherpenzeel werken wij voor particulieren en bedrijven. Het dorp ligt tussen Woudenberg en Barneveld, op korte afstand van ons bedrijf in Amersfoort.",""],
  woon="In Scherpenzeel staan veel eengezinswoningen en vrijstaande huizen. Wij vervangen hier groepenkasten, leggen kookgroepen aan en maken keukens klaar voor montage.",
  faq=[("Werken jullie ook in het buitengebied van Scherpenzeel?","Ja. Ook bij boerderijen en vrijstaande woningen buiten het dorp."),
       ("Kan ik een storing ook 's avonds melden?","Ja. Onze storingsdienst is 24/7 bereikbaar op 085 303 92 93.")],
  buren=["Woudenberg","Barneveld","Veenendaal","Leusden"], img="thuisbatterij-installatie.jpg", pos="50% 50%"),
]


SVC_LINKS = [("panel","Groepenkast vervangen","groepenkast-vervangen.html"),("alert","Storing verhelpen (24/7)","storingen.html"),
             ("pot","Kookgroep & perilex","inductiekookplaat-aansluiten.html"),("home","Keukeninstallatie","keukeninstallatie.html"),
             ("bulb","Verlichting","verlichting.html"),("plug","Stopcontacten & schakelaars","stopcontacten.html"),
             ("bolt","Krachtstroom (3-fase)","krachtstroom.html"),("check","NEN 3140-inspectie","nen-3140-inspectie.html")]

def city_page(c, g):
    ic, shell, TEL, TELH, URL = g["ic"], g["shell"], g["TEL"], g["TELH"], g["URL"]
    n = c["n"]
    kern = "".join(f"<li>{k}</li>" for k in c["kern"])
    svc = "".join(f'<a class="lp-s" href="{u}"><span class="si">{ic(i)}</span><b>{t}</b><span class="lp-in">in {n}</span></a>' for i,t,u in SVC_LINKS)
    gen_faq = [(f"Wat kost een elektricien in {n}?","Dat hangt af van de klus. U krijgt altijd een vaste prijs vooraf, na een opname of op basis van foto's. Zo weet u wat het kost voordat wij beginnen."),
               (f"Zijn jullie in {n} ook 's avonds en in het weekend bereikbaar?","Ja. Bij een storing zijn wij 24/7 bereikbaar op 085 303 92 93.")]
    faqs = c["faq"] + gen_faq
    faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)
    buren = "".join(f'<a href="{slug(b)}.html">{ic("pin")}Elektricien {b}</a>' for b in c["buren"])
    intro = "".join(f"<p>{p}</p>" for p in c["intro"])
    from kaarten import wijkkaart
    wijk = wijkkaart(n, ic)
    main = f'''
<section class="lp-hero"><div class="c lp-hg">
<div><nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <a href="werkgebied.html">Werkgebied</a> / <span>{n}</span></nav>
<span class="eyebrow">{c["reg"]}</span>
<h1>Elektricien in {n}</h1>
<p class="hero-sub">Storing, nieuwe groepenkast, kookgroep, verlichting of een complete keukeninstallatie in {n}. Vakkundig volgens NEN 1010, met een vaste prijs vooraf.</p>
<div class="st-b"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="btn btn-line" href="tel:{TELH}">{ic("phone")} {TEL}</a></div>
<ul class="lp-usp"><li>{ic("clock")}24/7 storingsdienst</li><li>{ic("euro")}Vaste prijs vooraf</li><li>{ic("shield")}NEN 1010 · NEN 3140 · VCA</li></ul></div>
<div class="lp-img"><img src="img/{c["img"]}" alt="Elektricien Van Asch aan het werk in de regio {n}" style="object-position:{c["pos"]}" fetchpriority="high"></div>
</div></section>

<section class="sec" style="padding-top:0"><div class="c lp-two">
<div class="lp-txt"><h2>Uw elektricien voor {n} en omgeving</h2>{intro}</div>
<aside class="lp-box"><b>Werkgebied {n}</b><ul class="lp-kern">{kern}</ul>
<dl><dt>Netbeheerder</dt><dd>{c["nb"]}</dd><dt>Storing</dt><dd><a href="tel:{TELH}">{TEL}</a> (24/7)</dd><dt>Vestiging</dt><dd>Bitterkruid 23, Amersfoort</dd></dl></aside>
</div></section>

<section class="sec"><div class="c">
<h2>Woningen en installaties in {n}</h2>
<p class="lp-lead">{c["woon"]}</p>
<a class="mkt lp-mkt" href="meterkast-check.html"><div class="mkt-t"><span class="eyebrow">Gratis meterkast-check</span><h3>Is uw meterkast in {n} nog in goede staat?</h3><p>7 korte vragen, direct advies. Daarna kunt u meteen een gratis offerte aanvragen.</p><span class="btn btn-cta">Doe de meterkast-check {ic("arrow")}</span></div></a>
</div></section>

{wijk}

<section class="sec"><div class="c">
<div class="head-row"><div><span class="eyebrow">Werkzaamheden</span><h2>Wat wij doen in {n}</h2></div><a class="btn btn-line" href="werkzaamheden.html">Alle werkzaamheden</a></div>
<div class="lp-svc">{svc}</div>
</div></section>

<section class="sec" style="padding-top:0"><div class="c">
<div class="storing"><div class="st-l"><span class="pill">{ic("alert")} Storingsdienst 24/7</span>
<h2>Storing in {n}? Bel direct.</h2>
<p>Stroom uitgevallen of slaat de aardlek steeds af? Wij zijn dag en nacht bereikbaar en maken uw installatie zo snel mogelijk weer veilig.</p>
<div class="st-b"><a class="btn btn-cta" href="tel:{TELH}">{ic("phone")} Bel {TEL}</a><a class="btn btn-ghost" href="storingen.html">Meer over storingen</a></div></div>
<div class="st-r"><b>Wat kunt u eerst zelf doen?</b><ol><li><b>Kijk in de meterkast.</b>Welke schakelaar staat omlaag: een groep of de aardlekschakelaar?</li><li><b>Haal stekkers eruit.</b>Van apparaten op de groep die uitviel, en schakel weer in.</li><li><b>Blijft het afslaan?</b>Laat de groep uit en bel ons.</li></ol></div></div>
</div></section>

<section class="sec sec--stone"><div class="c faq">
<div><span class="eyebrow">Veelgestelde vragen</span><h2>Elektricien {n}</h2><p class="sub">Staat uw vraag er niet tussen? Bel ons, wij denken graag mee.</p><a class="btn btn-dark" href="tel:{TELH}">{ic("phone")} {TEL}</a></div>
<div>{faq}</div>
</div></section>

<section class="sec"><div class="c">
<h2>Ook actief in de buurt van {n}</h2>
<div class="wg" style="margin-top:18px">{buren}</div>
</div></section>

<section class="sec" style="padding-top:0"><div class="c">
<div class="cta"><div><h2>Elektricien nodig in {n}?</h2><p style="margin:0">Vraag een offerte aan of bel ons. Wij reageren binnen 1 werkdag, bij storing direct.</p></div>
<div class="b"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="btn btn-ghost" href="tel:{TELH}">{ic("phone")} Bel {TEL}</a></div></div>
</div></section>
'''
    page = slug(n) + ".html"
    ld = json.dumps({"@context":"https://schema.org","@graph":[
        {"@type":"Electrician","@id":URL+"/#org","name":"Van Asch Elektrotechniek","url":URL+"/","telephone":"+31 85 303 92 93",
         "address":{"@type":"PostalAddress","streetAddress":"Bitterkruid 23","postalCode":"3824 ND","addressLocality":"Amersfoort","addressCountry":"NL"}},
        {"@type":"Service","name":f"Elektricien {n}","serviceType":"Elektrotechnische installaties en storingen","provider":{"@id":URL+"/#org"},
         "areaServed":{"@type":"City","name":n},"url":URL+"/"+page},
        {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]},
        {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":URL+"/"},{"@type":"ListItem","position":2,"name":"Werkgebied","item":URL+"/werkgebied.html"},{"@type":"ListItem","position":3,"name":f"Elektricien {n}","item":URL+"/"+page}]}]},ensure_ascii=False)
    title = f"Elektricien {n} | Storing 24/7, groepenkast, keuken | Van Asch"
    desc = f"Elektricien in {n}: storingen (24/7), groepenkast vervangen, kookgroep en perilex, keukeninstallaties en verlichting. Vaste prijs vooraf. Van Asch Elektrotechniek uit Amersfoort."
    return shell(title, desc, page, main, ld, "", "page-lp")

def werkgebied_page(g):
    from kaarten import regiokaart
    ic, shell, TEL, TELH, URL = g["ic"], g["shell"], g["TEL"], g["TELH"], g["URL"]
    groups = {}
    for c in CITIES: groups.setdefault(c["reg"], []).append(c)
    blocks = ""
    for reg, cs in groups.items():
        cards = "".join(f'<a class="wgc" href="{slug(c["n"])}.html"><b>{ic("pin")}Elektricien {c["n"]}</b><span>{", ".join(c["kern"][:4])}{"…" if len(c["kern"])>4 else ""}</span>{("<small>Netbeheerder: "+c["nb"]+"</small>") if c["nb"] else ""}</a>' for c in cs)
        blocks += f'<h2 class="wgh">{reg}</h2><div class="wgg">{cards}</div>'
    main = f'''
<section class="lp-hero"><div class="c">
<nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Werkgebied</span></nav>
<span class="eyebrow">Werkgebied</span>
<h1>Elektricien in Amersfoort en Midden-Nederland</h1>
<p class="hero-sub" style="max-width:44em">Van Asch Elektrotechniek werkt vanuit Amersfoort. Het meeste werk doen wij in Midden-Nederland, van Nijkerk en Bunschoten tot Utrecht, Zeist en De Bilt. Voor bedrijven, VvE's en grotere projecten werken wij landelijk.</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="c"><div class="wg-map">{regiokaart(ic,"full")}</div>{blocks}
<p class="lp-lead" style="margin-top:34px">Staat uw plaats er niet tussen? Bel ons op <a href="tel:{TELH}">{TEL}</a>. Wij werken ook in de omliggende dorpen en voor projecten in heel Nederland.</p>
</div></section>'''
    ld = json.dumps({"@context":"https://schema.org","@type":"Electrician","@id":URL+"/#org","name":"Van Asch Elektrotechniek","url":URL+"/",
        "areaServed":[{"@type":"City","name":c["n"]} for c in CITIES]+[{"@type":"Country","name":"Nederland"}]},ensure_ascii=False)
    return shell("Werkgebied: elektricien in Amersfoort, Utrecht en Midden-Nederland | Van Asch",
                 "Van Asch Elektrotechniek werkt vanuit Amersfoort in Hoogland, Leusden, Soest, Baarn, Bunschoten-Spakenburg, Woudenberg, Nijkerk, Utrecht, Zeist en De Bilt.",
                 "werkgebied.html", main, ld, "", "page-lp")

_FOTO = [("p/groepenkast-nieuw-3fase.jpg","50% 40%"),("p/keuken-donker.jpg","50% 55%"),("p/verdeelkast-bedrijf.jpg","50% 30%"),
         ("p/verlichting-nissen.jpg","60% 50%"),("p/groepenkast-uitgebreid.jpg","50% 40%"),("p/keuken-klaar-1.jpg","50% 45%"),
         ("p/meterruimte-vve.jpg","35% 45%"),("p/nieuwbouw-vloer.jpg","50% 55%"),("p/keuken-nieuw-1.jpg","50% 40%"),
         ("p/verlichting-hal.jpg","50% 20%"),("p/keuken-donker-ovens.jpg","50% 40%"),("p/renovatie-leidingen.jpg","50% 45%")]
for _i, _c in enumerate(CITIES):
    _c["img"], _c["pos"] = _FOTO[_i % len(_FOTO)]

def get(g):
    pages = {slug(c["n"]) + ".html": (lambda c=c: city_page(c, g)) for c in CITIES}
    pages["werkgebied.html"] = lambda: werkgebied_page(g)
    return pages
