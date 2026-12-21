"""Homepage-blok Veilig/Vakkundig/Duidelijk/Bereikbaar met bewegende iconen + mooiere keurmerkenbalk (Rolf 15 dec:
'deze symbolen bewegen niet, moet echt mooier'). Iconen tekenen zich bij in beeld komen, daarna kleine doorlopende
animaties (schild-glans, sleutel draait, regels schrijven, klok tikt). Zachte kaarten met hover. Respecteert
prefers-reduced-motion. Idempotent."""
import os, re
B = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
P = os.path.join(B, 'content', 'index.html'); CSSP = os.path.join(B, 'assets', 'style.css'); JS = os.path.join(B, 'assets', 'site.js')
SV = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">'
ICONS = [
 ('sh', SV + '<path class="d" pathLength="1" d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path class="d vw-ck" pathLength="1" d="m9 12 2 2 4-4"/></svg>'),
 ('wr', SV + '<g class="vw-wr"><path class="d" pathLength="1" d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/></g></svg>'),
 ('dc', SV + '<rect class="d" pathLength="1" x="4" y="3" width="16" height="18" rx="2"/><path class="d d2 vw-l1" pathLength="1" d="M8 8h8"/><path class="d d2 vw-l2" pathLength="1" d="M8 12h8"/><path class="d vw-l3" pathLength="1" d="M8 16h5"/></svg>'),
 ('ck', SV + '<circle class="d" pathLength="1" cx="12" cy="12" r="9"/><path class="vw-hm" d="M12 12V6.5"/><path class="vw-hh" d="M12 12l3 2"/><circle cx="12" cy="12" r=".9" class="vw-dot"/></svg>'),
]
h = open(P, encoding='utf-8').read()
i = h.find('<ul class="hc-vw'); j = h.find('</ul>', i)
blk = h[i:j]
blk = re.sub(r'<ul class="hc-vw[^"]*">', '<ul class="hc-vw hc-vw2">', blk, count=1)
lis = re.findall(r'<li>.*?</li>', blk, re.S) or re.findall(r'<li class="[^"]*">.*?</li>', blk, re.S)
new = '<ul class="hc-vw hc-vw2">'
for (k, svg), li in zip(ICONS, re.findall(r'<li[^>]*>(.*?)</li>', blk, re.S)):
    body = re.sub(r'<span class="hc-vi[^"]*">.*?</svg></span>', '', li, count=1, flags=re.S)
    new += f'<li class="vw-{k}"><span class="hc-vi">{svg}</span>{body}</li>'
h = h[:i] + new + h[j:]
# keurmerken in kaartjes
h = re.sub(r'<div class="hc-cert[^"]*"><span>Gecertificeerd</span>(.*?)</div>',
           lambda m: '<div class="hc-cert hc-cert2"><span>Gecertificeerd</span>' + re.sub(r'(<img[^>]*>)', r'<i class="hc-cb">\1</i>', re.sub(r'<i class="hc-cb">(<img[^>]*>)</i>', r'\1', m.group(1))) + '</div>', h, count=1, flags=re.S)
open(P, 'w', encoding='utf-8').write(h)

CSS = """
/* hcvw */
.hc-vw2{gap:16px!important;border:0!important}
.hc-vw2 li{position:relative;border:1px solid #e3ebe7!important;border-radius:20px;padding:28px 24px 26px!important;background:#fff;overflow:hidden;
  transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s,border-color .35s;opacity:0;transform:translateY(18px)}
.hc-vw2 li::before{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:linear-gradient(90deg,#f2b200,#7fd1a8);transform:scaleX(0);transform-origin:left;transition:transform .5s}
.hc-vw2 li::after{content:"";position:absolute;width:180px;height:180px;right:-70px;top:-70px;border-radius:50%;background:radial-gradient(circle,rgba(127,209,168,.18),transparent 70%);opacity:0;transition:opacity .4s}
.hc-vw2.in li{opacity:1;transform:none;transition:opacity .6s,transform .6s cubic-bezier(.2,.7,.2,1),box-shadow .35s,border-color .35s}
.hc-vw2.in li:nth-child(2){transition-delay:.12s}.hc-vw2.in li:nth-child(3){transition-delay:.24s}.hc-vw2.in li:nth-child(4){transition-delay:.36s}
.hc-vw2 li:hover{transform:translateY(-6px);box-shadow:0 22px 48px rgba(11,44,34,.12);border-color:#cfe6dc!important;transition-delay:0s}
.hc-vw2 li:hover::before{transform:scaleX(1)}.hc-vw2 li:hover::after{opacity:1}
.hc-vw2 .hc-vi{position:relative;width:60px!important;height:60px!important;border-radius:16px!important;background:linear-gradient(145deg,#14513f,#0b2c22)!important;
  display:grid!important;place-items:center;margin-bottom:22px;box-shadow:0 10px 24px rgba(11,44,34,.25);transition:transform .35s,background .35s}
.hc-vw2 .hc-vi::after{content:"";position:absolute;inset:-6px;border-radius:20px;border:2px solid rgba(242,178,0,.35);opacity:0}
.hc-vw2.in .hc-vi::after{animation:vwRing 2.8s ease-out 1.4s infinite}
.hc-vw2 li:hover .hc-vi{transform:rotate(-6deg) scale(1.06)}
.hc-vw2 .hc-vi .ic{width:28px!important;height:28px!important;color:#f2b200;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;overflow:visible}
.hc-vw2 .d{stroke-dasharray:1;stroke-dashoffset:1}
.hc-vw2.in .d{animation:vwDraw 1.1s cubic-bezier(.6,.1,.2,1) forwards}
.hc-vw2.in li:nth-child(2) .d{animation-delay:.15s}.hc-vw2.in li:nth-child(3) .d{animation-delay:.3s}.hc-vw2.in li:nth-child(4) .d{animation-delay:.45s}
.hc-vw2.in .d2{animation-delay:.9s!important}
.hc-vw2.in .vw-l2{animation-delay:1.05s!important}
.hc-vw2.in li .vw-ck{animation:vwDraw .6s 1s forwards,vwCheck 4s 2.4s infinite}
g.vw-wr{transform-origin:12px 12px;transform-box:view-box}
.hc-vw2.in g.vw-wr{animation:vwWrench 4.5s 1.6s ease-in-out infinite}
.hc-vw2 li:hover g.vw-wr{animation:vwWrench 1s ease-in-out infinite}
.hc-vw2.in li .vw-l3{animation:vwDraw .5s 1.6s forwards,vwWrite 4s 3s infinite}
.vw-hm,.vw-hh{transform-origin:12px 12px;transform-box:view-box}
.hc-vw2.in .vw-hm{animation:vwSpin 6s linear infinite}.hc-vw2.in .vw-hh{animation:vwSpin 72s linear infinite}
.vw-dot{fill:currentColor;stroke:none}
.hc-vw2 b{font-size:20px!important}
@keyframes vwDraw{to{stroke-dashoffset:0}}
@keyframes vwRing{0%{opacity:.9;transform:scale(.9)}70%,100%{opacity:0;transform:scale(1.25)}}
@keyframes vwCheck{0%,70%,100%{stroke-dashoffset:0}80%{stroke-dashoffset:1}90%{stroke-dashoffset:0}}
@keyframes vwWrench{0%,60%,100%{transform:rotate(0)}70%{transform:rotate(-22deg)}80%{transform:rotate(14deg)}90%{transform:rotate(-6deg)}}
@keyframes vwWrite{0%,60%,100%{stroke-dashoffset:0}65%{stroke-dashoffset:1}85%{stroke-dashoffset:0}}
@keyframes vwSpin{to{transform:rotate(360deg)}}
.hc-cert2{gap:14px!important}
.hc-cert2 .hc-cb{display:grid;place-items:center;height:72px;padding:0 22px;border:1px solid #e3ebe7;border-radius:16px;background:#fff;transition:transform .3s,box-shadow .3s}
.hc-cert2 .hc-cb:hover{transform:translateY(-3px);box-shadow:0 14px 30px rgba(11,44,34,.1)}
.hc-cert2 img{height:40px!important;width:auto}
@media(max-width:900px){.hc-vw2{grid-template-columns:1fr 1fr!important}.hc-vw2 li{padding:20px 18px!important}.hc-vw2 .hc-vi{width:50px!important;height:50px!important;margin-bottom:14px}.hc-vw2 b{font-size:17px!important}}
@media(max-width:480px){.hc-cert2 .hc-cb{height:58px;padding:0 14px}.hc-cert2 img{height:30px!important}}
@media(prefers-reduced-motion:reduce){.hc-vw2 li{opacity:1;transform:none}.hc-vw2 .d{stroke-dashoffset:0}.hc-vw2 *{animation:none!important}}
"""
c = open(CSSP, encoding='utf-8').read()
c = re.sub(r'\n/\* hcvw \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', c, flags=re.S)
open(CSSP, 'w', encoding='utf-8').write(c.rstrip() + '\n' + CSS)
js = open(JS, encoding='utf-8').read()
if 'hc-vw2' not in js:
    js += "\n/* Veilig/Vakkundig-blok: animatie starten bij in beeld */\n(function(){var e=document.querySelector('.hc-vw2');if(!e)return;if(!('IntersectionObserver' in window)){e.classList.add('in');return}var o=new IntersectionObserver(function(x){if(x[0].isIntersecting){e.classList.add('in');o.disconnect()}},{threshold:.25});o.observe(e)})();\n"
    open(JS, 'w', encoding='utf-8').write(js)
print('hc-vw ok')
