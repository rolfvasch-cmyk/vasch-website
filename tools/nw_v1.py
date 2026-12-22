"""22 dec 18:45 (Rolf: 'Dit is al beter inderdaad'): nieuwe stijl op de hoofdpagina en sitebreed de basis.
- Hoofdpagina opgebouwd uit proto/home-nieuw.html, met de bestaande tekening, wijkkaart en vragen.
  Teksten zijn de bestaande teksten. Intro-video blijft. Backup: tools/backup/index_voor_nw1.html.
- Sitebreed: letter Archivo (breedte-as) voor koppen en tekst, kopbalk met de drie aders als onderrand.
Idempotent: bouwt altijd opnieuw vanuit de backup."""
import os, re, json, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); C = os.path.join(R, 'vasch-site', 'content'); A = os.path.join(R, 'vasch-site', 'assets')
B = os.path.join(R, 'tools', 'backup', 'index_voor_nw1.html'); P = os.path.join(C, 'index.html')
if not os.path.exists(B): shutil.copy(P, B)
src = open(B, encoding='utf-8').read()
def block(s, start):
    i = s.index(start); d = 0
    for m in re.finditer(r'<(/?)div\b[^>]*>', s[i:]):
        d += -1 if m.group(1) else 1
        if d == 0: return s[i:i + m.end()]
def section(s, marker):
    i = s.index(marker); a = s.rfind('<section', 0, i); return s[a:s.index('</section>', i) + 10]
pre = src[:src.index('<section class="hc-hero')]
draw = block(src, '<div class="kh-w hcx"')
wijk = section(src, 'wk-sec').replace('<section class="', '<section class="nw-s ', 1)
faq = section(src, 'Veelgestelde vragen over uw elektricien').replace('<section class="', '<section class="nw-s nw-faq ', 1)
body = open(os.path.join(R, 'proto', 'home-nieuw.html'), encoding='utf-8').read()
body = body.replace('{{DRAWING}}', draw).replace('{{WIJK}}', wijk).replace('{{FAQ}}', faq)
open(P, 'w', encoding='utf-8').write(pre + body)
M = os.path.join(C, 'manifest.json'); m = json.load(open(M, encoding='utf-8'))
m['']['bodycls'] = 'page-nw nwp'
json.dump(m, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
css = open(os.path.join(R, 'proto', 'nieuw.css'), encoding='utf-8').read().replace('url(archivo.woff2)', 'url(fonts/archivo.woff2)')
css += r'''
/* sitebreed: koppen in Archivo, iets breder; kopbalk met drie aders */
main h1,main h2{font-family:Archivo,system-ui,sans-serif;font-stretch:108%;letter-spacing:-.02em}
.hd.h2:after{content:"";position:absolute;left:0;right:0;bottom:-7px;height:7px;pointer-events:none;
 background:linear-gradient(var(--nw-fase),var(--nw-fase)) 0 0/100% 2px no-repeat,linear-gradient(var(--nw-nul),var(--nw-nul)) 0 2.5px/100% 2px no-repeat,
 repeating-linear-gradient(90deg,var(--nw-aarde-y) 0 10px,var(--nw-aarde-g) 10px 20px) 0 5px/100% 2px no-repeat}
@media (max-width:760px){main h1{font-stretch:104%}}
/* kleine kopjes worden groepenstickers */
main .eyebrow,main .hc-eb,main .hc-k,main .tb3-eb{display:table!important;align-self:flex-start;width:max-content;max-width:100%;box-sizing:border-box;background:#fff!important;color:#10201a!important;border:1px solid #d9ddd9;border-radius:3px;padding:4px 10px 3px!important;font:600 13.5px/1.3 Archivo,system-ui,sans-serif!important;font-stretch:100%!important;letter-spacing:0!important;text-transform:none!important;box-shadow:0 1px 0 rgba(0,0,0,.06)}
main .eyebrow::before,main .hc-eb::before,main .hc-k::before,main .tb3-eb span{display:none!important}
'''
cp = os.path.join(A, 'style.css'); st = open(cp, encoding='utf-8').read()
if '/* nw1 */' in st:
    i = st.index('\n/* nw1 */'); e = st.index('/* nw1-end */\n') + len('/* nw1-end */\n')
    st = st[:i] + st[e:]
open(cp, 'w', encoding='utf-8').write(st + '\n/* nw1 */\n' + css + '\n/* nw1-end */\n')
print('ok', len(pre + body))
