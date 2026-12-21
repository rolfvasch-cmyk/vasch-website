"""Concept 'strakker' (21 dec): ontwerp-polish als schakelbare laag html.v2, zodat Rolf live kan vergelijken.
Aan: vasch.nl/?v2 (onthouden), uit: vasch.nl/?v1. Geen invloed op SEO (alleen CSS, standaard uit).
Gebaseerd op design-audit: 10 verschillende hoekafrondingen, 2 containerbreedtes (linkerrand verspringt 36px
tussen secties), 8 schaduwen, wisselende sectie-afstanden (40-120px), 5 grijstinten voor lopende tekst.
Idempotent."""
import os, re
B = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'assets')
CSS = r'''
/* strakv2 */
/* 1. één container: elke sectie begint op dezelfde lijn */
html.v2{--container:1280px}
html.v2 .c{max-width:1280px}
html.v2 .lo-faq .c{max-width:1280px}
/* 2. één ritme voor secties */
html.v2 .x-sec,html.v2 .hc-sec{padding-top:clamp(56px,6.4vw,92px);padding-bottom:clamp(56px,6.4vw,92px)}
html.v2 .hc-sec.hc-br{padding-top:40px;padding-bottom:40px}
/* 3. één hoekafronding: kaarten 16px, kleine elementen 10px, knoppen 10px */
html.v2 :is(.pj,.x-card,.rv-c,.mrk-c,.vck-in,.lo-tile,.tbx-sz,.tbt-card,.lfv-call,.lfv-c,.lfv-p,.lfv-al-f,.vw-sh,.vw-wr,.vw-dc,.vw-ck,.c3-card,.hc-cb,.hc-dc,.hc-pf,.of-tile,.wkm-map,.wkm-card,.tb2-brand,.tb2-chip,.x-strip,.lfv-note,.lfv-kz,.dd2){border-radius:16px}
html.v2 main :is(figure,article) {border-radius:16px}
html.v2 main details{border-radius:12px}
html.v2 :is(.btn,.x-btn,.hc-btn,a[class*="btn"]){border-radius:10px}
/* 4. één kaartstijl: dunne rand + zachte schaduw, zelfde hover */
html.v2 :is(.x-card,.c3-card,.lo-tile,.tbt-card,.mrk-c,.vck-in,.of-tile,.hc-cb){border:1px solid #e3eae6;box-shadow:0 1px 2px rgba(14,29,23,.04),0 8px 24px rgba(14,29,23,.05)}
html.v2 :is(a.x-card,a.c3-card,a.lo-tile,a.tbt-card):hover{transform:translateY(-2px);box-shadow:0 2px 4px rgba(14,29,23,.05),0 14px 32px rgba(14,29,23,.09)}
html.v2 :is(.hc-dc,.hc-pf,.pj){box-shadow:0 10px 30px rgba(14,29,23,.12)}
html.v2 :is(.hc-dc,.hc-pf,.pj) img{transition:transform .5s cubic-bezier(.2,.7,.2,1)}
html.v2 :is(.hc-dc,.hc-pf,.pj):hover img{transform:scale(1.04)}
/* 5. tekst: twee grijstinten, iets groter en rustiger */
html.v2 main :is(small,.x-card p,.c3-card p,.hc-dc small,.lo-tile small){color:#5a6964}
html.v2 main :is(.x-card,.c3-card,.lo-tile,.tbt-card) p{font-size:15.5px;line-height:1.6}
html.v2 main h2{letter-spacing:-.025em}
/* 6. merken: rustige balk met scheidingslijnen i.p.v. losse grijze woorden */
html.v2 .hc-br .c{justify-content:space-between}
html.v2 .hc-br ul{gap:0}
html.v2 .hc-br li{font-size:16px;color:#7d8a85;padding:0 22px;border-left:1px solid #dfe6e2}
html.v2 .hc-br li:first-child{border-left:0;padding-left:0}
/* 7. mobiel: diensten en projecten twee naast elkaar, minder scrollen */
@media (max-width:640px){
  html.v2 .hc-dg{grid-template-columns:1fr 1fr;gap:10px}
  html.v2 .hc-dc{min-height:0;aspect-ratio:3/4}
  html.v2 .hc-dc .hc-dc-t b{font-size:14.5px;line-height:1.2}
  html.v2 .hc-dc .hc-dc-t small{display:none}
  html.v2 .hc-dc .hc-dc-n{display:none}
  html.v2 .hc-dc .hc-dc-a{display:none}
  html.v2 .hc-dc .hc-dc-t{left:12px;right:12px;bottom:12px;padding:0}
  html.v2 .hc-dc .hc-dc-t b{hyphens:auto;overflow-wrap:anywhere}
  html.v2 .hc-br li{padding:0 14px;font-size:14px}
  html.v2 .hc-cert{gap:8px!important}
  html.v2 .hc-cert>span{flex-basis:100%}
  html.v2 .hc-cert .hc-cb{padding:8px 12px!important}
  html.v2 .hc-cert img{max-height:24px;width:auto}
  html.v2 .hc-big{font-size:24px!important;line-height:1.25!important}
}
'''
JS = ("\n/* v2toggle */\n(function(){try{var q=location.search;if(/[?&]v2\\b/.test(q))localStorage.setItem('vasch_v2','1');"
      "if(/[?&]v1\\b/.test(q))localStorage.removeItem('vasch_v2');if(localStorage.getItem('vasch_v2'))document.documentElement.classList.add('v2')}catch(e){}})();\n/* /v2toggle */\n")
p = os.path.join(B, 'style.css'); c = open(p, encoding='utf-8').read()
c = re.sub(r'\n/\* strakv2 \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', c, flags=re.S)
open(p, 'w', encoding='utf-8').write(c.rstrip() + '\n' + CSS)
p = os.path.join(B, 'site.js'); s = open(p, encoding='utf-8').read()
s = re.sub(r'\n/\* v2toggle \*/.*?/\* /v2toggle \*/\n', '', s, flags=re.S)
open(p, 'w', encoding='utf-8').write(JS + s)
print('strak v2 ok')
