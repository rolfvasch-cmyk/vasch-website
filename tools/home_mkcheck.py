# Voorpagina: blok 'Is uw meterkast nog in goede staat? Doe de check!' met eerste vraag, vervangt 'Wat zit er in uw meterkast?'
import os, re
R = os.path.dirname(os.path.abspath(__file__)) + '/../vasch-site'
H = R + '/content/index.html'; J = R + '/assets/keuzehulp.js'; C = R + '/assets/style.css'
s = open(H).read()
if 'mkh-sec' not in s:
    a = s.index('<section class="nw-s vmk-sec">'); b = s.index('</section>', a) + len('</section>')
    blk = ('<section class="nw-s mkh-sec" id="meterkast-check"><div class="nw-c mkh-g">\n'
           '<div class="mkh-t"><span class="mkh-ey">Gratis meterkast-check</span>\n'
           '<h2>Is uw meterkast nog in goede staat? Doe de check!</h2>\n'
           '<p class="mkh-lead">8 korte vragen, binnen 1 minuut advies. Gratis, en u hoeft niets los te schroeven: kijken is genoeg.</p>\n'
           '<div class="mkh-q"><b>Vraag 1: heeft u 1-fase of 3-fase?</b><small>Dat staat op de sticker van de meter: 230V is 1-fase, 3x230/400V is 3-fase.</small>\n'
           '<div class="mkh-o"><a class="mkh-b" href="{{U}}/meterkast-check/?fase=1" data-v="1">1-fase</a><a class="mkh-b" href="{{U}}/meterkast-check/?fase=3" data-v="3">3-fase</a><a class="mkh-b mkh-b2" href="{{U}}/meterkast-check/?fase=%3F" data-v="?">Weet ik niet</a></div></div>\n'
           '<a class="mkh-more" href="{{U}}/meterkast-check/">Eerst lezen hoe de check werkt</a></div>\n'
           '<a class="mkh-v" href="{{U}}/meterkast-check/?start=1" aria-label="Start de meterkast-check"><img src="{{T}}/img/meterkast-opbouw.webp" width="880" height="1123" alt="Meterkast-check: groepenkast, slimme meter en huisaansluitkast" loading="lazy"><span class="mkh-glow" aria-hidden="true"></span><span class="mkh-pin"><i aria-hidden="true"></i>Start de check</span></a>\n'
           '</div></section>')
    s = s[:a] + blk + s[b:]
    open(H, 'w').write(s)
j = open(J).read()
old = "      show(0);window.__khDirect=1}}catch(e){}"
if old in j:
    j = j.replace(old, "      var st=0;while(st<qs.length-1&&window.__khPre&&window.__khPre[qs[st].dataset.key]){delete window.__khPre[qs[st].dataset.key];st++}draw(A);show(st);window.__khDirect=1;\n      try{if(window.gtag&&U.get('fase')!==null)gtag('event','meterkast_check_start',{bron:'voorpagina',fase:U.get('fase')})}catch(e){}}}catch(e){}", 1)
    open(J, 'w').write(j)
c = open(C).read()
if '.mkh-sec{' not in c:
    css = '''
.mkh-sec{background:#0b241c;color:#fff;overflow:hidden}
.mkh-g{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:56px;align-items:center}
.mkh-ey{display:inline-block;font-size:13px;font-weight:700;color:#0b241c;background:#f2b134;border-radius:999px;padding:6px 12px;margin-bottom:16px}
.mkh-sec h2{color:#fff;font-size:clamp(32px,3.6vw,50px);line-height:1.06;letter-spacing:-.02em;margin:0 0 14px}
.mkh-lead{color:#cfe0d8;font-size:18px;line-height:1.55;margin:0 0 26px;max-width:540px}
.mkh-q{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:18px;padding:20px 22px;max-width:560px}
.mkh-q b{display:block;font-size:18px;color:#fff}
.mkh-q small{display:block;color:#a9c3b8;font-size:14px;margin:4px 0 14px}
.mkh-o{display:flex;flex-wrap:wrap;gap:10px}
.mkh-b{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 22px;border-radius:999px;background:#f2b134;color:#0b241c;font-weight:800;text-decoration:none;transition:transform .15s,background .15s}
.mkh-b:hover{background:#ffc552;transform:translateY(-1px)}
.mkh-b2{background:transparent;color:#fff;border:1.5px solid rgba(255,255,255,.4)}
.mkh-b2:hover{background:rgba(255,255,255,.08)}
.mkh-b:focus-visible,.mkh-v:focus-visible{outline:3px solid #f2b134;outline-offset:3px}
.mkh-more{display:inline-block;margin-top:16px;color:#cfe0d8;font-size:15px;text-decoration:underline;text-underline-offset:3px}
.mkh-v{position:relative;display:block;justify-self:center;border-radius:20px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.45);max-width:440px;width:100%}
.mkh-v img{display:block;width:100%;height:auto}
.mkh-glow{position:absolute;left:85.7%;top:7.8%;width:34%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle,rgba(255,236,170,.75),rgba(255,236,170,0) 65%);animation:mkhglow 3.4s ease-in-out infinite;pointer-events:none}
@keyframes mkhglow{0%,100%{opacity:.55;transform:translate(-50%,-50%) scale(.92)}50%{opacity:1;transform:translate(-50%,-50%) scale(1.06)}}
.mkh-pin{position:absolute;left:50%;top:44%;transform:translate(-50%,-50%);display:inline-flex;align-items:center;gap:10px;background:#f2b134;color:#0b241c;font-weight:800;font-size:16px;padding:12px 18px 12px 14px;border-radius:999px;box-shadow:0 10px 24px rgba(0,0,0,.35);white-space:nowrap}
.mkh-pin i{position:relative;width:12px;height:12px;border-radius:50%;background:#0b241c}
.mkh-pin i::after{content:"";position:absolute;inset:-5px;border-radius:50%;border:2px solid #0b241c;animation:mkgp 1.8s ease-out infinite}
.mkh-v:hover .mkh-pin{background:#ffc552}
@media (max-width:900px){.mkh-g{grid-template-columns:1fr;gap:32px}.mkh-v{max-width:none;aspect-ratio:4/3.4}.mkh-v img{height:100%;object-fit:cover;object-position:50% 12%}.mkh-glow{display:none}.mkh-b{flex:1 1 30%;padding:0 12px}}
@media (prefers-reduced-motion:reduce){.mkh-glow,.mkh-pin i::after{animation:none}}
'''
    c = c.replace('/* excl-end */', css + '/* excl-end */', 1)
    open(C, 'w').write(c)
print('ok')
