"""Concept 'bijschaven' homepage in Laadpuntsnel-stijl (Rolf 15 dec: 'gewoon wat beter', eerst als concept).
Maakt /home-concept/ (noindex, niet in sitemap) als kopie van de homepage met:
1. vertrouwensbalk met iconen en Google-score
2. snelkeuze-tegels als losse kaarten met icoon en knop
3. 'Zo werken wij' met cirkels, stippellijn en knop
4. nieuw blok 'U betaalt pas als alles werkt'
5. zachtere hoeken (12-16 px) op knoppen, kaarten en foto's
Alle CSS is gescoped op body.hc2, zodat de live homepage niet verandert.
Live zetten: zelfde ingrepen op index.html + bodycls 'page-hc hc2' (of CSS-scope weghalen). Idempotent."""
import json, os, re
B = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
C = os.path.join(B, 'content'); CSS = os.path.join(B, 'assets', 'style.css')
m = json.load(open(os.path.join(C, 'manifest.json'), encoding='utf-8'))
h = open(os.path.join(C, 'index.html'), encoding='utf-8').read()

def ic(d, cls='ic'): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
I = {
 'shield': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 'helmet': '<path d="M3 17h18"/><path d="M5 17v-3a7 7 0 0114 0v3"/><path d="M10 7V5h4v2"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'bolt': '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 'panel': '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h2M12 8h4M8 12h2M12 12h4M8 16h8"/>',
 'pan': '<rect x="3" y="4" width="18" height="16" rx="2.5"/><circle cx="8.5" cy="9.5" r="2.2"/><circle cx="15.5" cy="9.5" r="2.2"/><circle cx="8.5" cy="15.5" r="1.6"/><circle cx="15.5" cy="15.5" r="1.6"/>',
 'battery': '<rect x="3" y="7" width="16" height="10" rx="2"/><path d="M21 11v2"/><path d="M11 9l-2 3h4l-2 3"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'doc': '<path d="M14 3H7a2 2 0 00-2 2v14a2 2 0 002 2h10a2 2 0 002-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
 'users': '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0113 0"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14.5a5 5 0 015.5 5"/>',
 'meter': '<path d="M4 15a8 8 0 0116 0"/><path d="M12 15l4-5"/><circle cx="12" cy="15" r="1.2"/>',
 'check': '<path d="M5 12.5l4.5 4.5L19 7"/>',
}
G = ('<svg class="hc2-g" viewBox="0 0 24 24" aria-hidden="true"><path fill="#4285F4" d="M22.5 12.3c0-.8-.1-1.5-.2-2.2H12v4.2h5.9a5 5 0 01-2.2 3.3v2.7h3.5c2.1-1.9 3.3-4.7 3.3-8z"/>'
     '<path fill="#34A853" d="M12 23c3 0 5.5-1 7.2-2.7l-3.5-2.7c-1 .7-2.2 1.1-3.7 1.1-2.9 0-5.3-1.9-6.2-4.5H2.2v2.8A11 11 0 0012 23z"/>'
     '<path fill="#FBBC05" d="M5.8 14.2a6.6 6.6 0 010-4.3V7.1H2.2a11 11 0 000 9.9z"/>'
     '<path fill="#EA4335" d="M12 5.4c1.6 0 3.1.6 4.2 1.7l3.1-3.1A11 11 0 002.2 7.1l3.6 2.8C6.7 7.3 9.1 5.4 12 5.4z"/></svg>')

# 1. vertrouwensbalk
old_trust = re.search(r'<ul class="hc-trust c">.*?</ul>', h, re.S).group(0)
trust = ('<ul class="hc-trust c">'
         f'<li>{ic(I["shield"])}<span><b>NEN 1010</b> en <b>NEN 3140</b></span></li>'
         f'<li>{ic(I["helmet"])}<span><b>VCA</b>-gecertificeerd</span></li>'
         f'<li><a href="#reviews">{G}<span class="hc2-stars" aria-hidden="true">★★★★★</span><span><b>4,9</b> uit 77 reviews</span></a></li>'
         f'<li>{ic(I["clock"])}<span><b>24/7</b> storingsdienst</span></li></ul>')
h = h.replace(old_trust, trust, 1)

# 2. snelkeuze-tegels
old_q = re.search(r'<section class="hc-quick">.*?</section>', h, re.S).group(0)
T = [('storingen/', 'bolt', 'Storing?', 'Dag en nacht bereikbaar', 'Bel <span class="hc2-d">033 202 24 55</span><span class="hc2-m">direct</span>', True),
     ('meterkast-check/', 'panel', 'Meterkast-check', 'Is uw groepenkast nog veilig?', 'Start de check', False),
     ('keuken-check/', 'pan', 'Keuken-check', 'Hoeveel groepen heeft uw keuken nodig?', 'Start de check', False),
     ('thuisbatterij-keuzehulp/', 'battery', 'Thuisbatterij-check', 'Welke batterij past bij u?', 'Start de check', False)]
q = '<section class="hc-quick"><div class="c hc-qg">'
for href, icn, t, s, cta, dark in T:
    url = 'tel:+31332022455' if dark else '{{U}}/' + href
    q += (f'<a class="hc-q{" hc-q--s" if dark else ""}" href="{url}"><span class="hc2-qi">{ic(I[icn])}</span>'
          f'<b>{t}</b><small>{s}</small><span class="hc2-qb">{cta} {ic(I["arrow"])}</span></a>')
q += '</div></section>'
h = h.replace(old_q, q, 1)

# 3. stappen met cirkels
old_st = re.search(r'<section class="hc-sec hc-sec--g"><div class="c"><div class="hc-head"><div><p class="hc-k">Werkwijze</p>.*?</section>', h, re.S).group(0)
S = [('Opname', 'Wij komen kijken of beoordelen het op foto\'s.'), ('Vaste prijs', 'U krijgt vooraf precies wat het kost.'),
     ('Uitvoering', 'Eigen monteurs, op de afgesproken dag.'), ('Oplevering', 'Doorgemeten volgens NEN 1010, met groepenschema.')]
st = ('<section class="hc-sec hc-sec--g"><div class="c"><div class="hc-head"><div><p class="hc-k">Werkwijze</p><h2>Zo werken wij</h2></div>'
      '<a class="hc-btn hc-btn--o" href="{{U}}/werkwijze/">Bekijk onze werkwijze</a></div><ol class="hc-st hc2-st">')
for i, (t, p) in enumerate(S, 1):
    st += f'<li><span>{i}</span><b>{t}</b><p>{p}</p></li>'
st += f'</ol><a class="hc-btn hc-btn--y hc2-stcta" href="{{{{U}}}}/offerte/">Start uw aanvraag {ic(I["arrow"])}</a></div></section>'
# 4. belofteblok direct na de werkwijze
P = [('doc', 'Vaste prijs vooraf', 'Wat in de offerte staat, betaalt u. Geen verrassingen achteraf.'),
     ('users', 'Eigen monteurs', 'Onze eigen gecertificeerde monteurs doen het werk, van begin tot eind.'),
     ('meter', 'Doorgemeten en uitgelegd', 'Wij meten alles door volgens NEN 1010 en laten zien hoe het werkt.'),
     ('check', 'Dan pas de factuur', 'U betaalt pas na oplevering, als alles werkt.')]
pb = ('<section class="hc2-pr"><div class="c hc2-pr-g"><div class="hc2-ring" aria-hidden="true"><svg viewBox="0 0 200 200"><defs><linearGradient id="hc2rg" x1="0" y1="0" x2="1" y2="1">'
      '<stop offset="0" stop-color="#f2b200"/><stop offset="1" stop-color="#7fd1a8"/></linearGradient></defs><circle cx="100" cy="100" r="84" fill="none" stroke="rgba(255,255,255,.08)" stroke-width="14"/>'
      '<circle class="hc2-ring-a" cx="100" cy="100" r="84" fill="none" stroke="url(#hc2rg)" stroke-width="14" stroke-linecap="round"/></svg>'
      f'<div class="hc2-ring-t">{ic(I["check"])}<b>Pas betalen</b><small>na oplevering</small></div></div>'
      '<div><h2>U betaalt pas als <span>alles werkt.</span></h2><ol class="hc2-pl">')
for i, (icn, t, p) in enumerate(P, 1):
    pb += f'<li><span class="hc2-pi">{ic(I[icn])}</span><span><b>{t}</b><small>{p}</small></span><em>{i}</em></li>'
pb += ('</ol><p class="hc2-pn"><span>Zo zeker zijn wij van ons werk.</span> <small><a href="{{U}}/algemene-voorwaarden/">Algemene voorwaarden</a> van toepassing.</small></p></div></div></section>')
h = h.replace(old_st, st + '\n' + pb, 1)
# anker voor reviews
h = h.replace('<section class="rv">', '<section class="rv" id="reviews">', 1)

open(os.path.join(C, 'home-concept.html'), 'w', encoding='utf-8').write(h)
e = dict(m[''])
e.update({'title': 'Concept homepage | Van Asch Elektrotechniek', 'desc': 'Testpagina', 'bodycls': 'page-hc hc2', 'ld': ''})
m['home-concept'] = e
json.dump(m, open(os.path.join(C, 'manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
rp = os.path.join(C, 'redirects.json'); r = json.load(open(rp, encoding='utf-8'))
if isinstance(r, dict) and 'home-concept' in r:
    del r['home-concept']; json.dump(r, open(rp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

CSSB = r"""
/* hc2 */
.hc2 .hc-btn,.hc2 .lo-btn{border-radius:12px}
.hc2 .hc-btn--o{display:inline-flex;align-items:center;height:48px;padding:0 22px;border:1.5px solid #0b2c22;color:#0b2c22;background:#fff;font-weight:700;text-decoration:none}
.hc2 .hc-btn--o:hover{background:#0b2c22;color:#fff}
.hc2 .hc-trust{align-items:center;gap:0;border-top:0;padding-top:26px}
.hc2 .hc-trust li{display:flex;align-items:center;gap:10px;justify-content:center;padding:0 12px;border-left:1px solid rgba(255,255,255,.14)}
.hc2 .hc-trust li:first-child{border-left:0;justify-content:flex-start;padding-left:0}
.hc2 .hc-trust li a{display:flex;align-items:center;gap:10px;color:inherit;text-decoration:none}
.hc2 .hc-trust .ic{color:#f2b200;width:22px;height:22px}
.hc2 .hc2-g{width:20px;height:20px;flex:none}
.hc2 .hc2-stars{color:#f2b200;letter-spacing:1px;font-size:15px}
.hc2 .hc-qg{background:none;box-shadow:none;border-radius:0;overflow:visible;gap:18px}
.hc2 .hc-q{background:#fff;border:0;border-radius:16px;box-shadow:0 18px 44px rgba(5,20,15,.14);padding:24px 24px 22px;gap:6px}
.hc2 .hc-q:hover{background:#fff;transform:translateY(-3px);box-shadow:0 24px 54px rgba(5,20,15,.2)}
.hc2 .hc-q{transition:transform .2s,box-shadow .2s}
.hc2 .hc-q .ic{position:static;margin:0;top:auto;right:auto}
.hc2 .hc2-qi{display:grid;place-items:center;width:46px;height:46px;border-radius:12px;background:#edf7f3;margin-bottom:8px}
.hc2 .hc2-qi .ic{width:24px;height:24px;color:#1d6b55}
.hc2 .hc-q--s{background:#0b2c22;color:#fff}
.hc2 .hc-q--s:hover{background:#0b2c22}
.hc2 .hc-q--s .hc2-qi{background:rgba(242,178,0,.16)}
.hc2 .hc-q--s .hc2-qi .ic{color:#f2b200}
.hc2 .hc-q--s small{color:rgba(255,255,255,.72)}
.hc2 .hc2-qb{display:inline-flex;align-items:center;gap:8px;margin-top:14px;padding:11px 16px;border-radius:10px;background:#0b2c22;color:#fff;font-weight:700;font-size:15px;align-self:flex-start}
.hc2 .hc2-m{display:none}
.hc2 .hc2-qb .ic{width:17px;height:17px;color:inherit;transition:transform .2s}
.hc2 .hc-q:hover .hc2-qb .ic{transform:translateX(3px)}
.hc2 .hc-q--s .hc2-qb{background:#f2b200;color:#0b2c22}
.hc2 .hc2-st{position:relative;gap:24px}
.hc2 .hc2-st li{border-top:0;padding-top:0;position:relative}
.hc2 .hc2-st li:not(:last-child)::after{content:"";position:absolute;top:27px;left:68px;right:-12px;border-top:2px dashed #b9d8cb}
.hc2 .hc2-st span{display:grid;place-items:center;width:56px;height:56px;border-radius:50%;background:#fff;border:2px solid #b9d8cb;color:#1d6b55;font-size:22px;letter-spacing:0;margin-bottom:18px;position:relative;z-index:1}
.hc2 .hc2-st li:first-child span{background:#0b2c22;border-color:#0b2c22;color:#f2b200;box-shadow:0 0 0 6px rgba(11,44,34,.12)}
.hc2 .hc2-stcta{margin-top:34px;display:inline-flex}
.hc2 .hc-head{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;flex-wrap:wrap}
.hc2-pr{background:radial-gradient(120% 140% at 0% 0%,#14513f 0%,#0b2c22 55%,#082219 100%);color:#fff;padding:96px 0}
.hc2-pr-g{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:64px;align-items:center}
.hc2-ring{position:relative;max-width:340px;margin:0 auto;width:100%}
.hc2-ring>svg{display:block;width:100%;transform:rotate(-90deg)}
.hc2-ring-a{stroke-dasharray:528;stroke-dashoffset:528;transition:stroke-dashoffset 1.6s cubic-bezier(.2,.7,.2,1)}
.hc2-pr.in .hc2-ring-a{stroke-dashoffset:0}
.hc2-ring-t{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.hc2-ring-t .ic{width:44px;height:44px;color:#f2b200;stroke-width:2.4;margin-bottom:8px}
.hc2-ring-t b{font-size:30px;letter-spacing:-.02em;line-height:1.1}
.hc2-ring-t small{color:#7fd1a8;font-weight:700;text-transform:uppercase;letter-spacing:.12em;font-size:12px;margin-top:6px}
.hc2-pr h2{color:#fff;font-size:clamp(30px,3.4vw,44px);line-height:1.1;margin:0 0 28px;letter-spacing:-.02em}
.hc2-pr h2 span{color:#f2b200}
.hc2-pl{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.hc2-pl li{position:relative;display:flex;gap:16px;align-items:center;padding:18px 64px 18px 18px;border-radius:14px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);overflow:hidden}
.hc2-pi{display:grid;place-items:center;flex:none;width:44px;height:44px;border-radius:11px;background:#f2b200}
.hc2-pi .ic{width:22px;height:22px;color:#0b2c22}
.hc2-pl li:nth-child(2) .hc2-pi{background:#7fd1a8}
.hc2-pl b{display:block;font-size:17px}
.hc2-pl small{display:block;color:rgba(255,255,255,.72);font-size:14.5px;margin-top:2px}
.hc2-pl em{position:absolute;right:18px;bottom:-8px;font-style:normal;font-weight:800;font-size:56px;line-height:1;color:rgba(255,255,255,.07)}
.hc2-pn{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;margin:22px 0 0;align-items:baseline}
.hc2-pn span{color:#7fd1a8;font-weight:700;font-style:italic}
.hc2-pn small{color:rgba(255,255,255,.6)}
.hc2-pn a{color:#fff}
.hc2 .hc-dc,.hc2 .hc-dc img,.hc2 .hc-ab img,.hc2 .hc-pj figure,.hc2 .hc-pj img,.hc2 .rv-c{border-radius:16px}
.hc2 .hc-sec img{border-radius:14px}
@media(max-width:900px){.hc2 .hc-qg{grid-template-columns:repeat(2,1fr);gap:12px}.hc2 .hc-q{padding:18px}.hc2 .hc2-qb{font-size:14px;padding:9px 12px}
.hc2 .hc-trust{grid-template-columns:repeat(2,1fr);row-gap:14px}.hc2 .hc-trust li{border-left:0;justify-content:flex-start;padding:0}
.hc2 .hc2-st li:not(:last-child)::after{display:none}.hc2-pr{padding:64px 0}.hc2-pr-g{grid-template-columns:1fr;gap:36px}.hc2-ring{max-width:220px}}
@media(max-width:560px){.hc2 .hc2-stars{display:none}.hc2 .hc-trust{grid-template-columns:auto auto;justify-content:space-between;column-gap:10px}.hc2 .hc-trust li{font-size:12.5px;gap:7px}.hc2 .hc-trust li span{white-space:nowrap}.hc2 .hc-trust .ic{width:19px;height:19px}
.hc2 .hc2-st{gap:0}.hc2 .hc2-st li{display:grid;grid-template-columns:46px 1fr;column-gap:16px;padding-bottom:22px}.hc2 .hc2-st li span{grid-row:1/3;width:46px;height:46px;font-size:18px;margin:0}
.hc2 .hc2-st li:not(:last-child)::after{display:block;top:52px;bottom:4px;left:22px;right:auto;border-top:0;border-left:2px dashed #b9d8cb}.hc2 .hc2-st b{align-self:end;font-size:18px}.hc2 .hc2-st p{margin-top:4px}.hc2 .hc2-d{display:none}.hc2 .hc2-m{display:inline}.hc2 .hc2-qb{font-size:13.5px;padding:9px 12px;white-space:nowrap;gap:6px}.hc2 .hc2-qb .ic{width:15px;height:15px}.hc2 .hc-qg{grid-template-columns:1fr 1fr}.hc2 .hc-q b{font-size:16px}.hc2 .hc-q small{font-size:13px}.hc2 .hc2-qi{width:40px;height:40px}.hc2-pl li{padding:14px 44px 14px 14px}.hc2-pl em{font-size:44px}}
"""
css = open(CSS, encoding='utf-8').read()
css = re.sub(r'\n/\* hc2 \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', css, flags=re.S)
open(CSS, 'w', encoding='utf-8').write(css.rstrip() + '\n' + CSSB)
print('concept klaar')
