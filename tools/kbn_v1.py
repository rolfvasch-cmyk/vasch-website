"""22 dec 18:00: kennisbank-knop zei 'Toon alle 100 artikelen' terwijl er 111 zijn. Knop telt nu zelf. Idempotent."""
import os, re
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vasch-site', 'content', 'kennisbank.html')
s = open(p, encoding='utf-8').read()
n = s.count(' kb-c')
s = re.sub(r'Toon alle \d+ artikelen', f'Toon alle {n} artikelen', s)
a = "mb=document.getElementById('kbmore'),all=false;"
if a in s and "mb.textContent='Toon alle '" not in s:
    s = s.replace(a, a + "mb.textContent='Toon alle '+cs.length+' artikelen';")
open(p, 'w', encoding='utf-8').write(s); print(n)
