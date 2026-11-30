"""Privacyverklaring en algemene voorwaarden."""

BIJGEWERKT = "30 november 2026"

PRIVACY = [
 ("Wie wij zijn", [
  "Van Asch Elektrotechniek B.V. is verantwoordelijk voor de verwerking van persoonsgegevens zoals beschreven in deze privacyverklaring.",
  ["Van Asch Elektrotechniek B.V., Bitterkruid 23, 3824 ND Amersfoort",
   "KvK 78403855",
   "Telefoon 085 303 92 93, e-mail info@vasch.nl"],
 ]),
 ("Welke gegevens wij verwerken", [
  "Wij verwerken alleen gegevens die u zelf aan ons geeft, of die nodig zijn om onze website te laten werken.",
  ["Offerte- of contactformulier: naam, e-mailadres, telefoonnummer, adres van het werk, uw omschrijving en eventuele foto's of bestanden die u meestuurt",
   "Keuzehulpen (meterkast-check en keuken-check): uw antwoorden en de uitslag, als u die met een aanvraag meestuurt",
   "Telefoon, e-mail en WhatsApp: de gegevens en berichten die u ons stuurt",
   "Opdrachten: de gegevens die nodig zijn voor de uitvoering, oplevering en facturatie",
   "Websitebezoek: technische gegevens zoals IP-adres en browser, en, alleen met uw toestemming, statistieken over het gebruik van de website"],
 ]),
 ("Waarom wij die gegevens gebruiken", [
  ["Om uw aanvraag te beantwoorden en een offerte te maken (op uw verzoek, voorafgaand aan een overeenkomst)",
   "Om het werk uit te voeren, op te leveren en te factureren (uitvoering van de overeenkomst)",
   "Om onze administratie bij te houden (wettelijke plicht)",
   "Om de website te beveiligen en goed te laten werken (gerechtvaardigd belang)",
   "Om te meten hoe de website wordt gebruikt en hem te verbeteren (alleen met uw toestemming)"],
  "Wij gebruiken uw gegevens niet voor geautomatiseerde besluiten en verkopen ze nooit aan anderen.",
 ]),
 ("Hoe lang wij gegevens bewaren", [
  ["Aanvragen die niet tot een opdracht leiden: uiterlijk 2 jaar",
   "Gegevens van opdrachten en facturen: 7 jaar, vanwege de wettelijke bewaarplicht",
   "Statistieken over websitebezoek: volgens de bewaartermijn van de dienst, maximaal 14 maanden"],
 ]),
 ("Met wie wij gegevens delen", [
  "Wij delen gegevens alleen met partijen die ons helpen om onze diensten te leveren, en alleen voor zover dat nodig is. Met deze partijen maken wij afspraken over beveiliging en geheimhouding.",
  ["Onze hostingpartij, voor het draaien van de website en het opslaan van aanvragen",
   "Microsoft, voor e-mail (Microsoft 365) en, met uw toestemming, websitestatistieken (Microsoft Clarity)",
   "Google, met uw toestemming, voor websitestatistieken (Google Analytics)",
   "WhatsApp (Meta), als u ons via WhatsApp benadert",
   "Leveranciers en de netbeheerder, als dat nodig is voor de uitvoering van uw opdracht",
   "Laadpuntsnel en Thuisaccusnel, onze zusterbedrijven, alleen als uw vraag over een laadpaal of thuisbatterij gaat en u daarmee instemt"],
  "Sommige van deze partijen verwerken gegevens buiten de Europese Unie. Dat gebeurt alleen met passende waarborgen, zoals het EU-VS Data Privacy Framework of de standaardcontractbepalingen van de Europese Commissie.",
 ]),
 ("Cookies", [
  "Onze website gebruikt functionele cookies en vergelijkbare technieken die nodig zijn om de site te laten werken, bijvoorbeeld om uw cookiekeuze te onthouden. Daarvoor is geen toestemming nodig.",
  "Statistische cookies (Google Analytics en Microsoft Clarity) plaatsen wij alleen als u daar toestemming voor geeft. U kunt uw keuze altijd wijzigen via de knop Cookie-instellingen onderaan elke pagina.",
  "Wij gebruiken geen cookies om u op andere websites advertenties te tonen.",
 ]),
 ("Beveiliging", [
  "Wij beveiligen uw gegevens met passende technische en organisatorische maatregelen. De website gebruikt een beveiligde verbinding (https), aanvragen zijn alleen toegankelijk voor onze medewerkers en wij beperken het aantal aanvragen per bezoeker om misbruik te voorkomen.",
 ]),
 ("Uw rechten", [
  "U heeft het recht om uw gegevens in te zien, te laten corrigeren of te laten verwijderen. Ook kunt u bezwaar maken tegen de verwerking, de verwerking laten beperken of uw gegevens laten overdragen. Gegeven toestemming kunt u altijd intrekken.",
  "Stuur uw verzoek naar info@vasch.nl. Wij reageren binnen een maand. Om misbruik te voorkomen kunnen wij u vragen om u te identificeren.",
  "Heeft u een klacht over hoe wij met uw gegevens omgaan? Laat het ons weten, dan zoeken wij samen naar een oplossing. U kunt ook een klacht indienen bij de Autoriteit Persoonsgegevens.",
 ]),
 ("Wijzigingen", [
  f"Wij kunnen deze privacyverklaring aanpassen. De nieuwste versie staat altijd op deze pagina. Deze versie is bijgewerkt op {BIJGEWERKT}.",
 ]),
]


def get(g):
    ic, shell, URL = g["ic"], g["shell"], g["URL"]

    def blk(b):
        if isinstance(b, list):
            return "<ul>" + "".join(f"<li>{x}</li>" for x in b) + "</ul>"
        return f"<p>{b}</p>"

    def legal_page(fn, title, h1, lead, secs, desc, extra_end=""):
        toc = "".join(f'<li><a href="#s{i}">{h}</a></li>' for i, (h, _) in enumerate(secs))
        body = "".join(f'<h2 id="s{i}">{h}</h2>' + "".join(blk(b) for b in bs) for i, (h, bs) in enumerate(secs))
        main = f'''
<section class="lo-hero"><div class="c">
<nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>{h1}</span></nav>
<h1>{h1}</h1>
<p class="lo-lead">{lead}</p>
</div></section>
<section class="x-sec x-sec--tight lf"><div class="c lf-g">
<aside class="lf-toc"><p>Op deze pagina</p><ol>{toc}</ol></aside>
<article class="lf-a">{body}{extra_end}</article></div></section>'''
        return shell(title, desc, fn, main, "{}", "", "page-legal")

    def privacy():
        knop = '<p><button type="button" class="btn btn-line js-cookie-settings">Cookie-instellingen wijzigen</button></p>'
        return legal_page("privacyverklaring.html", "Privacyverklaring | Van Asch Elektrotechniek", "Privacyverklaring",
                          "Hoe Van Asch Elektrotechniek omgaat met uw gegevens: wat wij verwerken, waarom, hoe lang en wat uw rechten zijn.",
                          PRIVACY, "Privacyverklaring van Van Asch Elektrotechniek B.V.: welke gegevens wij verwerken, waarom, hoe lang wij ze bewaren en wat uw rechten zijn.", knop)

    def voorwaarden():
        import voorwaarden_parse as vp
        arts = vp.parse("content/voorwaarden.txt")
        toc = "".join(f'<li><a href="#art{a["n"]}">{a["t"]}</a></li>' for a in arts)
        pdf = "img/docs/algemene-voorwaarden-van-asch-elektrotechniek.pdf"
        main = f'''
<section class="lo-hero"><div class="c">
<nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Algemene voorwaarden</span></nav>
<h1>Algemene voorwaarden</h1>
<p class="lo-lead">De voorwaarden van Van Asch Elektrotechniek B.V. voor offertes, opdrachten en werkzaamheden. Laatst bijgewerkt op 1 januari 2026.</p>
<div class="bd-act bd-act--l" style="margin-top:20px"><a class="btn btn-cta" href="{pdf}" download>Download als pdf</a></div>
</div></section>
<section class="x-sec x-sec--tight lf"><div class="c lf-g">
<aside class="lf-toc"><p>Artikelen</p><ol>{toc}</ol></aside>
<article class="lf-a lf-av">{vp.to_html(arts)}</article></div></section>'''
        return shell("Algemene voorwaarden | Van Asch Elektrotechniek", "Algemene voorwaarden van Van Asch Elektrotechniek B.V. voor offertes, opdrachten en werkzaamheden. Ook te downloaden als pdf.",
                     "algemene-voorwaarden.html", main, "{}", "", "page-legal")

    def redirect(to):
        return f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Doorgestuurd</title><link rel="canonical" href="{URL}/{to}"><meta http-equiv="refresh" content="0; url={to}"><meta name="robots" content="noindex"></head><body><a href="{to}">Ga verder</a></body></html>'

    return {"privacyverklaring.html": privacy, "algemene-voorwaarden.html": voorwaarden,
            "privacy-policy.html": lambda: redirect("privacyverklaring.html"),
            "privacy.html": lambda: redirect("privacyverklaring.html")}
