# Google Ads: stappenplan (voorbereid 21 december 2026)

Alles is klaargezet op de testbranch. Er gaat niets live en er wordt geen geld uitgegeven zolang u het niet zelf aanzet.

## 1. Eerst het account op orde (alleen u kunt dit)
- Werk de betaalmethode bij en betaal de openstaande facturen (Facturering > Overzicht).
- De oude advertentie verwijst naar business.google.com. Zet die campagne op pauze. De nieuwe advertenties gaan naar vasch.nl.
- De oproepextensie werd afgekeurd. Voeg het nummer opnieuw toe als oproepitem: **033 202 24 55**. Google controleert of het nummer op de site staat, en dat is zo.

## 2. Conversies aanmaken in Google Ads
Ga naar Doelen > Conversies > Nieuwe conversieactie > Website. Kies daar **Handmatig instellen**. Maak deze drie acties aan:

| Conversieactie | Categorie | Waarde | Telling |
|---|---|---|---|
| Aanvraag via formulier | Lead indienen (formulier) | geen | Eén |
| Klik op telefoonnummer | Contact | geen | Eén |
| Klik op WhatsApp | Contact | geen | Eén |

Elke actie krijgt een **conversie-ID** en een **label**:
- Het ID begint met AW- en is voor alle drie gelijk.
- Het label is per actie anders.

## 3. In WordPress invullen
Ga naar **Instellingen > Van Asch > Google Ads: conversies meten**. Vul daar het AW-ID en de drie labels in en sla op.

Daarna gebeurt het volgende:
- De Google-tag voor Ads wordt geladen.
- De cookiemelding krijgt een extra keuze: **Advertenties**. Bij "Accepteren" staat die aan.
- Elke aanvraag, klik op bellen of klik op WhatsApp telt als conversie, maar alleen bij bezoekers die toestemming gaven.

Laat u het ID leeg, dan verandert er niets aan de site.

## 4. Campagne importeren
Het bestand `google-ads-editor-import.csv` opent u in Google Ads Editor via Account > Importeren > Vanuit bestand. Daarin staat:
- 1 zoekcampagne: *Search | Elektricien Midden-Nederland*
- 6 advertentiegroepen, elk met een eigen landingspagina:

| Advertentiegroep | Landingspagina |
|---|---|
| Storing en spoed | /storingen/ |
| Groepenkast | /groepenkast-vervangen/ |
| Keuken en inductie | /keuken-voorbereiden/ |
| 3-fase en krachtstroom | /3-fase-aansluiting/ |
| Warmtepomp aansluiten | /warmtepomp-aansluiten/ |
| Elektricien algemeen | homepage |

- 88 zoekwoorden, als woordgroep en als exact zoekwoord.
- 27 uitsluitingen, zoals vacature, opleiding, zelf, Gamma en storing KPN/Ziggo.
- Per groep 1 responsieve advertentie met 15 koppen en 4 beschrijvingen. Er staan alleen claims in die ook op de site staan, zonder prijzen en zonder reviewscore.

Stel na het importeren zelf in:
- **Locatie**: Amersfoort + 25 km, of de plaatsen uit uw werkgebied. Kies "Aanwezigheid: mensen in of regelmatig in uw doelgebied".
- **Budget**: kies zelf een dagbudget.
- **Biedstrategie**: begin met "Klikken maximaliseren" met een maximum-CPC. Schakel na ongeveer 30 conversies over op "Conversies maximaliseren".
- **Advertentieplanning**: Storing en spoed mag 24/7 draaien. De andere groepen kunt u beperken tot werktijden.
- **Items**: oproepitem 033 202 24 55, plus sitelinks naar Offerte, Storingen, Keuken-check en Meterkast-check.

## 5. Nog van u nodig
- Toestemming om de reviewlink in de plugin te zetten, zodat klanten na oplevering automatisch een reviewverzoek krijgen. Meer reviews helpen ook de advertenties.
- Prijzen: bewust geen bedragen. Op de dienstpagina's staat "Wat kost ...?" met de factoren en een knop naar de offerte; zet daarom ook geen prijzen in de advertenties.
