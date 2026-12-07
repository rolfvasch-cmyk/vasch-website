# vasch.nl – stand van zaken (6 december 2026, 19:05)

## Live
- Nieuwe site live op vasch.nl (plugin "vasch-site"). Repo rolfvasch-cmyk/vasch-website; `vasch-site/` is de bron (HTML in content/, manifest.json), `python3 repack.py` maakt de zip. Zip ~9,6 MB → Rolf uploadt zelf of Claude via WordPress-koppeling.
- Sheet "SEO per pagina vasch.nl" (https://claude.ai/artifact/Xv9CUsU1T2ZHFz51vJkpbR) t/m revisie 10 = zoekwoord→URL-matrix.
- Search Console: sitemap 1 dec; indexering 1 dec voor home, elektricien-amersfoort, groepenkast-vervangen, storingen, keuken-voorbereiden, contact.
- GA4 G-04ZV2CK0HD via Site Kit (Consent Mode v2), events generate_lead, click_tel, click_whatsapp; Clarity na toestemming.

## LIVE sinds 6 dec 17:30 (plugin geüpload door Claude via WP-admin, upload via raw.githubusercontent + fetch in ingebouwde browser)
- Thuisaccusnel valt weg (besluit Rolf 6 dec): alle vermeldingen verwijderd. Thuisbatterijen en zonnepanelen doet Van Asch zelf; laadpalen via Laadpuntsnel. Rolf akkoord met doorsturen thuisaccusnel.nl → vasch.nl: repo `thuisaccusnel-redirect/` (WP-plugin thuisaccusnel-naar-vasch.zip met 301 per pagina-type, of 301 bij domeinregistratie; zie LEESMIJ.md). Domein blijft geregistreerd. Bedrijfsprofiel/vermeldingen Thuisaccusnel sluiten (via Chrome).
- Thuisbatterijen: betalen pas na installatie en oplevering (bevestigd door Rolf) – op /thuisbatterij/, /thuisbatterij-amersfoort/ (ticks + FAQ + schema) en homepageblok.
- Extra focus thuisbatterijen: /thuisbatterij/ uitgebreid (focus "thuisbatterij installeren"; uitleg salderen 2027, keuze, Sigenergy 8,06 kWh-modules en Bliq, meterkast, slim laden, zakelijk/VvE, installatie; 8 FAQ's), nieuwe /thuisbatterij-amersfoort/, homepageblok met badge "Salderen stopt 1 januari 2027".
- Aanvragen naar aanvraag@vasch.nl (instelbaar onder Instellingen > Van Asch website). Rolf ontving ze op rolf@laadpuntsnel.nl → na WP-koppeling doorsturing/mailinstellingen controleren; mailbox aanvraag@vasch.nl moet bestaan.
- Homepage inhoud zoals Koetsier (gevestigd bedrijf; design blijft): disciplines 01–08, sectoren, groepsblok (Van Asch + Laadpuntsnel). Geen vacatures.
- SEO volgens zoekwoordenonderzoek: homepage "elektrotechnisch installatiebedrijf", hub elektricien-amersfoort, 7 Amersfoort-landingspagina's, focus per dienstpagina, footer "In Amersfoort".
- Eerder vandaag: visueel bewerken, hero-animatie, dimmer met foto's, fixes, openingstijden ma–zo 08–22, Hilversum, social-velden, Yoast-keyphrases.
- Controle: 158 pagina's zonder fouten.

- 6 dec middag: aanvraagnummer VA-<jaar>-<0001> (teller per jaar in optie vasch_aanvraag_teller; ook in onderwerp, WP-aanvraag, bedankpagina), reviewblok 4,9 met sterren + link (aanpasbaar), interne mail vernieuwd (nummer, chips dienst/plaats/bron, knoppen Bel, WhatsApp, Mail, Route, Open in WordPress). Bevestigingsmail volledig aanpasbaar onder Instellingen > Bevestigingsmail (teksten, tips en brochure per dienst, reviews, AV-bijlage, voorbeeld + testmail). Brochures: docs/van-asch-informatie-bij-uw-aanvraag.pdf en docs/van-asch-brochure-thuisbatterij.pdf (bron offerte/brochure.py); Rolf stuurt eigen brochure en flyer.

## Klantcommunicatie
- Bevestigingsmail na aanvraag bestaat (voorbeeld-bevestigingsmail-klant.png). Telefoonnummer aanpassen zodra nieuw nummer bekend is.
- Offerte-pdf: repo `offerte/offerte.py` + `voorbeeld.json` (groepenkast) en `voorbeeld-thuisbatterij.json` (Sigenergy 2 x 8,06 kWh; bedragen fictief). Betaling: pas na oplevering, als alles naar wens werkt; factuur binnen 14 dagen.

## Gedaan 6 dec na livegang
- Plugin live (versie e75344b3, commit 7e16d23); sitemap 193 URL's (157 pagina's + 36 projecten) allemaal 200/indexeerbaar/canonical ok. Fix: projecten in sitemap met nette URL.
- Search Console: sitemap opnieuw ingediend; indexering aangevraagd (dag 1, quotum 11): home, elektricien-amersfoort, thuisbatterij, thuisbatterij-amersfoort, groepenkast-vervangen-amersfoort, spoed-elektricien-amersfoort, elektra-aanleggen-amersfoort, krachtstroom-amersfoort, keuken-voorbereiden-amersfoort, elektricien-bedrijven-amersfoort, elektricien-leusden. Dag 2 gepland (send_later 7 dec 10:07).
- Oude URL's: 404's in GSC zijn alleen nep-URL's met * ; ?p=-projecten en /keukeninstallatie/ sturen goed door.
- GBP Van Asch: beschrijving vervangen (goedgekeurd), categorieën Elektricien (primair) + Elektrotechnisch installatiebedrijf + Service voor zonne-energiesystemen + Installateur van beveiligingssystemen (in beoordeling), website https://vasch.nl/?utm_source=google&utm_medium=organic&utm_campaign=bedrijfsprofiel (in beoordeling). Openingstijden stonden al goed. Naam NIET gewijzigd (Google keurde eerdere naamwijziging af; vraag aan Rolf). Diensten nog toevoegen na goedkeuring categorie.
- Reviewlink Van Asch: https://g.page/r/CUSOZhNLhjOJEBM/review (ingevuld bij vervolgmails). LinkedIn in footer/sameAs: linkedin.com/company/vanasch-elektrotechnisch-installatie-bedrijf.
- Testaanvraag VA-2026-0001 (contactformulier) verstuurd naar aanvraag@vasch.nl (Email Log ok); Rolf moet ontvangst bevestigen. Eerder gingen mails naar rolf@vasch.nl.
- PageSpeed mobiel na fixes: 99 / 100 / 100 / 100 (home en elektricien-amersfoort; LCP 2,0–2,1 s). Oorzaak NO_LCP was scroll-snap op de reviewslider (snap bij laden stopt LCP-meting); snap nu pas na eerste interactie (html.ux). Verder: contrast dl8-n, footer h4→h3, logo.webp, 11 zware foto's verkleind, AdSense-code van Site Kit geblokkeerd (filter googlesitekit_adsense_tag_blocked), Hello/Elementor-scripts niet geladen op onze pagina's, LiteSpeed browsercache aan.
- Visueel bewerken (keuze: eigen editor i.p.v. Elementor/Divi, vanwege snelheid/SEO; Laadpuntsnel draait op Divi): knop 'Visueel bewerken' bij elke pagina, '+ Blok toevoegen' met 7 blokken (tekst, tekst+foto, 3 kaarten, foto's, vragen, opvallende balk, knoppenbalk), 'Concept opslaan' (meta _vasch_draft, alleen zichtbaar in bewerkmodus, status 'concept klaar') en 'Publiceren'. Getest op /werkwijze/ en concept weer verwijderd.
- Projecten zoals Laadpuntsnel (6 dec avond): in WP bij Projecten > Nieuw: categorie, plaats, soort klant, specificaties (aanvinken per groep), 'tekst laten schrijven' (prompt kopiëren, antwoord plakken → vult kort/vraag/aanpak/resultaat), klantreactie, extra foto's. Verschijnt automatisch op /projecten/ en in sitemap. Projectpagina toont meta (plaats/opgeleverd/klant), korte tekst, specs, oude tekst, vraag/aanpak/resultaat, reactie, foto's. Fout hersteld: commit 13b5b31 toonde de tekst van bestaande projecten niet meer (kort live) — nu weer ok, alle 36 projecten 200 + tekst. Testproject 395 in prullenbak.
- Mail in spam (Rolf, 6 dec): DNS ok (SPF incl. server-IP 23.88.83.52, DKIM selector x, DMARC p=none, MX mail.vasch.nl); php-mail stuurt met -f vasch9187@vasch.nl. Toegevoegd: envelop-afzender = From (info@vasch.nl), tekstversie (AltBody) bij elke html-mail, Hostname vasch.nl. mail-tester.com klantmail: 10/10. Advies Rolf: info@vasch.nl als veilige afzender markeren. Later eventueel DMARC naar quarantine. Endpoints: admin-post vasch_mail_diag, vasch_mail_tester (alleen mail-tester.com).
- 21:40 Rolf: bij klanten nog spam. Geen blacklist, PTR server4.wpprovider.nl ok; oorzaak vooral gedeelde Hetzner-webserver (reputatie) + grote bijlagen. Gedaan: pdf's gecomprimeerd (klantmail 4,0 → 1,5 MB), SMTP-instelling in Instellingen > Van Asch website (#verzenden) + testmail naar eigen adres + laatste fout. Plan: Brevo (gratis 300/dag): Rolf maakt account, domein vasch.nl authenticeren (DNS bij wpprovider: brevo-code TXT + DKIM), SMTP-login + sleutel invullen door Rolf zelf. Microsoft 365-tenant bestaat (laadpuntsnel.nl), vasch.nl-mail staat bij wpprovider.
- Avond 6 dec, inhoud en vindbaarheid (akkoord Rolf 'puur inhoud en vindbaarheid'): alle ~85 korte kennisbankartikelen uitgebreid (tools/kb2_a..g.py via tools/kb_run.py; daarna altijd tools/kb_author.py draaien, kb_run overschrijft de auteurskaart). Alle 100 artikelen: byline 'Door Rolf van Asch' + auteurskaart + Article.author = Person (@id over-ons/#rolf); over-ons alinea over Rolf + Person-schema. 15 plaatspagina's aangevuld (tools/towns_plus2.py): wijken, netbeheerder (Utrecht-provincie Stedin; Barneveld/Scherpenzeel/Hilversum Liander; Veenendaal grotendeels Stedin, oosten Liander), 2 FAQ. Live gecontroleerd: 193 URL's 200, 123 FAQ-schema's geldig, 100 Person-auteurs. Geen prijzen genoemd. Nog kort: alleen /diensten/ (hub).
- 7 dec 10:10: GSC-quotum nog vol (vermoedelijk 24 uur na de aanvragen van 6 dec) → dag 2 opnieuw om 20:10 (send_later). Pagina-indexering: 151 geïndexeerd, 13 niet (5 canonical-alternatief, 3x 404, 3 omleiding, 2 gecrawld-niet-geïndexeerd). GBP: categorieën en website (UTM) goedgekeurd. Diensten toegevoegd (in beoordeling, tot 1 dag): Elektrische inspecties, Installatie algemene alarmen, Installatie elektrische armaturen, Installatie/Reparatie elektrische bedrading, Reparatie elektrische panelen, Reparatie verlichtingsarmaturen, Vervanging zekeringen + eigen: Groepenkast vervangen, Groepenkast uitbreiden en extra groep aanleggen, Storingsdienst 24/7, Keuken voorbereiden, Inductiekookplaat aansluiten, Krachtstroom en 3-fase aansluiting, Thuisbatterij installeren, NEN 3140-inspectie voor bedrijven, Beheer en onderhoud. Naam blijft (oude naamwijziging staat als 'niet goedgekeurd').
- Google Ads: betaalmethode/onbetaalde facturen, belextensie afgekeurd (melden aan Rolf).
- Overige GBP-profielen in account: 033laadpalen.nl, Prestige Elektrotechniek, Thuisaccusnel (2x, 1 dubbel), Laadpuntsnel.

- 7 dec 17:30 MAIL VIA BREVO LIVE: gratis Brevo-account (Rolf), domein vasch.nl geauthenticeerd (DNS via login.wpprovider.nl > dienst vasch.nl > DNS Management: TXT brevo-code, CNAME brevo1/brevo2._domainkey → b1/b2.vasch-nl.dkim.brevo.com., bestaande DMARC aangepast naar 'v=DMARC1; p=none; sp=none; rua=mailto:rua@dmarc.brevo.com'; MX/SPF/x._domainkey ongewijzigd). SMTP smtp-relay.brevo.com:587, login c72b01001@smtp-brevo.com, sleutel door Rolf zelf ingevuld (sleutel verloopt na 1 jaar of 90 dagen zonder gebruik). mail-tester 8,8/10 (aftrek: Brevo-telpixel zonder alt, Hostkarma brown op Brevo-IP, From/bounce-domein verschil). DirectAdmin-login werkt niet met e-mail: gebruik klantenportaal login.wpprovider.nl (One Click Login).
- 7 dec: alle aanvraagmails (intern, klantbevestiging, vervolgmails, testmails) vanaf en met antwoordadres aanvraag@vasch.nl (constante VASCH_MAIL_FROM); ontvangst blijft aanvraag@vasch.nl; footer klantmail, bedankt- en offertepagina verwijzen naar aanvraag@. Mailboxen bij wpprovider: aanvraag@, administratie@, info@, rolf@.

## Oorspronkelijke volgorde na WP-koppeling
1. Plugin uploaden/vervangen, LiteSpeed-cache legen, één keer WP-admin openen (Yoast-sync).
2. Mailroute testen (testaanvraag → aanvraag@vasch.nl; zoeken naar rolf@laadpuntsnel.nl).
3. Sitemap opnieuw indienen; indexering (~6–10/dag): dag 1 home, elektricien-amersfoort, thuisbatterij, thuisbatterij-amersfoort, groepenkast-vervangen-amersfoort, spoed-elektricien-amersfoort, elektra-aanleggen-amersfoort, krachtstroom-amersfoort; dag 2 keuken-voorbereiden-amersfoort, elektricien-bedrijven-amersfoort, groepenkast-vervangen, bedrijfsinstallaties, nieuwbouw-renovatie, storingen, 3-fase-aansluiting, beheer-onderhoud; dag 3 elektrotechnische-installaties, verlichting, werkgebied, kennisbank, over-ons, hilversum, leusden, soest.
4. thuisaccusnel.nl doorsturen (plugin of registrar).
5. Google Bedrijfsprofiel aanpassen (via Chrome) – voorstel hieronder.
6. Opruimen plugins (akkoord per plugin; back-up behouden).

## Google Bedrijfsprofiel – voorstel
- Naam Van Asch Elektrotechniek; hoofdcategorie Elektricien (extra indien beschikbaar: elektrotechnisch installatiebedrijf, installateur zonne-energie/thuisbatterijen, beveiligingssystemen); openingstijden ma–zo 08:00–22:00, storingen 24/7; website https://vasch.nl/; telefoon: nieuw nummer.
- Beschrijving: Van Asch Elektrotechniek is een gecertificeerd elektrotechnisch installatiebedrijf uit Amersfoort. Wij werken voor particulieren, bedrijven, VvE's en aannemers in Midden-Nederland. Wij vervangen en breiden groepenkasten uit, leggen krachtstroom en kookgroepen aan, installeren thuisbatterijen en verzorgen verlichting en beveiliging. Bij nieuwbouw en renovatie doen wij de elektrotechnische installatie. Onze specialiteit is keuken voorbereiden: sloop, elektra, water, stucwerk en schilderwerk door één partij. Voor bedrijven voeren wij NEN 3140-inspecties uit en verzorgen wij technisch beheer en onderhoud. Wij werken volgens NEN 1010 en NEN 3140, zijn VCA-gecertificeerd en geven een vaste prijs vooraf. Bij storingen zijn wij 24/7 bereikbaar. (746 tekens)
- Diensten met links naar de juiste pagina's; foto's, logo/omslag, wekelijks bericht, reviews vragen, Q&A uit FAQ.

## Vervolgmails (gebouwd, 6 dec)
- WP > Aanvragen: kolom Status met snelle knoppen + zijbox "Status en vervolgmails" (Nieuw > Offerte verstuurd > Akkoord/Afgewezen > Opgeleverd; meta _vasch_status, _vasch_status_tijd).
- Cron vasch_vervolgmails (elk uur, alleen 9–20 uur): herinnering na X werkdagen op 'Offerte verstuurd' (standaard 3), reviewverzoek X dagen na 'Opgeleverd' (standaard 1). Eén keer per aanvraag (_vasch_herinnering / _vasch_review).
- Reviewverzoek gaat pas als de Google-reviewlink van Van Asch is ingevuld (Instellingen > Bevestigingsmail > Vervolgmails). Na Google-toegang invullen.
- Teksten, aan/uit, aantal dagen en voorbeeld aanpasbaar in dezelfde instellingen.

## Brochure en flyer van Rolf (6 dec)
- docs/van-asch-brochure-particulier.pdf (2,3 MB) = standaard bijlage voor algemeen, keuken en storing; thuisbatterij houdt eigen thuisbatterij-brochure; zakelijk houdt informatie-pdf. Flyer NIET meesturen of aanbieden (besluit Rolf): alleen de brochure (+ algemene voorwaarden).
- Klantmail: brochure-kaart met omslag, teamfoto (uit brochure) met slogan "Gebouwd op techniek. Gedreven door zekerheid.". "U hoort uiterlijk" verwijderd; blok "Uit ons eigen werk" verwijderd (te lang, besluit Rolf).
- Site en mails: overal "meestal binnen 1 werkdag" i.p.v. harde belofte (besluit Rolf 6 dec).
- Let op: brochure (en flyer) noemen nog Thuisaccusnel.nl (p. 2, 3, 7, 12); aanpassen bij nieuwe druk.

## Laatste ronde vóór livegang (6 dec, akkoord Rolf: 2 en 4 doen, 1 en 3 niet)
- 15 kennisbankartikelen uitgebreid naar 600+ woorden (thuisbatterij, salderen, zonnepanelen, warmtepomp, verzwaren, 1/3-fase, groep valt uit, hoofdzekering, groep bijplaatsen, meterkast-eisen, aantal groepen, gas→inductie, krachtstroom/perilex, laadpaal, elektrakeuring); FAQ + schema bijgewerkt; feiten gecheckt (salderen 50% tot 2030, capaciteitstarief t/m 3x25A gelijk). Landelijk storingsnummer (0800-9009) NIET op de site noemen (besluit Rolf); bij twijfel naar Van Asch 085 303 92 93 verwijzen. Bron: tools/kb_plus_data.py.
- Leusden, Soest, Nijkerk, Utrecht: blokken 'wat wij het vaakst doen' + 'uw elektricien voor' + 2 FAQ (Nijkerk = Liander). Bron: tools/towns_plus.py.
- Geen brochurefoto's op site en geen VvE-pagina (besluit Rolf).
- 3x gecontroleerd: 158 pagina's 0 problemen, geen JS-fouten, links/ankers/FAQ-schema/keyphrase ok.

## Nog te doen (SEO)
- Reviews Laadpuntsnel overnemen (via Chrome; geen AggregateRating-schema).
- Zoekwoorden valideren (Keyword Planner) en posities volgen.
- Utrecht, Leusden, Soest, Nijkerk versterken; VvE-pagina overwegen.
- Google Ads negatieve zoekwoorden uit onderzoek.
- Van Rolf: teamfoto's, projecten met plaats + maand, vermeldingen andere sites, nieuw telefoonnummer, akkoord Bedrijfsprofiel, social links.
