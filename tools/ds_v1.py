"""22 dec 17:31 (Rolf): de balk bovenaan (Overzicht / Samenstellen) is lelijk, de footer ziet er niet uit, de hoofdpagina is matig.
- Subnav thuisbatterij/keukens: rustige witte tabbalk met gele onderstreping, geen pillen.
- Nieuwe footer (f5): helpblok met bellen/WhatsApp, 4 overzichtelijke linkgroepen (op mobiel 2 kolommen, geen 7 uitklappers),
  werkgebied als één regel links, contactgegevens, keurmerken en juridische links. Kopjes in gewone zinsvorm.
- Hoofdpagina (vooral mobiel): Google-score in de bovenkant, rustiger 'Veilig/Vakkundig'-blok, projecten als veegrij,
  werkwijze compact 2x2, lange plaatsenlijst ingeklapt, kleinere storingsfoto.
Idempotent. Backup: tools/backup/_footer_voor_ds1.html"""
import os, re, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); C = os.path.join(R, 'vasch-site', 'content'); A = os.path.join(R, 'vasch-site', 'assets')
def L(items): return ''.join(f'<li><a href="{{{{U}}}}{u}">{t}</a></li>' for u, t in items)
TEL = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
WA = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.5 3.5A11 11 0 0 0 3.2 16.8L2 22l5.3-1.2A11 11 0 1 0 20.5 3.5zm-8.4 16.8a9 9 0 0 1-4.6-1.3l-.3-.2-3.1.7.7-3-.2-.3a9 9 0 1 1 7.5 4.1zm5-6.7c-.3-.1-1.6-.8-1.9-.9-.3-.1-.4-.1-.6.1l-.9 1.1c-.2.2-.3.2-.6.1a7.4 7.4 0 0 1-3.7-3.2c-.3-.5.3-.4.8-1.4.1-.2 0-.3 0-.5l-.9-2c-.2-.5-.4-.5-.6-.5h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.1 5.1 0 0 0 1.1 2.7 11.7 11.7 0 0 0 4.5 4c1.7.7 2.4.8 3.2.7.5-.1 1.6-.7 1.9-1.3.2-.6.2-1.2.2-1.3-.1-.1-.3-.2-.6-.3z"/></svg>'
FOOTER = ('<footer class="f5"><div class="c">\n'
 '<div class="f5-top"><div class="f5-brand"><a href="{{U}}/" class="f5-logo"><img src="{{T}}/img/logo-wit-s.webp" alt="Van Asch Elektrotechniek" width="400" height="101" loading="lazy"></a>'
 '<p>Elektrotechnisch installatiebedrijf voor woning, bedrijf en bouw. Vanuit Amersfoort, voor heel Midden-Nederland.</p></div>'
 '<div class="f5-help"><p class="f5-q"><span class="h2-st-dot" aria-hidden="true"></span>Storing of een vraag?</p><p class="f5-s">Wij zijn dag en nacht bereikbaar.</p>'
 '<div class="f5-b"><a class="f5-btn f5-btn--y" href="tel:+31332022455">' + TEL + '033 202 24 55</a>'
 '<a class="f5-btn" href="https://wa.me/31639246625?text=Hallo%20Van%20Asch%2C%20ik%20heb%20een%20vraag%20over%20" target="_blank" rel="noopener">' + WA + 'WhatsApp</a></div></div></div>\n'
 '<nav class="f5-g" aria-label="Overzicht van de website">'
 '<div><h2>Particulier</h2><ul>' + L([('/groepenkast-vervangen/', 'Groepenkast vervangen'), ('/3-fase-aansluiting/', 'Krachtstroom en 3-fase'), ('/elektrotechnische-installaties/', 'Elektra aanleggen'),
   ('/keuken-voorbereiden/', 'Keuken voorbereiden'), ('/thuisbatterij/', 'Thuisbatterij'), ('/verlichting/', 'Verlichting'), ('/storingen/', 'Storing melden')]) + '</ul></div>'
 '<div><h2>Zakelijk</h2><ul>' + L([('/bedrijfsinstallaties/', 'Elektrotechnische installaties'), ('/nieuwbouw-renovatie/', 'Nieuwbouw en renovatie'), ('/beheer-onderhoud/', 'Beheer en onderhoud'),
   ('/nen-3140-inspectie/', 'NEN 3140-inspectie'), ('/keukenzaken/', 'Voor keukenzaken'), ('/zakelijk/', 'Alles voor bedrijven')]) + '</ul></div>'
 '<div><h2>Handige tools</h2><ul>' + L([('/meterkast-check/', 'Meterkast-check'), ('/groepenkast-vervangen/#check', 'Groepenkast-check'), ('/keuken-check/', 'Keuken-check'),
   ('/thuisbatterij-keuzehulp/', 'Thuisbatterij-keuzehulp'), ('/thuisbatterij-terugverdientijd-berekenen/', 'Rekentool thuisbatterij'), ('/groepen-berekenen/', 'Groepen berekenen'), ('/ampere-berekenen/', 'Ampère berekenen')]) + '</ul></div>'
 '<div><h2>Van Asch</h2><ul>' + L([('/over-ons/', 'Over ons'), ('/werkwijze/', 'Werkwijze'), ('/projecten/', 'Projecten'), ('/kennisbank/', 'Kennisbank'), ('/offerte/', 'Offerte aanvragen'), ('/contact/', 'Contact')]) + '</ul></div>'
 '</nav>\n'
 '<div class="f5-wk"><h2>Werkgebied</h2><p>' + ''.join(f'<a href="{{{{U}}}}{u}">{t}</a>' for u, t in [('/', 'Amersfoort'), ('/elektricien-leusden/', 'Leusden'), ('/elektricien-soest/', 'Soest'), ('/elektricien-nijkerk/', 'Nijkerk'),
   ('/elektricien-barneveld/', 'Barneveld'), ('/elektricien-utrecht/', 'Utrecht'), ('/elektricien-zeist/', 'Zeist'), ('/elektricien-veenendaal/', 'Veenendaal')]) + '</p>'
 '<p class="f5-am"><span>In Amersfoort:</span>' + ''.join(f'<a href="{{{{U}}}}{u}">{t}</a>' for u, t in [('/groepenkast-vervangen-amersfoort/', 'Meterkast vervangen'), ('/elektra-aanleggen-amersfoort/', 'Elektra aanleggen'),
   ('/krachtstroom-amersfoort/', 'Krachtstroom'), ('/keuken-voorbereiden-amersfoort/', 'Keuken voorbereiden'), ('/thuisbatterij-amersfoort/', 'Thuisbatterij'), ('/elektricien-bedrijven-amersfoort/', 'Voor bedrijven'), ('/spoed-elektricien-amersfoort/', 'Spoed elektricien')]) + '</p>'
 '<p class="f5-land">Voor bedrijven, VvE\'s en projecten werken wij in heel Nederland.</p></div>\n'
 '<div class="f5-ct"><div><h2>Adres</h2><address>Van Asch Elektrotechniek<br>Bitterkruid 23<br>3824 ND Amersfoort</address><p class="f5-n">Hoofdkantoor, geen bezoekadres. <a href="https://www.google.com/maps?cid=9886393264014528068" target="_blank" rel="noopener">Bekijk op Google Maps</a></p></div>'
 '<div><h2>Contact</h2><p><a href="tel:+31332022455">033 202 24 55</a><br><a href="mailto:info@vasch.nl">info@vasch.nl</a></p><p class="f5-n">KvK 78403855</p></div>'
 '<div><h2>Openingstijden</h2><dl class="f5-h"><dt>Maandag t/m zondag</dt><dd>08:00–22:00</dd><dt>Storingen</dt><dd>24/7 bereikbaar</dd></dl><p class="f4-now f5-now" hidden><span></span><b></b></p>{{SOCIAL}}</div></div>\n'
 '<div class="f5-bot"><div class="f5-k" aria-label="Keurmerken"><img src="{{T}}/img/keur/vca.webp" alt="VCA gecertificeerd" width="266" height="120" loading="lazy"><img src="{{T}}/img/keur/nen-1010.webp" alt="Werkt volgens NEN 1010" width="176" height="120" loading="lazy"><img src="{{T}}/img/keur/nen-3140.webp" alt="Werkt volgens NEN 3140" width="176" height="120" loading="lazy"></div>'
 '<p class="f5-lg"><span>© 2026 Van Asch Elektrotechniek</span><a href="{{U}}/algemene-voorwaarden/">Algemene voorwaarden</a><a href="{{U}}/privacyverklaring/">Privacyverklaring</a><button type="button" class="js-cookie-settings">Cookie-instellingen</button></p></div>\n'
 '</div></footer>')

NAV_ZK = ('<nav class="f5-g" aria-label="Overzicht van de website">'
 '<div><h2>Zakelijke diensten</h2><ul>' + L([('/zakelijk/', 'Zakelijk overzicht'), ('/bedrijfsinstallaties/', 'Bedrijfsinstallaties'), ('/nieuwbouw-renovatie/', 'Nieuwbouw en renovatie'),
   ('/beheer-onderhoud/', 'Vastgoedbeheer en onderhoud'), ('/nen-3140-inspectie/', 'NEN 3140-inspectie'), ('/beveiliging/', 'Alarm en camera')]) + '<li><a href="https://laadpuntsnel.nl">Laadpalen via Laadpuntsnel</a></li></ul></div>'
 '<div><h2>Voor wie</h2><ul>' + L([('/bedrijfsinstallaties/', 'Bedrijven en kantoren'), ('/beheer-onderhoud/', "Vastgoed en VvE's"), ('/nieuwbouw-renovatie/', 'Aannemers en ontwikkelaars'),
   ('/keukenzaken/', 'Keukenbedrijven'), ('/elektricien-bedrijven-amersfoort/', 'Bedrijven in Amersfoort')]) + '</ul></div>'
 '<div><h2>Zakelijk contact</h2><ul>' + L([('/offerte/?dienst=zakelijk', 'Zakelijke aanvraag'), ('/storingen/', 'Storing melden 24/7'), ('/projecten/', 'Projecten'), ('/over-ons/', 'Over Van Asch'), ('/contact/', 'Contact')]) + '</ul></div>'
 '<div><h2>Particulier</h2><ul>' + L([('/', 'Naar de woningdiensten'), ('/groepenkast-vervangen/', 'Groepenkast vervangen'), ('/keuken-voorbereiden/', 'Keuken voorbereiden'), ('/thuisbatterij/', 'Thuisbatterij')]) + '</ul></div>'
 '</nav>\n')

def footer_zk():
    p = os.path.join(C, '_footer_zk.html'); s = open(p, encoding='utf-8').read()
    b = os.path.join(R, 'tools', 'backup', '_footer_zk_voor_ds1.html')
    if not os.path.exists(b): shutil.copy(p, b)
    i = FOOTER.index('<nav class="f5-g"'); j = FOOTER.index('</nav>', i) + len('</nav>\n')
    f = FOOTER[:i] + NAV_ZK + FOOTER[j:]
    f = f.replace('<p class="f5-land">Voor bedrijven, VvE\'s en projecten werken wij in heel Nederland.</p>', '<p class="f5-land">Landelijk actief voor bedrijven, vastgoed en projecten.</p>')
    i = s.index('<footer'); j = s.index('</footer>') + len('</footer>')
    open(p, 'w', encoding='utf-8').write(s[:i] + f + s[j:]); return 'ok'

def footer():
    p = os.path.join(C, '_footer.html'); s = open(p, encoding='utf-8').read()
    b = os.path.join(R, 'tools', 'backup', '_footer_voor_ds1.html')
    if not os.path.exists(b): shutil.copy(p, b)
    i = s.index('<footer'); j = s.index('</footer>') + len('</footer>')
    s = s[:i] + FOOTER + s[j:]
    open(p, 'w', encoding='utf-8').write(s); return 'ok'

def home():
    p = os.path.join(C, 'index.html'); s = open(p, encoding='utf-8').read()
    if 'hc-rv' in s: return 'al'
    a = s.index('<div class="hc-act">'); d = 0
    for m in re.finditer(r'<div\b|</div>', s[a:]):
        d += 1 if m.group(0) == '<div' else -1
        if d == 0: e = a + m.end(); break
    s = s[:e] + '<p class="hc-rv"><span aria-hidden="true">★★★★★</span> 5,0 uit 12 Google-reviews</p>' + s[e:]
    open(p, 'w', encoding='utf-8').write(s); return 'ok'

JS = r'''
/* Lange lijsten met links (plaatsen en diensten) op mobiel inkorten (22 dec) */
(function(){
  if(!window.matchMedia||!matchMedia('(max-width:760px)').matches)return;
  document.querySelectorAll('.wk-chips .x-chips').forEach(function(w){var a=w.querySelectorAll('a');if(a.length<9)return;
    for(var i=6;i<a.length;i++)a[i].classList.add('chip-x');w.classList.add('chips-c');
    var b=document.createElement('button');b.type='button';b.className='chips-b';b.textContent='Toon alle '+a.length;b.addEventListener('click',function(){w.classList.remove('chips-c');b.remove()});w.appendChild(b)});
})();
'''
CSS = r'''
/* ds1 */
/* subnav: rustige tabbalk */
.tbn,.kkn{background:#fff;border-bottom:1px solid #e3ebe7}
.tbn .c{min-height:50px;gap:0}
.tbn-h{color:#0b3d2c;font-size:14px;font-weight:700;padding-right:18px;margin-right:18px;border-right:1px solid #dfe8e4}
.tbn-h .ic{display:none}
.tbn-l{gap:24px;mask-image:linear-gradient(90deg,#000 88%,transparent);-webkit-mask-image:linear-gradient(90deg,#000 88%,transparent)}
.tbn-l a,.kkn .tbn-l a{padding:15px 0;border-radius:0;background:none!important;color:#55645e;font-size:14.5px;font-weight:600;box-shadow:none;transition:color .2s,box-shadow .2s}
@media (hover:hover){.tbn-l a:hover{color:#0b3d2c;box-shadow:inset 0 -2px #cfdcd6}}
.tbn-l a[aria-current],.kkn .tbn-l a[aria-current]{color:#0b3d2c;background:none;box-shadow:inset 0 -3px #ffb800}
.tbn-l a:focus-visible{outline:2px solid #0b3d2c;outline-offset:-2px}
body.zk .tbn{background:#fff}body.zk .tbn-h{color:#0f2340}body.zk .tbn-l a[aria-current]{color:#0f2340}
@media (max-width:700px){.tbn-h{display:none}.tbn .c{min-height:46px}.tbn-l{gap:20px}.tbn-l a,.kkn .tbn-l a{padding:13px 0;font-size:14px}}
/* footer */
.f5{--f5-bg:#071d16;--f5-line:rgba(255,255,255,.12);background:var(--f5-bg);color:rgba(233,241,238,.74);font-size:15px;line-height:1.55;padding:56px 0 40px}
body.zk .f5{--f5-bg:#0d2038}body.zk .f5-btn--y{color:#0f2340!important}
.f5 h2{margin:0 0 14px;font:700 15px/1.3 var(--f-head,inherit);color:#fff;letter-spacing:0}
.f5 a{color:inherit;text-decoration:none}
@media (hover:hover){.f5 a:hover{color:#fff;text-decoration:underline;text-underline-offset:3px}}
.f5-top{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,440px);gap:28px 48px;align-items:center;padding-bottom:40px;border-bottom:1px solid var(--f5-line)}
.f5-logo img{width:170px;height:auto;display:block;margin-bottom:14px}
.f5-brand p{margin:0;max-width:420px}
.f5-help{padding:22px 24px;border-radius:16px;background:rgba(255,255,255,.05);border:1px solid var(--f5-line)}
.f5-q{display:flex;align-items:center;gap:10px;margin:0;color:#fff;font:700 19px/1.25 var(--f-head,inherit)}
.f5-s{margin:4px 0 16px}
.f5-b{display:flex;flex-wrap:wrap;gap:10px}
.f5-btn{display:inline-flex;align-items:center;gap:9px;padding:12px 18px;white-space:nowrap;border-radius:10px;border:1.5px solid rgba(255,255,255,.28);color:#fff!important;font-weight:700;text-decoration:none!important}
.f5-btn .ic{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2}
.f5-btn--y{background:#ffb800;border-color:#ffb800;color:#071d16!important}
.f5-btn:not(.f5-btn--y) .ic{fill:currentColor;stroke:none}
@media (hover:hover){.f5-btn:hover{border-color:#fff}.f5-btn--y:hover{background:#ffc933;border-color:#ffc933}}
.f5-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:32px 28px;padding:40px 0;border-bottom:1px solid var(--f5-line)}
.f5-g ul{list-style:none;margin:0;padding:0;display:grid;gap:9px}
.f5-wk{padding:32px 0;border-bottom:1px solid var(--f5-line)}
.f5-wk p{margin:0;display:flex;flex-wrap:wrap;gap:6px 22px}
.f5-wk .f5-am{margin-top:12px;font-size:14px}
.f5-am span{color:rgba(233,241,238,.5)}
.f5-land{margin-top:12px!important;font-size:14px;color:rgba(233,241,238,.55)}
.f5-ct{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px;padding:32px 0;border-bottom:1px solid var(--f5-line)}
.f5-ct address{font-style:normal;margin:0 0 8px}
.f5-ct p{margin:0 0 8px}
.f5-n{font-size:13.5px;color:rgba(233,241,238,.55)}
.f5-n a{text-decoration:underline;text-underline-offset:2px}
.f5-h{display:grid;grid-template-columns:auto auto;justify-content:start;gap:4px 18px;margin:0 0 10px}
.f5-h dt{color:#fff;font-weight:600}.f5-h dd{margin:0}
.f5 .f4-so{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}.f5 .f4-so a{display:inline-grid;place-items:center;width:38px;height:38px;border-radius:50%;border:1px solid var(--f5-line)}
.f5-now{display:flex;align-items:center;gap:8px;margin:0;font-size:14px}
.f5-bot{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:18px;padding-top:28px}
.f5-k{display:flex;gap:10px}
.f5-k img{height:34px;width:auto;border-radius:6px;background:#fff;padding:4px 8px;box-sizing:content-box}
.f5-lg{display:flex;flex-wrap:wrap;gap:8px 20px;margin:0;font-size:13.5px;color:rgba(233,241,238,.55)}
.f5-lg button{background:none;border:0;padding:0;font:inherit;color:inherit;cursor:pointer}
.f5-lg a:hover,.f5-lg button:hover{color:#fff}
@media (max-width:900px){.f5-top{grid-template-columns:1fr}.f5-g{grid-template-columns:1fr 1fr}.f5-ct{grid-template-columns:1fr 1fr}}
@media (max-width:560px){.f5{padding:44px 0 110px;font-size:14.5px}.f5-help{padding:18px}.f5-b .f5-btn{flex:1 1 auto;justify-content:center;padding:12px 14px}
 .f5-g{gap:28px 18px;padding:32px 0}.f5-ct{grid-template-columns:1fr;gap:22px}.f5-bot{flex-direction:column;align-items:flex-start}}
/* koppen niet midden in een woord afbreken */
main h1,main h2,h1,h2,h3,.hx2 h1,.kb h1{-webkit-hyphens:manual;hyphens:manual;overflow-wrap:break-word}
/* hoofdpagina */
.hh2-sto .hh2-in>img{max-height:620px;object-fit:cover;width:100%}
.hc-rv{display:flex;align-items:center;gap:8px;margin:18px 0 0;color:rgba(255,255,255,.85);font-size:14.5px;font-weight:600}
.hc-rv span{color:#ffb800;letter-spacing:2px}
@media (max-width:760px){
 .hc-big{font-size:clamp(21px,6vw,25px)!important;line-height:1.3!important}
 .hc-vw2{grid-template-columns:1fr!important;gap:0!important}
 .hc-vw2 li{display:grid!important;grid-template-columns:44px 1fr;column-gap:14px;align-items:start;padding:16px 0!important;border:0!important;border-bottom:1px solid #e6ece9!important;border-radius:0!important;background:none!important;box-shadow:none!important;min-height:0!important}
 .hc-vw2 li::before,.hc-vw2 li::after{display:none}
 .hc-vw2 .hc-vi{grid-row:span 2;margin:0!important}
 .hc-vw2 b{margin:0!important}.hc-vw2 p{margin:2px 0 0!important}
 .hc-pg{display:flex!important;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px!important;grid-template-rows:none!important;margin-right:-20px;padding-right:20px;padding-bottom:6px}
 .hc-pg .hc-pf{flex:0 0 78%;height:300px;scroll-snap-align:start;grid-row:auto!important;grid-column:auto!important}
 .hc-st{grid-template-columns:1fr 1fr!important;gap:22px 16px!important}
 .hc-st li{padding-top:14px!important}.hc-st span{font-size:26px!important;margin-bottom:8px!important}.hc-st b{font-size:17px!important}.hc-st p{font-size:14.5px}
 .hh2-sto .hh2-in>img{max-height:280px;width:100%;object-fit:cover}
 .chips-c .chip-x{display:none}
 .chips-b{padding:8px 14px;border-radius:999px;border:1.5px solid #0b3d2c;background:#fff;color:#0b3d2c;font-weight:700;cursor:pointer}
}
'''
if __name__ == '__main__':
    ph = os.path.join(R, 'vasch-site', 'vasch-site.php'); t = open(ph, encoding='utf-8').read()
    if "document.querySelector('footer.f4')" in t: open(ph, 'w', encoding='utf-8').write(t.replace("document.querySelector('footer.f4')", "document.querySelector('footer.f5,footer.f4')"))
    print('footer', footer()); print('footer zk', footer_zk()); print('home', home())
    j = os.path.join(A, 'site.js'); s = open(j, encoding='utf-8').read()
    if 'Lange lijsten met links' not in s: open(j, 'a', encoding='utf-8').write(JS)
    cp = os.path.join(A, 'style.css'); st = open(cp, encoding='utf-8').read()
    if '/* ds1 */' in st:
        i = st.index('\n/* ds1 */'); k = st.find('\n/* ', i + 5)
        # ds1 bevat zelf commentaar; knip tot het volgende blok dat met een bekende marker begint
        k = min([x for x in [st.find('\n/* ' + mk + ' */', i + 5) for mk in ('qa2', 'ds2')] if x > 0] or [len(st)])
        st = st[:i] + st[k:]
    open(cp, 'w', encoding='utf-8').write(st + CSS); print('css ok')
