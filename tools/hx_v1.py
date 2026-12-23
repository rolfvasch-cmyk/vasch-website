"""Rolf 22 dec 22:23: (2) terugbelformulier bovenaan dienstpagina's, (3) reviews direct bij de knoppen,
(7) intro-video sneller. Idempotent; backups tools/backup/*_voor_hx1.*"""
import os, re, glob, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); S = os.path.join(R, 'vasch-site'); B = os.path.join(R, 'tools', 'backup')
def bk(p, tag='hx1'):
    d = os.path.join(B, os.path.basename(p).rsplit('.', 1)[0] + f'_voor_{tag}.' + p.rsplit('.', 1)[1])
    if not os.path.exists(d): shutil.copy(p, d)
RV = ('<a class="x-rv" href="https://g.page/r/CUSOZhNLhjOJEBE" target="_blank" rel="noopener">'
      '<span class="x-rv-s" aria-hidden="true">★★★★★</span> <b>{{RV_S}}</b> uit {{RV_N}} Google-reviews</a>')
def CB(slug):
    return ('<form class="x-cb js-form" method="post" data-endpoint="{{REST}}" novalidate>'
            '<input type="hidden" name="formulier" value="Terugbelverzoek">'
            f'<input type="hidden" name="bron" value="Terugbelformulier bovenaan /{slug}/">'
            '<div class="hp" aria-hidden="true"><label>Laat dit veld leeg<input name="website" tabindex="-1" autocomplete="off"></label></div>'
            '<p class="x-cbk">Liever gebeld? Wij bellen u meestal binnen 1 werkdag terug.</p>'
            '<div class="x-cbr"><label class="vh" for="xcbn">Naam</label><input id="xcbn" name="naam" autocomplete="name" placeholder="Naam" required>'
            '<label class="vh" for="xcbt">Telefoonnummer</label><input id="xcbt" name="telefoon" type="tel" autocomplete="tel" placeholder="Telefoonnummer" required>'
            '<button type="submit" class="btn btn-cta">Bel mij terug</button></div>'
            '<input type="hidden" name="akkoord" value="ja"><p class="of-err" role="alert"></p></form>')
n = 0
for p in sorted(glob.glob(os.path.join(S, 'content', '*.html'))):
    slug = os.path.basename(p)[:-5]
    if slug in ('sitemap',) or slug.startswith('_'): continue
    s = open(p, encoding='utf-8').read()
    if '<section class="x-hero' not in s or 'class="x-cb js-form"' in s: continue
    i = s.find('<section class="x-hero'); j = s.find('</section>', i)
    h = s[i:j]
    heeft_form = '<form' in h; heeft_rv = 'Google-reviews' in h or 'rv-st' in h
    if heeft_form and heeft_rv: continue
    a = h.find('<div class="x-act">')
    if a < 0: print('geen x-act', slug); continue
    e = h.find('</div>', a) + 6
    h2 = h if heeft_rv else h[:e] + RV + h[e:]
    u = h2.find('</ul>', h2.find('<ul class="x-ticks">')) if '<ul class="x-ticks">' in h2 else -1
    if u >= 0: h2 = h2[:u + 5] + CB(slug) + h2[u + 5:]
    else:
        k = h2.find(RV) + len(RV) if RV in h2 else e; h2 = h2[:k] + CB(slug) + h2[k:]
    bk(p); s = s[:i] + h2 + s[j:]; open(p, 'w', encoding='utf-8').write(s); n += 1
print('pagina\'s met reviews + terugbelformulier:', n)

# (7) intro sneller: 1,6x afspelen, kortere pauze en vlucht
for p in [os.path.join(S, 'content', 'index.html'), os.path.join(R, 'tools', 'rolf_2212.py')]:
    s = open(p, encoding='utf-8').read(); o = s
    s = s.replace("var p=v.play();", "v.defaultPlaybackRate=v.playbackRate=1.6;var p=v.play();") if 'playbackRate=1.6' not in s else s
    s = s.replace("setTimeout(fly,350)", "setTimeout(fly,120)").replace("i.remove()},880)", "i.remove()},620)").replace("setTimeout(fly,4200)", "setTimeout(fly,2800)")
    if s != o: bk(p); open(p, 'w', encoding='utf-8').write(s); print('intro sneller in', os.path.basename(p))

css = os.path.join(S, 'assets', 'style.css'); s = open(css, encoding='utf-8').read()
s = s.replace('.intro-bg{position:fixed;inset:0;z-index:998;background:#fff;transition:opacity .7s ease .15s}', '.intro-bg{position:fixed;inset:0;z-index:998;background:#fff;transition:opacity .5s ease .08s}')
s = s.replace('transform-origin:0 0;transition:transform .85s cubic-bezier(.65,0,.25,1);background:#fff}', 'transform-origin:0 0;transition:transform .6s cubic-bezier(.65,0,.25,1);background:#fff}')
s = re.sub(r'/\* hx1 \*/.*?/\* hx1-end \*/\n?', '', s, flags=re.S)
s += """/* hx1 */
.x-rv{display:flex;align-items:center;gap:6px;width:max-content;margin-top:14px;font-size:14.5px;color:inherit;text-decoration:none}
.x-rv:hover b{text-decoration:underline}
.x-rv-s{color:#e8a200;letter-spacing:1px;font-size:15px}
.x-rv b{font-weight:700}
.x-cb{margin-top:22px;padding:14px 14px 12px;border:1px solid #dbe4e0;border-radius:12px;background:#fff;max-width:560px}
.x-hero .x-cb p.x-cbk{margin:0 0 10px;font-weight:600;font-size:15px;line-height:1.35;color:#10201a!important}
.x-cbr{display:grid;grid-template-columns:1fr 1fr auto;gap:8px}
.x-cbr input{min-width:0;height:46px;box-sizing:border-box;padding:0 12px;border:1px solid #c9d5cf;border-radius:10px;background:#fff;font:inherit;font-size:16px;color:#10201a}
.x-cbr input:focus{outline:2px solid #1d6b55;outline-offset:1px}
.x-cbr input.bad{border-color:#c0392b}
.x-cbr .btn{height:46px;padding:0 16px;white-space:nowrap}
.x-cb .of-err{margin:6px 0 0;color:#b3261e;font-size:14px}
.x-cb .of-err:empty{display:none}
.x-cb .ct2-ok h3{margin:0 0 4px;font-size:17px}.x-cb .ct2-ok p{margin:0;font-size:15px}
@media (max-width:560px){.x-cbr{grid-template-columns:1fr 1fr}.x-cbr .btn{grid-column:1/-1}}
/* hx1-end */
"""
bk(css); open(css, 'w', encoding='utf-8').write(s)
