"""Homepage-kop: vloeiende overgang (14 dec, Rolf: 'overgang groen-wit moet netjes mee veranderen').
Bovenaan transparant, tijdens het scrollen over de donkere hero donkergroen (glas), pas wit zodra de hero onder de kop voorbij is.
Kleuren, logo en randen schuiven mee in 0,35 s. Idempotent."""
import os, re
R = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
OLD = 'function f(){h.classList.toggle("hdw",scrollY>40)}f();addEventListener("scroll",f,{passive:true});'
NEW = ('var hero=document.querySelector(".hc-hero"),q=0;function f(){q=0;var y=scrollY,past=hero?hero.getBoundingClientRect().bottom<=h.offsetHeight+1:y>40;'
       'h.classList.toggle("hdw",past);h.classList.toggle("dk",!past&&y>8)}f();addEventListener("scroll",function(){if(!q){q=1;requestAnimationFrame(f)}},{passive:true});addEventListener("resize",f);')
for p in [os.path.join(R, 'content', 'index.html'), os.path.join(R, '..', 'tools', 'home_concept.py')]:
    t = open(p, encoding='utf-8').read()
    if OLD in t: t = t.replace(OLD, NEW); open(p, 'w', encoding='utf-8').write(t)
CS = os.path.join(R, 'assets', 'style.css'); c = open(CS, encoding='utf-8').read()
c = re.sub(r'\n/\* hchdr \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', c, flags=re.S)
c = c.rstrip('\n') + '''
/* hchdr */.page-hc .hd.h2{transition:background-color .35s ease,border-color .35s ease,box-shadow .35s ease,backdrop-filter .35s ease}
.page-hc .hd.h2 .logo img,.page-hc .hd.h2 .h2-a,.page-hc .hd.h2 .h2-nav a,.page-hc .hd.h2 .h2-tel,.page-hc .hd.h2 .h2-tel span,.page-hc .hd.h2 .h2-tel .ic,.page-hc .hd.h2 .h2-burger,.page-hc .hd.h2 .h2-burger b,.page-hc .hd.h2 .h2-burger span,.page-hc .hd.h2 .h2-st2,.page-hc .hd.h2 .h2-a svg{transition:color .35s ease,background-color .35s ease,border-color .35s ease,filter .35s ease,stroke .35s ease}
.page-hc .hd.h2.dk{background:rgba(7,28,21,.92);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border-bottom-color:rgba(255,255,255,.08);box-shadow:0 10px 30px rgba(0,0,0,.18)}
@media (prefers-reduced-motion:reduce){.page-hc .hd.h2,.page-hc .hd.h2 *{transition:none!important}}
'''
open(CS, 'w', encoding='utf-8').write(c)
print('ok')
