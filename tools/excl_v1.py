"""Rolf 23 dec 14:44: 'zelfde inhoud, gewoon wat exclusiever, niet meteen prijs noemen, SEO zelfde'.
Homepage: donkere hero met eigen foto (tv-wand met verlichte nissen) i.p.v. de tekening, prijs uit de hero,
diensten als fotokaarten (zelfde teksten en links), rustiger typografie, pillknoppen, geen kabelstrepen.
Alles geschaald onder body.excl. Idempotent; draait NA home9_v1 en rv2_v1. Backup index_voor_excl.html."""
import os, re, json, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); S = os.path.join(R, 'vasch-site')
p = os.path.join(S, 'content', 'index.html'); b = os.path.join(R, 'tools', 'backup', 'index_voor_excl.html')
h = open(p, encoding='utf-8').read()
if not os.path.exists(b): shutil.copy(p, b)
# hero: tekening -> foto
i = h.find('<div class="nw-hero-v">')
if i >= 0:
    j = h.find('</div>\n </div>\n <div class="nw-c"><ul class="nw-proof">', i)
    assert j > 0, 'einde tekening niet gevonden'
    j += len('</div>')  # sluit-tag van nw-hero-v hoort bij de tekening
    h = h[:i] + ('<figure class="nw-hero-v ex-ph"><img src="{{T}}/img/p/verlichting-tv-wand.webp" width="900" height="1200" '
                 'alt="Wand met tv en verlichte nissen, elektra en verlichting aangelegd door Van Asch Elektrotechniek" fetchpriority="high" decoding="async"></figure>') + h[j:]
h = h.replace('Eigen monteurs, een vaste prijs vooraf en dag en nacht bereikbaar.', 'Eigen monteurs en dag en nacht bereikbaar.')
h = re.sub(r'\s*<li><b>Vaste prijs vooraf</b>[^<]*</li>', '', h)
# diensten als fotokaarten
FOTO = {'groepenkast-vervangen': 'groepenkast-schneider-20', 'elektrotechnische-installaties': 'renovatie-wand',
        'keuken-voorbereiden': 'keuken-donker', 'thuisbatterij': 'thuisbatterij-sigenergy-1',
        'bedrijfsinstallaties': 'verdeelkast-bedrijf', 'storingen': 'groepenkast-oud-stoppen'}
ALT = {'groepenkast-schneider-20': 'Nieuwe groepenkast met twintig groepen', 'renovatie-wand': 'Nieuwe bedrading in een muur tijdens een renovatie', 'keuken-donker': 'Keuken met kookeiland en verlichting, elektra door Van Asch', 'thuisbatterij-sigenergy-1': 'Sigenergy-thuisbatterij geplaatst door Van Asch', 'verdeelkast-bedrijf': 'Verdeelkast in een bedrijfspand', 'groepenkast-oud-stoppen': 'Oude meterkast met stoppen bij een storing'}
if 'nw-tek--foto' not in h:
    h = h.replace('<div class="nw-tek-g nw-tek-g--l">', '<div class="nw-tek-g nw-tek-g--l nw-tek--foto">')
    for slug, f in FOTO.items():
        h = h.replace(f'<li><a href="{{{{U}}}}/{slug}/"><b>', f'<li><a href="{{{{U}}}}/{slug}/"><img src="{{{{T}}}}/img/p/{f}.webp" alt="{ALT[f]}" width="900" height="1200" loading="lazy" decoding="async"><b>', 1)
open(p, 'w', encoding='utf-8').write(h)
M = os.path.join(S, 'content', 'manifest.json'); m = json.load(open(M, encoding='utf-8'))
cls = m['']['bodycls'].split()
if 'excl' not in cls: cls.append('excl')
m['']['bodycls'] = ' '.join(cls)
m['']['scripts'] = [x for x in m[''].get('scripts', []) if x != 'hh.js']
json.dump(m, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
css = os.path.join(S, 'assets', 'style.css'); c = open(css, encoding='utf-8').read()
c = re.sub(r'/\* excl \*/.*?/\* excl-end \*/\n?', '', c, flags=re.S)
c += r"""/* excl */
body.excl{--x-n:#0f1613;--x-n2:#17211d;--x-a:#f2b134;--x-z:#a9b4ae;--x-l:#26312c}
body.excl .hd.h2:after,body.excl .nw-s:before,body.excl .nw-s h2:before,body.excl .nw-s h2:after{display:none!important}
body.excl .nw-end .nw-tel{color:#fff}
body.excl main h1,body.excl main h2{font-stretch:112%;font-weight:620;letter-spacing:-.032em}
body.excl .nw-hero .nw-lbl{display:block;background:none;border:0;box-shadow:none;padding:0;margin:0 0 14px;font-size:15px;font-weight:500;color:var(--x-z)}
body.excl .nw-btn{border-radius:999px;background:var(--x-a);box-shadow:none;min-height:56px;padding:0 30px;font-weight:650}
body.excl .nw-btn:hover{background:#f5c04f}
/* hero */
body.excl .nw-hero{background:var(--x-n);color:#fff;padding-top:0}
body.excl .nw-hero h1{color:#fff;font-size:clamp(40px,5.4vw,84px);line-height:.98;max-width:13ch}
body.excl .nw-hero .nw-lead{color:#d3dad6;font-size:clamp(17px,1.4vw,20px);line-height:1.55;max-width:44ch}
body.excl .nw-hero .nw-tel{color:#fff}
body.excl .nw-hero .nw-tel small{color:var(--x-z)}
body.excl .nw-hero .nw-rv{color:var(--x-z)}
body.excl .ex-ph{margin:0;border-radius:26px;overflow:hidden;background:var(--x-n2)}
body.excl .ex-ph img{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 40%;animation:exkb 20s ease-in-out infinite alternate}
@keyframes exkb{from{transform:scale(1)}to{transform:scale(1.07)}}
body.excl .nw-proof{border-top-color:var(--x-l);grid-template-columns:repeat(3,1fr)}
body.excl .nw-proof li{color:var(--x-z);padding-left:0}
body.excl .nw-proof li:before{display:none}
body.excl .nw-proof b{color:#fff;font-weight:600}
@media (min-width:761px){
 body.excl .nw-hero-g{grid-template-columns:1.05fr .95fr;align-items:center;gap:56px;min-height:min(78vh,760px);padding-top:40px}
 body.excl .ex-ph{height:min(72vh,700px)}
}
@media (max-width:760px){
 body.excl .nw-hero{position:relative;overflow:hidden}
 body.excl .nw-hero-g{display:block;position:static}
 body.excl .nw-hero-t{display:block;position:relative;z-index:2;padding-top:40svh}
 body.excl .ex-ph{position:absolute;inset:0 0 auto;height:66svh;margin:0;border-radius:0;z-index:0}
 body.excl .ex-ph:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,22,19,.15) 0%,rgba(15,22,19,0) 25%,rgba(15,22,19,.75) 62%,var(--x-n) 100%)}
 body.excl .nw-hero h1{font-size:36px}
 body.excl .nw-hero .nw-lead{font-size:16.5px;margin-top:14px}
 body.excl .nw-act{margin-top:24px}
 body.excl .nw-proof{grid-template-columns:1fr;gap:0;margin-top:40px;padding:8px 0 24px;position:relative;z-index:2}
 body.excl .nw-proof li{padding:12px 0;border-bottom:1px solid var(--x-l)}
}
/* donkere blokken */
body.excl .nw-dark{background:var(--x-n)}
/* diensten als fotokaarten */
body.excl .nw-tek--foto .nw-ln{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;border:0;margin:0;padding:0}
body.excl .nw-tek--foto .nw-ln li{border:0;padding:0;margin:0}
body.excl .nw-tek--foto .nw-ln li a:not(.nw-all){position:relative;display:flex;flex-direction:column;justify-content:flex-end;gap:4px;aspect-ratio:4/5;border-radius:20px;overflow:hidden;padding:20px;background:var(--x-n2);text-decoration:none}
body.excl .nw-tek--foto .nw-ln img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .6s ease}
body.excl .nw-tek--foto .nw-ln a:hover img{transform:scale(1.045)}
body.excl .nw-tek--foto .nw-ln li a:not(.nw-all):after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,22,19,0) 42%,rgba(15,22,19,.9))}
body.excl .nw-tek--foto .nw-ln b,body.excl .nw-tek--foto .nw-ln span{position:relative;z-index:1;margin:0}
body.excl .nw-tek--foto .nw-ln b{font-size:22px;line-height:1.15;font-stretch:110%;font-weight:620;letter-spacing:-.015em;color:#fff}
body.excl .nw-tek--foto .nw-ln span{font-size:14.5px;line-height:1.4;color:#d3dad6}
body.excl .nw-tek--foto .nw-ln li:has(.nw-all){grid-column:1/-1;padding-top:10px}
body.excl .nw-tek--foto .nw-all{display:inline-block;color:var(--x-a)}
@media (max-width:900px){
 body.excl .nw-tek--foto .nw-ln{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;gap:12px;margin-right:-20px;padding-right:20px}
 body.excl .nw-tek--foto .nw-ln::-webkit-scrollbar{display:none}
 body.excl .nw-tek--foto .nw-ln li{flex:0 0 72%;scroll-snap-align:start}
 body.excl .nw-tek--foto .nw-ln li:has(.nw-all){flex:0 0 auto;align-self:center;padding:0 8px}
}
/* team, werk, afsluiter */
body.excl .nw-over img{border-radius:20px}
body.excl .nw-proj img,body.excl .nw-proj figure{border-radius:16px}
body.excl .nw-chks a{border-radius:999px}
body.excl .rv2-c,body.excl .rv2-sum{border-radius:20px}
@media (prefers-reduced-motion:reduce){body.excl .ex-ph img{animation:none}}
/* excl-end */
"""
open(css, 'w', encoding='utf-8').write(c)
print('ok', h.count('nw-tek--foto'), 'img in diensten:', h.count('/img/p/') )
