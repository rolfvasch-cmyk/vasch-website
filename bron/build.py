#!/usr/bin/env python3
"""Van Asch Elektrotechniek – homepage in Laadpuntsnel-stijl."""
import json, pathlib
from kaarten import regiokaart
from widgets import keuken, licht, mktest, keuken_teaser, mk_teaser, keuken_beweegt, mk_teaser_foto

OUT = pathlib.Path(__file__).parent
TEL, TELH = "085 303 92 93", "+31853039293"
MAIL = "info@vasch.nl"
URL = "https://www.vasch.nl"

I = {
 "phone":'<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 "headset":'<path d="M3 14v-2a9 9 0 0 1 18 0v2"/><path d="M21 15a2 2 0 0 1-2 2h-1v-6h1a2 2 0 0 1 2 2zM3 15a2 2 0 0 0 2 2h1v-6H5a2 2 0 0 0-2 2z"/><path d="M18 17v1a3 3 0 0 1-3 3h-3"/>',
 "bolt":'<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 "panel":'<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 7h8M8 11h8M8 15h3"/><circle cx="15.5" cy="15.5" r="1.2"/>',
 "alert":'<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4M12 17h.01"/>',
 "mail":'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "search":'<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
 "bulb":'<path d="M9 18h6M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7c.6.5 1 1.3 1 2.1V17h6v-.2c0-.8.4-1.6 1-2.1A7 7 0 0 0 12 2z"/>',
 "pot":'<path d="M3 11h18M5 11v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7"/><path d="M9 7c0-1.5 1-2 1-3M14 7c0-1.5 1-2 1-3"/>',
 "battery":'<rect x="2" y="7" width="17" height="10" rx="2"/><path d="M22 11v2M6 10v4M10 10v4"/>',
 "sun":'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 "shield":'<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
 "build":'<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M12 6h.01M16 6h.01M8 10h.01M12 10h.01M16 10h.01M8 14h.01M12 14h.01M16 14h.01"/>',
 "home":'<path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
 "helmet":'<path d="M2 18h20M4 18v-3a8 8 0 0 1 16 0v3"/><path d="M10 7V4h4v3"/>',
 "wrench":'<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/>',
 "check":'<path d="M20 6 9 17l-5-5"/>',
 "clock":'<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "euro":'<path d="M18 7a7 7 0 1 0 0 10M4 10h10M4 14h10"/>',
 "user":'<circle cx="12" cy="8" r="4"/><path d="M4 22a8 8 0 0 1 16 0"/>',
 "spark":'<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
 "pin":'<path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
 "star":'<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
 "chev":'<path d="m6 9 6 6 6-6"/>',
 "arrow":'<path d="M5 12h14M13 6l6 6-6 6"/>',
 "menu":'<path d="M3 6h18M3 12h18M3 18h18"/>',
 "plug":'<path d="M9 2v6M15 2v6M6 8h12v4a6 6 0 0 1-12 0zM12 18v4"/>',
 "net":'<rect x="9" y="2" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="16" y="16" width="6" height="6" rx="1"/><path d="M12 8v4M5 16v-4h14v4"/>',
 "smoke":'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3"/><path d="M12 3v2M12 19v2"/>',
 "cable":'<path d="M4 9a2 2 0 0 1 2-2h2v6H6a2 2 0 0 1-2-2zM8 8h3M8 12h3M16 7h2a2 2 0 0 1 2 2v2a2 2 0 0 1-2 2h-2zM13 10H11M16 10h-3v0a4 4 0 0 0-4 4v6"/>',
 "grid":'<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M9 3v18M15 3v18"/>',
 "moon":'<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
 "car":'<path d="M5 17h14M3 13l2-6h14l2 6v4H3z"/><circle cx="7.5" cy="17" r="1.5"/><circle cx="16.5" cy="17" r="1.5"/>',
}
def ic(n, cls="ic"): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[n]}</svg>'


# ---------- inhoud ----------
MENU = [
 ("Meterkast & groepen","panel",[
  ("check","Meterkast-check (gratis)","meterkast-check.html"),
  ("panel","Groepenkast vervangen","groepenkast-vervangen.html"),
  ("grid","Extra groep bijplaatsen","groepenkast-uitbreiden.html"),
  ("pot","Kookgroep & perilex","inductiekookplaat-aansluiten.html"),
  ("bolt","Krachtstroom (3-fase)","krachtstroom.html"),
  ("shield","Aardlekschakelaar vervangen","aardlekschakelaar.html")]),
 ("Installatie & aanleg","cable",[
  ("plug","Stopcontacten & schakelaars","stopcontacten.html"),
  ("cable","Woning herbedraden","herbedraden.html"),
  ("home","Keukeninstallatie","keukeninstallatie.html"),
  ("helmet","Nieuwbouw & renovatie","nieuwbouw-renovatie.html"),
  ("wrench","Grondkabel naar schuur of tuin","grondkabels.html")]),
 ("Verlichting, data & beveiliging","bulb",[
  ("bulb","Verlichting binnen","verlichting.html"),
  ("sun","Tuin- & buitenverlichting","buitenverlichting.html"),
  ("net","Data & netwerk","data-netwerk.html"),
  ("shield","Camera, alarm & intercom","beveiliging.html")]),
 ("Zakelijk & duurzaam","build",[
  ("check","NEN 3140-inspectie","nen-3140-inspectie.html"),
  ("build","Bedrijfsinstallaties","bedrijfsinstallaties.html"),
  ("wrench","Beheer & onderhoud","beheer-onderhoud.html"),
  ("battery","Thuisbatterij & zonnepanelen","thuisbatterij.html"),
  ("car","Laadpalen (Laadpuntsnel)","https://laadpuntsnel.nl")]),
]
PLAATSEN = ["Amersfoort","Hoogland","Leusden","Soest","Baarn","Bunschoten-Spakenburg","Woudenberg","Nijkerk","Eemnes","Utrecht","Zeist","De Bilt","Bunnik","Houten","Nieuwegein","Utrechtse Heuvelrug","Veenendaal","Scherpenzeel","Barneveld"]
def pslug(p): return "elektricien-" + p.lower().replace(" ", "-")

def mega():
    cols="".join(f'<div class="mg-c"><b>{t}</b>'+"".join(f'<a href="{u}">{ic(i)}{n}</a>' for i,n,u in items)+'</div>' for t,_,items in MENU)
    side=f'<div class="mg-s"><span class="pill">{ic("alert")} 24/7</span><b>Storing?</b><p>Stroom uit of aardlek slaat af? Wij zijn dag en nacht bereikbaar.</p><a class="btn btn-cta btn-sm" href="tel:{TELH}">{ic("phone")} {TEL}</a><a class="mg-all" href="werkzaamheden.html">Alle werkzaamheden {ic("arrow")}</a></div>'
    return f'<div class="mega"><div class="c mg">{cols}{side}</div></div>'

def header():
    wg="".join(f'<a href="{pslug(p)}.html">{ic("pin")}Elektricien {p}</a>' for p in PLAATSEN)
    nav = f'''<nav class="nav" aria-label="Hoofdmenu">
<div class="has-mega"><a href="werkzaamheden.html" aria-haspopup="true">Diensten {ic("chev","ic chev")}</a>{mega()}</div>
<div><a href="keukeninstallatie.html">Keukens</a></div>
<div><a href="storingen.html">Storingsdienst</a></div>
<div><a href="meterkast-check.html" class="nav-kh">Meterkast-check <em>Gratis</em></a></div>
<div><a href="werkgebied.html" aria-haspopup="true">Werkgebied {ic("chev","ic chev")}</a><div class="dd dd-wg"><div class="dd-l">{wg}</div></div></div>
<div><a href="over-ons.html">Over ons</a></div>
<div><a href="contact.html">Contact</a></div>
</nav>'''
    mcat="".join(f'<details><summary>{t} {ic("chev")}</summary>'+"".join(f'<a href="{u}">{n}</a>' for _,n,u in items)+'</details>' for t,_,items in MENU)
    return f'''<header class="hd"><div class="c">
<a class="logo" href="index.html" aria-label="Van Asch Elektrotechniek – home"><img src="img/logo.png" alt="Van Asch Elektrotechniek" width="792" height="199"></a>
{nav}
<div class="hd-r">
<a class="tel" href="tel:{TELH}">{ic("headset")}<span>{TEL}</span></a>
<a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a>
<button class="menu-btn" aria-expanded="false" aria-controls="mnav">{ic("menu")} Menu</button>
</div></div>
<nav class="mnav" id="mnav" aria-label="Mobiel menu">
<a class="m-st" href="tel:{TELH}">{ic("alert")} Storing? Bel 24/7: {TEL}</a>
<p class="m-h">Diensten</p>
{mcat}
<a href="keukeninstallatie.html">Keukeninstallatie</a>
<a href="storingen.html">Storingsdienst</a>
<a href="meterkast-check.html">Meterkast-check (gratis keuzehulp)</a>
<a href="werkgebied.html">Werkgebied</a>
<a href="over-ons.html">Over ons</a>
<a href="contact.html">Contact</a>
<div class="mc"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="btn btn-line" href="tel:{TELH}">{ic("phone")} Bel {TEL}</a></div>
</nav></header>'''

# werkzaamheden: (icoon, titel, omschrijving, url)
SVC = {
 "particulier": ("home","Particulier",[
  ("alert","Storing verhelpen","Aardlek slaat af, groep valt uit of stopcontact doet het niet. Wij zoeken de oorzaak.","storingen.html"),
  ("panel","Groepenkast vervangen","Van smeltzekeringen naar een veilige kast met aardlekautomaten.","groepenkast-vervangen.html"),
  ("grid","Extra groep bijplaatsen","Voor wasmachine, droger, close-in boiler of airco op een eigen groep.","groepenkast-uitbreiden.html"),
  ("pot","Kookgroep & perilex","Inductiekookplaat aansluiten op een aparte 2- of 3-fase groep.","inductiekookplaat-aansluiten.html"),
  ("bolt","Krachtstroom (3-fase)","Aansluiting verzwaren en groepenkast ombouwen naar 3-fase.","krachtstroom.html"),
  ("plug","Stopcontacten & schakelaars","Bijplaatsen, verplaatsen, aarden of buitenstopcontact aanleggen.","stopcontacten.html"),
  ("bulb","Verlichting","Inbouwspots, dimmers, tuin- en gevelverlichting.","verlichting.html"),
  ("cable","Woning herbedraden","Oude bedrading vervangen bij renovatie of aankoop van een ouder huis.","herbedraden.html"),
  ("home","Keukeninstallatie","Complete keuken: elektra, waterleiding, stucwerk en schilderwerk.","keukeninstallatie.html"),
  ("net","Data & netwerk","UTP-kabels en netwerkpunten voor stabiel internet in elke kamer.","data-netwerk.html"),
  ("shield","Camera, alarm & intercom","Beveiliging rond uw woning, netjes ingebouwd en uitgelegd.","beveiliging.html"),
  ("check","NEN 3140-inspectie","Periodieke inspectie voor bedrijven, met rapport en herstel.","nen-3140-inspectie.html"),
 ]),
 "zakelijk": ("build","Zakelijk",[
  ("build","Elektrotechnische installaties","Aanleg en uitbreiding voor kantoor, winkel, praktijk of werkplaats.","bedrijfsinstallaties.html"),
  ("check","NEN 3140-inspectie","Periodieke inspectie met rapport en herstel van gebreken.","nen-3140-inspectie.html"),
  ("alert","Storingsdienst bedrijven","24/7 bereikbaar, zodat uw bedrijf snel weer draait.","storingen.html"),
  ("bolt","Krachtstroom & machines","Machines, compressoren en werkplaatsen veilig aansluiten.","krachtstroom.html"),
  ("bulb","LED-verlichting","Bestaande verlichting vervangen door zuinige LED-armaturen.","verlichting.html"),
  ("net","Data & netwerk","Netwerkbekabeling en patchkasten voor uw kantoor.","data-netwerk.html"),
  ("shield","Beveiliging & toegang","Camera, alarm en intercom voor uw pand.","beveiliging.html"),
  ("wrench","Beheer & onderhoud","Vaste elektricien die uw installatie kent en onderhoudt.","beheer-onderhoud.html"),
 ]),
 "aannemer": ("helmet","Aannemers & VvE",[
  ("helmet","Nieuwbouw","Complete elektra volgens tekening en planning, opgeleverd volgens NEN 1010.","aannemers.html"),
  ("wrench","Renovatie & verbouw","Installatie aanpassen of vernieuwen tijdens de verbouwing.","aannemers.html"),
  ("home","Keukens","Elektra en waterleiding voor keukenbouwers en aannemers.","keukeninstallatie.html"),
  ("user","VvE & verhuurders","Algemene ruimtes, verlichting, groepenkasten en storingen.","vve.html"),
  ("cable","Grondkabels","Kabel naar schuur, tuinhuis of laadpaal, inclusief graafwerk.","grondkabels.html"),
  ("car","Laadpalen","Via ons zusterbedrijf Laadpuntsnel, ook voor VvE's.","https://laadpuntsnel.nl"),
 ]),
}

def services():
    return '<div class="svc">'+"".join(f'<a class="svc-c" href="{u}"><span class="si">{ic(i)}</span><b>{t}</b><span>{d}</span></a>' for i,t,d,u in SVC["particulier"][2])+'</div>'

STEPS = [("Aanvraag","Bel, mail of vul het formulier in. Binnen 1 werkdag reageren wij."),
 ("Opname","Wij komen kijken, meten de installatie door en bespreken uw wensen."),
 ("Offerte","Een vaste prijs vooraf, met precies wat wij gaan doen."),
 ("Uitvoering","Op de afgesproken dag, met het juiste materiaal bij de hand."),
 ("Oplevering","Alles doorgemeten, uitgelegd en vastgelegd volgens NEN 1010.")]

FAQ = [
 ("Mijn aardlekschakelaar slaat steeds af. Wat nu?","Zet alle groepen uit en schakel de aardlek weer in. Zet daarna de groepen één voor één aan. Slaat hij af bij een bepaalde groep, haal dan op die groep alle stekkers eruit. Lukt het niet of ruikt u iets branderigs? Bel ons, ook buiten kantoortijd."),
 ("Wanneer moet ik mijn groepenkast vervangen?","Bij smeltzekeringen (stoppen), ontbrekende aardlekschakelaars, een kast zonder hoofdschakelaar of geen ruimte voor extra groepen. Ook als u gaat koken op inductie of een warmtepomp of thuisbatterij plaatst, kijken wij of uw kast het aankan."),
 ("Hoe lang duurt het vervangen van een groepenkast?","Meestal één werkdag. U zit een deel van de dag zonder stroom; dat stemmen wij vooraf met u af."),
 ("Wat heb ik nodig voor een inductiekookplaat?","Een aparte kookgroep, vaak met een perilex-aansluiting op 2-fase of 3-fase. Wij kijken wat uw aansluiting aankan en leggen de groep veilig aan."),
 ("Wat kost een elektricien in Amersfoort?","Dat hangt af van de klus. Wij geven een vaste prijs vooraf, na een opname of op basis van foto's. Zo weet u wat het kost voordat wij beginnen."),
 ("Mag ik zelf een stopcontact in de badkamer plaatsen?","Liever niet. In de badkamer gelden strenge eisen voor afstand tot bad en douche, aarding en aardlekbeveiliging. Wij plaatsen het veilig volgens NEN 1010."),
 ("Is NEN 3140-inspectie verplicht voor mijn bedrijf?","Werkgevers moeten aantonen dat hun elektrische installatie en arbeidsmiddelen veilig zijn. Een periodieke inspectie volgens NEN 3140 is daarvoor de gangbare manier. Wij voeren hem uit en leveren een rapport."),
 ("In welke plaatsen werken jullie?","Vanuit Amersfoort werken wij in Hoogland, Leusden, Soest, Baarn, Bunschoten-Spakenburg, Woudenberg, Nijkerk, Utrecht, Zeist, De Bilt en omgeving."),
]

PLAATSEN = ["Amersfoort","Hoogland","Leusden","Soest","Baarn","Bunschoten-Spakenburg","Woudenberg","Nijkerk","Eemnes","Utrecht","Zeist","De Bilt","Bunnik","Houten","Nieuwegein","Utrechtse Heuvelrug","Veenendaal","Scherpenzeel","Barneveld"]
def pslug(p): return "elektricien-" + p.lower().replace(" ", "-")

def jsonld():
    org = {"@type":"Electrician","@id":URL+"/#org","name":"Van Asch Elektrotechniek","url":URL+"/","telephone":"+31 85 303 92 93","email":MAIL,
      "logo":URL+"/img/logo.png","image":URL+"/img/groepenkast-abb.jpg",
      "address":{"@type":"PostalAddress","streetAddress":"Bitterkruid 23","postalCode":"3824 ND","addressLocality":"Amersfoort","addressCountry":"NL"},
      "areaServed":[{"@type":"City","name":p} for p in PLAATSEN]+[{"@type":"Country","name":"Nederland"}],
      "vatID":"NL003329515B66","identifier":"KvK 78403855","legalName":"Van Asch Elektrotechniek B.V.",
      "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"17:00"}],
      "subOrganization":{"@type":"Organization","name":"Laadpuntsnel","url":"https://laadpuntsnel.nl"},
      "hasOfferCatalog":{"@type":"OfferCatalog","name":"Werkzaamheden","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":t}} for k in SVC for _,t,_,_ in SVC[k][2]]},
      "knowsAbout":["NEN 1010","NEN 3140","groepenkast vervangen","storing verhelpen","perilex","krachtstroom","verlichting"]}
    faq = {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
    site = {"@type":"WebSite","@id":URL+"/#web","url":URL+"/","name":"Van Asch Elektrotechniek","inLanguage":"nl-NL","publisher":{"@id":URL+"/#org"}}
    return json.dumps({"@context":"https://schema.org","@graph":[org,site,faq]},ensure_ascii=False)

def page():
    steps = "".join(f'<div class="step"><span class="n">{n}</span><small>STAP {n}</small><h3>{t}</h3><p>{d}</p></div>' for n,(t,d) in enumerate(STEPS,1))
    faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)
    plaatsen = "".join(f'<a href="{pslug(p)}.html">{ic("pin")}Elektricien {p}</a>' for p in PLAATSEN)
    revs = "".join(f'''<article class="rev ph"><header><span class="av">?</span><span><b>Naam klant</b><small>Google-review · {pl}</small></span></header><div class="stars">★★★★★</div><p>Hier komt een echte Google-review van een klant in {pl}.</p></article>''' for pl in ["Amersfoort","Leusden","Soest"])
    signs = "".join(f"<li>{x}</li>" for x in ["Er zitten nog smeltzekeringen (stoppen) in","Er is geen of maar één aardlekschakelaar","De kast heeft geen hoofdschakelaar","Er is geen ruimte voor een extra groep","U gaat koken op inductie of plaatst een warmtepomp","De kast is ouder dan 30 jaar"])
    eerst = "".join(f"<li><b>{a}</b>{b}</li>" for a,b in [("Kijk in de meterkast.","Welke schakelaar staat omlaag: een groep of de aardlekschakelaar?"),("Haal stekkers eruit.","Van apparaten op de groep die uitviel, en schakel weer in."),("Blijft het afslaan?","Laat de groep uit en bel ons. Ruikt u iets branderigs: zet de hoofdschakelaar uit.")])
MERKEN = [("abb","ABB"),("zap","Zaptec"),("dyn","Dyness"),("pyl","Pylontech")]

def FOOTER(): return ''

def shell(title, desc, path, main, ld, extra='', bodycls=''):
    return f'''<!doctype html>
<html lang="nl"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{URL}/{path}">
<meta property="og:type" content="website"><meta property="og:locale" content="nl_NL"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{URL}/img/vasch-delen.jpg"><meta property="og:url" content="{URL}/{path}">
<meta name="theme-color" content="#0b2c22">
<link rel="preload" href="fonts/inter.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="fonts/inter-tight.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
<script type="application/ld+json">{ld}</script>{extra}
</head><body class="{bodycls}">
<a class="skip" href="#main">Naar inhoud</a>
{header()}
<main id="main">
{main}
</main>

{FOOTER()}

<a class="wa" href="https://wa.me/31639246625?text=Hallo%20Van%20Asch%2C%20ik%20heb%20een%20vraag%20over%20" target="_blank" rel="noopener" aria-label="Stuur ons een WhatsApp-bericht"><svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2a13 13 0 0 0 6.6 1.8c7.2 0 13-5.7 13-12.9S23.2 3 16 3zm0 23.6c-2.1 0-4.2-.6-6-1.7l-.4-.3-3.8 1.2 1.2-3.7-.3-.4a10.6 10.6 0 0 1-1.7-5.8C5 9.9 9.9 5.2 16 5.2s11 4.7 11 10.6-4.9 10.8-11 10.8zm6-8c-.3-.2-2-1-2.3-1.1-.3-.1-.5-.2-.8.2l-1 1.3c-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.7-1.7-1-.9-1.7-2-1.9-2.3-.2-.3 0-.5.1-.7l.5-.6.4-.6v-.6l-1-2.5c-.3-.7-.6-.6-.8-.6h-.7c-.2 0-.6.1-.9.4-.3.3-1.2 1.2-1.2 2.9s1.2 3.3 1.4 3.6c.2.2 2.4 3.7 5.9 5.1 2.9 1.1 3.5.9 4.1.8.6-.1 2-.8 2.3-1.6.3-.8.3-1.5.2-1.6l-.7-.4z"/></svg><span>WhatsApp</span></a>
<div class="stick"><a class="btn btn-line" href="tel:{TELH}">{ic("phone")} Storing</a><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a></div>
<script src="site.js" defer></script>
</body></html>'''

def home():
    steps = "".join(f'<div class="step"><span class="n">{n}</span><small>STAP {n}</small><h3>{t}</h3><p>{d}</p></div>' for n,(t,d) in enumerate(STEPS,1))
    faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)
    plaatsen = "".join(f'<a href="{pslug(p)}.html">{ic("pin")}Elektricien {p}</a>' for p in PLAATSEN)
    revs = "".join(f'''<article class="rev ph"><header><span class="av">?</span><span><b>Naam klant</b><small>Google-review · {pl}</small></span></header><div class="stars">★★★★★</div><p>Hier komt een echte Google-review van een klant in {pl}.</p></article>''' for pl in ["Amersfoort","Leusden","Soest"])
    signs = "".join(f"<li>{x}</li>" for x in ["Er zitten nog smeltzekeringen (stoppen) in","Er is geen of maar één aardlekschakelaar","De kast heeft geen hoofdschakelaar","Er is geen ruimte voor een extra groep","U gaat koken op inductie of plaatst een warmtepomp","De kast is ouder dan 30 jaar"])
    eerst = "".join(f"<li><b>{a}</b>{b}</li>" for a,b in [("Kijk in de meterkast.","Welke schakelaar staat omlaag: een groep of de aardlekschakelaar?"),("Haal stekkers eruit.","Van apparaten op de groep die uitviel, en schakel weer in."),("Blijft het afslaan?","Laat de groep uit en bel ons. Ruikt u iets branderigs: zet de hoofdschakelaar uit.")])
    main = f'''
<section class="hx2">
<img class="hx2-bg" src="img/groepenkast-abb.jpg" alt="" width="650" height="868" fetchpriority="high">
<div class="c hx2-in">
<div class="hx2-t">
<p class="eyebrow">Erkend elektricien in Amersfoort</p>
<h1>Elektrotechniek voor woning en bedrijf.</h1>
<p class="hx2-sub">Storingen, groepenkasten, kookgroepen, verlichting en complete keukeninstallaties. Aangelegd volgens NEN 1010, met een vaste prijs vooraf.</p>
<div class="st-b"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="btn btn-ghost" href="tel:{TELH}">{ic("phone")} {TEL}</a></div>
<ul class="hx2-meta"><li>Reactie binnen 1 werkdag</li><li>Vaste prijs vooraf</li><li>NEN 1010, NEN 3140 en VCA</li></ul>
</div>
<nav class="hx2-side" aria-label="Snel naar">
<a href="tel:{TELH}" class="hx2-s1"><span><small>Storingsdienst, 24/7</small><b>Stroom uitgevallen?</b></span>{ic("phone")}</a>
<a href="meterkast-check.html"><span><small>Gratis meterkast-check</small><b>Is uw groepenkast nog veilig?</b></span>{ic("arrow")}</a>
<a href="keukeninstallatie.html"><span><small>Keukeninstallatie</small><b>Van sloop tot schilderwerk</b></span>{ic("arrow")}</a>
</nav>
</div>
<div class="hx2-bar"><div class="c"><a href="groepenkast-vervangen.html">Groepenkast</a><a href="storingen.html">Storingen</a><a href="inductiekookplaat-aansluiten.html">Kookgroep en perilex</a><a href="keukeninstallatie.html">Keukeninstallatie</a><a href="verlichting.html">Verlichting</a><a href="nen-3140-inspectie.html">NEN 3140</a></div></div>
</section>
<section class="mk" aria-label="Merken waarmee wij werken"><div class="c mk-g"><p>Merken waarmee wij werken</p>
<div class="mk-v"><div class="mk-t">{"".join(f'<span class="mk-{k}">{n}</span>' for k,n in MERKEN*4)}</div></div></div></section>

<section class="sec"><div class="c">
<div class="head-row"><div><span class="eyebrow">Werkzaamheden</span><h2>Waarmee kunnen wij u helpen?</h2><p class="sub">Van één extra stopcontact tot de complete installatie van uw woning of bedrijfspand.</p></div><a class="btn btn-line" href="werkzaamheden.html">Alle werkzaamheden</a></div>
{services()}
</div></section>

{keuken_beweegt(ic)}

<section class="sec sec--stone"><div class="c">
<div class="storing">
<div class="st-l"><span class="pill">{ic("alert")} Storingsdienst 24/7</span>
<h2>Stroom uitgevallen of slaat de aardlek steeds af?</h2>
<p>Wij zijn dag en nacht bereikbaar, ook in het weekend. Een monteur spoort de oorzaak op met meetapparatuur en maakt uw installatie direct weer veilig.</p>
<div class="st-b"><a class="btn btn-cta" href="tel:{TELH}">{ic("phone")} Bel {TEL}</a><a class="btn btn-ghost" href="storingen.html">Meer over storingen</a></div></div>
<div class="st-r"><b>Wat kunt u eerst zelf doen?</b><ol>{eerst}</ol></div>
</div>
</div></section>

{licht(ic)}

{mk_teaser_foto(ic)}

<section class="sec"><div class="c">
<div class="zak">
<div class="zak-t"><span class="eyebrow" style="color:#9fe0c4">Zakelijk</span>
<h2>Vaste elektricien voor uw bedrijf</h2>
<p>Voor kantoren, winkels, praktijken, werkplaatsen en VvE's. Wij kennen uw installatie, houden hem veilig en zorgen dat u voldoet aan de NEN 3140.</p>
<ul class="zl"><li>{ic("check")}NEN 3140-inspectie met rapport</li><li>{ic("alert")}Storingsdienst met vast aanspreekpunt</li><li>{ic("wrench")}Onderhoud en kleine aanpassingen</li><li>{ic("helmet")}Elektra voor aannemers en nieuwbouw</li></ul>
<div class="st-b"><a class="btn btn-cta" href="bedrijfsinstallaties.html">Zakelijke diensten</a><a class="btn btn-ghost" href="nen-3140-inspectie.html">NEN 3140-inspectie</a></div></div>
<img src="img/graafwerk.jpg" alt="Monteur van Van Asch legt een grondkabel aan" loading="lazy">
</div>
</div></section>

<section class="sec sec--stone"><div class="c">
<div class="head-row"><div><span class="eyebrow">Zo werken wij</span><h2>Van aanvraag tot oplevering</h2></div><a class="btn btn-line" href="werkwijze.html">Onze werkwijze</a></div>
<div class="steps" id="steps"><span class="line"></span>{steps}</div>
</div></section>

<section class="sec"><div class="c">
<div class="head-row"><div><span class="eyebrow">Projecten</span><h2>Recent opgeleverd</h2></div><a class="btn btn-line" href="projecten.html">Alle projecten</a></div>
<div class="proj">
<a href="projecten.html"><img src="img/groepenkast-abb.jpg" alt="Nieuwe ABB-groepenkast" loading="lazy" style="object-position:50% 30%"><span class="cap"><span class="tag">Groepenkast</span><b>Groepenkast vervangen, 3-fase</b><small>Woning, Amersfoort</small></span></a>
<a href="projecten.html"><img src="img/meterkast-installatie.jpg" alt="Uitgebreide meterkast met krachtgroep" loading="lazy" style="object-position:50% 40%"><span class="cap"><span class="tag">Uitbreiding</span><b>Kookgroep en extra groepen</b><small>Woning, Leusden</small></span></a>
<a href="projecten.html"><img src="img/graafwerk.jpg" alt="Graafwerk voor een grondkabel" loading="lazy"><span class="cap"><span class="tag">Grondkabel</span><b>Voeding naar tuinhuis</b><small>Woning, Soest</small></span></a>
</div></div></section>

<section class="sec sec--stone"><div class="c about">
<img src="img/team-bus.jpg" alt="Monteurs van Van Asch Elektrotechniek" loading="lazy">
<div><span class="eyebrow">Over Van Asch</span>
<h2>Elektrotechniek uit Amersfoort</h2>
<p>Van Asch Elektrotechniek B.V. is een elektrotechnisch installatiebedrijf aan het Bitterkruid in Amersfoort. Onze monteurs werken voor particulieren, bedrijven, VvE's en aannemers in de regio.</p>
<p>Wij werken volgens NEN 1010 en NEN 3140 en zijn VCA-gecertificeerd. U krijgt één aanspreekpunt, een vaste prijs vooraf en een installatie die bij oplevering is doorgemeten.</p>
<div class="badges" style="margin:18px 0 24px"><span>NEN 1010</span><span>NEN 3140</span><span>VCA</span></div>
<a class="btn btn-dark" href="over-ons.html">Over ons</a></div>
</div></section>

<section class="sec"><div class="c">
<div class="head-row"><div><span class="eyebrow">Ook duurzaam</span><h2>Thuisbatterij, zonnepanelen en laadpaal</h2><p class="sub">Aangesloten door de elektricien die ook uw groepenkast kent.</p></div></div>
<div class="duo">
<a href="thuisbatterij.html">{ic("battery")}<b>Thuisbatterij</b><span>Dyness en Pylontech. Salderen stopt per 1 januari 2027; wij rekenen uit of opslag voor u loont.</span></a>
<a href="zonnepanelen.html">{ic("sun")}<b>Zonnepanelen</b><span>Inclusief eigen groep in de meterkast en aansluiting op uw installatie.</span></a>
<a href="https://laadpuntsnel.nl">{ic("car")}<b>Laadpaal</b><span>Via ons zusterbedrijf Laadpuntsnel.nl, voor thuis, VvE en bedrijf.</span></a>
</div></div></section>

<section class="sec sec--stone"><div class="c">
<div class="revs">
<div class="rbox"><span class="eyebrow">Ervaringen</span><b>Wat klanten over ons zeggen</b><p>Ervaringen van klanten in Amersfoort en omgeving.</p><a class="btn btn-line btn-sm" href="#">Alle reviews op Google</a></div>
{revs}
</div></div></section>

<section class="sec"><div class="c faq">
<div><span class="eyebrow">Veelgestelde vragen</span><h2>Vragen over elektra</h2><p class="sub">Staat uw vraag er niet tussen? Bel ons, wij denken graag mee.</p><a class="btn btn-dark" href="tel:{TELH}">{ic("phone")} {TEL}</a></div>
<div>{faq}</div>
</div></section>

<section class="sec sec--stone"><div class="c hm-rg">
<div><span class="eyebrow">Werkgebied</span><h2>Vanuit Amersfoort, in heel Midden-Nederland</h2>
<p class="sub">Onze monteurs vertrekken vanaf het Bitterkruid in Amersfoort. Klik op uw plaats voor informatie over uw wijk.</p>
<div class="wg hm-wg">{plaatsen}</div>
<a class="btn btn-line" href="werkgebied.html" style="margin-top:18px">Bekijk het hele werkgebied</a></div>
<div class="hm-map">{regiokaart(ic,"compact")}</div>
</div></section>

<section class="sec"><div class="c">
<div class="cta"><div><h2>Elektra laten regelen?</h2><p style="margin:0">Vraag een offerte aan of bel ons. Wij reageren binnen 1 werkdag, bij storing direct.</p></div>
<div class="b"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="btn btn-ghost" href="tel:{TELH}">{ic("phone")} Bel {TEL}</a></div></div>
</div></section>'''
    return shell('Elektricien Amersfoort | Van Asch Elektrotechniek | 24/7 storingsdienst','Erkend elektricien in Amersfoort. Storing verhelpen (24/7), groepenkast vervangen of uitbreiden, kookgroep en perilex, keukeninstallaties, verlichting en NEN 3140-inspectie. Vaste prijs vooraf.','',main,jsonld())

PAGES = {"index.html": home}

if __name__ == "__main__":
    import header2
    header, FOOTER = header2.build(globals())
    import pages
    PAGES.update(pages.get(globals()))
    import plaatsen
    PAGES.update(plaatsen.get(globals()))
    import pages2
    PAGES.update(pages2.get(globals()))
    import diensten
    PAGES.update(diensten.get(globals()))
    import offerte2
    PAGES.update(offerte2.get(globals()))
    import contact2
    PAGES.update(contact2.get(globals()))
    import home2
    PAGES.update(home2.get(globals()))
    import kennis
    PAGES.update(kennis.get(globals()))
    import about2
    PAGES.update(about2.get(globals()))
    import lp2
    PAGES.update(lp2.get(globals()))
    import storing2
    PAGES.update(storing2.get(globals()))
    import keuken2
    PAGES.update(keuken2.get(globals()))
    import extra
    PAGES.update(extra.get(globals()))
    import err404, legal, bedankt
    PAGES.update(bedankt.get(globals()))
    PAGES.update(legal.get(globals()))
    PAGES.update(err404.get(globals()))
    import seo_meta, re as _re, html as _h
    _city = {pslug(p)+".html": p for p in PLAATSEN}
    def apply_meta(fn, s):
        if not fn.endswith('.html') or 'http-equiv="refresh"' in s: return s
        key = fn[:-5]
        td = seo_meta.META.get(key) or (seo_meta.city(_city[fn]) if fn in _city else None)
        if td is None:
            m = _re.search(r"<title>(.*?)</title>", s)
            t = _h.unescape(m.group(1))
            if len(t) > 60 and t.endswith(" | Van Asch"): t = t[:-11]
            td = (t, None)
        t, d = td
        te = _h.escape(t, quote=True)
        s = _re.sub(r"<title>.*?</title>", lambda m: f"<title>{te}</title>", s, count=1)
        s = _re.sub(r'<meta property="og:title" content=".*?">', lambda m: f'<meta property="og:title" content="{te}">', s, count=1)
        if d:
            de = _h.escape(d, quote=True)
            s = _re.sub(r'<meta name="description" content=".*?">', lambda m: f'<meta name="description" content="{de}">', s, count=1)
            s = _re.sub(r'<meta property="og:description" content=".*?">', lambda m: f'<meta property="og:description" content="{de}">', s, count=1)
        return s
    for fn,f in PAGES.items():
        (OUT/fn).write_text(apply_meta(fn, f()), encoding="utf-8")
    print("ok", list(PAGES))
