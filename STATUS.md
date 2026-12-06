# vasch.nl – stand van zaken (6 december 2026, 17:45)

## Live
- Nieuwe site live op vasch.nl (plugin "vasch-site"). Repo rolfvasch-cmyk/vasch-website; `vasch-site/` is de bron (HTML in content/, manifest.json), `python3 repack.py` maakt de zip. Zip ~9,6 MB → Rolf uploadt zelf of Claude via WordPress-koppeling.
- Sheet "SEO per pagina vasch.nl" (https://claude.ai/artifact/Xv9CUsU1T2ZHFz51vJkpbR) t/m revisie 10 = zoekwoord→URL-matrix.
- Search Console: sitemap 1 dec; indexering 1 dec voor home, elektricien-amersfoort, groepenkast-vervangen, storingen, keuken-voorbereiden, contact.
- GA4 G-04ZV2CK0HD via Site Kit (Consent Mode v2), events generate_lead, click_tel, click_whatsapp; Clarity na toestemming.

## Klaar in repo, nog niet geüpload (plugin 2.20261206.1713, commit 06aebcd; zip 14 MB, te groot voor upload via Chrome → via WordPress-koppeling of Rolf zelf)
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

## Zodra WordPress gekoppeld is (volgorde)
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
- Kennisbank: nog ~59 pagina's <300 woorden.
- Zoekwoorden valideren (Keyword Planner) en posities volgen.
- Utrecht, Leusden, Soest, Nijkerk versterken; VvE-pagina overwegen.
- Google Ads negatieve zoekwoorden uit onderzoek.
- Van Rolf: teamfoto's, projecten met plaats + maand, vermeldingen andere sites, nieuw telefoonnummer, akkoord Bedrijfsprofiel, social links.
