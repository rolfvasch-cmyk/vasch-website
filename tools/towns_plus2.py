# Extra inhoud voor 15 plaatspagina's (idempotent: marker <!--plus-->). Netbeheerder: provincie Utrecht = Stedin; Gelderland/Gooi = Liander.
import json,re,sys
C='/home/claude/vasch-website/vasch-site/content/'
def a(href,txt): return f'<a href="{{{{U}}}}/{href}/">{txt}</a>'
VAST='U krijgt vooraf een vaste prijs, eigen monteurs en bij oplevering een nieuw groepenschema.'
def nb_stedin(N): return (f'Wie is de netbeheerder in {N}?',f'In {N} is dat Stedin. Wilt u uw aansluiting verzwaren, bijvoorbeeld naar 3-fase, dan vraagt u dat bij Stedin aan. Wij helpen met de aanvraag en passen de groepenkast aan.')
T={
'baarn':dict(N='Baarn',vaak=[
 ('Villa\'s en karakteristieke woningen.',f'In de oudere delen van Baarn en rond het P.H.W.park vernieuwen wij installaties die in stukken zijn uitgebreid. Wij meten alles door, leggen waar nodig {a("kennisbank-geen-aarding","aarding")} aan en plaatsen een {a("groepenkast-vervangen","nieuwe groepenkast")}.'),
 ('Baarn-Noord, Eemdal en Eemland.',f'Hier staan veel eengezinswoningen waar de groepenkast nog uit de bouwtijd stamt. Voor inductie of een warmtepomp {a("groepenkast-uitbreiden","breiden wij de kast uit")}, eventueel met een {a("3-fase-aansluiting","3-fase aansluiting")}.'),
 ('Lage Vuursche en het buitengebied.',f'Rond vrijstaande huizen leggen wij kabels naar schuren en tuinhuizen, en {a("verlichting","buitenverlichting")} langs oprit en tuin.'),
 ('Keuken en duurzaam.',f'Wij maken uw keuken klaar voor montage en installeren {a("thuisbatterij","thuisbatterijen")}. Zie {a("keuken-voorbereiden","keuken voorbereiden")}.')],
 wij=f'Baarn ligt vlak bij Amersfoort, waar wij gevestigd zijn. Daardoor zijn wij snel ter plaatse, ook bij een storing buiten kantoortijd. In Baarn is Stedin de netbeheerder. {VAST}',
 faq=[nb_stedin('Baarn'),('Kunnen jullie een installatie in een villa in delen vernieuwen?','Ja. Wij meten eerst alles door en maken een plan. Daarna vernieuwen wij in één keer of in fases, bijvoorbeeld per verdieping of samen met een verbouwing.')]),
'barneveld':dict(N='Barneveld',vaak=[
 ('Barneveld-dorp.',f'In de oudere straten rond het centrum vervangen wij groepenkasten met weinig aardlekbeveiliging. In de nieuwere wijken gaat het vaker om een extra groep of een {a("thuisbatterij","thuisbatterij")}.'),
 ('Voorthuizen, Kootwijkerbroek en Garderen.',f'Hier werken wij veel in vrijstaande woningen en twee-onder-een-kappers. Voor inductie of een warmtepomp is de kast vaak te klein; wij {a("groepenkast-uitbreiden","breiden hem uit")} of {a("groepenkast-vervangen","vervangen hem")}.'),
 ('Boerderijen en het buitengebied.',f'Rond Terschuur, Stroe, Zwartebroek en De Glind leggen wij grondkabels naar stallen, schuren en werkplaatsen, vaak met {a("krachtstroom-amersfoort","krachtstroom")}. Ook {a("kennisbank-tussenmeter","tussenmeters")} voor een bijgebouw of verhuurde ruimte.'),
 ('Bedrijven.',f'Voor ondernemers doen wij installaties, storingen en {a("nen-3140-inspectie","NEN 3140-inspecties")}. Zie {a("bedrijfsinstallaties","bedrijfsinstallaties")}.')],
 wij=f'Barneveld ligt in Gelderland, ten oosten van Amersfoort. Daardoor zijn wij snel ter plaatse. Het verschil zit in de netbeheerder: dat is hier meestal Liander, niet Stedin. Wij weten hoe die aanvraag loopt en regelen het voor u. {VAST}',
 faq=[('Wie is de netbeheerder in Barneveld?','Meestal Liander. Op mijnaansluiting.nl ziet u het voor uw adres. Wilt u verzwaren, dan helpen wij met de aanvraag en passen wij de groepenkast aan.'),('Kunnen jullie krachtstroom aanleggen in een stal of werkplaats?','Ja. Wij leggen een grondkabel met een eigen verdeelkast in het bijgebouw, met krachtgroepen waar u ze nodig heeft.')]),
'bunnik':dict(N='Bunnik',vaak=[
 ('Bunnik-dorp.',f'Veel woningen zijn gebouwd vóór 2000. Bij een nieuwe keuken of inductie is de groepenkast dan vaak te klein. Wij {a("groepenkast-uitbreiden","breiden de kast uit")} of {a("groepenkast-vervangen","vervangen hem")}.'),
 ('Odijk.',f'Hier gaat het vaak om extra groepen, een {a("3-fase-aansluiting","3-fase aansluiting")} voor een warmtepomp of de voorbereiding op een {a("thuisbatterij","thuisbatterij")}.'),
 ('Werkhoven en het buitengebied.',f'Rond boerderijen en vrijstaande huizen leggen wij stroom aan naar schuren en tuinhuizen, en {a("verlichting","buitenverlichting")}.'),
 ('Verbouwen en keuken.',f'Bij een verbouwing passen wij de elektra aan en maken wij uw keuken klaar voor montage. Zie {a("nieuwbouw-renovatie","nieuwbouw en renovatie")}.')],
 wij=f'Vanuit Amersfoort zijn wij snel in Bunnik, Odijk en Werkhoven. In de gemeente Bunnik is Stedin de netbeheerder. {VAST}',
 faq=[nb_stedin('Bunnik'),('Kunnen jullie de elektra aanpassen tijdens een verbouwing?','Ja. Wij stemmen af met de aannemer en zorgen dat leidingen en dozen op tijd liggen, voordat de wanden dicht gaan.')]),
'bunschoten-spakenburg':dict(N='Bunschoten-Spakenburg',vaak=[
 ('Het oude centrum van Spakenburg.',f'Hier staan oudere woningen met een kleine meterkast. Wij plaatsen een compacte {a("groepenkast-vervangen","nieuwe groepenkast")} en leggen waar nodig {a("kennisbank-geen-aarding","aarding")} aan.'),
 ('Nieuwere wijken in Bunschoten.',f'De groepenkast zit vaak vol zodra er inductie, een warmtepomp of een {a("thuisbatterij","thuisbatterij")} bij komt. Wij {a("groepenkast-uitbreiden","breiden de kast uit")}, eventueel met een {a("3-fase-aansluiting","3-fase aansluiting")}.'),
 ('Eemdijk en de polder.',f'Rond boerderijen en vrijstaande woningen leggen wij grondkabels naar schuren en bijgebouwen, soms met {a("krachtstroom-amersfoort","krachtstroom")}.'),
 ('Ondernemers.',f'Voor bedrijven in Bunschoten-Spakenburg doen wij installaties, storingen en {a("nen-3140-inspectie","NEN 3140-inspecties")}.')],
 wij=f'Bunschoten-Spakenburg grenst aan Amersfoort. Daardoor zijn wij snel ter plaatse. In Bunschoten-Spakenburg is Stedin de netbeheerder. {VAST}',
 faq=[nb_stedin('Bunschoten-Spakenburg'),('Past een nieuwe groepenkast in een kleine meterkast?','Meestal wel. Wij kiezen dan een compacte kast en kijken of de indeling slimmer kan. Stuur gerust eerst een foto.')]),
'de-bilt':dict(N='De Bilt',vaak=[
 ('Bilthoven.',f'In de villa\'s en vrijstaande huizen uit de eerste helft van de vorige eeuw vernieuwen wij oude installaties: {a("kennisbank-draaistoppen-vervangen","draaistoppen eruit")}, aarding erin en een nieuwe groepenkast.'),
 ('De Bilt-Oost en -West.',f'Hier staan veel woningen uit de jaren 50 tot 80. Voor inductie, een warmtepomp of een laadpaal {a("groepenkast-uitbreiden","breiden wij de kast uit")} of plaatsen wij een {a("3-fase-aansluiting","3-fase aansluiting")}.'),
 ('Maartensdijk, Groenekan, Westbroek en Hollandsche Rading.',f'Rond vrijstaande huizen leggen wij kabels naar bijgebouwen en {a("verlichting","tuinverlichting")} aan.'),
 ('Duurzaam.',f'Wij installeren {a("thuisbatterij","thuisbatterijen")} en zorgen dat uw meterkast klaar is voor zonnepanelen en een warmtepomp.')],
 wij=f'Vanuit Amersfoort zijn wij snel in De Bilt en Bilthoven. In de gemeente De Bilt is Stedin de netbeheerder. {VAST}',
 faq=[nb_stedin('De Bilt'),('Kunnen jullie een oude installatie doormeten voordat ik ga verbouwen?','Ja. Wij meten de installatie door en vertellen wat goed is, wat moet en wat u het beste kunt meenemen in de verbouwing.')]),
'eemnes':dict(N='Eemnes',vaak=[
 ('Noordbuurt en Zuidbuurt.',f'Veel woningen zijn gebouwd vóór 2000. Bij een nieuwe keuken, inductie of een {a("thuisbatterij","thuisbatterij")} is de groepenkast dan vaak te klein. Wij {a("groepenkast-uitbreiden","breiden hem uit")} of {a("groepenkast-vervangen","vervangen hem")}.'),
 ('Het oude dorp en de Wakkerendijk.',f'In oudere woningen en boerderijen meten wij de installatie door, leggen wij {a("kennisbank-geen-aarding","aarding")} aan en vernieuwen wij oude bedrading.'),
 ('De Eempolder.',f'Rond boerderijen en vrijstaande huizen leggen wij grondkabels naar schuren en werkplaatsen, soms met {a("krachtstroom-amersfoort","krachtstroom")}.'),
 ('Bedrijven.',f'Voor ondernemers doen wij installaties, storingen en {a("nen-3140-inspectie","NEN 3140-inspecties")}.')],
 wij=f'Eemnes ligt tussen Amersfoort en het Gooi. Wij zijn er snel. In Eemnes is Stedin de netbeheerder. {VAST}',
 faq=[nb_stedin('Eemnes'),('Kunnen jullie mijn meterkast klaarmaken voor een warmtepomp?','Ja. Wij rekenen uit of uw aansluiting het aankan, plaatsen een eigen groep en regelen zo nodig het verzwaren.')]),
'hilversum':dict(N='Hilversum',anchor_h2='<h2>Wat klanten zeggen</h2>',vaak=[
 ('Villawijken zoals Trompenberg en Boomberg.',f'In grote, oudere woningen is de installatie vaak in stukken uitgebreid. Wij meten alles door, leggen {a("kennisbank-geen-aarding","aarding")} aan waar die ontbreekt en plaatsen een {a("groepenkast-vervangen","nieuwe groepenkast")}.'),
 ('Woningen uit de jaren 20 en 30.',f'In de oudere wijken rond het centrum vervangen wij {a("kennisbank-draaistoppen-vervangen","groepenkasten met draaistoppen")} en oude bedrading.'),
 ('Kerkelanden en de Hilversumse Meent.',f'Hier gaat het vaak om een extra groep, een {a("3-fase-aansluiting","3-fase aansluiting")} of de voorbereiding op een {a("thuisbatterij","thuisbatterij")}.'),
 ('Appartementen en VvE\'s.',f'Voor bewoners en VvE\'s doen wij groepenkasten, verlichting in algemene ruimtes en {a("beheer-onderhoud","beheer en onderhoud")}.')],
 wij=f'Vanuit Amersfoort zijn wij snel in Hilversum. Hilversum ligt in Noord-Holland; de netbeheerder is hier Liander, niet Stedin. Wij weten hoe die aanvraag loopt en regelen het voor u. {VAST}',
 faq=[('Wie is de netbeheerder in Hilversum?','Dat is Liander. Wilt u verzwaren, bijvoorbeeld naar 3-fase, dan helpen wij met de aanvraag en passen wij de groepenkast aan.'),('Kunnen jullie in een oude villa nieuwe leidingen trekken zonder alles open te breken?','Vaak wel. Wij gebruiken bestaande buizen en ruimtes waar dat kan. Waar toch gesleuven moet worden, bespreken wij dat vooraf.')]),
'hoogland':dict(N='Hoogland',vaak=[
 ('Het oude dorp.',f'In oudere woningen en boerderijen is de installatie vaak in de loop der jaren uitgebreid. Wij meten alles door en {a("groepenkast-vervangen","vervangen de groepenkast")} waar nodig.'),
 ('Hoogland-West.',f'Hier staan veel eengezinswoningen waar de groepenkast nog origineel is. Voor inductie of een warmtepomp {a("groepenkast-uitbreiden","breiden wij de kast uit")}.'),
 ('Hooglanderveen.',f'Een groot deel van de woningen is na 2000 gebouwd. Hier gaat het vaak om een {a("thuisbatterij","thuisbatterij")}, een {a("3-fase-aansluiting","3-fase aansluiting")} of een extra groep.'),
 ('Buitengebied.',f'Rond boerderijen en vrijstaande huizen leggen wij grondkabels naar schuren, werkplaatsen en tuinhuizen, soms met {a("krachtstroom-amersfoort","krachtstroom")}.')],
 wij=f'Hoogland hoort bij Amersfoort, waar wij gevestigd zijn. Korter kan bijna niet. Stedin is hier de netbeheerder. {VAST}',
 faq=[nb_stedin('Hoogland'),('Kunnen jullie mijn keuken in Hoogland helemaal voorbereiden?','Ja. Wij doen het slopen, de elektra, water en afvoer, stucwerk en schilderwerk, zodat de keukenmonteur direct kan beginnen.')]),
'houten':dict(N='Houten',vaak=[
 ('Houten-Noord.',f'Bijna alles is gebouwd vóór 2000. Wij komen veel groepenkasten tegen die te klein zijn voor inductie of een warmtepomp. Wij {a("groepenkast-uitbreiden","breiden de kast uit")} of {a("groepenkast-vervangen","vervangen hem")}.'),
 ('Houten-Zuid.',f'De woningen zijn nieuwer. Hier gaat het vaker om een {a("thuisbatterij","thuisbatterij")}, extra groepen of een {a("3-fase-aansluiting","3-fase aansluiting")}.'),
 ('Schalkwijk, \'t Goy en Tull en \'t Waal.',f'Rond boerderijen en vrijstaande huizen leggen wij grondkabels naar schuren en bijgebouwen, en {a("verlichting","buitenverlichting")}.'),
 ('Bedrijven.',f'Voor ondernemers in Houten doen wij installaties, storingen en {a("nen-3140-inspectie","NEN 3140-inspecties")}. Zie {a("bedrijfsinstallaties","bedrijfsinstallaties")}.')],
 wij=f'Vanuit Amersfoort rijden wij regelmatig naar Houten. In Houten is Stedin de netbeheerder. {VAST}',
 faq=[nb_stedin('Houten'),('Kunnen jullie een thuisbatterij plaatsen in Houten?','Ja. Wij kijken eerst of uw meterkast er klaar voor is, plaatsen de batterij en sluiten hem aan op een eigen groep.')]),
'nieuwegein':dict(N='Nieuwegein',vaak=[
 ('Batau, Doorslag en Galecop.',f'Een groot deel is gebouwd in de jaren 70 en 80. De groepenkast is vaak nog origineel, met weinig aardlekbeveiliging. Wij {a("groepenkast-vervangen","vervangen de kast")} door een kast met een aardlekautomaat per groep.'),
 ('Fokkesteeg, Zuilenstein en Huis de Geer.',f'Hier gaat het vaak om uitbreiden voor inductie, een warmtepomp of een {a("thuisbatterij","thuisbatterij")}.'),
 ('Vreeswijk en Jutphaas.',f'In de oudere woningen meten wij de installatie door, leggen wij waar nodig {a("kennisbank-geen-aarding","aarding")} aan en vernieuwen wij oude bedrading.'),
 ('Appartementen en bedrijven.',f'Voor VvE\'s doen wij {a("beheer-onderhoud","beheer en onderhoud")}, voor bedrijven installaties en {a("nen-3140-inspectie","NEN 3140-inspecties")}.')],
 wij=f'Vanuit Amersfoort rijden wij regelmatig naar Nieuwegein. In Nieuwegein is Stedin de netbeheerder. {VAST}',
 faq=[nb_stedin('Nieuwegein'),('Kunnen jullie werken in een bewoond appartement?','Ja. Wij plannen het werk in overleg, beperken de stroomonderbreking tot een paar uur en laten alles netjes achter.')]),
'scherpenzeel':dict(N='Scherpenzeel',vaak=[
 ('Eengezinswoningen in het dorp.',f'Wij vervangen groepenkasten, leggen kookgroepen aan voor inductie en {a("groepenkast-uitbreiden","breiden de kast uit")} voor een warmtepomp.'),
 ('Vrijstaande huizen en boerderijen.',f'In het buitengebied leggen wij grondkabels naar schuren en werkplaatsen, soms met {a("krachtstroom-amersfoort","krachtstroom")}.'),
 ('Keukens.',f'Wij maken uw keuken klaar voor montage: slopen, elektra, water, stucwerk en schilderwerk. Zie {a("keuken-voorbereiden","keuken voorbereiden")}.'),
 ('Duurzaam.',f'Wij installeren {a("thuisbatterij","thuisbatterijen")} en zorgen dat uw meterkast klaar is voor zonnepanelen.')],
 wij=f'Scherpenzeel ligt in Gelderland, net over de grens met Utrecht. Wij zijn er vanuit Amersfoort snel. De netbeheerder is hier meestal Liander; op mijnaansluiting.nl ziet u het voor uw adres. {VAST}',
 faq=[('Wie is de netbeheerder in Scherpenzeel?','Meestal Liander. Op mijnaansluiting.nl ziet u het voor uw adres. Wij helpen met een aanvraag voor verzwaren.'),('Kunnen jullie mijn meterkast klaarmaken voor inductie?','Ja. Wij leggen een kookgroep aan, via perilex of 3-fase, en breiden de groepenkast uit als dat nodig is.')]),
'utrechtse-heuvelrug':dict(N='Utrechtse Heuvelrug',vaak=[
 ('Villa\'s in Driebergen en Doorn.',f'In grote, oudere woningen is de installatie vaak in stukken uitgebreid. Wij meten alles door, leggen {a("kennisbank-geen-aarding","aarding")} aan en plaatsen een {a("groepenkast-vervangen","nieuwe groepenkast")}.'),
 ('Leersum, Amerongen en Maarn.',f'Hier werken wij veel in eengezinswoningen en vrijstaande huizen. Voor inductie of een warmtepomp {a("groepenkast-uitbreiden","breiden wij de kast uit")}, eventueel met een {a("3-fase-aansluiting","3-fase aansluiting")}.'),
 ('Buitengebied.',f'Rond vrijstaande huizen leggen wij kabels naar bijgebouwen en {a("verlichting","tuin- en buitenverlichting")}.'),
 ('Duurzaam.',f'Wij installeren {a("thuisbatterij","thuisbatterijen")} en maken uw meterkast klaar voor een warmtepomp.')],
 wij=f'Vanuit Amersfoort zijn wij snel op de Heuvelrug. In de gemeente Utrechtse Heuvelrug is Stedin de netbeheerder. {VAST}',
 faq=[nb_stedin('Utrechtse Heuvelrug'),('Werken jullie in Driebergen, Doorn, Leersum, Amerongen en Maarn?','Ja, in alle kernen van de gemeente Utrechtse Heuvelrug.')]),
'veenendaal':dict(N='Veenendaal',vaak=[
 ('Veenendaal-West, Zuidoost en Zuidwest.',f'Het grootste deel is gebouwd vóór 2000. De groepenkast is vaak aan vervanging toe, zeker bij een nieuwe keuken of inductie. Wij {a("groepenkast-vervangen","vervangen hem")} of {a("groepenkast-uitbreiden","breiden hem uit")}.'),
 ('Het centrum.',f'In oudere woningen en panden met een winkel of bedrijf meten wij de installatie door en vernieuwen wij waar nodig.'),
 ('Nieuwere wijken.',f'Hier gaat het vaak om een {a("thuisbatterij","thuisbatterij")}, een {a("3-fase-aansluiting","3-fase aansluiting")} of extra groepen.'),
 ('Bedrijven.',f'Voor ondernemers doen wij installaties, storingen en {a("nen-3140-inspectie","NEN 3140-inspecties")}. Zie {a("bedrijfsinstallaties","bedrijfsinstallaties")}.')],
 wij=f'Vanuit Amersfoort zijn wij snel in Veenendaal. In het grootste deel van Veenendaal is Stedin de netbeheerder; in een paar wijken in het oosten is dat Liander. Op mijnaansluiting.nl ziet u het voor uw adres. {VAST}',
 faq=[('Wie is de netbeheerder in Veenendaal?','In het grootste deel van Veenendaal Stedin, in een paar wijken in het oosten Liander. Op mijnaansluiting.nl ziet u het voor uw adres. Wij helpen met een aanvraag voor verzwaren.'),('Kunnen jullie een inductiekookplaat aansluiten in Veenendaal?','Ja. Wij leggen de kookgroep aan, via perilex of 3-fase, en breiden de groepenkast uit als dat nodig is.')]),
'woudenberg':dict(N='Woudenberg',vaak=[
 ('Het dorp.',f'In de eengezinswoningen is de groepenkast vaak nog origineel. Voor inductie, een warmtepomp of een {a("thuisbatterij","thuisbatterij")} {a("groepenkast-uitbreiden","breiden wij de kast uit")} of {a("groepenkast-vervangen","vervangen wij hem")}.'),
 ('Het buitengebied.',f'Rond Den Treek, Geerestein, Voskuilen en Rumelaar staan veel vrijstaande woningen, boerderijen en schuren. Wij leggen grondkabels naar bijgebouwen, vaak met {a("krachtstroom-amersfoort","krachtstroom")}.'),
 ('Oudere installaties.',f'Wij meten de installatie door, leggen waar nodig {a("kennisbank-geen-aarding","aarding")} aan en vernieuwen oude bedrading.'),
 ('Keuken en verbouwing.',f'Wij maken uw keuken klaar voor montage en passen de elektra aan bij een verbouwing. Zie {a("keuken-voorbereiden","keuken voorbereiden")}.')],
 wij=f'Woudenberg grenst aan Amersfoort en Leusden. Wij zijn er snel. In Woudenberg is Stedin de netbeheerder. {VAST}',
 faq=[nb_stedin('Woudenberg'),('Kunnen jullie een tussenmeter plaatsen voor een bijgebouw?','Ja. Zo meet u apart wat een schuur, werkplaats of verhuurde ruimte verbruikt.')]),
'zeist':dict(N='Zeist',vaak=[
 ('Zeist-Noord en Bosch en Duin.',f'In grotere, oudere woningen is de installatie vaak in delen uitgebreid. Wij meten alles door en plaatsen een {a("groepenkast-vervangen","nieuwe groepenkast")} met ruimte voor later.'),
 ('Zeist-West en Zeist-Oost.',f'Hier staan veel woningen uit de jaren 50 tot 80. Voor inductie of een warmtepomp {a("groepenkast-uitbreiden","breiden wij de kast uit")}, eventueel met een {a("3-fase-aansluiting","3-fase aansluiting")}.'),
 ('Den Dolder en Austerlitz.',f'Rond vrijstaande huizen leggen wij kabels naar bijgebouwen en {a("verlichting","buitenverlichting")} aan.'),
 ('Appartementen en bedrijven.',f'Voor VvE\'s doen wij {a("beheer-onderhoud","beheer en onderhoud")}, voor bedrijven installaties en {a("nen-3140-inspectie","NEN 3140-inspecties")}.')],
 wij=f'Vanuit Amersfoort zijn wij snel in Zeist. In Zeist is Stedin de netbeheerder. {VAST}',
 faq=[nb_stedin('Zeist'),('Kunnen jullie een thuisbatterij plaatsen in Zeist?','Ja. Wij kijken eerst of uw meterkast er klaar voor is, plaatsen de batterij en sluiten hem aan op een eigen groep.')]),
}
man=json.load(open(C+'manifest.json'))
for k,d in T.items():
    f=C+f'elektricien-{k}.html'; t=open(f).read()
    if '<!--plus-->' in t: print('al gedaan',k); continue
    N=d['N']
    paras=''.join(f'<p><b>{h}</b> {p}</p>' for h,p in d['vaak'])
    blok=(f'<!--plus--><section class="x-sec"><div class="c x-split">\n<div><h2>Elektra in {N}: wat wij het vaakst doen</h2></div>\n'
          f'<div><p class="x-lead">Elke kern en wijk heeft zijn eigen soort werk. Zo weet u wat u van ons kunt verwachten.</p>\n{paras}</div>\n</div></section>\n'
          f'<section class="x-sec x-sec--stone"><div class="c x-split">\n<div><h2>Uw elektricien voor {N}</h2></div>\n<div><p class="x-lead">{d["wij"]}</p>\n'
          f'<ul class="x-ticks"><li>Gecertificeerd: NEN 1010, NEN 3140 en VCA</li><li>Vaste prijs vooraf, na opname of foto\'s</li><li>24/7 storingsdienst: 085 303 92 93</li></ul></div>\n</div></section>\n')
    anchor='<section class="rv">'
    assert t.count(anchor)==1,k
    t=t.replace(anchor,blok+anchor)
    fq=''.join(f'<details><summary>{q}</summary><p>{an}</p></details>' for q,an in d['faq'])
    i=t.find('<div class="x-faq">'); assert i>0,k
    j=t.find('</div>',i)
    t=t[:j]+fq+t[j:]
    open(f,'w').write(t)
    ld=json.loads(man[f'elektricien-{k}']['ld'])
    hit=False
    for g in ld.get('@graph',[]):
        if g['@type']=='FAQPage':
            hit=True
            for q,an in d['faq']: g['mainEntity'].append({'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':an}})
    assert hit,k
    man[f'elektricien-{k}']['ld']=json.dumps(ld,ensure_ascii=False)
    print('ok',k)
open(C+'manifest.json','w').write(json.dumps(man,ensure_ascii=False,indent=0))
