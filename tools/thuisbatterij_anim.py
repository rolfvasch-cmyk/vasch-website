"""Bewegende thuisbatterij-scene (dag -> batterij vol -> avond -> batterij levert) voor
/thuisbatterij/ hero en het thuisbatterijblok op de homepage. Idempotent."""
import os, re
os.chdir('/home/claude/vasch-website/vasch-site')

def panels():
    out = []
    i = 0
    for y, h in ((176, 30), (211, 32)):
        for c in range(5):
            x = 224 + c * 35
            out.append(f'<g class="tba-pv" style="--i:{i}"><rect x="{x}" y="{y}" width="32" height="{h}" rx="2"/>'
                       f'<path d="M{x+16} {y+1}V{y+h-1}M{x+1} {y+h//2}H{x+31}"/></g>')
            i += 1
    return ''.join(out)

STARS = [(40, 40), (120, 70), (210, 30), (300, 58), (380, 24), (450, 64), (590, 40), (610, 120), (160, 130), (560, 160), (30, 150), (340, 110)]

def svg():
    stars = ''.join(f'<circle cx="{x}" cy="{y}" r="{1.6 if k % 3 else 2.2}" style="--i:{k % 4}"/>' for k, (x, y) in enumerate(STARS))
    rays = ''.join(f'<path d="M0 -40V-52" transform="rotate({a})"/>' for a in range(0, 360, 30))
    return f'''<svg class="tba" data-tba viewBox="0 0 640 480" role="img" aria-label="Animatie: overdag laden de zonnepanelen de thuisbatterij op, als de batterij vol is gaat de rest naar het net en 's avonds gebruikt het huis de opgeslagen stroom">
<defs>
<linearGradient id="tba-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5aaed6"/><stop offset=".75" stop-color="#bfe4dc"/></linearGradient>
<radialGradient id="tba-sg"><stop offset="0" stop-color="#ffe27a" stop-opacity=".9"/><stop offset=".45" stop-color="#ffd23f" stop-opacity=".35"/><stop offset="1" stop-color="#ffd23f" stop-opacity="0"/></radialGradient>
<radialGradient id="tba-wg"><stop offset="0" stop-color="#ffd98a" stop-opacity=".75"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>
<linearGradient id="tba-lv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7cf5b8"/><stop offset="1" stop-color="#1fa36a"/></linearGradient>
<linearGradient id="tba-sh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".7"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="tba-cp"><rect x="224" y="176" width="172" height="67"/></clipPath>
<filter id="tba-gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3.5"/></filter>
</defs>
<rect class="tba-sky" width="640" height="480"/>
<g class="tba-sun lp"><circle r="78" fill="url(#tba-sg)"/><g class="tba-rays">{rays}</g><circle class="tba-sc" r="26"/></g>
<g class="tba-cl"><path class="tba-cl1" d="M468 92a18 18 0 0 1 34-8 14 14 0 0 1 24 10 12 12 0 0 1-2 24h-52a13 13 0 0 1-4-26z"/><path class="tba-cl2" d="M96 128a14 14 0 0 1 27-6 11 11 0 0 1 19 8 9 9 0 0 1-2 19h-42a10 10 0 0 1-2-21z"/></g>
<path class="tba-hill" d="M0 352Q120 300 250 336T470 322Q570 312 640 336V480H0Z"/>
<path class="tba-gr" d="M0 400H640V480H0Z"/>
<g class="tba-py"><path d="M58 400 70 196 82 400M61 350H79M64 300H76M66 252H74M44 226H96M50 210H90M61 350 76 300M79 350 64 300M64 300 74 252M76 300 66 252"/><path class="tba-ins" d="M46 226v6M94 226v6M52 210v6M88 210v6"/></g>
<g class="tba-wire"><path d="M216 200C150 200 112 214 94 230"/><path d="M402 200C446 200 488 220 488 266"/><path d="M458 350C440 350 428 336 415 330M458 372H235V336"/></g>
<g class="tba-house">
<rect class="tba-wl" x="180" y="250" width="260" height="150"/>
<path class="tba-rf" d="M160 252H460L400 165H220Z"/>
<g class="tba-pvs">{panels()}</g>
<g clip-path="url(#tba-cp)"><rect class="tba-shine lp" x="-60" y="160" width="60" height="100" fill="url(#tba-sh)" transform="skewX(-20)"/></g>
<rect class="tba-wn" x="205" y="280" width="60" height="55" rx="3"/><rect class="tba-wn" x="355" y="280" width="60" height="55" rx="3"/>
<path class="tba-wf" d="M235 280V335M205 307H265M385 280V335M355 307H415"/>
<rect class="tba-dr" x="290" y="318" width="40" height="82" rx="3"/><circle cx="322" cy="362" r="2.5" fill="#f2b200"/>
</g>
<g class="tba-bat"><rect class="tba-bb" x="458" y="272" width="60" height="128" rx="10"/><rect class="tba-bd" x="472" y="286" width="32" height="100" rx="6"/><rect class="tba-cap" x="478" y="266" width="20" height="8" rx="2"/></g>
<rect class="tba-night lp" width="640" height="480"/>
<g class="tba-stars lp">{stars}</g>
<path class="tba-moon lp" d="M548 66a22 22 0 1 0 22 30 17 17 0 1 1-22-30z"/>
<g class="tba-win lp"><ellipse cx="235" cy="308" rx="70" ry="50" fill="url(#tba-wg)"/><ellipse cx="385" cy="308" rx="70" ry="50" fill="url(#tba-wg)"/><rect x="205" y="280" width="60" height="55" rx="3"/><rect x="355" y="280" width="60" height="55" rx="3"/><path d="M235 280V335M205 307H265M385 280V335M355 307H415"/></g>
<rect class="tba-lvl lp" x="476" y="290" width="24" height="92" rx="4"/>
<path class="tba-chg lp" d="M491 322l-9 15h7l-5 15 13-19h-8l5-11z"/>
<g class="tba-f tba-f1 lp"><path class="g" d="M402 200C446 200 488 220 488 266"/><path d="M402 200C446 200 488 220 488 266"/></g>
<g class="tba-f tba-f2 lp"><path class="g" d="M216 200C150 200 112 214 94 230"/><path d="M216 200C150 200 112 214 94 230"/></g>
<g class="tba-f tba-f3 lp"><path class="g" d="M458 350C440 350 428 336 415 330M458 372H235V336"/><path d="M458 350C440 350 428 336 415 330M458 372H235V336"/></g>
<g class="tba-pct"><rect x="456" y="232" width="64" height="26" rx="13"/><text x="488" y="250" text-anchor="middle" data-tba-pct>80%</text></g>
<text class="tba-lb" x="70" y="422" text-anchor="middle">Net</text><text class="tba-lb" x="488" y="422" text-anchor="middle">Thuisbatterij</text>
<g class="tba-tag tba-t1 lp"><rect x="96" y="432" width="448" height="40" rx="20"/><circle cx="122" cy="452" r="6"/><text x="138" y="459">Overdag: zonnestroom laadt de batterij</text></g>
<g class="tba-tag tba-t2 lp"><rect x="96" y="432" width="448" height="40" rx="20"/><circle cx="122" cy="452" r="6"/><text x="138" y="459">Batterij vol: de rest gaat naar het net</text></g>
<g class="tba-tag tba-t3 lp"><rect x="96" y="432" width="448" height="40" rx="20"/><circle cx="122" cy="452" r="6"/><text x="138" y="459">'s Avonds: u gebruikt uw eigen stroom</text></g>
</svg>'''

CSS = r'''/* ===== Thuisbatterij-animatie (tba) ===== */
.tba{display:block;width:100%;height:auto;font-family:var(--f-body);--P:16s;--D:-.6s}
.tba .lp{animation-duration:var(--P);animation-delay:var(--D);animation-iteration-count:infinite;animation-timing-function:linear;animation-fill-mode:both}
.tba-sky{fill:url(#tba-sky)}
.tba-sc{fill:#ffd23f}
.tba-rays path{stroke:#ffd23f;stroke-width:4;stroke-linecap:round}
.tba-rays{animation:tbaSpin 24s linear infinite}
.tba-sun{opacity:0;animation-name:tbaSun}
.tba-cl path{fill:#fff;opacity:.9}
.tba-cl1{animation:tbaDrift 22s ease-in-out infinite alternate}.tba-cl2{animation:tbaDrift 28s ease-in-out -6s infinite alternate}
.tba-hill{fill:#4f9a74}.tba-gr{fill:#2f7352}
.tba-py path{fill:none;stroke:#28463c;stroke-width:3;stroke-linejoin:round;stroke-linecap:round}.tba-py .tba-ins{stroke:#e8efe9}
.tba-wire path{fill:none;stroke:#28463c;stroke-width:2.5;opacity:.55;stroke-linecap:round}
.tba-house{animation:tbaRise .9s cubic-bezier(.2,.7,.2,1) both}
.tba-wl{fill:#f4f1ea;stroke:#0e2a21;stroke-width:3}
.tba-rf{fill:#25343b;stroke:#0e2a21;stroke-width:3;stroke-linejoin:round}
.tba-pv rect{fill:#1b4a78;stroke:#9fc3e6;stroke-width:1.2}.tba-pv path{stroke:#9fc3e6;stroke-width:.8;opacity:.55}
.tba-pv{transform-box:fill-box;transform-origin:center;animation:tbaPop .45s cubic-bezier(.2,.8,.3,1.3) both;animation-delay:calc(.35s + var(--i)*.05s)}
.tba-shine{opacity:0;animation-name:tbaShine}
.tba-wn{fill:#9fc3d8;stroke:#0e2a21;stroke-width:3}.tba-wf{stroke:#0e2a21;stroke-width:3;fill:none}
.tba-dr{fill:#0e2a21}
.tba-bat{animation:tbaIn .8s cubic-bezier(.2,.7,.2,1) .5s both}
.tba-bb{fill:#eef2ef;stroke:#0e2a21;stroke-width:3}.tba-cap{fill:#0e2a21}.tba-bd{fill:#0e2a21}
.tba-night{fill:#03130e;opacity:0;animation-name:tbaNight}
.tba-stars circle{fill:#fff}.tba-stars{opacity:0;animation-name:tbaStars}
.tba-moon{fill:#f3efd8;opacity:0;animation-name:tbaStars}
.tba-win{opacity:0;animation-name:tbaWin}.tba-win rect{fill:#ffd98a}.tba-win path{stroke:#7a5a1a;stroke-width:3;fill:none}
.tba-lvl{fill:url(#tba-lv);transform-box:fill-box;transform-origin:50% 100%;transform:scaleY(.8);animation-name:tbaLvl}
.tba-chg{fill:#0e2a21;opacity:0;animation-name:tbaF1}
.tba-f{opacity:0}
.tba-f path{fill:none;stroke-linecap:round;stroke-linejoin:round;stroke-width:5;stroke-dasharray:3 15;animation:tbaDash .6s linear infinite}
.tba-f path.g{stroke-width:11;filter:url(#tba-gl);opacity:.75}
.tba-f1 path,.tba-f2 path{stroke:#ffd23f}.tba-f3 path{stroke:#5ef0a8}
.tba-f1{animation-name:tbaF1}.tba-f2{animation-name:tbaF2}.tba-f3{animation-name:tbaF3}
.tba-pct rect{fill:#0e2a21;stroke:#5ef0a8;stroke-width:1.5}.tba-pct text{fill:#fff;font-size:15px;font-weight:800}
.tba-lb{fill:#fff;font-size:16px;font-weight:700;paint-order:stroke;stroke:#0e2a21;stroke-width:3px}
.tba-tag{opacity:0}.tba-tag rect{fill:rgba(7,29,22,.9);stroke:rgba(255,214,90,.6);stroke-width:1.2}.tba-tag circle{fill:#ffd23f}.tba-t3 circle{fill:#5ef0a8}
.tba-tag text{fill:#fff;font-size:19px;font-weight:700}
.tba-t1{animation-name:tbaT1}.tba-t2{animation-name:tbaT2}.tba-t3{animation-name:tbaT3}
.tba.js:not(.go) *{animation-play-state:paused!important}
@keyframes tbaSpin{to{transform:rotate(360deg)}}
@keyframes tbaDrift{to{transform:translateX(60px)}}
@keyframes tbaRise{from{opacity:0;transform:translateY(26px)}}
@keyframes tbaIn{from{opacity:0;transform:translateX(40px)}}
@keyframes tbaPop{from{opacity:0;transform:scale(.4)}}
@keyframes tbaDash{to{stroke-dashoffset:-16}}
@keyframes tbaSun{0%{opacity:0;transform:translate(40px,330px)}5%{opacity:1;transform:translate(70px,230px)}16%{transform:translate(140px,130px)}28%{transform:translate(250px,82px)}40%{transform:translate(370px,92px)}47%{opacity:1;transform:translate(440px,180px)}53%{opacity:0;transform:translate(480px,300px)}100%{opacity:0;transform:translate(40px,330px)}}
@keyframes tbaShine{0%,12%{opacity:0;transform:skewX(-20deg) translateX(0)}14%{opacity:1}30%{opacity:1;transform:skewX(-20deg) translateX(560px)}31%,100%{opacity:0;transform:skewX(-20deg) translateX(560px)}}
@keyframes tbaNight{0%{opacity:.5}6%,42%{opacity:0}53%,87%{opacity:.72}97%,100%{opacity:.5}}
@keyframes tbaStars{0%,46%{opacity:0}55%,86%{opacity:1}95%,100%{opacity:0}}
@keyframes tbaWin{0%,47%{opacity:0}54%,87%{opacity:1}94%,100%{opacity:0}}
@keyframes tbaLvl{0%,7%{transform:scaleY(.12)}38%,53%{transform:scaleY(1)}88%{transform:scaleY(.18)}100%{transform:scaleY(.12)}}
@keyframes tbaF1{0%,6%{opacity:0}8%,36%{opacity:1}38%,100%{opacity:0}}
@keyframes tbaF2{0%,37%{opacity:0}39%,46%{opacity:1}48%,100%{opacity:0}}
@keyframes tbaF3{0%,52%{opacity:0}55%,86%{opacity:1}88%,100%{opacity:0}}
@keyframes tbaT1{0%,6%{opacity:0}8%,36%{opacity:1}38%,100%{opacity:0}}
@keyframes tbaT2{0%,37%{opacity:0}39%,46%{opacity:1}48%,100%{opacity:0}}
@keyframes tbaT3{0%,52%{opacity:0}55%,86%{opacity:1}88%,100%{opacity:0}}
@media (prefers-reduced-motion:reduce){.tba *{animation:none!important}.tba-sun{opacity:1;transform:translate(250px,82px)}.tba-f1,.tba-t1,.tba-chg{opacity:1}.tba-n .tba-sun,.tba-n .tba-f1,.tba-n .tba-t1,.tba-n .tba-chg{opacity:0}.tba-n .tba-night{opacity:.72}.tba-n .tba-stars,.tba-n .tba-moon,.tba-n .tba-win,.tba-n .tba-f3,.tba-n .tba-t3{opacity:1}.tba-n .tba-lvl{transform:scaleY(.4)}}
.x-img--tba{position:relative;background:#0b241c;border-radius:24px;overflow:hidden;aspect-ratio:auto;box-shadow:0 24px 50px rgba(8,36,30,.16)}
.tbh-img--anim{aspect-ratio:auto;max-height:none;background:#0b241c}
.tbh-img--anim .tbh-badge{top:14px;bottom:auto;left:14px}
.h2-bat{color:#f2b200;margin-right:-2px}
@media (min-width:1281px) and (max-width:1520px){.hd.h2 .h2-a{padding:9px 8px;font-size:15px}.hd.h2 .h2-nav{margin-left:8px;gap:0}.hd.h2 .h2-sec a{padding:4px 8px;font-size:14px}}
@media (min-width:1281px) and (max-width:1420px){.hd.h2 .h2-sec a[href$="/werkwijze/"]{display:none}}.h2-bat rect,.h2-bat path{fill:none;stroke:currentColor;stroke-width:2;stroke-linejoin:round;stroke-linecap:round}
.tba-ctl{display:flex;justify-content:center;gap:8px;padding:10px 12px 14px;background:#0b241c}
.tba-ctl button{display:inline-flex;align-items:center;gap:7px;font:inherit;font-size:14.5px;font-weight:700;color:#cfe0d8;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:8px 16px;min-height:40px;cursor:pointer;transition:background .2s,color .2s,border-color .2s}
.tba-ctl button svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round}
.tba-ctl button[aria-pressed=true]{background:#f2b200;border-color:#f2b200;color:#0b2c22}
.tba-ctl button:focus-visible{outline:3px solid #fff;outline-offset:2px}
/* ===== /tba ===== */'''

JS = r'''/* tba */(function(){var S=document.querySelectorAll('[data-tba]');if(!S.length)return;var rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
S.forEach(function(s){s.classList.add('js');var L=s.querySelector('.tba-lvl'),T=s.querySelector('[data-tba-pct]'),N=s.querySelector('.tba-night'),W=s.parentNode,B=[].slice.call(W.querySelectorAll('[data-tba-m]')),on=false,raf=0,ph=null;
B.forEach(function(b){b.addEventListener('click',function(){var f=parseFloat(b.getAttribute('data-tba-m'));s.classList.add('go');if(rm){s.classList.toggle('tba-n',f>.3);T.textContent=f>.3?'40%':'80%';B.forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});return}if(s.getAnimations){s.getAnimations({subtree:true}).forEach(function(a){var e=a.effect&&a.effect.target;if(e&&e.classList&&e.classList.contains('lp'))a.currentTime=-600+f*16000})}if(!on){on=true;tick()}})});
function tick(){var m=getComputedStyle(L).transform,v=.8;if(m&&m!=='none'){var a=m.match(/matrix\(([^)]+)\)/);if(a)v=parseFloat(a[1].split(',')[3])}T.textContent=Math.round(Math.max(0,Math.min(1,v))*100)+'%';var n=parseFloat(getComputedStyle(N).opacity)>.3;if(n!==ph){ph=n;B.forEach(function(b,k){b.setAttribute('aria-pressed',String((k===1)===n))})}if(on)raf=requestAnimationFrame(tick)}
if(rm||!('IntersectionObserver' in window)){s.classList.add('go');if(!rm){on=true;tick()}return}
new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting){s.classList.add('go');if(!on){on=true;tick()}}else{s.classList.remove('go');on=false;cancelAnimationFrame(raf)}})},{threshold:.25}).observe(s)})})();
/* /tba */'''

SUN='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></svg>'
MOON='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></svg>'
def ctl():
    return ('<div class="tba-ctl" role="group" aria-label="Bekijk de batterij met of zonder zon">'
            f'<button type="button" data-tba-m="0.08" aria-pressed="true">{SUN}Met zon</button>'
            f'<button type="button" data-tba-m="0.53" aria-pressed="false">{MOON}Zonder zon</button></div>')
def block():
    return svg() + ctl()

def put_css():
    p = 'assets/style.css'; s = open(p).read()
    s = re.sub(r'\n?/\* ===== Thuisbatterij-animatie \(tba\) ===== \*/.*?/\* ===== /tba ===== \*/', '', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n' + CSS + '\n')

def put_js():
    p = 'assets/site.js'; s = open(p).read()
    s = re.sub(r'\n?/\* tba \*/.*?/\* /tba \*/', '', s, flags=re.S)
    open(p, 'w').write(s.rstrip('\n') + '\n' + JS + '\n')

def put_hub():
    p = 'content/thuisbatterij.html'; s = open(p).read()
    i = s.find('<section class="x-hero">'); j = s.find('</section>', i)
    h = s[i:j]
    h2 = re.sub(r'<div class="x-img[^"]*">.*?</div> </div>$', '<div class="x-img x-img--tba">' + block() + '</div> </div>', h, flags=re.S)
    if h2 == h:
        h2 = re.sub(r'<div class="x-img[^"]*">.*</div>(\s*</div>\s*)$', lambda m: '<div class="x-img x-img--tba">' + block() + '</div>' + m.group(1), h, flags=re.S)
    assert h2 != h or 'data-tba' in h, 'hub hero niet vervangen'
    open(p, 'w').write(s[:i] + h2 + s[j:])

def put_home():
    p = 'content/index.html'; s = open(p).read()
    s, n = re.subn(r'<div class="tbh-img[^"]*">.*?(<span class="tbh-badge" data-salderen>[^<]*</span>)</div>',
                   lambda m: '<div class="tbh-img tbh-img--anim">' + block() + m.group(1) + '</div>', s, count=1, flags=re.S)
    assert n == 1
    # thuisbatterijblok + merkenslider direct onder de hero
    i = s.find('<section class="x-sec tbh">'); j = s.find('</section>', s.find('<section class="x-sec mrk" data-mrk>')) + len('</section>')
    blk = s[i:j]; s = s[:i].rstrip() + '\n' + s[j:].lstrip()
    h = s.find('</section>', s.find('<section class="hh">')) + len('</section>')
    if s.find('<section class="x-sec tbh">') == -1:
        s = s[:h] + '\n' + blk + '\n' + s[h:].lstrip('\n')
    open(p, 'w').write(s)

if __name__ == '__main__':
    put_css(); put_js(); put_hub(); put_home(); print('tba ok')
