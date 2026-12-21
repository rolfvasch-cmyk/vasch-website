"""Links van algemene dienstpagina's naar de Amersfoort-landingspagina (21 dec).
De dienstpagina blijft voor het hele werkgebied; één zin onderaan de tekst wijst Amersfoorters de weg.
Idempotent: marker <!--amsl-->."""
import os, re
C = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content')
AR = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
L = {  # dienst: (amersfoort-pagina, linktekst)
 'groepenkast-vervangen': ('groepenkast-vervangen-amersfoort', 'groepenkast vervangen in Amersfoort'),
 'groepenkast-uitbreiden': ('groepenkast-vervangen-amersfoort', 'groepenkast uitbreiden of vervangen in Amersfoort'),
 'elektrotechnische-installaties': ('elektra-aanleggen-amersfoort', 'elektra aanleggen in Amersfoort'),
 '3-fase-aansluiting': ('krachtstroom-amersfoort', 'krachtstroom aanleggen in Amersfoort'),
 'inductiekookplaat-aansluiten': ('inductiekookplaat-aansluiten-amersfoort', 'inductiekookplaat aansluiten in Amersfoort'),
 'keuken-elektra-aanleggen': ('keuken-voorbereiden-amersfoort', 'keuken voorbereiden in Amersfoort'),
 'bedrijfsinstallaties': ('elektricien-bedrijven-amersfoort', 'elektricien voor bedrijven in Amersfoort'),
 'nen-3140-inspectie': ('nen-3140-inspectie-amersfoort', 'NEN 3140-inspectie in Amersfoort'),
 'warmtepomp-aansluiten': ('warmtepomp-aansluiten-amersfoort', 'warmtepomp aansluiten in Amersfoort'),
 'kookgroep-aanleggen': ('inductiekookplaat-aansluiten-amersfoort', 'inductiekookplaat aansluiten in Amersfoort'),
}
for s, (a, txt) in L.items():
    f = os.path.join(C, s + '.html'); t = open(f, encoding='utf-8').read()
    t = re.sub(r'<!--amsl-->.*?<!--/amsl-->', '', t, flags=re.S)
    i = t.find('</article>', t.find('<article class="lf-a'))
    if t.find('<article class="lf-a') >= 0 and i > 0:
        t = t[:i] + f'<!--amsl--><p>Woont u in Amersfoort? Lees dan meer over <a href="{{{{U}}}}/{a}/">{txt}</a>, met uitleg per wijk.</p><!--/amsl-->' + t[i:]
    else:  # geen lopende tekst: bovenaan de rij 'Meer over dit onderwerp'
        j = t.find('<div class="x-rows x-rows--1">')
        if j < 0: print('overgeslagen', s); continue
        j += len('<div class="x-rows x-rows--1">')
        t = t[:j] + f'<!--amsl--><a class="x-row" href="{{{{U}}}}/{a}/"><b>{txt[0].upper() + txt[1:]}</b><span></span>{AR}</a><!--/amsl-->' + t[j:]
    open(f, 'w', encoding='utf-8').write(t)
print('links gezet:', len(L))
