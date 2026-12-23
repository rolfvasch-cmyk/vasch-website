"""Rolf 23 dec 08:40 punt 4: dienstpagina's korter.
- 'Op deze pagina' (inhoudsopgave) op mobiel weg bij dienstpagina's (stond halverwege; het artikel klapt al in met 'Lees verder').
- Waar zowel 'Advies of een offerte?' (mcta) als 'Twijfelt u? Stuur ons een foto' (dp-fc) staan: mcta weg (dubbele oproep).
Idempotent; backups *_voor_dpk.html"""
import os, re, glob, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); S = os.path.join(R, 'vasch-site'); B = os.path.join(R, 'tools', 'backup')
n_toc = n_cta = 0
for p in sorted(glob.glob(os.path.join(S, 'content', '*.html'))):
    s = open(p, encoding='utf-8').read(); o = s
    if '<section class="x-hero' not in s: continue
    if '<aside class="lf-toc">' in s:
        s = s.replace('<aside class="lf-toc">', '<aside class="lf-toc lf-toc--dp">'); n_toc += 1
    if 'dp-fc' in s and '<section class="mcta">' in s:
        i = s.find('<section class="mcta">'); j = s.find('</section>', i) + 10
        s = s[:i] + s[j:].lstrip('\n'); n_cta += 1
    if s != o:
        d = os.path.join(B, os.path.basename(p)[:-5] + '_voor_dpk.html')
        if not os.path.exists(d): shutil.copy(p, d)
        open(p, 'w', encoding='utf-8').write(s)
css = os.path.join(S, 'assets', 'style.css'); c = open(css, encoding='utf-8').read()
c = re.sub(r'/\* dpk \*/.*?/\* dpk-end \*/\n?', '', c, flags=re.S)
c += "/* dpk */\n@media (max-width:980px){.lf-toc--dp{display:none}}\n/* dpk-end */\n"
open(css, 'w', encoding='utf-8').write(c)
print('inhoudsopgave mobiel weg:', n_toc, '| dubbele oproep weg:', n_cta)
