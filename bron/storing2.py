"""Storingsdienst: eigen pagina met bewegende scène."""
import json
from kaarten import contactkaart

def scene():
    win = "".join(f'<rect class="sd-win" x="{x}" y="{y}" width="44" height="40" rx="2"/>' for x,y in [(168,188),(268,188),(168,268),(318,268)])
    sw = "".join(f'<rect class="sd-sw" x="{502+i*18}" y="170" width="12" height="26" rx="2"/>' for i in range(4))
    return f'''<svg class="sd" viewBox="0 0 640 430" role="img" aria-label="Animatie: de aardlekschakelaar slaat af, u belt, een monteur van Van Asch komt en het licht gaat weer aan">
<defs><radialGradient id="sdg"><stop offset="0" stop-color="#ffd98a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient></defs>
<ellipse class="sd-glow" cx="250" cy="250" rx="200" ry="140" fill="url(#sdg)"/>
<path class="sd-l" d="M0 372H640"/><path class="sd-road" d="M0 396H640"/>
<path class="sd-l" d="M130 372V180L250 96L370 180V372Z"/><path class="sd-l" d="M110 196L250 84L390 196"/>
<rect class="sd-door" x="226" y="300" width="48" height="72" rx="2"/>
{win}
<g class="sd-kast"><rect class="sd-box" x="486" y="140" width="100" height="120" rx="6"/><text x="536" y="130" text-anchor="middle" class="sd-t">Meterkast</text>
{sw}<g class="sd-al"><rect x="502" y="214" width="66" height="30" rx="3" class="sd-alb"/><rect class="sd-alk" x="526" y="219" width="18" height="10" rx="2"/></g>
<circle class="sd-alert" cx="578" cy="150" r="6"/></g>
<g class="sd-ph" transform="translate(540 330)"><circle class="sd-ring" r="16"/><circle class="sd-ring sd-ring2" r="16"/><circle r="22" class="sd-phb"/><path d="M-7-8c1-2 3-2 4 0l2 4c.5 1 0 2-1 3l-1 1c1 3 3 5 6 6l1-1c1-1 2-1.5 3-1l4 2c2 1 2 3 0 4l-2 2c-2 2-6 1-11-3s-7-9-5-11z" class="sd-phi"/></g>
<g class="sd-van"><path d="M0 0h92v-44H0z" class="sd-vb"/><path d="M92 0h40v-26l-12-18H92z" class="sd-vb"/><path d="M98-40h18l9 13H98z" class="sd-vw"/>
<path d="M6-18h80" class="sd-vs"/><circle cx="24" cy="2" r="9" class="sd-wh"/><circle cx="110" cy="2" r="9" class="sd-wh"/><path class="sd-hl" d="M132-14l60-12v24z"/>
<text x="46" y="-25" text-anchor="middle" class="sd-vt">VAN ASCH</text></g>
<g class="sd-ok" transform="translate(250 60)"><circle r="20"/><path d="M-8 0l5 5 10-11"/></g>
</svg>'''

STAPPEN = [("Bel ons","Dag en nacht, ook in het weekend: 085 303 92 93."),("Wij denken mee","Aan de telefoon kijken wij wat u zelf veilig kunt doen."),("Monteur onderweg","Wij spreken direct af wanneer de monteur er is."),("Veilig weer aan","Wij zoeken de oorzaak en maken de installatie veilig.")]
CHECK = [("aardlek","De aardlekschakelaar staat omlaag","Zet alle groepen eronder uit en de aardlek weer aan. Zet daarna de groepen één voor één aan. Slaat hij af bij een groep? Haal op die groep alle stekkers eruit en probeer opnieuw. Blijft hij afslaan, bel ons."),
         ("groep","Eén groep staat omlaag","Haal de stekkers eruit van apparaten op die groep en zet de groep weer aan. Springt hij meteen terug, dan zit de fout vaak in de bedrading of een vast apparaat. Bel ons."),
         ("alles","Alles staat aan, maar er is geen stroom","Kijk of de buren ook zonder stroom zitten. Dan is het waarschijnlijk een storing van de netbeheerder. Is het alleen bij u, bel ons."),
         ("brand","Ik ruik brandlucht of zie schade","Zet de hoofdschakelaar uit en kom niet aan beschadigde onderdelen. Bel direct. Bij rook of vuur: bel 112.")]
SOORT = [("Aardlekschakelaar slaat af","Vaak door vocht of een defect apparaat. Wij meten uit welke groep het komt."),
         ("Groep valt steeds uit","Overbelasting of een fout in de bedrading. Soms is een extra groep de oplossing."),
         ("Warm stopcontact of brandlucht","Direct laten nakijken. Een losse verbinding kan brand veroorzaken."),
         ("Storing na onweer of lekkage","Wij controleren de installatie en vervangen beschadigde onderdelen."),
         ("Storing in een bedrijfspand","Snel weer draaien, met een vast aanspreekpunt voor uw installatie."),
         ("Storing bij thuisbatterij of omvormer","Wij kennen ook de duurzame kant van uw installatie.")]
FAQ = [("Zijn jullie echt 24/7 bereikbaar?","Ja. Onze storingsdienst is dag en nacht bereikbaar op 085 303 92 93, ook in het weekend en op feestdagen."),
       ("Wat kost een storing?","Dat hangt af van het moment en de oorzaak. Aan de telefoon hoort u vooraf wat u kunt verwachten."),
       ("In welke plaatsen komen jullie?","In Amersfoort en heel Midden-Nederland, van Nijkerk en Bunschoten tot Utrecht, Zeist en Woudenberg."),
       ("Wanneer bel ik de netbeheerder?","Als de hele straat zonder stroom zit. In de regio Utrecht is dat Stedin, in Nijkerk Liander.")]

def get(g):
    ic, shell, TEL, TELH, URL, pslug = g["ic"], g["shell"], g["TEL"], g["TELH"], g["URL"], g["pslug"]
    def page():
        st = "".join(f'<li><span>{n}</span><b>{t}</b><p>{d}</p></li>' for n,(t,d) in enumerate(STAPPEN,1))
        cb = "".join(f'<button type="button" class="sd-cb{" on" if i==0 else ""}" data-i="{i}" aria-pressed="{str(i==0).lower()}">{t}</button>' for i,(k,t,d) in enumerate(CHECK))
        ca = "".join(f'<p class="sd-ca" data-i="{i}"{"" if i==0 else " hidden"}>{d}</p>' for i,(k,t,d) in enumerate(CHECK))
        so = "".join(f'<li><b>{t}</b><span>{d}</span></li>' for t,d in SOORT)
        faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)
        caps = "".join(f'<span style="--i:{i}">{t}</span>' for i,t in enumerate(["De aardlek slaat af","U belt 085 303 92 93","Monteur onderweg","Veilig weer aan"]))
        main = f'''
<section class="sd-hero"><div class="c sd-hg">
<div class="sd-ht">
<nav class="crumb crumb-d" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Storingsdienst</span></nav>
<p class="sd-live"><span class="ct2-dot"></span>Storingsdienst, nu bereikbaar</p>
<h1>Storing of spoed? Wij komen eraan.</h1>
<p class="sd-lead">Stroom uitgevallen, aardlek die blijft afslaan of brandlucht? Bel ons dag en nacht. Wij denken direct mee en sturen een monteur.</p>
<a class="sd-call" href="tel:{TELH}">{ic("phone")}<span><small>Bel 24/7</small>{TEL}</span></a>
<a class="sd-wa" href="https://wa.me/31639246625?text=Hallo%20Van%20Asch%2C%20ik%20heb%20een%20storing%20in%20" target="_blank" rel="noopener">Of stuur een WhatsApp</a>
</div>
<div class="sd-v">{scene()}<p class="sd-caps" aria-hidden="true">{caps}</p></div>
</div></section>

<section class="x-sec"><div class="c">
<div class="x-split"><div><h2>Zo werkt het</h2></div><p class="x-lead">Eén telefoontje. Wij nemen het vanaf daar over.</p></div>
<ol class="sd-st">{st}</ol>
</div></section>

<section class="x-sec x-sec--stone"><div class="c x-split">
<div><h2>Eerst zelf kijken</h2><p class="x-lead">Wat ziet u in de meterkast?</p></div>
<div class="sd-chk"><div class="sd-cbs" role="group" aria-label="Wat ziet u in de meterkast">{cb}</div><div class="sd-cas" aria-live="polite">{ca}</div>
<a class="btn btn-dark" href="tel:{TELH}">{ic("phone")} Lukt het niet? Bel {TEL}</a></div>
</div></section>

<section class="x-sec"><div class="c x-split">
<div><h2>Storingen die wij oplossen</h2><p class="x-lead">Thuis en in bedrijfspanden.</p></div>
<ul class="sd-so">{so}</ul>
</div></section>

<section class="x-sec x-sec--stone"><div class="c">
<div class="x-split"><div><h2>Snel ter plaatse in Midden-Nederland</h2></div><p class="x-lead">Onze monteurs vertrekken vanuit Amersfoort. Klik op uw plaats.</p></div>
<div class="ct2-map" style="margin-top:28px">{contactkaart(ic)}</div>
</div></section>

<section class="x-sec"><div class="c x-split">
<div><h2>Vragen over storingen</h2></div><div class="x-faq">{faq}</div>
</div></section>

<section class="sd-end"><div class="c"><h2>Nu een storing?</h2><a class="sd-call" href="tel:{TELH}">{ic("phone")}<span><small>Bel 24/7</small>{TEL}</span></a></div></section>
'''
        ld = json.dumps({"@context":"https://schema.org","@graph":[
            {"@type":"EmergencyService","name":"Storingsdienst Van Asch Elektrotechniek","telephone":"+31 85 303 92 93","openingHours":"Mo-Su 00:00-23:59","areaServed":["Amersfoort","Leusden","Soest","Baarn","Nijkerk","Bunschoten-Spakenburg","Woudenberg","Utrecht","Zeist","De Bilt"],"parentOrganization":{"@id":URL+"/#org"},"url":URL+"/storingen.html"},
            {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},
            {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":URL+"/"},{"@type":"ListItem","position":2,"name":"Storingsdienst","item":URL+"/storingen.html"}]}]},ensure_ascii=False)
        return shell("Storingsdienst elektra 24/7 Amersfoort | Van Asch Elektrotechniek",
                     "Stroomstoring of aardlek die blijft afslaan? De storingsdienst van Van Asch Elektrotechniek is 24/7 bereikbaar in Amersfoort en Midden-Nederland: 085 303 92 93.",
                     "storingen.html", main, ld, "", "page-sd")
    return {"storingen.html": page}
