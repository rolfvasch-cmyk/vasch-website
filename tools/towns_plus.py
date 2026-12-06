# Extra inhoud voor Leusden, Soest, Nijkerk en Utrecht (idempotent: marker <!--plus-->)
import json,re,sys
C='/home/claude/vasch-website/vasch-site/content/'
def a(href,txt): return f'<a href="{{{{U}}}}/{href}/">{txt}</a>'
T={
'leusden':dict(
 vaak=[
  ('Woningen uit de jaren 70 tot 90 in Leusden-Centrum.', f'Hier is de groepenkast vaak nog de eerste. Wilt u inductie, een warmtepomp of een laadpaal, dan is er meestal te weinig ruimte of aardlekbeveiliging. Wij {a("groepenkast-uitbreiden","breiden de kast uit")} of {a("groepenkast-vervangen","vervangen hem")}, met ruimte voor wat er later nog bij komt.'),
  ('Leusden-Zuid.', f'De woningen zijn hier jonger, maar ook die installaties zijn niet gemaakt voor het huidige verbruik. Vaak gaat het om een extra groep, een {a("3-fase-aansluiting","3-fase aansluiting")} of de voorbereiding op een {a("thuisbatterij","thuisbatterij")}.'),
  ('Achterveld en Stoutenburg.', f'Rond vrijstaande huizen en boerderijen leggen wij vaak stroom aan naar een schuur, tuinhuis of werkplaats, soms met {a("krachtstroom-amersfoort","krachtstroom")}. De kabel gaat dan netjes de grond in, met een eigen groep in de meterkast.'),
  ('Keukens en verbouwingen.', f'Voor een nieuwe keuken doen wij het hele voorwerk: slopen, elektra, water, stucwerk en schilderwerk. Zie {a("keuken-voorbereiden","keuken voorbereiden")}.')],
 wij=f'Van Asch Elektrotechniek zit in Amersfoort, op een paar kilometer van Leusden. Daardoor zijn wij snel ter plaatse, ook bij een storing buiten kantoortijd. In Leusden is Stedin de netbeheerder, net als in Amersfoort. Moet uw aansluiting zwaarder, dan regelen wij de aanvraag en passen wij de groepenkast aan. U krijgt vooraf een vaste prijs, eigen monteurs en bij oplevering een nieuw groepenschema.',
 faq=[('Hoe snel zijn jullie in Leusden?','Leusden grenst aan Amersfoort, waar wij gevestigd zijn. Voor een geplande klus spreken wij een datum af die u past. Bij een storing bent u dag en nacht welkom op 085 303 92 93.'),
      ('Wie is de netbeheerder in Leusden?','Dat is Stedin. Wilt u uw aansluiting verzwaren, bijvoorbeeld naar 3-fase, dan vraagt u dat bij Stedin aan. Wij helpen met de aanvraag en passen de groepenkast aan.')]),
'soest':dict(
 vaak=[
  ('Oudere villa\'s en vrijstaande huizen.', f'Rond Soestdijk, Soestduinen en de Eng is de installatie vaak in stukken uitgebreid. Wij meten de hele installatie door, leggen waar nodig {a("kennisbank-geen-aarding","aarding")} aan en zetten een {a("groepenkast-vervangen","nieuwe groepenkast")} neer.'),
  ('Woningen uit de jaren 60 tot 80 in Soest-Zuid, Smitsveen en Overhees.', f'Hier zien wij vaak groepenkasten met maar één of twee aardlekschakelaars. Voor inductie of een warmtepomp breiden wij de kast uit, eventueel met een {a("3-fase-aansluiting","3-fase aansluiting")}.'),
  ('Soesterberg.', f'Naast oudere woningen staan hier ook nieuwe wijken. Daar gaat het vaak om een extra groep, {a("verlichting","verlichting")} in huis en tuin of de aansluiting van een {a("thuisbatterij","thuisbatterij")}.'),
  ('Bedrijven en winkels.', f'Voor ondernemers in Soest doen wij installaties, storingen en {a("nen-3140-inspectie","NEN 3140-inspecties")}. Zie ook {a("bedrijfsinstallaties","bedrijfsinstallaties")}.')],
 wij=f'Vanuit Amersfoort zijn wij via de Amersfoortseweg snel in Soest en Soesterberg. In de gemeente Soest is Stedin de netbeheerder. Moet uw aansluiting zwaarder, dan regelen wij de aanvraag en passen wij de groepenkast aan. U krijgt vooraf een vaste prijs, eigen monteurs en bij oplevering een nieuw groepenschema.',
 faq=[('Wie is de netbeheerder in Soest?','In Soest en Soesterberg is dat Stedin. Een zwaardere aansluiting vraagt u daar aan; wij helpen met de aanvraag en passen de groepenkast aan.'),
      ('Kunnen jullie een oude installatie in een villa in Soest vernieuwen?','Ja. Wij meten eerst de hele installatie door. Daarna vernieuwen wij in delen of in één keer, zodat u weet wat er gebeurt en wat het kost.')]),
'nijkerk':dict(
 vaak=[
  ('Nijkerk-stad.', f'In de oudere straten rond het centrum komen wij groepenkasten tegen met weinig aardlekbeveiliging. Wij {a("groepenkast-vervangen","vervangen de kast")} en zorgen dat elke groep goed beveiligd is.'),
  ('Hoevelaken.', f'Hier zien wij veel groepenkasten die nog uit de bouwtijd van de woning stammen. Bij inductie, een warmtepomp of een laadpaal is de kast vaak te klein; wij {a("groepenkast-uitbreiden","breiden hem uit")} of zetten een nieuwe neer.'),
  ('Nijkerkerveen, Holkerveen en het buitengebied.', f'Rond boerderijen en vrijstaande huizen leggen wij stroom aan naar schuren en werkplaatsen, ook {a("krachtstroom-amersfoort","krachtstroom")}.'),
  ('Duurzaam en keuken.', f'Wij installeren {a("thuisbatterij","thuisbatterijen")} en maken uw keuken klaar voor montage: slopen, elektra, water, stucwerk en schilderwerk. Zie {a("keuken-voorbereiden","keuken voorbereiden")}.')],
 wij=f'Nijkerk ligt in Gelderland, maar direct naast Amersfoort. Daardoor zijn wij snel ter plaatse. Het verschil zit in de netbeheerder: dat is hier meestal Liander, niet Stedin. Wij weten hoe die aanvraag loopt en regelen het voor u. U krijgt vooraf een vaste prijs, eigen monteurs en bij oplevering een nieuw groepenschema.',
 faq=[('Hoe snel zijn jullie in Nijkerk en Hoevelaken?','Wij zijn gevestigd in Amersfoort, vlak bij Hoevelaken en Nijkerk. Voor een geplande klus spreken wij een datum af die u past. Bij een storing bent u dag en nacht welkom op 085 303 92 93.'),
      ('Regelen jullie ook de 3-fase aansluiting bij Liander?','Ja. Wij helpen met de aanvraag bij Liander en passen daarna uw groepenkast aan, zodat alles in één keer goed is.')]),
'utrecht':dict(
 vaak=[
  ('Vooroorlogse woningen in Oost, Zuid en West.', f'Hier vervangen wij {a("kennisbank-draaistoppen-vervangen","groepenkasten met draaistoppen")}, leggen wij aarding aan en vernieuwen wij oude bedrading. In smalle meterkasten kiezen wij een compacte kast.'),
  ('Flats in Overvecht en appartementen.', f'Voor bewoners en {a("kennisbank-vve-elektra-verantwoordelijk","VvE\'s")} doen wij groepenkasten, verlichting in algemene ruimtes en storingen.'),
  ('Leidsche Rijn en Vleuten-De Meern.', f'De woningen zijn jonger, maar inductie, een warmtepomp of een {a("thuisbatterij","thuisbatterij")} vraagt vaak om een extra groep of een {a("3-fase-aansluiting","3-fase aansluiting")}.'),
  ('Binnenstad en monumenten.', f'In oude panden werken wij de leidingen netjes weg en denken wij vooraf mee over het leidingverloop. Voor bedrijven doen wij ook {a("nen-3140-inspectie","NEN 3140-inspecties")}.')],
 wij=f'Vanuit Amersfoort zijn wij via de A28 snel in Utrecht. In Utrecht is Stedin de netbeheerder. Moet uw aansluiting zwaarder, dan regelen wij de aanvraag en passen wij de groepenkast aan. U krijgt vooraf een vaste prijs, eigen monteurs en bij oplevering een nieuw groepenschema.',
 faq=[('Wie is de netbeheerder in Utrecht?','In de stad Utrecht is dat Stedin. Een zwaardere aansluiting vraagt u daar aan; wij helpen met de aanvraag en passen de groepenkast aan.'),
      ('Kunnen jullie in een bewoond appartement werken?','Ja. Wij plannen het werk in overleg, beperken de stroomonderbreking tot een paar uur en ruimen elke dag netjes op.')]),
}
NAMES={'leusden':'Leusden','soest':'Soest','nijkerk':'Nijkerk','utrecht':'Utrecht'}
man=json.load(open(C+'manifest.json'))
for k,d in T.items():
    f=C+f'elektricien-{k}.html'; t=open(f).read()
    if '<!--plus-->' in t: print('al gedaan',k); continue
    N=NAMES[k]
    paras=''.join(f'<p><b>{h}</b> {p}</p>' for h,p in d['vaak'])
    blok=(f'<!--plus--><section class="x-sec"><div class="c x-split">\n<div><h2>Elektra in {N}: wat wij het vaakst doen</h2></div>\n'
          f'<div><p class="x-lead">Elke wijk in {N} heeft zijn eigen soort werk. Zo weet u wat u van ons kunt verwachten.</p>\n{paras}</div>\n</div></section>\n'
          f'<section class="x-sec x-sec--stone"><div class="c x-split">\n<div><h2>Uw elektricien voor {N}</h2></div>\n<div><p class="x-lead">{d["wij"]}</p>\n'
          f'<ul class="x-ticks"><li>Gecertificeerd: NEN 1010, NEN 3140 en VCA</li><li>Vaste prijs vooraf, na opname of foto\'s</li><li>24/7 storingsdienst: 085 303 92 93</li></ul></div>\n</div></section>\n')
    anchor='<section class="rv">'
    assert t.count(anchor)==1,k
    t=t.replace(anchor,blok+anchor)
    fq=''.join(f'<details><summary>{q}</summary><p>{an}</p></details>' for q,an in d['faq'])
    i=t.find('<div class="x-faq">'); assert i>0
    j=t.find('</div>',i)  # einde x-faq (details bevatten geen div)
    t=t[:j]+fq+t[j:]
    # zorg dat de x-stone faq-sectie niet direct na de nieuwe stone-sectie zit: rv zit ertussen, ok
    open(f,'w').write(t)
    ld=json.loads(man[f'elektricien-{k}']['ld'])
    for g in ld['@graph']:
        if g['@type']=='FAQPage':
            for q,an in d['faq']: g['mainEntity'].append({'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':an}})
    man[f'elektricien-{k}']['ld']=json.dumps(ld,ensure_ascii=False)
    print('ok',k)
open(C+'manifest.json','w').write(json.dumps(man,ensure_ascii=False,indent=0))
