"""Reviewblok + merken homepage, versie 3 (Rolf 23 dec 06:40: merken als slider, Google-paneel matig, reviews automatisch).
Kopregel met cijfer, reviewkaarten als slider (kaarten komen automatisch uit Google via <!--RVK--> in PHP), merkenband die beweegt.
Idempotent; backup tools/backup/index_voor_rv2.html"""
import os, re, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); S = os.path.join(R, 'vasch-site')
p = os.path.join(S, 'content', 'index.html'); h = open(p, encoding='utf-8').read()
b = os.path.join(R, 'tools', 'backup', 'index_voor_rv2.html')
if not os.path.exists(b): shutil.copy(p, b)
G = 'https://g.page/r/CUSOZhNLhjOJEBE'
REV = [('Roland van der Poel', 'RP', 'Nieuwe meterkast geplaatst en nieuwe groep. Vakmanschap en zeer betrouwbaar.'),
       ('Xavier', 'X', 'Meterkast laten plaatsen, reageert snel en komt zijn afspraken na.'),
       ('Valerie Jehee', 'VJ', 'Wat fijn dat er snel hulp kwam. Fijn in de omgang en snelle communicatie.')]
BR = [('ABB', 'groepenkasten'), ('Schneider Electric', 'schakelmateriaal'), ('Sigenergy', 'thuisbatterijen'), ('Enphase', 'omvormers'),
      ('KSTAR', 'thuisbatterijen'), ('Solis', 'omvormers'), ('Dyness', 'thuisbatterijen'), ('Pylontech', 'thuisbatterijen')]
cards = ''.join(f'<figure class="rv2-c"><span class="rv2-st" role="img" aria-label="5 van 5 sterren">★★★★★</span><blockquote><p>{t}</p></blockquote>'
                f'<figcaption><span class="rv2-av" aria-hidden="true">{ini}</span><span><b>{n}</b></span></figcaption></figure>' for n, ini, t in REV)
li = ''.join(f'<li><b>{n}</b><small>{c}</small></li>' for n, c in BR)
new = ('<section class="nw-s nw-quote rv2">\n <div class="nw-c">\n'
       f'  <div class="rv2-top"><h2>Wat klanten zeggen</h2><a class="rv2-sum" href="{G}" target="_blank" rel="noopener"><b>{{{{RV_S}}}}</b>'
       '<span><span class="rv2-st" aria-hidden="true">★★★★★</span><small>{{RV_N}} reviews op Google</small></span></a></div>\n'
       f'  <div class="rv2-cs" tabindex="0" role="region" aria-label="Reviews van klanten"><!--RVK-->{cards}<!--/RVK--></div>\n'
       '  <div class="rv2-ft"><p class="rv2-src">Reviews via Google Maps</p><div class="rv2-nav" hidden><button type="button" class="rv2-pr" aria-label="Vorige reviews">'
       '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button><button type="button" class="rv2-nx" aria-label="Volgende reviews">'
       '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button></div></div>\n'
       ' </div>\n'
       f' <div class="rv2-br"><p class="rv2-brl">Merken die wij installeren</p><div class="rv2-mq"><ul>{li}</ul><ul aria-hidden="true">{li}</ul></div></div>\n'
       '</section>')
i = h.find('<section class="nw-s nw-quote'); j = h.find('</section>', i) + 10
assert i > 0
h = h[:i] + new + h[j:]
open(p, 'w', encoding='utf-8').write(h)
css = os.path.join(S, 'assets', 'style.css'); s = open(css, encoding='utf-8').read()
s = re.sub(r'/\* rv2 \*/.*?/\* rv2-end \*/\n?', '', s, flags=re.S)
s += """/* rv2 */
.rv2{padding-bottom:0!important}
.rv2-top{display:flex;align-items:flex-end;justify-content:space-between;gap:18px 32px;flex-wrap:wrap;margin-bottom:28px}
.rv2 .rv2-top h2{margin:0}
.rv2-sum{display:inline-flex;align-items:center;gap:14px;padding:10px 18px 10px 16px;border:1px solid #dfe5e1;border-radius:14px;background:#fff;color:var(--nw-ink);text-decoration:none;transition:border-color .15s}
.rv2-sum:hover{border-color:var(--nw-ink)}
.rv2-sum b{font-size:38px;line-height:1;font-stretch:125%;font-weight:800;letter-spacing:-.03em}
.rv2-st{display:block;color:#e0a200;letter-spacing:2px;font-size:16px;line-height:1}
.rv2-sum small{display:block;margin-top:5px;font-size:13.5px;color:var(--nw-grijs);text-decoration:underline;text-decoration-color:var(--nw-geel);text-decoration-thickness:2px;text-underline-offset:3px}
.rv2-cs{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;scrollbar-width:none;padding:2px 2px 6px;margin:0 -2px}
.rv2-cs::-webkit-scrollbar{display:none}
.rv2-cs:focus-visible{outline:2px solid var(--nw-kast);outline-offset:4px;border-radius:18px}
.rv2-c{flex:0 0 calc((100% - 32px)/3);scroll-snap-align:start;margin:0;display:flex;flex-direction:column;gap:14px;padding:24px 24px 20px;background:#fff;border:1px solid #dfe5e1;border-radius:18px}
.rv2-c blockquote{margin:0;padding:0;border:0;flex:1}
.rv2-c p{margin:0;font-size:17.5px;line-height:1.55;color:var(--nw-ink)}
.rv2-c figcaption{display:flex;align-items:center;gap:12px;padding-top:14px;border-top:1px solid #eef2ef}
.rv2-av{flex:none;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:var(--nw-kast);color:#fff;font-weight:700;font-size:14px}
.rv2-c figcaption b{display:block;font-size:15px;line-height:1.25;color:var(--nw-ink)}
.rv2-c figcaption b a{color:inherit;text-decoration:none}
.rv2-c figcaption small{display:block;margin-top:2px;font-size:13px;color:var(--nw-grijs)}
.rv2-ft{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-top:14px;min-height:44px}
.rv2-src{margin:0;font-size:13px;color:var(--nw-grijs)}
.rv2-nav{display:flex;gap:8px}
.rv2-nav[hidden]{display:none}
.rv2-nav button{width:44px;height:44px;display:grid;place-items:center;border:1px solid #cfd8d3;border-radius:50%;background:#fff;color:var(--nw-ink);cursor:pointer;transition:background .15s,opacity .15s}
.rv2-nav button:hover{background:var(--nw-kalk)}
.rv2-nav button:disabled{opacity:.35;cursor:default}
.rv2-nav svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.rv2-br{margin-top:64px;padding:22px 0;border-top:1px solid #e3e8e5;border-bottom:1px solid #e3e8e5;background:var(--nw-kalk);display:flex;align-items:center;overflow:hidden}
.rv2-brl{flex:none;margin:0;padding:0 28px 0 var(--nw-gut);font-size:14px;font-weight:650;color:var(--nw-ink);white-space:nowrap;position:relative;z-index:1;background:var(--nw-kalk);box-shadow:16px 0 18px var(--nw-kalk)}
.rv2-mq{display:flex;width:max-content;animation:rvmq 38s linear infinite}
.rv2-br:hover .rv2-mq{animation-play-state:paused}
.rv2-mq ul{display:flex;align-items:baseline;gap:56px;list-style:none;margin:0;padding:0 56px 0 0}
.rv2-mq li{display:flex;align-items:baseline;gap:10px;white-space:nowrap}
.rv2-mq b{font-size:24px;font-stretch:118%;font-weight:760;letter-spacing:-.015em;color:#2b3a33}
.rv2-mq small{font-size:13px;color:var(--nw-grijs)}
@keyframes rvmq{to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.rv2-mq{animation:none;flex-wrap:wrap;width:auto}.rv2-mq ul[aria-hidden]{display:none}.rv2-mq ul{flex-wrap:wrap;gap:14px 32px}}
@media (max-width:900px){.rv2-c{flex-basis:84%}}
@media (max-width:760px){.rv2-top{margin-bottom:22px}.rv2-sum{width:100%;box-sizing:border-box}.rv2-c p{font-size:17px}.rv2-br{margin-top:44px;flex-direction:column;align-items:stretch;gap:12px;padding:18px 0}.rv2-brl{padding:0 20px;box-shadow:none}.rv2-mq b{font-size:20px}.rv2-mq ul{gap:36px;padding-right:36px}}
/* rv2-end */
"""
open(css, 'w', encoding='utf-8').write(s)
js = os.path.join(S, 'assets', 'site.js'); t = open(js, encoding='utf-8').read()
t = re.sub(r'/\* rv2 \*/.*?/\* rv2-end \*/\n?', '', t, flags=re.S)
t += """/* rv2 */
(function(){var C=document.querySelector('.rv2-cs');if(!C)return;var N=document.querySelector('.rv2-nav'),pr=N.querySelector('.rv2-pr'),nx=N.querySelector('.rv2-nx');
function st(){var m=C.scrollWidth-C.clientWidth;N.hidden=m<8;pr.disabled=C.scrollLeft<4;nx.disabled=C.scrollLeft>m-4}
function go(d){var c=C.querySelector('.rv2-c');C.scrollBy({left:d*(c?c.offsetWidth+16:300),behavior:'smooth'})}
pr.addEventListener('click',function(){go(-1)});nx.addEventListener('click',function(){go(1)});C.addEventListener('scroll',st,{passive:true});addEventListener('resize',st);st()})();
/* rv2-end */
"""
open(js, 'w', encoding='utf-8').write(t); print('ok')
