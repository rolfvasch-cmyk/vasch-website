"""Bouwt de proefhoofdpagina in de lokale preview: out/home-nieuw/. Niet voor de live site."""
import os, re, shutil
H = os.path.dirname(os.path.abspath(__file__)); OUT = '/home/claude/preview/out'
U = 'http://localhost:8765'; T = U + '/assets'
page = open(f'{OUT}/index.html', encoding='utf-8').read()
def block(s, start):
    i = s.index(start); d = 0; j = i
    for m in re.finditer(r'<(/?)div\b[^>]*>', s[i:]):
        d += -1 if m.group(1) else 1
        if d == 0: return s[i:i + m.end()]
def section(s, marker):
    i = s.index(marker); a = s.rfind('<section', 0, i); return s[a:s.index('</section>', i) + 10]
draw = block(page, '<div class="kh-w hcx"')
wijk = section(page, 'wk-sec').replace('<section class="', '<section class="nw-s ', 1)
faq = section(page, 'Veelgestelde vragen over uw elektricien').replace('<section class="', '<section class="nw-s nw-faq ', 1)
body = open(f'{H}/home-nieuw.html', encoding='utf-8').read()
body = body.replace('{{DRAWING}}', draw).replace('{{WIJK}}', wijk).replace('{{FAQ}}', faq).replace('{{U}}', U).replace('{{T}}', T)
i = page.index('<main id="main">') + len('<main id="main">'); j = page.index('</main>')
new = page[:i] + body + page[j:]
new = new.replace('<body class="page-hc', '<body class="nwp page-nw', 1)
new = new.replace('</head>', f'<link rel="stylesheet" href="{U}/proto/nieuw.css"><meta name="robots" content="noindex"></head>', 1)
new = re.sub(r'<div class="intro[^"]*".*?</div>\s*<script>.*?</script>', '', new, count=0, flags=re.S) if False else new
os.makedirs(f'{OUT}/home-nieuw', exist_ok=True)
open(f'{OUT}/home-nieuw/index.html', 'w', encoding='utf-8').write(new)
os.makedirs(f'{OUT}/proto', exist_ok=True)
shutil.copy(f'{H}/nieuw.css', f'{OUT}/proto/nieuw.css')
shutil.copy(f'{H}/archivo.woff2', f'{OUT}/proto/archivo.woff2')
print('ok', len(new))
