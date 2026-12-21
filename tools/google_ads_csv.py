"""Google Ads-opzet (21 dec) als import voor Google Ads Editor: 1 zoekcampagne, 6 advertentiegroepen,
zoekwoorden (woordgroep + exact), uitsluitingen en 1 responsieve advertentie per groep.
Alleen claims die op de site staan; geen prijzen of reviewscores. Schrijft docs/google-ads/google-ads-editor-import.csv"""
import csv, os
OUT = os.path.join(os.path.dirname(__file__), '..', 'docs', 'google-ads', 'google-ads-editor-import.csv')
C = 'Search | Elektricien Midden-Nederland'
U = 'https://vasch.nl'
REGIO = 'Elektricien uit Amersfoort, voor heel Midden-Nederland.'
G = {
'Storing en spoed': ('/storingen/', 'storing', 'spoed',
 ['elektricien storing', 'storingsdienst elektricien', 'spoed elektricien', 'spoed elektricien amersfoort', 'elektricien 24 uur',
  'stroomstoring elektricien', 'aardlekschakelaar slaat af', 'stroom uitgevallen in huis', 'kortsluiting elektricien'],
 ['Storing? Bel 033 202 24 55', '24/7 storingsdienst', 'Elektricien met spoed', 'Stroom uitgevallen?', 'Aardlek slaat steeds af?',
  'Gevestigd in Amersfoort', 'Dag en nacht bereikbaar', 'Eigen monteurs', 'Van Asch Elektrotechniek', 'Snel ter plaatse in de regio',
  'Gecertificeerd: NEN en VCA', 'Werkt volgens NEN 1010', 'Storing in de meterkast?', 'Midden-Nederland', 'Bel direct, wij helpen u'],
 ['Stroomstoring of aardlek die blijft afslaan? Onze storingsdienst is 24/7 bereikbaar.',
  'Gevestigd in Amersfoort. Wij zoeken de oorzaak en lossen het waar mogelijk direct op.',
  'Belt u na sluitingstijd? Blijf na het bandje aan de lijn, dan krijgt u de monteur.',
  'Voor woning en bedrijf in Amersfoort, Leusden, Soest, Nijkerk, Zeist en omgeving.']),
'Groepenkast': ('/groepenkast-vervangen/', 'groepenkast', 'vervangen',
 ['groepenkast vervangen', 'meterkast vervangen', 'groepenkast uitbreiden', 'nieuwe groepenkast', 'groepenkast laten vervangen',
  'meterkast vernieuwen', 'groepenkast 3 fase', 'extra groep aanleggen'],
 ['Groepenkast vervangen', 'Vaste prijs vooraf', 'Ook 3-fase groepenkasten', 'Nieuw groepenschema', 'Gevestigd in Amersfoort',
  'Klaar voor inductie', 'Klaar voor warmtepomp', 'Groepenkast uitbreiden', 'Eigen monteurs', 'Van Asch Elektrotechniek',
  'Werkt volgens NEN 1010', 'Doorgemeten bij oplevering', 'Vraag een offerte aan', 'Oude meterkast?', 'Midden-Nederland'],
 ['Groepenkast vervangen of uitbreiden voor inductie, warmtepomp of laadpaal. Vaste prijs.',
  'Wij meten alles door en u krijgt een nieuw groepenschema bij de oplevering.',
  "Stuur foto's van uw meterkast, dan krijgt u snel een vaste prijs.", REGIO]),
'Keuken en inductie': ('/keuken-voorbereiden/', 'keuken', 'elektra',
 ['inductie aansluiten', 'inductiekookplaat aansluiten', 'perilex aansluiten', 'kookgroep aanleggen', 'keuken elektra aanleggen',
  'elektricien keuken', 'kookeiland aansluiten', 'keuken voorbereiden elektra'],
 ['Keuken laten voorbereiden', 'Inductie aansluiten', 'Perilex of vaste aansluiting', 'Kookgroep aanleggen', 'Vaste prijs vooraf',
  'Werkt met uw keukentekening', 'Kookeiland aansluiten', 'Gevestigd in Amersfoort', 'Klaar voor uw keukenmonteur',
  'Van Asch Elektrotechniek', 'Eigen monteurs', 'Werkt volgens NEN 1010', 'Vraag een offerte aan', '1-fase of 2-fase kookgroep', 'Midden-Nederland'],
 ['Nieuwe keuken? Wij leggen groepen, perilex en aansluitpunten op de juiste plek.',
  'Inductiekookplaat aansluiten op een eigen kookgroep. Vaste prijs vooraf.',
  'Wij werken met de tekening van uw keuken, zodat de monteur direct verder kan.', REGIO]),
'3-fase en krachtstroom': ('/3-fase-aansluiting/', '3-fase', 'aansluiting',
 ['3 fase aansluiting', 'krachtstroom aanleggen', '3 fase aanvragen', 'aansluiting verzwaren', 'krachtstroom woning', '3x25a aansluiting'],
 ['3-fase-aansluiting', 'Krachtstroom aanleggen', 'Aansluiting verzwaren', 'Groepenkast klaar voor 3-fase', 'Hulp bij de aanvraag',
  'Vaste prijs vooraf', 'Gevestigd in Amersfoort', 'Voor inductie en warmtepomp', 'Ook voor laadpaal', 'Van Asch Elektrotechniek',
  'Eigen monteurs', 'Werkt volgens NEN 1010', 'Vraag een offerte aan', 'Groepen goed verdeeld', 'Midden-Nederland'],
 ['Inductie, warmtepomp en laadpaal tegelijk? Wij maken uw meterkast klaar voor 3-fase.',
  'U vraagt het verzwaren aan bij de netbeheerder, wij helpen u en doen de rest.',
  'Wij verdelen de groepen over de fasen, zodat de hoofdzekering niet meer uitvalt.', REGIO]),
'Warmtepomp aansluiten': ('/warmtepomp-aansluiten/', 'warmtepomp', 'aansluiten',
 ['warmtepomp aansluiten', 'elektricien warmtepomp', 'warmtepomp groep aanleggen', 'warmtepomp elektrisch aansluiten'],
 ['Warmtepomp aansluiten', 'Eigen groep voor warmtepomp', 'Vaste prijs vooraf', 'Gevestigd in Amersfoort', 'Meterkast klaar voor later',
  'Hybride of all-electric', 'Van Asch Elektrotechniek', 'Eigen monteurs', 'Werkt volgens NEN 1010', 'Vraag een offerte aan',
  '3-fase waar nodig', 'Midden-Nederland', 'Elektricien voor installateurs', 'Snel een vaste prijs', 'Netjes weggewerkt'],
 ['Wij sluiten uw warmtepomp aan op een eigen groep en kijken of uw meterkast het aankan.',
  'Vooraf rekenen wij uit of een zwaardere aansluiting nodig is. Vaste prijs vooraf.',
  'Ook voor installateurs: wij doen de elektra, u de warmtepomp.', REGIO]),
'Elektricien algemeen': ('/', 'elektricien', 'amersfoort',
 ['elektricien amersfoort', 'elektricien leusden', 'elektricien soest', 'elektricien nijkerk', 'elektricien zeist', 'elektricien baarn',
  'elektricien hoogland', 'elektricien in de buurt', 'erkend elektricien'],
 ['Elektricien in Amersfoort', 'Vaste prijs vooraf', '24/7 storingsdienst', 'Eigen monteurs', 'Van Asch Elektrotechniek',
  'Werkt volgens NEN 1010', 'NEN 3140 en VCA', 'Voor woning en bedrijf', 'Groepenkast en keuken', 'Vraag een offerte aan',
  'Bel 033 202 24 55', 'Midden-Nederland', 'Gevestigd in Amersfoort', 'Ook voor kleine klussen', 'Eén vast aanspreekpunt'],
 ['Elektricien uit Amersfoort voor woning en bedrijf. Vaste prijs vooraf, eigen monteurs.',
  'Groepenkast, keuken, 3-fase, storingen en meer. Ook voor kleine klussen.',
  'Werkgebied: Amersfoort, Leusden, Soest, Nijkerk, Zeist, Baarn en heel Midden-Nederland.',
  "Stuur foto's of vraag een offerte aan. Bij een storing zijn wij 24/7 bereikbaar."]),
}
NEG = ['vacature', 'vacatures', 'opleiding', 'cursus', 'salaris', 'loon', 'cao', 'stage', 'mbo', 'examen', 'zelf', 'diy',
       'handleiding', 'schema tekenen', 'gamma', 'praxis', 'hornbach', 'karwei', 'marktplaats', 'tweedehands', 'gratis',
       'wikipedia', 'storing kpn', 'storing ziggo', 'storing internet', 'storing tv', 'gasstoring']

for g, (u, p1, p2, kw, h, d) in G.items():
    assert len(h) == 15 and len(d) == 4, g
    assert all(len(x) <= 30 for x in h), [x for x in h if len(x) > 30]
    assert all(len(x) <= 90 for x in d), [x for x in d if len(x) > 90]
    assert len(p1) <= 15 and len(p2) <= 15
hdr = ['Campaign', 'Ad group', 'Keyword', 'Criterion Type', 'Final URL', 'Path 1', 'Path 2'] + \
      [f'Headline {i}' for i in range(1, 16)] + [f'Description {i}' for i in range(1, 5)]
n = len(hdr)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(hdr)
    for g, (u, p1, p2, kw, h, d) in G.items():
        for k in kw:
            for mt in ('Phrase', 'Exact'):
                r = [''] * n; r[:4] = [C, g, k, mt]; w.writerow(r)
        r = [''] * n; r[0], r[1], r[4], r[5], r[6] = C, g, U + u, p1, p2
        r[7:22] = h; r[22:26] = d; w.writerow(r)
    for k in NEG:
        r = [''] * n; r[0], r[2], r[3] = C, k, 'Campaign Negative Phrase'; w.writerow(r)
print('ok', len(G), 'groepen,', sum(len(v[3]) for v in G.values()) * 2, 'zoekwoorden,', len(NEG), 'uitsluitingen')
