# vasch.nl – Van Asch Elektrotechniek

- `vasch-site.zip` – WordPress-plugin met de complete nieuwe website (installeren via Plugins › Nieuwe plugin › Plugin uploaden).
- `vasch-site/` – uitgepakte inhoud van de plugin.
- `bron/` – oude broncode (Python-generator). Loopt achter op de live site: niet meer gebruiken om te bouwen.
- Wijzigingen: pas de bestanden in `vasch-site/` aan en draai `python3 repack.py` (nieuwe versie + zip).

## Testen en live zetten
1. Plugin activeren: de huidige site verandert niet voor bezoekers.
2. Ingelogd als beheerder: open `https://vasch.nl/?vasch_preview=1` om de nieuwe site te zien (`?vasch_preview=0` zet het uit).
3. Live: Instellingen › Permalinks op "Berichtnaam" zetten, Elementor-onderhoudsmodus uit, daarna Instellingen › Van Asch website › "Zet de nieuwe website live".

Formulieren gaan naar aanvraag@vasch.nl (aan te passen onder Instellingen › Van Asch website) en worden ook bewaard onder "Aanvragen" in WordPress.

## Offertes
`offerte/offerte.py` maakt een offerte-pdf in de huisstijl uit een json-bestand (zie `offerte/voorbeeld.json`): `python3 offerte/offerte.py offerte/voorbeeld.json`.

## VAkwerk, de app
`vasch-app/` is een aparte WordPress-plugin, los van de website-plugin. Na activeren staat de app op `https://vasch.nl/app/`.

- Agenda, klussen, inkoopbonnen (foto of pdf), uren, kilometers, materiaal en installaties.
- Niveaus: beheerder, kantoor, monteur, inhuur of stagiair, boekhouder. Wat elk niveau mag staat in `inc/rechten.php`. Websitebeheerders zijn altijd beheerder in de app.
- Mensen toegang geven of intrekken: in de app onder Meer, Mensen en toegang.
- Naam van de app: `VAPP_NAAM` in `vasch-app/vasch-app.php`.
- Bestanden staan in `wp-content/vasch-app-<willekeurig>/` (exacte map: WordPress-menu "VAkwerk"). Neem die map en de database mee in de back-up.
- Registraties verwijderen is altijd naar de prullenbak; er wordt niets echt gewist.
- Wijzigen: pas `vasch-app/` aan, verhoog de versie en draai `python3 repack_app.py`.
