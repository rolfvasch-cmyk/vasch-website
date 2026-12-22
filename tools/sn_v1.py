"""22 dec 19:25 (Rolf: 'die balk Overzicht, Keuzehulp enzovoort moet WEG'): de subnavigatie (nav.tbn) op de
thuisbatterij- en keukenpagina's verwijderd. De pagina's blijven bereikbaar via het hoofdmenu. Backups: tools/backup/*_voor_sn1.html.
Let op: tb_v*/kk_v1 niet opnieuw draaien zonder dit daarna weer te draaien. Idempotent."""
import os, re, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); C = os.path.join(R, 'vasch-site', 'content')
for f in sorted(os.listdir(C)):
    if not f.endswith('.html'): continue
    p = os.path.join(C, f); s = open(p, encoding='utf-8').read()
    if '<nav class="tbn' not in s: continue
    b = os.path.join(R, 'tools', 'backup', f[:-5] + '_voor_sn1.html')
    if not os.path.exists(b): shutil.copy(p, b)
    n = re.sub(r'<nav class="tbn[^"]*"[^>]*>.*?</nav>\s*', '', s, count=1, flags=re.S)
    open(p, 'w', encoding='utf-8').write(n); print(f, len(s) - len(n))
