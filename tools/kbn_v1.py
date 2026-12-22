"""22 dec 18:00: kennisbank-knop zei 'Toon alle 100 artikelen' terwijl er 111 zijn. Knop telt nu zelf. Idempotent."""
import os, re
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vasch-site', 'content', 'kennisbank.html')
s = open(p, encoding='utf-8').read()
n = s.count(' kb-c')
s = re.sub(r'Toon alle \d+ artikelen', f'Toon alle {n} artikelen', s)
a = "mb=document.getElementById('kbmore'),all=false;"
if a in s and "mb.textContent='Toon alle '" not in s:
    s = s.replace(a, a + "mb.textContent='Toon alle '+cs.length+' artikelen';")
# tellers bij de filterknoppen gelijk aan de kaarten
from collections import Counter
cnt = Counter(re.findall(r'<a class="x-card kb-c[^"]*" data-c="([^"]*)"', s))
s = re.sub(r'(class="pj-f on" data-f="">Alles <small>)\d+(</small>)', lambda x: x.group(1) + str(n) + x.group(2), s)
s = re.sub(r'(class="pj-f" data-f="([^"]+)">[^<]*<small>)\d+(</small>)', lambda x: x.group(1) + str(cnt.get(x.group(2), 0)) + x.group(3), s)
s = re.sub(r'\b1\d\d heldere antwoorden', f'{n} heldere antwoorden', s)
open(p, 'w', encoding='utf-8').write(s); print(n)
