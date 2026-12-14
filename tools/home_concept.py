"""Concept nieuwe homepage 'groot elektrabedrijf' (Rolf 13 dec). Testpagina /home-concept/ (noindex, niet in sitemap/menu).
Echte foto's, strak raster, weinig kleur, geen tekeningen. Na akkoord wordt dit de homepage."""
import json, re, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import hc_blueprint
R = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
C = os.path.join(R, 'content')
CS = os.path.join(R, 'assets', 'style.css')
U, T = '{{U}}', '{{T}}'
ARW = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
PH = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
IC_SH = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>'
IC_TL = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/></svg>'
IC_EU = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/></svg>'
IC_CL = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
OK = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
idx = open(os.path.join(C, 'index.html'), encoding='utf-8').read()
rv = re.search(r'<section class="rv">.*?</section>', idx, re.S).group(0)
faq = re.search(r'<section class="x-sec x-sec--stone"><div class="c"><div class="x-head"><h2>Veelgestelde vragen.*?</section>', idx, re.S)
faq = faq.group(0) if faq else ''

DIS = [('01', 'Meterkasten en groepenkasten', 'Vervangen, uitbreiden en 3-fase.', 'groepenkast-vervangen', 'p/verdeelkast-bedrijf.webp', '50% 30%'),
       ('02', 'Elektrotechnische installaties', 'Nieuwbouw, renovatie en verbouw.', 'elektrotechnische-installaties', 'p/nieuwbouw-vloer.webp', '50% 50%'),
       ('03', 'Keukeninstallaties', 'Van sloop tot montageklaar.', 'keuken-voorbereiden', 'p/keuken-donker.webp', '50% 60%'),
       ('04', 'Thuisbatterijen en energie', 'Advies, installatie en aansluiting.', 'thuisbatterij', 'p/thuisbatterij-sigenergy-1.webp', '50% 40%'),
       ('05', 'Bedrijven en VvE\'s', 'Installaties, beheer en NEN 3140.', 'bedrijfsinstallaties', 'p/meterruimte-vve.webp', '40% 50%'),
       ('06', 'Storingsdienst 24/7', 'Dag en nacht bereikbaar.', 'storingen', 'meterkast-installatie.webp', '50% 35%')]
dis = ''.join(f'<a class="hc-dc" href="{U}/{s}/"><img src="{T}/img/{img}" alt="{t}" loading="lazy" style="object-position:{pos}"><span class="hc-dc-n">{n}</span><span class="hc-dc-t"><b>{t}</b><small>{d}</small></span><span class="hc-dc-a">{ARW}</span></a>' for n, t, d, s, img, pos in DIS)
WHO = [('Particulieren', 'Groepenkast, keuken, thuisbatterij of een storing thuis.', 'diensten'),
       ('Bedrijven', 'Installaties, onderhoud en NEN 3140 voor panden en units.', 'bedrijfsinstallaties'),
       ('VvE\'s en beheerders', 'Meterruimtes, tussenmeters en planmatig onderhoud.', 'beheer-onderhoud'),
       ('Aannemers en keukenzaken', 'Een vaste elektrotechnische partner voor uw projecten.', 'nieuwbouw-renovatie')]
who = ''.join(f'<a class="hc-wc" href="{U}/{s}/"><b>{t}</b><p>{d}</p><span>Meer {ARW}</span></a>' for t, d, s in WHO)
PJ = [('p/meterruimte-vve.webp', 'Meterruimte met tussenmeters', 'VvE'), ('p/keuken-donker.webp', 'Keuken met kookeiland en railspots', 'Keuken'),
      ('p/groepenkast-uitgebreid.webp', 'Groepenkast uitgebreid', 'Meterkast'), ('p/batterijopslag-bedrijf.webp', 'Energieopslag bij een bedrijf', 'Energie'),
      ('p/nieuwbouw-leidingen.webp', 'Elektra en water in de vloer', 'Nieuwbouw')]
pj = ''.join(f'<figure class="hc-pf{" hc-pf--l" if i == 0 else ""}"><img src="{T}/img/{a}" alt="{b}" loading="lazy"><figcaption><small>{c}</small>{b}</figcaption></figure>' for i, (a, b, c) in enumerate(PJ))
ST = [('Opname', 'Wij komen kijken of beoordelen het op foto\'s.'), ('Vaste prijs', 'U krijgt vooraf precies wat het kost.'),
      ('Uitvoering', 'Eigen monteurs, op de afgesproken dag.'), ('Oplevering', 'Doorgemeten volgens NEN 1010, met groepenschema.')]
st = ''.join(f'<li><span>0{i+1}</span><b>{a}</b><p>{b}</p></li>' for i, (a, b) in enumerate(ST))
BR = ['ABB', 'Schneider Electric', 'Sigenergy', 'Enphase', 'KSTAR', 'Solis', 'Dyness', 'Pylontech']
br = ''.join(f'<li>{b}</li>' for b in BR)
CH = [('storingen', 'Storing?', 'Bel 24/7: 085 303 92 93', 'hc-q--s'), ('meterkast-check', 'Meterkast-check', 'Is uw groepenkast nog veilig?', ''),
      ('keuken-check', 'Keuken-check', 'Hoeveel groepen heeft uw keuken nodig?', ''), ('thuisbatterij-keuzehulp', 'Thuisbatterij-check', 'Welke batterij past bij u?', '')]
qk = ''.join(f'<a class="hc-q {c}" href="{U}/{s}/"><b>{t}</b><small>{d}</small>{ARW}</a>' for s, t, d, c in CH)
CHIPS = ['Amersfoort', 'Hoogland', 'Leusden', 'Soest', 'Baarn', 'Nijkerk', 'Hoevelaken', 'Bunschoten-Spakenburg', 'Woudenberg', 'Zeist', 'Utrecht']
def pslug(n): return '' if n == 'Amersfoort' else 'elektricien-' + n.lower().replace(' ', '-')
chips = ''.join(f'<a href="{U}/{pslug(n)}{"/" if pslug(n) else ""}">{n}</a>' for n in CHIPS)

H = (f'<section class="hc-hero hc-hero--bp"><div class="c hc-hero-in hc-bp-g"><div class="hc-bp-t">'
 '<h1><span class="hc-eb">Elektricien in Amersfoort</span>Elektrotechniek voor woning, bedrijf en bouw.</h1>'
 '<p class="hc-lead">Van Asch Elektrotechniek is een gecertificeerd installatiebedrijf uit Amersfoort. Eigen monteurs, een vaste prijs vooraf en dag en nacht bereikbaar.</p>'
 f'<div class="hc-act"><a class="hc-btn hc-btn--y" href="{U}/offerte/">Offerte aanvragen {ARW}</a><a class="hc-btn hc-btn--w" href="tel:+31853039293">{PH} 085 303 92 93</a></div></div>'
 f'<div class="hc-bp-v">{hc_blueprint.svg()}</div>'
 '</div><ul class="hc-trust c"><li><b>NEN 1010</b> en <b>NEN 3140</b></li><li><b>VCA</b>-gecertificeerd</li><li><b>24/7</b> storingsdienst</li><li><b>Vaste prijs</b> vooraf</li></ul></section>\n'
 f'<section class="hc-quick"><div class="c hc-qg">{qk}</div></section>\n'
 f'<section class="hc-sec hc-stat"><div class="c"><p class="hc-big">Van Asch Elektrotechniek is het elektrotechnisch installatiebedrijf uit Amersfoort voor woningen, bedrijven, VvE\'s en de bouw. <span>Van één groepenkast tot de complete installatie van een pand.</span></p>'
f'<ul class="hc-vw"><li><span class="hc-vi">{IC_SH}</span><b>Veilig</b><p>Alles volgens NEN 1010 en NEN 3140, doorgemeten en vastgelegd bij oplevering.</p></li>'
 f'<li><span class="hc-vi">{IC_TL}</span><b>Vakkundig</b><p>Eigen gecertificeerde monteurs die hun vak verstaan, van woning tot bedrijfspand.</p></li>'
 f'<li><span class="hc-vi">{IC_EU}</span><b>Duidelijk</b><p>Een vaste prijs vooraf. U weet precies wat er gebeurt en wat het kost.</p></li>'
 f'<li><span class="hc-vi">{IC_CL}</span><b>Bereikbaar</b><p>Storingsdienst 24/7 en meestal binnen 1 werkdag reactie op uw aanvraag.</p></li></ul>'
 f'<div class="hc-cert"><span>Gecertificeerd</span><img src="{T}/img/keur/vca.png" alt="VCA gecertificeerd" loading="lazy"><img src="{T}/img/keur/nen-1010.png" alt="Werkt volgens NEN 1010" loading="lazy"><img src="{T}/img/keur/nen-3140.png" alt="Werkt volgens NEN 3140" loading="lazy"></div></div></section>\n'
 f'<section class="hc-sec"><div class="c"><div class="hc-head"><div><p class="hc-k">Onze disciplines</p><h2>Alle elektrotechniek onder één dak</h2></div><a class="hc-link" href="{U}/diensten/">Alle diensten {ARW}</a></div><div class="hc-dg">{dis}</div></div></section>\n'
 f'<section class="hc-sec hc-sec--g"><div class="c hc-about"><div class="hc-about-img"><img src="{T}/img/team-bus.webp" alt="Monteurs van Van Asch Elektrotechniek in de bedrijfsbus" loading="lazy"></div>'
 '<div><p class="hc-k">Over Van Asch</p><h2>Eigen monteurs. Eigen bussen. Vaste prijs vooraf.</h2>'
 '<p>Vanuit Amersfoort werken wij in heel Midden-Nederland voor particulieren, bedrijven, VvE\'s en aannemers. Voor grotere projecten zijn wij landelijk actief.</p>'
 f'<ul class="hc-ul"><li>{OK}Gecertificeerd: NEN 1010, NEN 3140 en VCA</li><li>{OK}Vaste prijs vooraf, geen verrassingen achteraf</li><li>{OK}Nette oplevering met nieuw groepenschema</li><li>{OK}Storingsdienst 24/7 op 085 303 92 93</li></ul>'
 f'<div class="hc-act"><a class="hc-btn hc-btn--d" href="{U}/over-ons/">Over ons {ARW}</a><a class="hc-btn hc-btn--o" href="{U}/werkwijze/">Onze werkwijze</a></div></div></div></section>\n'
 f'<section class="hc-sec hc-sec--d"><div class="c"><div class="hc-head"><div><p class="hc-k">Voor wie wij werken</p><h2>Van woonhuis tot bedrijfspand</h2></div></div><div class="hc-wg">{who}</div></div></section>\n'
 f'<section class="hc-sec"><div class="c"><div class="hc-head"><div><p class="hc-k">Projecten</p><h2>Uit ons eigen werk</h2></div><a class="hc-link" href="{U}/projecten/">Alle projecten {ARW}</a></div><div class="hc-pg">{pj}</div></div></section>\n'
 f'<section class="hc-sec hc-sec--g"><div class="c"><div class="hc-head"><div><p class="hc-k">Werkwijze</p><h2>Zo werken wij</h2></div></div><ol class="hc-st">{st}</ol></div></section>\n'
 + rv + '\n' +
 f'<section class="hc-sec hc-br"><div class="c"><p class="hc-k">Wij werken met onder andere</p><ul>{br}</ul></div></section>\n'
 f'<section class="hc-sec hc-sec--g"><div class="c hc-area"><div><p class="hc-k">Werkgebied</p><h2>Elektricien in Amersfoort en Midden-Nederland</h2><p>Ons bedrijf zit aan het Bitterkruid in Amersfoort. Daardoor zijn wij snel in elke wijk, van de Binnenstad tot Vathorst, en in de plaatsen eromheen.</p></div><div class="hc-chips">{chips}<a href="{U}/werkgebied/">Heel het werkgebied {ARW}</a></div></div></section>\n'
 + faq + '\n' +
 f'<section class="hc-cta"><div class="c"><div><p class="hc-k">Klaar om te beginnen?</p><h2>Vraag een vrijblijvende offerte aan.</h2><p>Meestal binnen 1 werkdag reactie, met een vaste prijs vooraf.</p></div>'
 f'<div class="hc-act"><a class="hc-btn hc-btn--y" href="{U}/offerte/">Offerte aanvragen {ARW}</a><a class="hc-btn hc-btn--w" href="tel:+31853039293">{PH} 085 303 92 93</a></div></div></section>\n'
 '<script>(function(){var h=document.querySelector(".h2");if(!h)return;var hero=document.querySelector(".hc-hero"),q=0;function f(){q=0;var y=scrollY,past=hero?hero.getBoundingClientRect().bottom<=h.offsetHeight+1:y>40;h.classList.toggle("hdw",past);h.classList.toggle("dk",!past&&y>8)}f();addEventListener("scroll",function(){if(!q){q=1;requestAnimationFrame(f)}},{passive:true});addEventListener("resize",f);var v=document.querySelector(".hc-hero-bg");if(v&&matchMedia("(prefers-reduced-motion:reduce)").matches){v.removeAttribute("autoplay");v.pause()}})()</script>\n')
open(os.path.join(C, 'home-concept.html'), 'w', encoding='utf-8').write(H)
m = json.load(open(os.path.join(C, 'manifest.json'), encoding='utf-8'))
m['home-concept'] = {'title': 'Concept homepage | Van Asch Elektrotechniek', 'desc': 'Testpagina', 'ld': '', 'bodycls': 'page-hc', 'scripts': [], 'focus': ''}
json.dump(m, open(os.path.join(C, 'manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

CSS = r'''/* hc */.page-hc main{background:#fff}
.page-hc .c{max-width:1280px}
.hc-k{display:flex;align-items:center;gap:10px;margin:0 0 14px;font-size:12.5px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#1d6b55}.hc-k::before{content:"";width:28px;height:2px;background:#f2b200}
.hc-sec{padding:96px 0}.hc-sec--g{background:#f4f6f5}.hc-sec--d{background:#071c15;color:#e9f1ee}.hc-sec--d h2{color:#fff}.hc-sec--d .hc-k{color:#7fd3b0}
.hc-sec h2{hyphens:manual;-webkit-hyphens:manual;margin:0;font-size:clamp(30px,3.4vw,48px);line-height:1.08;letter-spacing:-.03em;max-width:760px}
.hc-head{display:flex;align-items:flex-end;justify-content:space-between;gap:24px;margin-bottom:44px}
.hc-link{display:inline-flex;align-items:center;gap:8px;font-weight:700;color:#0b2c22;text-decoration:none;border-bottom:2px solid #f2b200;padding-bottom:4px;white-space:nowrap}.hc-link .ic{width:16px;height:16px}
.hc-btn{display:inline-flex;align-items:center;gap:10px;height:54px;padding:0 26px;border-radius:4px;font-weight:700;font-size:16px;text-decoration:none;transition:background .2s,color .2s,border-color .2s}.hc-btn .ic{width:18px;height:18px}
.hc-btn--y{background:#f2b200;color:#0b2c22}.hc-btn--y:hover{background:#ffc928}
.hc-btn--w{border:1.5px solid rgba(255,255,255,.55);color:#fff}.hc-btn--w:hover{background:#fff;color:#0b2c22}
.hc-btn--d{background:#0b2c22;color:#fff}.hc-btn--d:hover{background:#174a39}
.hc-btn--o{border:1.5px solid #0b2c22;color:#0b2c22}.hc-btn--o:hover{background:#0b2c22;color:#fff}
.hc-act{display:flex;flex-wrap:wrap;gap:12px;margin-top:32px}
/* hc: hero */
.hc-hero{position:relative;min-height:min(86vh,860px);display:flex;flex-direction:column;justify-content:flex-end;color:#fff;overflow:hidden;background:#071c15}
.hc-hero-bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 45%}
.hc-hero::before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,rgba(5,20,15,.92) 0%,rgba(5,20,15,.75) 42%,rgba(5,20,15,.25) 100%),linear-gradient(0deg,rgba(5,20,15,.85) 0%,rgba(5,20,15,0) 40%)}
.hc-hero-in{position:relative;z-index:2;width:100%;padding-top:120px;padding-bottom:60px}
.hc-hero h1{hyphens:manual;-webkit-hyphens:manual;margin:0;max-width:820px;font-size:clamp(42px,6vw,84px);line-height:1;letter-spacing:-.04em;color:#fff}
.hc-eb{display:flex;align-items:center;gap:10px;margin-bottom:22px;font-size:13px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:#f2b200;line-height:1.4}.hc-eb::before{content:"";width:28px;height:2px;background:#f2b200}
.hc-lead{max-width:600px;margin:24px 0 0;font-size:19px;line-height:1.6;color:rgba(255,255,255,.82)}
.hc-trust{position:relative;z-index:2;display:grid;grid-template-columns:repeat(4,1fr);list-style:none;margin:0 auto;padding-top:22px;padding-bottom:96px;border-top:1px solid rgba(255,255,255,.18);width:100%;box-sizing:border-box}
.hc-trust li{font-size:15px;color:rgba(255,255,255,.75);padding-right:16px}.hc-trust b{color:#fff}
/* snelle keuze */
.hc-quick{position:relative;z-index:3;margin-top:-64px}
.hc-qg{display:grid;grid-template-columns:repeat(4,1fr);background:#fff;box-shadow:0 24px 60px rgba(5,20,15,.18);border-radius:6px;overflow:hidden}
.hc-q{position:relative;display:flex;flex-direction:column;gap:4px;padding:26px 56px 26px 26px;text-decoration:none;color:#0b2c22;border-right:1px solid #e6ece9;transition:background .2s}.hc-q:last-child{border-right:0}
.hc-q b{font-size:18px}.hc-q small{font-size:14.5px;color:#56655f}.hc-q .ic{position:absolute;right:22px;top:50%;width:20px;height:20px;margin-top:-10px;color:#1d6b55;transition:transform .2s}
.hc-q:hover{background:#f4f6f5}.hc-q:hover .ic{transform:translateX(4px)}
.hc-q--s{background:#0b2c22;color:#fff}.hc-q--s small{color:#f2b200;font-weight:700}.hc-q--s .ic{color:#f2b200}.hc-q--s:hover{background:#174a39}
/* hc: disciplines */
.hc-dg{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.hc-dc{position:relative;display:block;aspect-ratio:4/3.2;overflow:hidden;border-radius:6px;color:#fff;text-decoration:none;background:#071c15}
.hc-dc img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .6s cubic-bezier(.2,.7,.2,1)}
.hc-dc::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(5,20,15,.9) 0%,rgba(5,20,15,.15) 60%)}
.hc-dc:hover img{transform:scale(1.05)}
.hc-dc-n{position:absolute;z-index:2;left:24px;top:22px;font-size:13px;font-weight:700;letter-spacing:.12em;color:#f2b200}
.hc-dc-t{position:absolute;z-index:2;left:24px;right:70px;bottom:22px;display:flex;flex-direction:column;gap:4px}.hc-dc-t b{font-size:22px;line-height:1.15}.hc-dc-t small{font-size:14.5px;color:rgba(255,255,255,.78)}
.hc-dc-a{position:absolute;z-index:2;right:22px;bottom:22px;width:40px;height:40px;border-radius:50%;background:#f2b200;color:#0b2c22;display:grid;place-items:center}.hc-dc-a .ic{width:18px;height:18px}
/* hc: over */
.hc-about{display:grid;grid-template-columns:1.05fr 1fr;gap:72px;align-items:center}
.hc-about-img img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:6px}
.hc-about p{font-size:17.5px;line-height:1.7;color:#3b4a44;margin:22px 0 0}
.hc-ul{list-style:none;padding:0;margin:26px 0 0;display:grid;gap:12px}.hc-ul li{display:flex;gap:12px;align-items:center;font-weight:600;color:#0b2c22}.hc-ul .ic{flex:none;width:22px;height:22px;padding:4px;border-radius:50%;background:#f2b200;color:#0b2c22}
/* voor wie */
.hc-wg{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid rgba(255,255,255,.16)}
.hc-wc{padding:32px 28px 32px 0;margin-right:28px;color:#e9f1ee;text-decoration:none;border-right:1px solid rgba(255,255,255,.12)}.hc-wc:last-child{border-right:0;margin-right:0}
.hc-wc b{display:block;font-size:21px;color:#fff;margin-bottom:10px}.hc-wc p{margin:0 0 18px;color:rgba(233,241,238,.7);line-height:1.6}.hc-wc span{display:inline-flex;align-items:center;gap:6px;font-weight:700;color:#f2b200}.hc-wc .ic{width:16px;height:16px}
/* hc: projecten */
.hc-pg{display:grid;grid-template-columns:1.4fr 1fr 1fr;grid-template-rows:260px 260px;gap:18px}
.hc-pf{position:relative;margin:0;overflow:hidden;border-radius:6px;background:#071c15}.hc-pf--l{grid-row:1/3}
.hc-pf img{width:100%;height:100%;object-fit:cover;display:block}
.hc-pf figcaption{position:absolute;left:0;right:0;bottom:0;padding:40px 20px 18px;background:linear-gradient(0deg,rgba(5,20,15,.85),rgba(5,20,15,0));color:#fff;font-weight:700}.hc-pf figcaption small{display:block;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#f2b200;margin-bottom:4px}
/* hc: werkwijze */
.hc-st{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(4,1fr);gap:28px}
.hc-st li{border-top:2px solid #0b2c22;padding-top:22px}.hc-st span{display:block;font-size:44px;font-weight:800;letter-spacing:-.04em;color:#f2b200;line-height:1;margin-bottom:14px}.hc-st b{font-size:20px}.hc-st p{color:#56655f;margin:8px 0 0}
/* hc: merken */
.hc-br{padding:56px 0;border-top:1px solid #e6ece9;border-bottom:1px solid #e6ece9}.hc-br .c{display:flex;align-items:center;gap:36px;flex-wrap:wrap}.hc-br .hc-k{margin:0}
.hc-br ul{list-style:none;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:14px 40px}.hc-br li{font-size:20px;font-weight:800;letter-spacing:-.01em;color:#9aa6a1}
/* hc: werkgebied */
.hc-area{display:grid;grid-template-columns:1fr 1fr;gap:60px;align-items:center}.hc-area p{color:#3b4a44;font-size:17px;line-height:1.7}
.hc-chips{display:flex;flex-wrap:wrap;gap:10px}.hc-chips a{display:inline-flex;align-items:center;gap:6px;padding:10px 16px;border:1px solid #cfdad5;border-radius:4px;background:#fff;color:#0b2c22;font-weight:600;text-decoration:none}.hc-chips a:hover{border-color:#0b2c22}.hc-chips .ic{width:15px;height:15px}
/* hc: cta */
.hc-cta{background:#0b2c22;padding:80px 0;color:#fff}.hc-cta .c{display:flex;align-items:center;justify-content:space-between;gap:40px;flex-wrap:wrap}.hc-cta h2{color:#fff;margin:0;font-size:clamp(30px,3.4vw,46px);letter-spacing:-.03em}.hc-cta p{color:rgba(255,255,255,.75);margin:12px 0 0}.hc-cta .hc-k{color:#7fd3b0}.hc-cta .hc-act{margin-top:0}
@media(max-width:1000px){.hc-dg{grid-template-columns:repeat(2,1fr)}.hc-qg{grid-template-columns:repeat(2,1fr)}.hc-q:nth-child(2){border-right:0}.hc-q:nth-child(-n+2){border-bottom:1px solid #e6ece9}
.hc-about,.hc-area{grid-template-columns:1fr;gap:36px}.hc-wg{grid-template-columns:repeat(2,1fr)}.hc-wc:nth-child(2){border-right:0;margin-right:0}.hc-st{grid-template-columns:repeat(2,1fr)}.hc-trust{grid-template-columns:repeat(2,1fr);row-gap:10px}}
@media(max-width:640px){.hc-sec{padding:64px 0}.hc-hero{min-height:88svh}.hc-hero-in{padding-top:90px;padding-bottom:36px}.hc-lead{font-size:17px}.hc-hero-bg{object-position:65% 50%}
.hc-trust{padding-bottom:84px;font-size:14px;border-top:0}.hc-head{flex-direction:column;align-items:flex-start;margin-bottom:30px}
.hc-qg{grid-template-columns:1fr}.hc-q{border-right:0;border-bottom:1px solid #e6ece9;padding:20px 52px 20px 20px}.hc-q:last-child{border-bottom:0}
.hc-dg{grid-template-columns:1fr;gap:12px}.hc-dc{aspect-ratio:16/10}.hc-wg{grid-template-columns:1fr}.hc-wc{border-right:0;margin-right:0;border-bottom:1px solid rgba(255,255,255,.12);padding:24px 0}
.hc-pg{grid-template-columns:1fr 1fr;grid-template-rows:220px 160px 160px}.hc-pf--l{grid-column:1/3;grid-row:auto}.hc-pf:nth-child(5){display:none}
.hc-st{grid-template-columns:1fr;gap:22px}.hc-br .c{gap:18px}.hc-br li{font-size:17px}.hc-btn{height:52px;padding:0 20px}}
/* hc: kop */
.page-hc .hd.h2{position:fixed;left:0;right:0;top:0;background:transparent;border-bottom:1px solid rgba(255,255,255,.14);transition:background .3s,border-color .3s,box-shadow .3s}
.page-hc .hd.h2:not(.hdw) .logo img{filter:brightness(0) invert(1)}
.page-hc .hd.h2:not(.hdw) .h2-nav>.h2-it>.h2-a,.page-hc .hd.h2:not(.hdw) .h2-nav>.h2-it>a,.page-hc .hd.h2:not(.hdw) .h2-sec a,.page-hc .hd.h2:not(.hdw) .h2-tel,.page-hc .hd.h2:not(.hdw) .h2-burger{color:#fff;border-color:rgba(255,255,255,.35)}
.page-hc .hd.h2:not(.hdw) .h2-burger span{background:#fff}.page-hc .hd.h2:not(.hdw) .h2-burger,.page-hc .hd.h2:not(.hdw) .h2-tel{background:transparent!important;border-color:rgba(255,255,255,.35)!important;color:#fff!important}.page-hc .hd.h2:not(.hdw) .h2-burger b,.page-hc .hd.h2:not(.hdw) .h2-tel .ic,.page-hc .hd.h2:not(.hdw) .h2-tel span{color:#fff!important;stroke:#fff}.page-hc .hd.h2:not(.hdw) .h2-sec a{border-color:rgba(255,255,255,.25)}
.page-hc .hd.h2.hdw{background:#fff;border-bottom-color:#e3ebe7;box-shadow:0 8px 30px rgba(5,20,15,.08)}
.page-hc .hd.h2:has(.h2-burger[aria-expanded=true]){background:#fff}.page-hc .hd.h2:has(.h2-burger[aria-expanded=true]) .logo img{filter:none}
.hc-hero{min-height:100svh}
.hc-hero-in{padding-top:160px}
.hc-hero h1{font-size:clamp(44px,6.6vw,96px)}
/* hc: stat */
.hc-stat{padding-top:120px}
.hc-big{margin:0 0 72px;max-width:1080px;font-size:clamp(26px,2.9vw,42px);line-height:1.25;letter-spacing:-.02em;font-weight:700;color:#0b2c22}.hc-big span{color:#8a9893}
.hc-vw{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(4,1fr);gap:0;border-top:1px solid #dfe6e3}
.hc-vw li{padding:34px 30px 0 0;margin-right:30px;border-right:1px solid #dfe6e3}.hc-vw li:last-child{border-right:0;margin-right:0}
.hc-vi{display:grid;place-items:center;width:52px;height:52px;border-radius:4px;background:#0b2c22;color:#f2b200;margin-bottom:20px}.hc-vi .ic{width:26px;height:26px}
.hc-vw b{display:block;font-size:24px;letter-spacing:-.02em;color:#0b2c22}.hc-vw p{margin:10px 0 0;color:#56655f;line-height:1.6}
.hc-cert{display:flex;align-items:center;gap:36px;flex-wrap:wrap;margin-top:56px;padding-top:30px;border-top:1px solid #dfe6e3}.hc-cert span{font-size:12.5px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#8a9893}.hc-cert img{height:46px;width:auto}
@media(max-width:1000px){.hc-vw{grid-template-columns:repeat(2,1fr);row-gap:34px}.hc-vw li:nth-child(2){border-right:0;margin-right:0}}
@media(max-width:640px){.hc-vw{grid-template-columns:1fr}.hc-vw li{border-right:0;margin-right:0;padding:26px 0 0}.hc-vw li+li{border-top:1px solid #dfe6e3}.hc-cert{gap:22px}.hc-cert img{height:38px}}
.page-hc .rv{background:#f4f6f5}
@media(max-width:640px){.hc-hero-in{padding-top:120px}.hc-stat{padding-top:80px}.hc-big{margin-bottom:44px}}
/* hc: bouwtekening */
.hc-hero--bp{background:radial-gradient(60% 70% at 75% 45%,rgba(29,107,85,.45) 0,rgba(7,28,21,0) 70%),#071c15}
.hc-hero--bp::before{display:none}
.hc-bp-g{display:grid;grid-template-columns:minmax(0,.78fr) minmax(0,1.22fr);gap:48px;align-items:center;flex:1}
.hc-bp-g .hc-hero h1,.hc-bp-t h1{font-size:clamp(40px,4.8vw,76px)}
.hc-bp-v{position:relative;margin-right:-4vw}
@media(max-width:1000px){.hc-bp-g{grid-template-columns:minmax(0,1fr);gap:20px}.hc-bp-v{order:-1;margin:0 -8px}}
@media(max-width:640px){.hc-hero--bp{min-height:0}.hc-hero--bp .hc-hero-in{padding-top:96px}}
'''
t = open(CS, encoding='utf-8').read()
t = re.sub(r'\n/\* hc \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', t, flags=re.S)
t = re.sub(r'\n/\* hcb \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', t, flags=re.S)
open(CS, 'w', encoding='utf-8').write(t.rstrip('\n') + '\n' + CSS + hc_blueprint.CSS)
print('ok')
