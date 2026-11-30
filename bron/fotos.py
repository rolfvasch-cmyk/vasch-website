"""Echte projectfoto's per dienstpagina (hero + fotoreeks)."""
HERO = {
 "groepenkast-uitbreiden": ("p/groepenkast-uitgebreid.jpg", "50% 45%"),
 "3-fase-aansluiting": ("p/groepenkast-abb-krachtgroep.jpg", "50% 40%"),
 "bedrijfsinstallaties": ("p/verdeelkast-bedrijf.jpg", "50% 40%"),
 "beheer-onderhoud": ("p/meterruimte-vve.jpg", "40% 40%"),
 "nieuwbouw-renovatie": ("p/nieuwbouw-vloer.jpg", "50% 50%"),
 "nen-3140-inspectie": ("p/verdeelkast-vve.jpg", "50% 45%"),
 "thuisbatterij": ("p/batterijopslag-bedrijf.jpg", "50% 55%"),
 "verlichting": ("p/verlichting-nissen.jpg", "60% 50%"),
 "inductiekookplaat-aansluiten-foto": ("p/keuken-donker-kookplaat.jpg", "50% 50%"),
 "elektrotechnische-installaties": ("p/renovatie-vloer-leidingen.jpg", "50% 50%"),
}
ROW = {
 "groepenkast-vervangen": [("p/groepenkast-oud-stoppen.jpg","Oude kast met draaistoppen","Zo komen wij ze nog regelmatig tegen."),
                           ("p/groepenkast-abb-detail.jpg","Nieuwe groepenkast met krachtgroepen","Elke groep genummerd en gemerkt."),
                           ("p/groepenkast-nieuw-3fase.jpg","Nieuwe 3-fase groepenkast","Met aardlekschakelaars en hoofdschakelaar.")],
 "groepenkast-uitbreiden": [("p/groepenkast-uitgebreid.jpg","Extra kast erbij","Meer groepen zonder alles te vervangen."),
                            ("p/groepenkast-nieuw-3fase.jpg","Kookgroep en airco","Eigen groepen voor grote verbruikers."),
                            ("p/groepenkast-oud-stoppen.jpg","Of toch vervangen","Bij draaistoppen is uitbreiden geen optie.")],
 "3-fase-aansluiting": [("p/groepenkast-abb-krachtgroep.jpg","Twee krachtgroepen","Bijvoorbeeld voor de kookplaat en de warmtepomp."),
                        ("p/groepenkast-nieuw-3fase.jpg","3-fase groepenkast","Met 4-polige hoofdschakelaar."),
                        ("p/verdeelkast-bedrijf.jpg","Krachtstroom zakelijk","Verdeelkast met 3-fase groepen.")],
 "bedrijfsinstallaties": [("p/verdeelkast-bedrijf.jpg","Verdeelkast bedrijfspand","Krachtgroepen, aardlekautomaten en tijdklok."),
                          ("p/batterijopslag-bedrijf.jpg","Batterijopslag bij een bedrijf","Twee energieopslagsystemen aangesloten."),
                          ("p/meterruimte-vve.jpg","Meterruimte met tussenmeters","Per unit inzicht in het verbruik.")],
 "beheer-onderhoud": [("p/meterruimte-vve.jpg","Meterruimte appartementengebouw","Hoofdaansluiting, verdeling en tussenmeters."),
                      ("p/tussenmeters-vve.jpg","Tussenmeters per unit","Verbruik per woning of ruimte afleesbaar."),
                      ("p/verdeelkast-vve.jpg","Overzichtelijke verdeling","Elke groep gemerkt en gedocumenteerd.")],
 "nieuwbouw-renovatie": [("p/nieuwbouw-vloer.jpg","Leidingen in de breedplaatvloer","Dozen en buizen vóór het storten."),
                         ("p/verbouwing-aanbouw-elektra.jpg","Aanbouw: alles voorbereid","Lichtpunten in het plafond en dozen in de wand."),
                         ("p/renovatie-vloer-leidingen.jpg","Renovatie: leidingen in de vloer","Nieuwe buizen netjes in de vloer weggewerkt.")],
 "elektrotechnische-installaties": [("p/verbouwing-aanbouw-elektra.jpg","Bij een verbouwing","Lichtpunten, stopcontacten en data voorbereid."),
                                    ("p/renovatie-vloer-hoek.jpg","Nieuwe leidingen in de vloer","Buizen naar de nieuwe punten, netjes weggewerkt."),
                                    ("p/renovatie-leidingen.jpg","Nieuwe leidingen ingefreesd","Wasmachine, droger en cv op eigen groepen.")],
 "thuisbatterij": [("p/batterijopslag-bedrijf.jpg","Batterijopslag zakelijk","Ook voor bedrijven installeren wij opslag."),
                   ("p/batterijopslag-open.jpg","Aangesloten en getest","Veilig op de installatie aangesloten."),
                   ("p/groepenkast-nieuw-3fase.jpg","Ruimte in de groepenkast","Een batterij krijgt een eigen groep.")],
 "verlichting": [("p/verlichting-nissen.jpg","Ledverlichting in nissen en plafond","Indirect licht dat de ruimte rust geeft."),
                 ("p/verlichting-cove.jpg","Lichtlijn langs het plafond","Verborgen ledstrip in een verlaagd plafond."),
                 ("p/keuken-donker.jpg","Railspots boven de keuken","Licht precies waar u kookt.")],
 "inductiekookplaat-aansluiten": [("p/keuken-donker-kookplaat.jpg","Inductie met afzuiging","Kookplaat op een eigen kookgroep."),
                 ("p/keuken-donker.jpg","Kookeiland aangesloten","Stroom via de vloer naar het eiland."),
                 ("p/groepenkast-nieuw-3fase.jpg","De kookgroep in de kast","Gemerkt en doorgemeten.")],
 "stopcontacten": [("p/keuken-wcd-voorbereid.jpg","Wandcontactdozen voorbereid","Dubbel en meervoudig, op de juiste hoogte."),
                   ("p/keuken-nieuw-kookplaat.jpg","Stopcontacten in de achterwand","Strak uitgelijnd boven het werkblad."),
                   ("p/renovatie-leidingen.jpg","Netjes weggewerkt","Leidingen in de muur, niet erop.")],
}
def row(slug):
    items = ROW.get(slug)
    if not items: return ""
    figs = "".join(f'<figure><img src="img/{f}" alt="{t}" loading="lazy"><figcaption><b>{t}</b>{c}</figcaption></figure>' for f,t,c in items)
    return f'<section class="x-sec pf"><div class="c"><div class="x-head"><h2>Uit ons eigen werk</h2><a class="x-headlink" href="projecten.html">Alle projecten</a></div><div class="pf-g pf-g3">{figs}</div></div></section>\n'

def video_verlichting():
    return '''<section class="x-sec pf"><div class="c pv-g">
<div><h2>Trapverlichting die meeloopt</h2><p class="x-lead">Ledverlichting onder elke trede, die met een sensor stap voor stap aangaat. Hier nog met de trap afgeplakt, net na het aansluiten.</p>
<ul class="x-ticklist"><li>Sensor onder en boven aan de trap</li><li>Zachte, niet-verblindende ledstrips</li><li>Voeding netjes weggewerkt</li></ul></div>
<figure class="pv"><video src="img/p/trapverlichting.mp4" poster="img/p/trapverlichting-poster.jpg" muted loop playsinline autoplay preload="metadata" aria-label="Video: trapverlichting gaat trede voor trede aan"></video></figure>
</div></section>
'''
