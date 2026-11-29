# vasch.nl – Van Asch Elektrotechniek

- `vasch-site.zip` – WordPress-plugin met de complete nieuwe website (installeren via Plugins › Nieuwe plugin › Plugin uploaden).
- `vasch-site/` – uitgepakte inhoud van de plugin.
- `bron/` – broncode (Python-generator). `python3 build.py && python3 wpexport.py` maakt een nieuwe plugin.

## Testen en live zetten
1. Plugin activeren: de huidige site verandert niet voor bezoekers.
2. Ingelogd als beheerder: open `https://vasch.nl/?vasch_preview=1` om de nieuwe site te zien (`?vasch_preview=0` zet het uit).
3. Live: Instellingen › Permalinks op "Berichtnaam" zetten, Elementor-onderhoudsmodus uit, daarna Instellingen › Van Asch website › "Zet de nieuwe website live".

Formulieren gaan naar aanvraag@vasch.nl en worden ook bewaard onder "Aanvragen" in WordPress.
