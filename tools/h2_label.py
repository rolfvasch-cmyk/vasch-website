"""H2-labels (21 dec): het grijze label ('Werkgebied', 'Prijs', 'Uitleg') stond ín de H2, waardoor Google koppen las als
'WerkgebiedKrachtstroom in Amersfoortse woningen'. Het label staat nu vlak vóór de H2; zelfde plek en opmaak op het scherm.
Idempotent: zet alleen nog niet omgezette koppen om; CSS-blok met marker /* h2lbl */."""
import os, re, glob
H = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
P = re.compile(r'<h2([^>]*)><span class="lfv-k">(.*?)</span>', re.S)
n = 0
for f in glob.glob(os.path.join(H, 'content', '*.html')):
    t = open(f, encoding='utf-8').read()
    u, k = P.subn(lambda mt: f'<span class="lfv-k lfv-kx">{mt.group(2)}</span><h2{mt.group(1)}>', t)
    if k: open(f, 'w', encoding='utf-8').write(u); n += k
CSS = ('/* h2lbl */.lfv-kx{line-height:1.1}.lf-a .lfv-kx{margin-top:48px}.lfv .lfv-kx{margin-top:64px}.lf-a .lfv-kx:first-child{margin-top:0}.lfv .lfv-kx:has(+h2:first-of-type){margin-top:28px}'
       '.lfv-auto .lfv-kx:has(+h2:first-of-type){margin-top:12px}.lfv-kx+h2{margin-top:0!important}\n')
c = os.path.join(H, 'assets', 'style.css'); s = open(c, encoding='utf-8').read()
if '/* h2lbl */' not in s: open(c, 'a', encoding='utf-8').write(CSS)
print('koppen omgezet:', n)
