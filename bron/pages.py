"""Losse SEO-pagina's: meterkast-check (keuzehulp) en keukeninstallatie."""
import json
from scenes import meterkast_svg, keuken_svg

MKQ = [
 # key, hoofdstuk, vraag, toelichting, uitleg, focus, opties[(waarde, titel, sub, icoon)], multi
 ("fase","De aansluiting","Welke aansluiting heeft u?","Kijk op het display of de sticker van uw elektriciteitsmeter.",
  "<b>De elektriciteitsmeter</b> is het kastje met een display of telwerk, meestal links of bovenaan in de meterkast. Op de sticker of het display staat 230V (1-fase) of 3x230V of 3x230/400V (3-fase). Voor inductie, een warmtepomp of laadpaal is 3-fase vaak handig.",
  "meter",[("1","230V","1-fase aansluiting","plug"),("3","3x230V","3-fase aansluiting","bolt"),("?","Weet ik niet","Wij kijken het na","alert")],False),
 ("type","De groepenkast","Wat ziet u in uw groepenkast?","Open de meterkast en kijk naar de zekeringen.",
  "<b>De groepenkast</b> is het kastje met een rij schakelaars, naast of onder de meter. Elke schakelaar is een <b>groep</b>: één stroomkring in huis. Witte automaten zet u met een klein hendeltje omhoog en omlaag. Ronde porseleinen draaistoppen draait u erin: die zijn verouderd.",
  "gk",[("auto","Witte automaten","Schakelaars die u omhoog en omlaag zet","grid"),("stop","Ronde draaistoppen","Porseleinen zekeringen die u indraait","alert"),("mix","Een mix van beide","Deels automaten, deels stoppen","panel"),("?","Weet ik niet","Stuur ons later een foto","alert")],False),
 ("aardlek","De aardlekschakelaar","Hoeveel aardlekschakelaars heeft u?","Herken ze aan de testknop met een T erop.",
  "<b>De aardlekschakelaar</b> is breder dan een gewone groep en heeft een klein knopje met een <b>T</b> (test). Hij schakelt de stroom uit als er stroom weglekt, bijvoorbeeld via een persoon. Moderne kasten hebben er twee of meer.",
  "al",[("0","Geen","Geen testknop te zien","alert"),("1","Eén","Eén schakelaar met testknop","shield"),("2","Twee of meer","Meerdere testknoppen","check"),("?","Weet ik niet","Wij kijken het na","alert")],False),
 ("hoofd","De hoofdschakelaar","Is er een hoofdschakelaar?","Een brede schakelaar waarmee alles in één keer uit gaat.",
  "<b>De hoofdschakelaar</b> is de brede schakelaar helemaal links of bovenaan de groepenkast, vaak met een rode of grijze hendel en 0 en I erop. Daarmee zet u in één keer de hele woning stroomloos. Oudere kasten hebben er vaak geen.",
  "hoofd",[("ja","Ja","Een brede schakelaar links of bovenaan","check"),("nee","Nee","Die zie ik niet","alert"),("?","Weet ik niet","Wij kijken het na","alert")],False),
 ("age","De leeftijd","Hoe oud is de groepenkast ongeveer?","Een schatting is genoeg. Het bouwjaar van de woning helpt.",
  "Kijk naar het bouwjaar van de woning of naar een datum op de kast. Oude kasten hebben vaak te weinig aardlekbeveiliging en geen ruimte voor extra groepen.",
  "age",[("oud","Ouder dan 30 jaar","Vóór 1995 geplaatst","clock"),("mid","10 tot 30 jaar","Tussen 1995 en 2015","clock"),("nieuw","Jonger dan 10 jaar","Na 2015 geplaatst","check"),("?","Weet ik niet","Geen idee","alert")],False),
 ("trip","Storingen","Slaat er weleens iets af?","Een groep of de aardlekschakelaar.",
  "<b>Afslaan</b> betekent dat een schakelaar vanzelf naar beneden klapt en een deel van het huis geen stroom meer heeft. Gebeurt dat vaker, dan zit er een oorzaak achter: een apparaat, vocht of een fout in de bedrading.",
  "trip",[("vaak","Regelmatig","Meerdere keren per maand","alert"),("soms","Soms","Een paar keer per jaar","clock"),("nooit","Nooit","Het werkt gewoon","check")],False),
 ("extra","De toekomst","Komt er binnenkort iets bij?","Kies alles wat van toepassing is.",
  "Grote verbruikers hebben een eigen groep in de groepenkast nodig, en soms een 3-fase aansluiting. Dan houden wij daar meteen rekening mee.",
  "all",[("inductie","Inductie koken","Kookgroep met perilex","pot"),("wp","Warmtepomp","Eigen groep nodig","sun"),("laadpaal","Laadpaal","Via Laadpuntsnel","car"),("batterij","Thuisbatterij","Of zonnepanelen","battery"),("niets","Niets","Alles blijft zoals het is","check")],True),
]

MK_FAQ = [
 ("Wanneer moet een groepenkast vervangen worden?","Bij smeltzekeringen (draaistoppen), geen of maar één aardlekschakelaar, geen hoofdschakelaar of geen ruimte voor extra groepen. Ook bij een verbouwing, een nieuwe keuken met inductie of een warmtepomp is het vaak het moment."),
 ("Hoe lang duurt het vervangen van een groepenkast?","Meestal één werkdag. U zit een deel van de dag zonder stroom; dat plannen wij vooraf met u."),
 ("Is een groepenkast met één aardlekschakelaar nog veilig?","Hij beschermt wel, maar bij een storing valt een groot deel van uw huis uit. Volgens de huidige NEN 1010 worden groepen over meerdere aardlekschakelaars of aardlekautomaten verdeeld."),
 ("Heb ik 3-fase nodig?","Voor inductie koken, een warmtepomp of laadpaal is 3-fase vaak handig of nodig. Wij kijken wat uw aansluiting aankan en adviseren over verzwaren."),
 ("Wat gebeurt er na de meterkast-check?","U ontvangt de uitslag direct. Vraagt u een offerte aan, dan nemen wij binnen 1 werkdag contact op, eventueel na een foto van uw meterkast. U krijgt een vaste prijs vooraf."),
]

LAB={'fase': 'de elektriciteitsmeter', 'type': 'de groepenkast', 'aardlek': 'de aardlekschakelaar', 'hoofd': 'de hoofdschakelaar', 'age': 'de hele groepenkast', 'trip': 'een groep (automaat)', 'extra': 'de groepenkast'}
SUM={'fase': 'Waar vind ik de elektriciteitsmeter?', 'type': 'Wat is de groepenkast?', 'aardlek': 'Hoe herken ik een aardlekschakelaar?', 'hoofd': 'Hoe herken ik de hoofdschakelaar?', 'age': 'Hoe schat ik de leeftijd?', 'trip': 'Wat is afslaan?', 'extra': 'Waarom is dit belangrijk?'}

def _q_html(ic):
    out = ""
    for n,(key,chap,q,sub,uit,focus,opts,multi) in enumerate(MKQ):
        ob = "".join(f'<button type="button" class="kh-o" data-v="{v}"><span class="kh-oi">{ic(i)}</span><b>{t}</b><small>{s}</small></button>' for v,t,s,i in opts)
        nxt = '<button type="button" class="btn btn-dark kh-next" disabled>Bekijk mijn advies</button>' if multi else ''
        out += (f'<fieldset class="kh-q" data-key="{key}" data-focus="{focus}" data-chap="{chap}" data-lab="{LAB[key]}"{" data-multi" if multi else ""} hidden>'
                f'<legend>{q}</legend><p class="kh-sub">{sub}</p>'
                f'<details class="kh-wat"{" open" if n<4 else ""}><summary>{ic("alert")}{SUM[key]}</summary><p>{uit}</p></details>'
                f'<div class="kh-os{" kh-os5" if len(opts)==5 else ""}">{ob}</div>{nxt}</fieldset>')
    return out

CUR = ' aria-current="step"'
K_STEPS = [
 ("Slopen","De oude keuken eruit, leidingen veilig afgedopt en alles afgevoerd."),
 ("Elektra","Sleuven in de wand, nieuwe groepen en kabels naar elk punt op de keukentekening."),
 ("Waterleiding","Koud, warm en afvoer naar spoelbak, vaatwasser en kokendwaterkraan."),
 ("Stucwerk","Sleuven dicht en de wand strak gestuct, klaar voor de achterwand."),
 ("Schilderen","Wanden en plafond in de kleur die u kiest."),
 ("Klaar voor montage","Alles getest en opgeleverd. Uw keuken kan geplaatst worden."),
]
K_INCL = [
 ("wrench","Slopen & afvoeren",["Oude keuken demonteren","Leidingen veilig afdoppen","Puin en oude keuken afvoeren"]),
 ("bolt","Elektra & groepen",["Kookgroep met perilex","Eigen groepen voor oven en vaatwasser","Stopcontacten boven het werkblad","Groepenkast uitbreiden waar nodig"]),
 ("home","Waterleiding & afvoer",["Koud- en warmwaterleiding","Afvoer spoelbak en vaatwasser","Aansluiting kokendwaterkraan"]),
 ("grid","Stucwerk",["Sleuven dichtzetten","Wanden strak stucen","Plafond herstellen"]),
 ("spark","Schilderwerk",["Wanden en plafond","Kleur naar keuze","Netjes afgeplakt en opgeruimd"]),
 ("bulb","Verlichting",["Inbouwspots in het plafond","LED onder de bovenkasten","Hanglampen boven eiland of tafel"]),
]
K_VOOR = [
 ("home","Particulieren","U koopt een keuken bij een keukenzaak naar keuze. Wij maken de ruimte klaar, zodat de monteur direct kan plaatsen."),
 ("build","Keukenzaken & monteurs","Een vaste partner voor elektra en leidingwerk bij uw klanten in de regio Amersfoort, volgens uw tekening en planning."),
 ("helmet","Aannemers","Keukens in nieuwbouw en renovatie: wij leveren elektra en installatie volgens uw bouwplanning."),
]
K_FAQ = [
 ("Wat heb ik nodig voor een inductiekookplaat?","Een aparte kookgroep, meestal met een perilex-aansluiting op 2-fase of 3-fase. Wij kijken of uw aansluiting en groepenkast dat aankunnen."),
 ("Werken jullie samen met mijn keukenleverancier?","Ja. Wij werken volgens de installatietekening van uw keukenleverancier en stemmen de planning af op de leverdatum van uw keuken."),
 ("Hoe lang duurt het klaarmaken van een keuken?","Dat hangt af van de omvang. Slopen, elektra en leidingwerk zijn vaak in een paar dagen klaar; stucwerk moet daarna nog drogen voor er geschilderd wordt. U krijgt vooraf een planning."),
 ("Moet mijn groepenkast worden uitgebreid?","Vaak wel. Een inductiekookplaat, oven en vaatwasser hebben ieder een eigen groep nodig. Twijfelt u? Doe de meterkast-check of stuur een foto."),
 ("Plaatsen jullie ook de keuken zelf?","Wij maken alles klaar voor de montage. Het plaatsen van de keuken doet uw keukenleverancier of keukenmonteur."),
]

def get(g):
    ic, shell, TEL, TELH, URL = g["ic"], g["shell"], g["TEL"], g["TELH"], g["URL"]

    def meterkast():
        signs = "".join(f"<li>{x}</li>" for x in ["Er zitten nog draaistoppen (smeltzekeringen) in","Er is geen of maar één aardlekschakelaar","Er is geen hoofdschakelaar","Er is geen ruimte voor een extra groep","U gaat koken op inductie of plaatst een warmtepomp","Er slaat regelmatig iets af"])
        faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in MK_FAQ)
        n = len(MKQ)
        seg = "".join('<i></i>' for _ in range(n))
        main = f'''
<section class="kh" id="check" data-state="intro">
<div class="kh-fbar"><img src="img/logo.png" alt="Van Asch Elektrotechniek" width="160" height="40"><button type="button" class="kc2-stop kh-stop" aria-label="Meterkast-check stoppen">Stoppen <span aria-hidden="true">&times;</span></button></div>
<div class="kh-scene" aria-hidden="true">{meterkast_svg()}</div>
<p class="kh-cap" hidden><span></span>Geel omlijnd: <b></b></p>
<a class="kh-more" href="#meer" aria-label="Lees meer over de meterkast-check"><span>Meer uitleg</span><i></i></a>
<div class="kh-chap" aria-hidden="true"><small id="khcn">Vraag 1 van {n}</small><b id="khct">De aansluiting</b></div>
<div class="c kh-in">
<div class="kh-intro">
<span class="eyebrow">Gratis meterkast-check</span>
<h1><span class="w" style="--i:0">Is</span> <span class="w" style="--i:1">uw</span> <span class="w" style="--i:2">meterkast</span> <span class="w" style="--i:3">nog</span> <span class="w" style="--i:4">in</span> <span class="w" style="--i:5">goede</span> <span class="w" style="--i:6">staat?</span></h1>
<p>Beantwoord {n} korte vragen over uw aansluiting en groepenkast. U ziet direct of hij nog veilig is, of dat vervangen verstandig is.</p>
<button type="button" class="btn btn-cta kh-start">Start de meterkast-check {ic("arrow")}</button>
<ul class="kh-meta"><li>{ic("clock")}1 minuut</li><li>{ic("check")}Direct advies</li><li>{ic("euro")}Gratis offerte</li></ul>
</div>
<div class="kh-card" role="region" aria-label="Meterkast-check" aria-live="polite" hidden>
<div class="kh-top"><button type="button" class="kh-back" aria-label="Vorige vraag">{ic("arrow")}</button><div class="kh-seg">{seg}</div><span class="kh-cnt" id="khcnt">1/{n}</span></div>
<div class="kh-qs">{_q_html(ic)}</div>
<div class="kh-res" hidden>
<span class="kh-pill" id="khpill"></span>
<h2 id="khh"></h2>
<p id="khp"></p>
<ul id="khf"></ul>
<div class="kh-adv"><b>Ons advies</b><p id="khadv"></p></div>
<div class="kh-toggle" role="group" aria-label="Weergave meterkast"><button type="button" data-view="nu" aria-pressed="true">Uw kast nu</button><button type="button" data-view="na" aria-pressed="false">Na vervanging</button></div>
<button type="button" class="btn btn-cta kh-go">Vraag een gratis offerte aan</button>
<a class="kh-call" href="tel:{TELH}">{ic("phone")} Of bel {TEL}</a>
<button type="button" class="kh-again">Check opnieuw doen</button>
</div>
<form class="kh-form js-form" hidden method="post" enctype="multipart/form-data" data-endpoint="" novalidate><input type="hidden" name="formulier" value="Meterkast-check"><div class="hp" aria-hidden="true"><label>Laat dit veld leeg<input name="website" tabindex="-1" autocomplete="off"></label></div>
<h2>Gratis offerte aanvragen</h2>
<p>Laat uw gegevens achter. Wij nemen binnen 1 werkdag contact op.</p>
<input type="hidden" name="meterkast_check" id="khsum">
<label>Naam<input name="naam" autocomplete="name" required></label>
<label>Telefoon<input name="telefoon" type="tel" autocomplete="tel" required></label>
<label>E-mail<input name="email" type="email" autocomplete="email" required></label>
<div class="kh-2"><label>Postcode<input name="postcode" autocomplete="postal-code" required></label><label>Huisnummer<input name="huisnummer" required></label></div>
<label>Foto van uw meterkast (optioneel)<input name="foto" type="file" accept="image/*"></label>
<label>Opmerking (optioneel)<textarea name="opmerking" rows="2"></textarea></label>
<button class="btn btn-cta" type="submit">Verstuur aanvraag</button><p class="of-err" role="alert"></p>
<small>Wij gebruiken uw gegevens alleen voor deze aanvraag.</small>
</form>
</div>
</div>
</section>

<section class="sec wiw"><div class="c wiw-g">
<div class="wiw-v"><svg class="wiw-svg" viewBox="0 0 520 380" role="img" aria-label="Schema van een meterkast met hoofdaansluiting, elektriciteitsmeter, hoofdschakelaar, aardlekschakelaars en groepen">
<rect x="0" y="0" width="520" height="380" rx="18" fill="#efe6d3"/>
<rect x="34" y="250" width="120" height="104" rx="8" fill="#c9cbc8" stroke="#9a9c98" stroke-width="2"/><rect x="50" y="300" width="88" height="16" fill="#fff"/><rect x="50" y="300" width="88" height="4" fill="#c0392b"/><text x="94" y="314" text-anchor="middle" font-size="9" font-weight="700" fill="#333">NIET OPENEN</text>
<path d="M74 250V196M94 250V196M114 250V196" stroke="#5b4636" stroke-width="5"/><path d="M94 250V196" stroke="#2f5fa8" stroke-width="5"/>
<rect x="40" y="66" width="108" height="130" rx="10" fill="#f6f4ef" stroke="#b9b3a6" stroke-width="2"/><rect x="54" y="84" width="80" height="34" rx="4" fill="#a8cfa0"/><text x="94" y="106" text-anchor="middle" font-size="14" font-weight="700" fill="#1f3a2c" font-family="monospace">3x230V</text><rect x="58" y="132" width="72" height="16" fill="#fff" stroke="#ccc"/><text x="94" y="144" text-anchor="middle" font-size="8.5" fill="#333">3x230/400V</text>
<path d="M148 160H190" stroke="#5b4636" stroke-width="4"/>
<rect x="190" y="40" width="300" height="300" rx="10" fill="#f6f4ef" stroke="#b9b3a6" stroke-width="2"/>
<path d="M206 70H474M206 196H474" stroke="#9aa09c" stroke-width="4"/>
<rect x="210" y="96" width="62" height="74" rx="4" fill="#fff" stroke="#c9c3b6"/><rect x="226" y="110" width="30" height="28" rx="3" fill="#c0392b"/><text x="241" y="160" text-anchor="middle" font-size="9" fill="#555">0 - I</text>
<g fill="#fff" stroke="#c9c3b6"><rect x="276" y="96" width="40" height="74" rx="4"/><rect x="276" y="222" width="40" height="74" rx="4"/></g>
<g fill="#2f5fa8"><circle cx="306" cy="106" r="6"/><circle cx="306" cy="232" r="6"/></g><g fill="#fff" font-size="8" font-weight="700" text-anchor="middle"><text x="306" y="109">T</text><text x="306" y="235">T</text></g>
<g fill="#fff" stroke="#c9c3b6"><rect x="320" y="96" width="28" height="74" rx="3"/><rect x="351" y="96" width="28" height="74" rx="3"/><rect x="382" y="96" width="28" height="74" rx="3"/><rect x="413" y="96" width="28" height="74" rx="3"/><rect x="444" y="96" width="28" height="74" rx="3"/><rect x="320" y="222" width="28" height="74" rx="3"/><rect x="351" y="222" width="28" height="74" rx="3"/><rect x="382" y="222" width="28" height="74" rx="3"/><rect x="413" y="222" width="28" height="74" rx="3"/><rect x="444" y="222" width="28" height="74" rx="3"/></g>
<g fill="#222"><rect x="329" y="114" width="10" height="18" rx="2"/><rect x="360" y="114" width="10" height="18" rx="2"/><rect x="391" y="114" width="10" height="18" rx="2"/><rect x="422" y="114" width="10" height="18" rx="2"/><rect x="453" y="114" width="10" height="18" rx="2"/><rect x="329" y="240" width="10" height="18" rx="2"/><rect x="360" y="240" width="10" height="18" rx="2"/><rect x="391" y="240" width="10" height="18" rx="2"/><rect x="422" y="240" width="10" height="18" rx="2"/><rect x="453" y="240" width="10" height="18" rx="2"/></g>
<g fill="#e3b400"><rect x="324" y="158" width="20" height="3"/><rect x="355" y="158" width="20" height="3"/><rect x="386" y="158" width="20" height="3"/><rect x="417" y="158" width="20" height="3"/><rect x="448" y="158" width="20" height="3"/><rect x="324" y="284" width="20" height="3"/><rect x="355" y="284" width="20" height="3"/><rect x="386" y="284" width="20" height="3"/><rect x="417" y="284" width="20" height="3"/><rect x="448" y="284" width="20" height="3"/></g>
<g class="wiw-n" font-size="15" font-weight="800" text-anchor="middle">
<circle cx="168" cy="300" r="15"/><text x="168" y="305">1</text>
<circle cx="168" cy="96" r="15"/><text x="168" y="101">2</text>
<circle cx="241" cy="190" r="15"/><text x="241" y="195">3</text>
<circle cx="296" cy="316" r="15"/><text x="296" y="321">4</text>
<circle cx="460" cy="316" r="15"/><text x="460" y="321">5</text>
</g></svg></div>
<div class="wiw-t"><h2>Wat zit er in uw meterkast?</h2>
<p class="lead">Zo herkent u de onderdelen waar de check naar vraagt.</p>
<ol class="wiw-l"><li><b>Hoofdaansluiting</b><span>De grijze kast met de kabel van de netbeheerder. Die is verzegeld: niet openen.</span></li><li><b>Elektriciteitsmeter</b><span>Telt uw verbruik. Op het display of de sticker ziet u of u 1-fase (230V) of 3-fase (3x230V) heeft.</span></li><li><b>Hoofdschakelaar</b><span>De brede schakelaar met 0 en I. Hiermee zet u in één keer de hele woning stroomloos.</span></li><li><b>Aardlekschakelaar</b><span>Herkenbaar aan het testknopje met een T. Schakelt de stroom uit als er stroom weglekt, bijvoorbeeld via een persoon.</span></li><li><b>Groepen (automaten)</b><span>Elke schakelaar is één stroomkring, bijvoorbeeld de keuken of de bovenverdieping. Slaat er een af, dan klapt het hendeltje omlaag.</span></li></ol>
<p class="wiw-x">Ziet u ronde porseleinen stoppen die u erin draait? Dan heeft u een oude kast met smeltzekeringen. Die vervangen wij door een moderne groepenkast.</p>
</div></div></section>
<section class="sec" id="meer"><div class="c mkx">
<div><span class="eyebrow">Groepenkast vervangen</span>
<h2>Wanneer is uw meterkast aan vervanging toe?</h2>
<p>Een verouderde groepenkast beschermt u minder goed tegen brand en elektrische schokken. Ook nieuwe apparaten als een inductiekookplaat of warmtepomp vragen vaak om extra groepen. Herkent u een van deze punten?</p>
<ul class="signs">{signs}</ul>
<p>Wij plaatsen een nieuwe kast met aardlekautomaten, labelen elke groep en meten de installatie door volgens NEN 1010. Meestal is het in één dag klaar.</p>
<div class="st-b"><a class="btn btn-dark" href="#check">Doe de meterkast-check</a><a class="btn btn-line" href="groepenkast-vervangen.html">Groepenkast vervangen</a></div></div>
<div class="mkx-i"><img src="img/groepenkast-abb.jpg" alt="Nieuwe groepenkast geplaatst door Van Asch Elektrotechniek in Amersfoort" loading="lazy"><span class="gk-tag">{ic("check")} Opgeleverd volgens NEN 1010</span></div>
</div></section>

<section class="sec sec--stone"><div class="c">
<div class="head-row"><div><span class="eyebrow">Zo werkt het</span><h2>Van check tot nieuwe groepenkast</h2></div></div>
<div class="steps in"><span class="line" style="width:78%"></span>
<div class="step"><span class="n">1</span><small>STAP 1</small><h3>Meterkast-check</h3><p>In één minuut ziet u hoe uw kast ervoor staat.</p></div>
<div class="step"><span class="n">2</span><small>STAP 2</small><h3>Offerte</h3><p>Vaste prijs vooraf, eventueel op basis van een foto.</p></div>
<div class="step"><span class="n">3</span><small>STAP 3</small><h3>Opname</h3><p>Wij komen kijken en meten uw installatie door.</p></div>
<div class="step"><span class="n">4</span><small>STAP 4</small><h3>Vervangen</h3><p>Meestal in één dag, met zo kort mogelijk stroomloos.</p></div>
<div class="step"><span class="n">5</span><small>STAP 5</small><h3>Oplevering</h3><p>Groepen gelabeld, doorgemeten en uitgelegd.</p></div>
</div></div></section>

<section class="sec"><div class="c faq">
<div><span class="eyebrow">Veelgestelde vragen</span><h2>Over uw meterkast</h2><p class="sub">Twijfelt u? Stuur ons een foto van uw meterkast, dan kijken wij mee.</p><a class="btn btn-dark" href="tel:{TELH}">{ic("phone")} {TEL}</a></div>
<div>{faq}</div>
</div></section>
'''
        ld = json.dumps({"@context":"https://schema.org","@graph":[
            {"@type":"WebPage","name":"Meterkast-check","url":URL+"/meterkast-check.html","isPartOf":{"@id":URL+"/#web"}},
            {"@type":"Service","name":"Groepenkast vervangen","serviceType":"Groepenkast vervangen","provider":{"@id":URL+"/#org"},"areaServed":"Amersfoort en omgeving"},
            {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in MK_FAQ]},
            {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":URL+"/"},{"@type":"ListItem","position":2,"name":"Meterkast-check","item":URL+"/meterkast-check.html"}]}]},ensure_ascii=False)
        return shell("Meterkast-check: is uw groepenkast nog veilig? | Van Asch Elektrotechniek",
                     "Doe de gratis meterkast-check: 7 vragen, direct advies over uw groepenkast en aansluiting. Vervangen nodig? Vraag een gratis offerte aan bij uw elektricien in Amersfoort.",
                     "meterkast-check.html", main, ld, '<script src="keuzehulp.js" defer></script>', "page-kh kh-pre")

    def keuken():
        steps = "".join(f'<li><button type="button" data-s="{n}"{CUR if n==1 else ""}><span class="kn-n">{n}</span><span><b>{t}</b><small>{d}</small></span><i class="kn-bar"></i></button></li>' for n,(t,d) in enumerate(K_STEPS,1))
        incl = "".join(f'<div class="kp-c"><span class="si">{ic(i)}</span><h3>{t}</h3><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>' for i,t,xs in K_INCL)
        voor = "".join(f'<div class="kp-v"><span class="si">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i,t,d in K_VOOR)
        faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in K_FAQ)
        werk = "".join(f'<label class="kp-ck"><input type="checkbox" name="werk" value="{w}" checked><span>{w}</span></label>' for w in ["Slopen","Elektra","Waterleiding","Stucwerk","Schilderwerk","Verlichting"])
        main = f'''
<section class="kp-hero"><div class="c kp-hg">
<div><nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Keukeninstallatie</span></nav>
<span class="eyebrow">Keukeninstallatie Amersfoort</span>
<h1>Uw nieuwe keuken, van sloop tot schilderwerk.</h1>
<p class="hero-sub">Wij doen alles wat vóór de montage moet gebeuren: de oude keuken eruit, elektra en waterleiding volgens de keukentekening, stucwerk en schilderwerk. Eén partij, één planning, een vaste prijs.</p>
<ul class="kp-usp"><li>{ic("check")}Volgens de tekening van uw keukenleverancier</li><li>{ic("check")}Kookgroep en perilex volgens NEN 1010</li><li>{ic("check")}Klaar op de dag dat de keuken komt</li></ul>
<div class="st-b"><a class="btn btn-cta" href="#offerte">Stuur uw keukentekening</a><a class="btn btn-line" href="tel:{TELH}">{ic("phone")} {TEL}</a></div></div>
<div class="kp-art">{keuken_svg("final")}</div>
</div></section>

<section class="sec sec--stone" id="stappen"><div class="c">
<div class="head-row"><div><span class="eyebrow">Zo werken wij</span><h2>Van oude keuken naar klaar voor montage</h2><p class="sub">Klik op een stap of kijk hoe uw keukenwand wordt opgebouwd.</p></div></div>
<div class="kp-g">
<div class="kp-d"><div class="kp-chip"><span id="kpst">Stap 1 van 6</span><b id="kpnm">Slopen</b></div>{keuken_svg("player")}<p class="kp-cap" id="kpcap">{K_STEPS[0][1]}</p></div>
<ol class="kp-s">{steps}</ol>
</div></div></section>

<section class="sec"><div class="c">
<div class="head-row"><div><span class="eyebrow">Wat wij doen</span><h2>Alles voor uw keuken, uit één hand</h2></div><a class="btn btn-line" href="#offerte">Offerte aanvragen</a></div>
<div class="kp-inc">{incl}</div>
</div></section>

<section class="sec sec--stone"><div class="c kp-pi">
<div><span class="eyebrow">Inductie koken</span>
<h2>Kookgroep en perilex voor uw inductiekookplaat</h2>
<p>Een inductiekookplaat vraagt veel vermogen. Daarom krijgt hij een eigen kookgroep, meestal met een perilex-aansluiting op 2-fase of 3-fase. Wij kijken wat uw aansluiting en groepenkast aankunnen, en breiden uit waar nodig.</p>
<p>Ook oven, vaatwasser, combimagnetron en kokendwaterkraan krijgen waar nodig een eigen groep, zodat er niets uitvalt als alles tegelijk aan staat.</p>
<div class="st-b"><a class="btn btn-dark" href="inductiekookplaat-aansluiten.html">Meer over kookgroepen</a><a class="btn btn-line" href="meterkast-check.html">Doe de meterkast-check</a></div></div>
<div class="kp-tbl"><table><caption>Veelvoorkomende groepen in een keuken</caption><thead><tr><th>Apparaat</th><th>Aansluiting</th></tr></thead><tbody>
<tr><td>Inductiekookplaat</td><td>Kookgroep met perilex, 2- of 3-fase</td></tr>
<tr><td>Oven of combimagnetron</td><td>Eigen groep</td></tr>
<tr><td>Vaatwasser</td><td>Eigen groep</td></tr>
<tr><td>Kokendwaterkraan</td><td>Eigen groep of stopcontact op aparte groep</td></tr>
<tr><td>Koelkast en afzuigkap</td><td>Stopcontact, verdeeld over groepen</td></tr>
<tr><td>Werkblad</td><td>Meerdere dubbele stopcontacten</td></tr>
</tbody></table><small>Indicatie. Wij volgen altijd de voorschriften van de fabrikant en de NEN 1010.</small></div>
</div></section>

<section class="sec"><div class="c">
<span class="eyebrow">Voor wie</span><h2>Particulieren, keukenzaken en aannemers</h2>
<div class="kp-voor">{voor}</div>
</div></section>

<section class="sec sec--stone" id="offerte"><div class="c kp-of">
<div><span class="eyebrow">Offerte aanvragen</span>
<h2>Stuur uw keukentekening, wij maken een vaste prijs.</h2>
<p>Met de tekening van uw keukenleverancier zien wij precies waar stopcontacten, groepen en leidingen moeten komen. U ontvangt binnen een paar werkdagen een vaste prijs.</p>
<ul class="kp-usp"><li>{ic("check")}Tekening als pdf of foto</li><li>{ic("check")}Planning afgestemd op de leverdatum van uw keuken</li><li>{ic("check")}Eén aanspreekpunt voor alle werkzaamheden</li></ul>
<p class="kp-call">Liever bellen? <a href="tel:{TELH}">{TEL}</a></p></div>
<form class="kp-form" action="offerte-verzonden.html" method="post" enctype="multipart/form-data">
<div class="kh-2"><label>Naam<input name="naam" autocomplete="name" required></label><label>Telefoon<input name="telefoon" type="tel" autocomplete="tel" required></label></div>
<label>E-mail<input name="email" type="email" autocomplete="email" required></label>
<div class="kh-2"><label>Postcode<input name="postcode" autocomplete="postal-code" required></label><label>Gewenste plaatsing<input name="plaatsing" placeholder="Bijv. maart 2027"></label></div>
<fieldset class="kp-werk"><legend>Wat mogen wij doen?</legend>{werk}</fieldset>
<label class="kp-up">{ic("panel")}<span><b>Keukentekening uploaden</b><small>Pdf, jpg of png</small></span><input name="tekening" type="file" accept=".pdf,image/*"></label>
<label>Opmerking (optioneel)<textarea name="opmerking" rows="3"></textarea></label>
<button class="btn btn-cta" type="submit">Verstuur aanvraag</button>
</form>
</div></section>

<section class="sec"><div class="c faq">
<div><span class="eyebrow">Veelgestelde vragen</span><h2>Over keukeninstallaties</h2><p class="sub">Vraag het gerust, wij denken mee met u of uw keukenleverancier.</p><a class="btn btn-dark" href="tel:{TELH}">{ic("phone")} {TEL}</a></div>
<div>{faq}</div>
</div></section>
'''
        ld = json.dumps({"@context":"https://schema.org","@graph":[
            {"@type":"Service","name":"Keukeninstallatie","serviceType":"Keukeninstallatie: slopen, elektra, waterleiding, stucwerk en schilderwerk","provider":{"@id":URL+"/#org"},"areaServed":["Amersfoort","Leusden","Soest","Baarn","Hoogland","Nijkerk","Woudenberg","Bunschoten"],"url":URL+"/keukeninstallatie.html"},
            {"@type":"HowTo","name":"Keuken klaarmaken voor montage","step":[{"@type":"HowToStep","position":n,"name":t,"text":d} for n,(t,d) in enumerate(K_STEPS,1)]},
            {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in K_FAQ]},
            {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":URL+"/"},{"@type":"ListItem","position":2,"name":"Keukeninstallatie","item":URL+"/keukeninstallatie.html"}]}]},ensure_ascii=False)
        return shell("Keukeninstallatie Amersfoort | Elektra, waterleiding, stuc en schilderwerk | Van Asch",
                     "Nieuwe keuken? Van Asch Elektrotechniek maakt alles klaar voor montage: slopen, elektra met kookgroep en perilex, waterleiding, stucwerk en schilderwerk. Vaste prijs op basis van uw keukentekening.",
                     "keukeninstallatie.html", main, ld, '<script src="keuken.js" defer></script>', "page-kp")

    return {"meterkast-check.html": meterkast, "keukeninstallatie.html": keuken}
