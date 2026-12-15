"""Uitlegblok met schema op compacte dienstpagina's (Rolf 15 dec: 'informatie over aardlekschakelaar etc'). Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import lf_visual as L
C = L.C
S = {
 'aardlekschakelaar-vervangen': ('Hoe werkt een aardlekschakelaar?', 'Een aardlekschakelaar vergelijkt de stroom die een groep in gaat met de stroom die terugkomt. Is er een verschil van 30 milliampère of meer, dan lekt er ergens stroom weg: via een defect apparaat, vocht of iemand die iets aanraakt. Binnen een fractie van een seconde schakelt hij dan uit. Hoe meer aardlekbeveiligingen, hoe kleiner het deel van het huis dat uitvalt.', L.D_aardlek),
 'aardpen-slaan': ('Waarom is aarding zo belangrijk?', 'Aarding geeft lekstroom een veilige weg naar de grond. Pas dan kan de aardlekschakelaar zijn werk doen.', L.D_aarde),
 'kookgroep-aanleggen': ('1-fase of 3-fase voor uw kookplaat?', 'Een inductiekookplaat vraagt veel vermogen. Of dat op een gewone aansluiting past, hangt af van het aantal fasen en wat er verder tegelijk aanstaat.', L.D_fase),
 'warmtepomp-aansluiten': ('1-fase of 3-fase voor uw warmtepomp?', 'Een warmtepomp draait vaak uren achter elkaar. Samen met een kookplaat of laadpaal kan een 1-fase aansluiting dan krap worden.', L.D_fase),
 'zonnepanelen-aansluiten': ('1-fase of 3-fase voor uw zonnepanelen?', 'Bij een grotere installatie wordt de omvormer vaak 3-fase aangesloten, zodat het terugleververmogen over drie fasen wordt verdeeld.', L.D_fase),
 'meterkast-verplaatsen': ('Draaistoppen of aardlekautomaten?', 'Verplaatst u de meterkast, dan is dat een goed moment om ook de groepenkast te moderniseren.', L.D_stoppen),
}
n = 0
for slug, (t, intro, fn) in S.items():
    p = os.path.join(C, slug + '.html')
    if not os.path.exists(p): continue
    h = open(p, encoding='utf-8').read()
    if 'lfv-info' in h: continue
    i = h.find('<section class="x-hero"'); j = h.find('</section>', h.find('<section', i + 10))
    if i < 0 or j < 0: continue
    j += len('</section>')
    blk = (f'\n<section class="x-sec lfv-info"><div class="c"><div class="lfv lfv-in"><span class="lfv-k">Uitleg</span><h2>{t}</h2>'
           f'<p class="lfv-lead">{intro}</p>{fn()}</div></div></section>')
    h = h[:j] + blk + h[j:]; open(p, 'w', encoding='utf-8').write(h); n += 1
CSSP = L.CSSP; c = open(CSSP, encoding='utf-8').read()
c = re.sub(r'\n/\* lfvinfo \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', c, flags=re.S)
open(CSSP, 'w', encoding='utf-8').write(c.rstrip() + '\n/* lfvinfo */\n.lfv-in{max-width:980px}.lfv-info .lfv-in h2{margin-top:0}\n')
print('uitlegblokken:', n)
