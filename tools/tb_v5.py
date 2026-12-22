"""22 dec middag (Rolf): thuisbatterij na vergelijking met 11 installateurs in Midden-Nederland. Idempotent.
- Eigen bovenkant (niet meer de Bohm-achtige 'zonnestroom, ook na zonsondergang' met merkknoppen):
  kop + 1-klik-start keuzehulp links, bewegende dag/nacht-tekening (huis, panelen, batterij laadt en ontlaadt) rechts.
- Beweging verder op de pagina: batterijen vullen bij in beeld komen, 5 keuzepunten als kaarten, prijsschaal,
  dagcurve 'met en zonder batterij', installatiestappen met lopende lijn.
- Menu Thuisbatterij logisch: Oriënteren / Kiezen / Rekenen / Laten installeren + keuzehulp-kaart; subnavigatie gelijk.
- keuzehulp: ?zon=ja|komt|nee slaat vraag 1 over.
Oude pagina: tools/backup/thuisbatterij_voor_v5.html"""
import os, re, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
C = os.path.join(R, 'vasch-site', 'content')
A = os.path.join(R, 'vasch-site', 'assets')
B = os.path.join(R, 'tools', 'backup')

def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)
def bk(n, tag='v5'):
    t = os.path.join(B, n.replace('.html', f'_voor_{tag}.html'))
    if not os.path.exists(t): shutil.copy(os.path.join(C, n), t)

# ------------------------------------------------------------------ hero
SCENE = r'''<svg class="tb3-svg" viewBox="0 0 640 520" role="img" aria-label="Huis met zonnepanelen en thuisbatterij: overdag laadt de batterij, 's avonds levert hij stroom aan het huis">
<defs><linearGradient id="tb3sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f7d69"/><stop offset="1" stop-color="#bfe3d6"/></linearGradient>
<linearGradient id="tb3nt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#061612"/><stop offset="1" stop-color="#123a30"/></linearGradient>
<radialGradient id="tb3sun"><stop offset="0" stop-color="#ffe27a"/><stop offset=".55" stop-color="#ffb800"/><stop offset="1" stop-color="#ffb800" stop-opacity="0"/></radialGradient>
<clipPath id="tb3clip"><rect x="0" y="0" width="640" height="520" rx="22"/></clipPath></defs>
<g clip-path="url(#tb3clip)">
<rect width="640" height="520" fill="url(#tb3sky)"/><rect class="tb3-night" width="640" height="520" fill="url(#tb3nt)"/>
<g class="tb3-stars" fill="#fff"><circle cx="70" cy="60" r="1.6"/><circle cx="150" cy="110" r="1.2"/><circle cx="240" cy="48" r="1.4"/><circle cx="330" cy="90" r="1"/><circle cx="420" cy="40" r="1.6"/><circle cx="560" cy="70" r="1.2"/><circle cx="600" cy="130" r="1"/><circle cx="500" cy="120" r="1.3"/><circle cx="40" cy="150" r="1"/></g>
<g class="tb3-moon"><circle cx="380" cy="78" r="20" fill="#f4f1e3"/><circle cx="391" cy="72" r="18" fill="#0a221c"/></g>
<g class="tb3-sun"><circle r="58" fill="url(#tb3sun)"/><circle r="22" fill="#ffd54a"/></g>
<path d="M0 448H640V520H0Z" fill="#0b2a22"/><path class="tb3-grass" d="M0 448H640" stroke="#5fae8f" stroke-width="2"/>
<g class="tb3-house" fill="none" stroke-linejoin="round">
<path d="M112 448V278L262 168L412 278V448Z" fill="#f4f7f5" stroke="#0b3d2c" stroke-width="3"/>
<path d="M96 290L262 168L428 290" stroke="#0b3d2c" stroke-width="10" stroke-linecap="round"/>
<g class="tb3-pv"><path d="M276 196L392 281L374 294L258 209Z"/><path d="M300 214L282 227M324 231L306 244M348 249L330 262M370 265L352 278M267 203L383 288"/></g>
<rect class="tb3-win" x="146" y="314" width="58" height="50" rx="3"/><rect class="tb3-win" x="236" y="314" width="58" height="50" rx="3"/><rect class="tb3-win" x="326" y="314" width="52" height="50" rx="3"/>
<path d="M146 339H204M175 314V364M236 339H294M265 314V364M326 339H378M352 314V364" stroke="#0b3d2c" stroke-width="2"/>
<rect x="196" y="384" width="44" height="64" fill="#0b3d2c" stroke="#0b3d2c" stroke-width="3"/>
</g>
<path class="tb3-flow tb3-in" d="M384 282C440 282 470 300 478 330"/>
<path class="tb3-flow tb3-out" d="M456 404C430 404 418 404 412 404"/>
<g class="tb3-bat"><rect x="456" y="318" width="96" height="130" rx="10" fill="#f4f7f5" stroke="#0b3d2c" stroke-width="3"/>
<rect x="470" y="334" width="68" height="100" rx="5" fill="#dfe9e5"/><rect class="tb3-soc" x="470" y="334" width="68" height="100" rx="5" fill="#2fa36f"/>
<path d="M470 367H538M470 401H538" stroke="#f4f7f5" stroke-width="3"/><circle cx="504" cy="326" r="3" fill="#2fa36f"/></g>
</g></svg>'''

HERO = '''<section class="tb3-hero"><div class="c tb3-g"><div class="tb3-t"><nav class="crumb" aria-label="Kruimelpad"><a href="{{U}}/">Home</a> / <a href="{{U}}/diensten/">Diensten</a> / <span>Thuisbatterij</span></nav>
<p class="tb3-eb"><span></span>Thuisbatterij · Amersfoort en Midden-Nederland</p>
<h1>Thuisbatterij installeren <span>door uw eigen elektricien</span></h1>
<p class="tb3-lead">Wij kiezen met u de batterij die past bij uw zonnepanelen en verbruik, passen waar nodig de groepenkast aan en sluiten alles veilig aan volgens NEN 1010. Eén bedrijf voor batterij, meterkast en aansluiting.</p>
<div class="tb3-q"><p><b>Begin hier.</b> Heeft u zonnepanelen?</p><div class="tb3-qb"><a href="{{U}}/thuisbatterij-keuzehulp/?zon=ja">Ja</a><a href="{{U}}/thuisbatterij-keuzehulp/?zon=komt">Komen er</a><a href="{{U}}/thuisbatterij-keuzehulp/?zon=nee">Nee</a></div><small>6 korte vragen, daarna direct advies over grootte en prijs.</small></div>
<div class="tb3-act"><a class="btn btn-cta" href="{{U}}/offerte/?dienst=duurzaam">Offerte aanvragen</a><a class="btn tb3-gh" href="tel:+31332022455">Bel 033 202 24 55</a><a class="tb3-lk" href="#samenstellen">Of stel zelf samen</a></div>
<ul class="tb3-ticks"><li>Vaste prijs vooraf</li><li>Betalen na installatie</li><li>Volgens NEN 1010</li></ul></div>
<div class="tb3-v" data-tb3><div class="tb3-stage">''' + SCENE + '''<div class="tb3-clk" aria-hidden="true"><b data-tb3-t>12:00</b><span data-tb3-l>Zon laadt de batterij</span></div><div class="tb3-pct" aria-hidden="true"><small>Batterij</small><b data-tb3-p>60%</b></div><div class="tb3-dot"><small>Salderen stopt over</small><b data-tb2-days>…</b><span>dagen</span></div></div></div></div></section>'''

JS = r'''<script>(function(){var v=document.querySelector('[data-tb3]');if(!v)return;var s=v.querySelector('svg'),sun=s.querySelector('.tb3-sun'),nt=s.querySelector('.tb3-night'),st=s.querySelector('.tb3-stars'),mo=s.querySelector('.tb3-moon'),soc=s.querySelector('.tb3-soc'),win=s.querySelectorAll('.tb3-win'),pv=s.querySelector('.tb3-pv'),fi=s.querySelector('.tb3-in'),fo=s.querySelector('.tb3-out'),T=v.querySelector('[data-tb3-t]'),L=v.querySelector('[data-tb3-l]'),P=v.querySelector('[data-tb3-p]'),RM=matchMedia('(prefers-reduced-motion:reduce)').matches,run=false,t0=performance.now(),D=16000;
function cl(x){return x<0?0:x>1?1:x}function sm(a,b,x){x=cl((x-a)/(b-a));return x*x*(3-2*x)}
function frame(h){var day=sm(6,8,h)*(1-sm(18,20.5,h)),n=1-day;
var a=(h-6.5)/13*Math.PI,sx=60+520*cl((h-6.5)/13),sy=380-300*Math.sin(cl(a/Math.PI)*Math.PI);sun.setAttribute('transform','translate('+sx+' '+sy+')');sun.style.opacity=day;
nt.style.opacity=n*.96;st.style.opacity=n;mo.style.opacity=n;
var c=h<7?.55-.35*(h/7):h<15?.2+.8*sm(7.5,15,h):h<18?1:1-.45*sm(18,24,h);c=Math.max(.2,Math.min(1,c));
soc.setAttribute('y',334+100*(1-c));soc.setAttribute('height',100*c);
var chg=h>7.5&&h<15.5,dis=h>=18||h<6.5;win.forEach(function(w){w.style.fill=dis?'#ffd54a':'#dbe9f3'});pv.style.stroke=day>.5?'#2fa36f':'#7b8f88';
fi.style.opacity=chg?1:0;fo.style.opacity=dis?1:0;
var hh=Math.floor(h),mm=Math.floor((h-hh)*60/15)*15;T.textContent=(hh<10?'0':'')+hh+':'+(mm<10?'0':'')+mm;
L.textContent=chg?'Zon laadt de batterij':(h>=15.5&&h<18)?'Batterij vol, huis draait op zon':dis?'Batterij levert aan uw huis':'Zon komt op, batterij bijna leeg';P.textContent=Math.round(c*100)+'%'}
function loop(now){if(!run)return;var h=(7+((now-t0)%D)/D*24)%24;frame(h);requestAnimationFrame(loop)}
if(RM){frame(21);return}frame(12);
if('IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){var w=run;run=e.isIntersecting;if(run&&!w)requestAnimationFrame(loop)})}).observe(v)}else{run=true;requestAnimationFrame(loop)}})();
(function(){var els=document.querySelectorAll('[data-tb3-rv]');if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in')});return}var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -12% 0px'});els.forEach(function(e){io.observe(e)})})();</script>'''

ICON = {
 'cap': '<path d="M7 4h10v16H7z"/><path d="M10 2h4v2h-4zM9 14h6M9 10h6"/>',
 'kw': '<path d="M13 2 5 14h6l-1 8 8-12h-6z"/>',
 'fase': '<path d="M4 7h16M4 12h16M4 17h16"/><circle cx="8" cy="7" r="1.6"/><circle cx="14" cy="12" r="1.6"/><circle cx="18" cy="17" r="1.6"/>',
 'acdc': '<path d="M3 9c2-4 4-4 6 0s4 4 6 0 4-4 6 0"/><path d="M3 17h7M14 17h7M14 15v4"/>',
 'mod': '<rect x="5" y="3" width="14" height="5" rx="1"/><rect x="5" y="10" width="14" height="5" rx="1"/><rect x="5" y="17" width="14" height="4" rx="1" stroke-dasharray="2 2"/>',
}
def icon(k): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[k]}</svg>'

DAY = '''<figure class="tb3-day" data-tb3-rv><svg viewBox="0 0 720 300" role="img" aria-label="Voorbeelddag: zonnepanelen leveren overdag, u verbruikt vooral 's avonds; de batterij schuift het overschot naar de avond">
<g class="tb3-ax" stroke="#c9d6d1" stroke-width="1"><path d="M40 250H700"/><path d="M40 40V250"/></g>
<g class="tb3-tk" fill="#6b7c76" font-size="13"><text x="40" y="272">00:00</text><text x="190" y="272">06:00</text><text x="350" y="272">12:00</text><text x="510" y="272">18:00</text><text x="660" y="272">24:00</text></g>
<path class="tb3-a-sun" d="M200 250C260 250 290 70 370 70S480 250 540 250Z" fill="#ffb800" fill-opacity=".28"/>
<path class="tb3-a-chg" d="M262 182C300 110 330 70 370 70S440 110 478 182C440 186 300 186 262 182Z" fill="#2fa36f" fill-opacity=".35"/>
<path class="tb3-a-dis" d="M520 160C560 140 600 150 640 175V250H520Z" fill="#2fa36f" fill-opacity=".35"/>
<path class="tb3-l-use" d="M40 225C90 225 150 228 190 205S230 175 262 185S420 190 478 186S520 150 560 140S640 160 700 220" fill="none" stroke="#0b3d2c" stroke-width="3" pathLength="1"/>
<path class="tb3-l-sun" d="M200 250C260 250 290 70 370 70S480 250 540 250" fill="none" stroke="#e0a000" stroke-width="3" pathLength="1"/>
</svg><figcaption><span><i class="k1"></i>Opwek zonnepanelen</span><span><i class="k2"></i>Uw verbruik</span><span><i class="k3"></i>Overschot in de batterij, 's avonds gebruikt</span></figcaption></figure>'''

SCALE = '''<div class="tb3-sc" data-tb3-rv aria-label="Indicatie inclusief installatie"><div class="tb3-sc-bar"><i></i></div><div class="tb3-sc-m"><span style="--x:0%"><b>5 kWh</b>ca. € 4.500</span><span style="--x:33.3%"><b>10 kWh</b>ca. € 6.500</span><span style="--x:66.6%"><b>15 kWh</b>ca. € 8.000</span><span style="--x:100%"><b>20 kWh</b>ca. € 9.500</span></div><small>Indicaties inclusief installatie en btw. Uw vaste prijs staat in de offerte.</small></div>'''

CSS = r'''
/* tbv5 */
.tb3-hero{position:relative;overflow:hidden;background:radial-gradient(60% 70% at 80% 40%,rgba(47,163,111,.22) 0,rgba(6,20,15,0) 70%),var(--tbk,#06140f);color:#e9f1ee;padding:22px 0 64px}
.tb3-g{display:grid;grid-template-columns:minmax(0,1.02fr) minmax(0,1fr);gap:28px 56px;align-items:center}
.tb3-hero .crumb,.tb3-hero .crumb a{color:#9fbab0}
.tb3-eb{display:flex;align-items:center;gap:10px;margin:26px 0 14px;font:600 13px/1.3 var(--f-head);letter-spacing:.12em;text-transform:uppercase;color:#7fd0ab}
.tb3-eb span{width:26px;height:2px;background:#ffb800}
.tb3-hero h1{margin:0;font:800 clamp(34px,4.6vw,60px)/1.02 var(--f-head);letter-spacing:-.035em;color:#fff}
.tb3-hero h1 span{display:block;color:#ffb800}
.tb3-lead{margin:18px 0 0;max-width:36em;font-size:17px;line-height:1.6;color:#c9dbd4}
.tb3-q{margin:26px 0 0;padding:18px 20px;border:1px solid rgba(255,255,255,.14);border-radius:16px;background:rgba(255,255,255,.05);max-width:520px;animation:tb3pop .7s .2s both}
.tb3-q p{margin:0 0 12px;color:#fff;font-size:16px}
.tb3-qb{display:flex;gap:10px;flex-wrap:wrap}
.tb3-qb a{flex:1 1 0;min-width:96px;text-align:center;padding:12px 10px;border-radius:12px;background:#fff;color:#0b3d2c;font-weight:700;text-decoration:none;transition:transform .2s,background .2s}
.tb3-qb a:hover{background:#ffb800;transform:translateY(-2px)}
.tb3-q small{display:block;margin-top:10px;color:#9fbab0;font-size:13.5px}
.tb3-act{display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px;margin-top:20px}
.tb3-gh{background:transparent;border:1px solid rgba(255,255,255,.35);color:#fff}
.tb3-gh:hover{border-color:#ffb800;color:#ffb800}
.tb3-lk{color:#ffd966;font-weight:600;text-decoration:underline;text-underline-offset:4px}
.tb3-ticks{display:flex;flex-wrap:wrap;gap:8px 20px;margin:20px 0 0;padding:0;list-style:none;color:#c9dbd4;font-size:14.5px}
.tb3-ticks li:before{content:"";display:inline-block;width:7px;height:12px;margin:0 9px 2px 2px;border:solid #7fd0ab;border-width:0 2px 2px 0;transform:rotate(45deg)}
.tb3-stage{position:relative;animation:tb3pop .8s both}
.tb3-svg{display:block;width:100%;height:auto;border-radius:22px;box-shadow:0 30px 80px rgba(0,0,0,.45)}
.tb3-night,.tb3-stars,.tb3-moon,.tb3-sun,.tb3-flow{transition:opacity .4s linear}
.tb3-win{fill:#dbe9f3;stroke:#0b3d2c;stroke-width:2;transition:fill .6s}
.tb3-pv{stroke:#2fa36f;stroke-width:2.5;fill:rgba(11,61,44,.85);transition:stroke .6s}
.tb3-pv path:first-child{fill:#0b3d2c}
.tb3-flow{fill:none;stroke:#ffb800;stroke-width:5;stroke-linecap:round;stroke-dasharray:2 12;animation:tb3dash .7s linear infinite}
.tb3-soc{transition:y .3s linear,height .3s linear}
.tb3-clk,.tb3-pct{position:absolute;border-radius:14px;background:rgba(6,20,15,.78);backdrop-filter:blur(6px);color:#fff;padding:10px 14px;line-height:1.2}
.tb3-clk{left:16px;top:16px}
.tb3-clk b{display:block;font:800 26px/1 var(--f-head);letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.tb3-clk span{display:block;margin-top:4px;font-size:13.5px;color:#c9dbd4;min-width:14em}
.tb3-pct{right:16px;bottom:96px;text-align:right}
.tb3-pct small{display:block;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#7fd0ab}
.tb3-pct b{font:800 24px/1 var(--f-head);font-variant-numeric:tabular-nums}
.tb3-dot{position:absolute;right:-14px;top:-18px;width:118px;height:118px;border-radius:50%;background:#ffb800;color:#0b3d2c;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;box-shadow:0 12px 30px rgba(0,0,0,.35);animation:tb3spin 9s ease-in-out infinite}
.tb3-dot small{font-size:10.5px;line-height:1.15;font-weight:700;max-width:80px;text-transform:uppercase;letter-spacing:.04em}
.tb3-dot b{font:800 32px/1 var(--f-head)}
.tb3-dot span{font-size:12px;font-weight:700}
@keyframes tb3dash{to{stroke-dashoffset:-14}}
@keyframes tb3pop{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
@keyframes tb3spin{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg) scale(1.04)}}
.tbx-stats .tbx-st small{color:#4d5d57}
.tbx-stats .tbx-st span{color:#16241f}
[data-tb3-rv].tbx-szg .tbx-sz{opacity:0;transform:translateY(24px);transition:opacity .6s,transform .6s}
[data-tb3-rv].tbx-szg.in .tbx-sz{opacity:1;transform:none}
[data-tb3-rv].tbx-szg .tbx-sz:nth-child(2){transition-delay:.12s}[data-tb3-rv].tbx-szg .tbx-sz:nth-child(3){transition-delay:.24s}[data-tb3-rv].tbx-szg .tbx-sz:nth-child(4){transition-delay:.36s}
[data-tb3-rv].tbx-szg .tbx-bat i{transform:scaleY(0);transform-origin:bottom;transition:transform 1.4s cubic-bezier(.2,.8,.2,1) .3s}
[data-tb3-rv].tbx-szg.in .tbx-bat i{transform:none}
.tbx-sz:hover .tbx-bat i{animation:tb3pulse 1.2s ease-in-out infinite}
@keyframes tb3pulse{50%{filter:brightness(1.25)}}
.tb3-fx{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;margin:6px 0 30px;padding:0;list-style:none}
.tb3-fx li{padding:18px 16px;border-radius:16px;background:#fff;border:1px solid #e1e9e6;opacity:0;transform:translateY(20px);transition:opacity .55s,transform .55s,box-shadow .25s}
.tb3-fx.in li{opacity:1;transform:none}
.tb3-fx li:nth-child(2){transition-delay:.08s}.tb3-fx li:nth-child(3){transition-delay:.16s}.tb3-fx li:nth-child(4){transition-delay:.24s}.tb3-fx li:nth-child(5){transition-delay:.32s}
.tb3-fx li:hover{box-shadow:0 14px 30px rgba(11,61,44,.12)}
.tb3-fx svg{width:34px;height:34px;padding:7px;border-radius:10px;background:#0b3d2c;color:#ffb800;margin-bottom:12px}
.tb3-fx b{display:block;font:700 16px/1.25 var(--f-head);color:#16241f;margin-bottom:6px}
.tb3-fx p{margin:0;font-size:14px;line-height:1.5;color:#4d5d57}
.tb3-sc{margin:4px 0 26px}
.tb3-sc-bar{height:10px;border-radius:6px;background:#e6eeeb;overflow:hidden}
.tb3-sc-bar i{display:block;height:100%;width:100%;background:linear-gradient(90deg,#7fd0ab,#2fa36f 50%,#0b3d2c);transform:scaleX(0);transform-origin:left;transition:transform 1.4s cubic-bezier(.2,.8,.2,1)}
.tb3-sc.in .tb3-sc-bar i{transform:none}
.tb3-sc-m{position:relative;height:54px;margin:8px 0 4px}
.tb3-sc-m span{position:absolute;left:var(--x);transform:translateX(calc(var(--x) * -1)) translateY(8px);opacity:0;font-size:13.5px;line-height:1.3;color:#4d5d57;white-space:nowrap;transition:opacity .5s,transform .5s}
.tb3-sc-m span b{display:block;font-size:15px;color:#16241f}
.tb3-sc.in .tb3-sc-m span{opacity:1;transform:translateX(calc(var(--x) * -1))}
.tb3-sc.in .tb3-sc-m span:nth-child(2){transition-delay:.3s}.tb3-sc.in .tb3-sc-m span:nth-child(3){transition-delay:.6s}.tb3-sc.in .tb3-sc-m span:nth-child(4){transition-delay:.9s}
.tb3-sc small{color:#6b7c76;font-size:13px}
.tb3-day{margin:0 0 24px;padding:18px 18px 12px;border-radius:18px;background:#fff;border:1px solid #e1e9e6}
.tb3-day svg{display:block;width:100%;height:auto}
.tb3-day [class^=tb3-a]{opacity:0;transition:opacity .9s}
.tb3-day .tb3-a-chg,.tb3-day .tb3-a-dis{transition-delay:1.4s}
.tb3-day.in [class^=tb3-a]{opacity:1}
.tb3-day [class^=tb3-l]{stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.8s ease}
.tb3-day.in [class^=tb3-l]{stroke-dashoffset:0}
.tb3-day.in .tb3-a-dis{animation:tb3glow 2.4s 2.6s ease-in-out infinite}
@keyframes tb3glow{50%{fill-opacity:.6}}
.tb3-day figcaption{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:8px;font-size:13.5px;color:#4d5d57}
.tb3-day figcaption i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}
.tb3-day .k1{background:#ffb800}.tb3-day .k2{background:#0b3d2c}.tb3-day .k3{background:#7fd0ab}
.tbww ol[data-tb3-rv]{position:relative}
.tbww ol[data-tb3-rv]:before{content:"";position:absolute;left:0;right:0;top:22px;height:3px;background:#ffb800;transform:scaleX(0);transform-origin:left;transition:transform 1.6s ease;z-index:0}
.tbww ol[data-tb3-rv].in:before{transform:none}
.tbww ol[data-tb3-rv] li{position:relative;z-index:1;opacity:0;transform:translateY(16px);transition:opacity .5s,transform .5s}
.tbww ol[data-tb3-rv].in li{opacity:1;transform:none}
.tbww ol[data-tb3-rv].in li:nth-child(2){transition-delay:.35s}.tbww ol[data-tb3-rv].in li:nth-child(3){transition-delay:.7s}.tbww ol[data-tb3-rv].in li:nth-child(4){transition-delay:1.05s}
@media (max-width:980px){.tb3-g{grid-template-columns:1fr}.tb3-v{order:-1;margin-top:6px}.tb3-hero{padding-top:12px}.tb3-eb{margin-top:18px}.tb3-dot{width:92px;height:92px;right:-6px;top:-10px}.tb3-dot b{font-size:24px}.tb3-dot small{font-size:9px}.tb3-clk b{font-size:20px}.tb3-clk span{font-size:12px;min-width:0}.tb3-pct{bottom:70px}.tb3-pct b{font-size:19px}
.tb3-fx{grid-template-columns:1fr 1fr}.tbww ol[data-tb3-rv]:before{display:none}.tb3-sc-m span{font-size:12px}.tb3-sc-m span b{font-size:13px}.tb3-v .crumb{display:none}}
@media (max-width:560px){.tb3-fx{grid-template-columns:1fr}.tb3-q{padding:14px}.tb3-act .btn{flex:1 1 100%;justify-content:center}}
@media (prefers-reduced-motion:reduce){.tb3-flow,.tb3-dot,.tb3-day.in .tb3-a-dis{animation:none}}
'''

FX = [('cap', 'Opslag (kWh)', "Hoeveel stroom de batterij bewaart. Afgestemd op uw overschot en avondverbruik."),
      ('kw', 'Vermogen (kW)', 'Hoeveel stroom hij tegelijk levert, bijvoorbeeld als de kookplaat en de wasmachine aan staan.'),
      ('fase', '1-fase of 3-fase', 'De batterij moet passen bij uw aansluiting in de meterkast.'),
      ('acdc', 'AC of DC', 'Bestaande panelen: vaak AC-gekoppeld. Nieuwe panelen: een hybride omvormer met DC-koppeling.'),
      ('mod', 'Uitbreidbaar', 'Modulaire systemen groeien mee met een warmtepomp of elektrische auto.')]

def hub():
    p = os.path.join(C, 'thuisbatterij.html'); s = rd(p)
    if 'tb3-hero' in s: return 'al gedaan'
    bk('thuisbatterij.html')
    m = re.search(r'<section class="tb2-hero" data-tb2>.*?</section>', s, re.S); assert m
    s = s.replace(m.group(0), HERO)
    # 5 keuzepunten als kaarten
    m = re.search(r'<p>Bij het kiezen kijken wij naar vijf dingen:</p><ul>.*?</ul>', s, re.S)
    if not m:
        m = re.search(r'<p>[^<]*vijf dingen[^<]*</p>\s*<ul>.*?</ul>', s, re.S)
    assert m, 'vijf dingen'
    cards = ''.join(f'<li>{icon(k)}<b>{t}</b><p>{d}</p></li>' for k, t, d in FX)
    s = s.replace(m.group(0), '<p>Bij het kiezen kijken wij naar vijf dingen:</p><ul class="tb3-fx" data-tb3-rv>' + cards + '</ul>')
    s = s.replace('<div class="tbx-szg">', '<div class="tbx-szg" data-tb3-rv>', 1)
    # kosten: prijsschaal
    k = s.find('<h2>Wat kost een thuisbatterij?</h2></div><div class="tb4-b">'); assert k > 0
    k = s.find('<div class="tb4-b">', k) + len('<div class="tb4-b">')
    s = s[:k] + SCALE + s[k:]
    # opbrengst: dagcurve
    k = s.find('<h2>Wat levert een thuisbatterij op?</h2></div><div class="tb4-b">'); assert k > 0
    k = s.find('<div class="tb4-b">', k) + len('<div class="tb4-b">')
    s = s[:k] + DAY + s[k:]
    # installatiestappen
    s = s.replace('<h2 id="zo-gaat-de-installatie">Zo gaat de installatie</h2></div><ol class="sd-st x-steps">',
                  '<h2 id="zo-gaat-de-installatie">Zo gaat de installatie</h2></div><ol class="sd-st x-steps" data-tb3-rv>')
    assert s.count('data-tb3-rv') == 5, s.count('data-tb3-rv')
    # script na de laatste sectie
    k = s.rfind('</section>') + len('</section>')
    s = s[:k] + '\n' + JS + s[k:]
    wr(p, s); return 'ok'

# ------------------------------------------------------------------ menu
MENU = '''<div class="dd2 dd2--tb"><div class="dd2-cols dd2-cols--4"><div><p class="dd2-h">Oriënteren</p><ul><li><a href="{{U}}/thuisbatterij/">Alles over de thuisbatterij</a></li><li><a href="{{U}}/thuisbatterij/#wat-kost-een-thuisbatterij">Wat kost een thuisbatterij?</a></li><li><a href="{{U}}/kennisbank-salderen-stopt-thuisbatterij/">Salderen stopt: wat nu?</a></li><li><a href="{{U}}/kennisbank-thuisbatterij-subsidie/">Subsidie en btw</a></li></ul></div><div><p class="dd2-h">Kiezen</p><ul><li><a href="{{U}}/thuisbatterij-keuzehulp/">Keuzehulp in 6 vragen</a></li><li><a href="{{U}}/thuisbatterij/#samenstellen">Zelf samenstellen</a></li><li><a href="{{U}}/kennisbank-thuisbatterij-hoeveel-kwh/">Hoeveel kWh nodig?</a></li><li><a href="{{U}}/kennisbank-sigenergy-thuisbatterij/">Sigenergy thuisbatterij</a></li></ul></div><div><p class="dd2-h">Rekenen</p><ul><li><a href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">Terugverdientijd</a></li><li><a href="{{U}}/salderen-stopt-berekenen/">Wat kost salderen stoppen?</a></li><li><a href="{{U}}/thuisbatterij-dynamisch-contract-berekenen/">Dynamisch contract</a></li></ul></div><div><p class="dd2-h">Laten installeren</p><ul><li><a href="{{U}}/thuisbatterij/#zo-gaat-de-installatie">Zo gaat de installatie</a></li><li><a href="{{U}}/thuisbatterij/#wat-moet-er-in-de-meterkast-gebeuren">Meterkast en noodstroom</a></li><li><a href="{{U}}/thuisbatterij-amersfoort/">Thuisbatterij Amersfoort</a></li><li><a href="{{U}}/offerte/?dienst=duurzaam">Offerte aanvragen</a></li></ul></div></div><a class="dd2-ft" href="{{U}}/thuisbatterij-keuzehulp/"><span class="dd2-ft-i"></span><span><b>Keuzehulp thuisbatterij <em>1 minuut</em></b><small>6 korte vragen, direct advies over grootte en prijs.</small></span></a></div>'''

MOB = '''<a href="{{U}}/thuisbatterij-keuzehulp/"><b>Keuzehulp thuisbatterij</b></a><span class="h2-mh">Oriënteren</span><a href="{{U}}/thuisbatterij/">Alles over de thuisbatterij</a><a href="{{U}}/thuisbatterij/#wat-kost-een-thuisbatterij">Wat kost een thuisbatterij?</a><a href="{{U}}/kennisbank-salderen-stopt-thuisbatterij/">Salderen stopt: wat nu?</a><a href="{{U}}/kennisbank-thuisbatterij-subsidie/">Subsidie en btw</a><span class="h2-mh">Kiezen</span><a href="{{U}}/thuisbatterij-keuzehulp/">Keuzehulp in 6 vragen</a><a href="{{U}}/thuisbatterij/#samenstellen">Zelf samenstellen</a><a href="{{U}}/kennisbank-thuisbatterij-hoeveel-kwh/">Hoeveel kWh nodig?</a><a href="{{U}}/kennisbank-sigenergy-thuisbatterij/">Sigenergy thuisbatterij</a><span class="h2-mh">Rekenen</span><a href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">Terugverdientijd</a><a href="{{U}}/salderen-stopt-berekenen/">Wat kost salderen stoppen?</a><a href="{{U}}/thuisbatterij-dynamisch-contract-berekenen/">Dynamisch contract</a><span class="h2-mh">Laten installeren</span><a href="{{U}}/thuisbatterij/#zo-gaat-de-installatie">Zo gaat de installatie</a><a href="{{U}}/thuisbatterij-amersfoort/">Thuisbatterij Amersfoort</a><a href="{{U}}/offerte/?dienst=duurzaam">Offerte aanvragen</a>'''

TBN = '''<div class="tbn-l"><a href="{{U}}/thuisbatterij/">Overzicht</a><a href="{{U}}/thuisbatterij-keuzehulp/">Keuzehulp</a><a href="{{U}}/thuisbatterij/#samenstellen">Samenstellen</a><a href="{{U}}/kennisbank-thuisbatterij-hoeveel-kwh/">Hoeveel kWh</a><a href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">Terugverdientijd</a><a href="{{U}}/salderen-stopt-berekenen/">Salderen berekenen</a><a href="{{U}}/thuisbatterij-dynamisch-contract-berekenen/">Dynamisch contract</a><a href="{{U}}/kennisbank-salderen-stopt-thuisbatterij/">Na 2027</a><a href="{{U}}/kennisbank-thuisbatterij-subsidie/">Subsidie</a><a href="{{U}}/kennisbank-sigenergy-thuisbatterij/">Sigenergy</a><a href="{{U}}/thuisbatterij-amersfoort/">Amersfoort</a></div>'''

MENU_CSS = r'''
.tbcl .kc-g{grid-template-columns:repeat(4,minmax(0,1fr))}
@media (max-width:980px){.tbcl .kc-g{grid-template-columns:1fr 1fr}}
.tbx-sizes .tb4-in{max-width:none}
.tbx-sizes .tb4-in>p,.tbx-sizes .tb4-in>h3{max-width:46em}
.tb3-pct{right:auto;left:16px;bottom:16px}
.dd2-cols--4{grid-template-columns:repeat(4,minmax(0,1fr))!important}
.dd2--tb:has(.dd2-cols--4){min-width:min(980px,94vw)}
'''

def menu():
    out = []
    for n in ['_header.html']:
        p = os.path.join(C, n); s = rd(p)
        if 'dd2-cols--4' in s: out.append(n + ' al'); continue
        bk(n)
        m = re.search(r'(<div class="h2-it h2-it--tb"><button type="button" class="h2-a" aria-expanded="false">Thuisbatterij(?:(?!</button>).)*</button>)(<div class="dd2 dd2--tb">.*?</div></div>)(?=\s*<div class="h2-it")', s, re.S)
        assert m, 'menu'
        s = s.replace(m.group(2), MENU, 1)
        # mobiel
        mm = re.search(r'(<details class="h2-md-tb"><summary>Thuisbatterij(?:(?!</summary>).)*</summary><div>)(.*?)(</div></details>)', s, re.S)
        if mm:
            s = s.replace(mm.group(0), mm.group(1) + MOB + mm.group(3), 1)
        else:
            out.append('mobiel niet gevonden')
        wr(p, s); out.append(n + ' ok')
    # subnavigatie op alle thuisbatterij-pagina's
    cnt = 0
    for f in sorted(os.listdir(C)):
        if not f.endswith('.html') or f.startswith('_'): continue
        p = os.path.join(C, f); s = rd(p)
        m = re.search(r'<div class="tbn-l">.*?</div>', s, re.S)
        if not m: continue
        slug = f[:-5]
        new = TBN
        cur = '{{U}}/' + slug + '/"'
        if cur in new:
            new = new.replace('href="' + cur + '>', 'href="' + cur + ' aria-current="page">', 1)
        if m.group(0) != new:
            s = s.replace(m.group(0), new, 1); wr(p, s); cnt += 1
    out.append(f'subnav {cnt}')
    return out

def keuzehulp_js():
    p = os.path.join(A, 'tbw.js'); s = rd(p)
    if "U.get('zon')" in s: return 'al'
    anchor = "if(merk||location.hash||RM){B.classList.remove('tbk-pre');return}"
    assert anchor in s
    add = ("var zv=U.get('zon');if(/^(ja|komt|nee)$/.test(zv||'')){B.classList.remove('tbk-pre');start();A.zon=zv;sgcSet();draw();"
           "show(0);return}\n")
    s = s.replace(anchor, add + anchor, 1); wr(p, s); return 'ok'


KCL = [('Oriënteren', [('/thuisbatterij/', 'Alles over de thuisbatterij'), ('/thuisbatterij/#wat-kost-een-thuisbatterij', 'Wat kost een thuisbatterij?'),
        ('/kennisbank-salderen-stopt-thuisbatterij/', 'Salderen stopt, wat nu?'), ('/kennisbank-thuisbatterij-subsidie/', 'Subsidie en btw'),
        ('/thuisbatterij/#zonder-zonnepanelen', 'Zonder zonnepanelen?'), ('/thuisbatterij/#winter', 'In de winter'), ('/thuisbatterij/#levensduur', 'Levensduur en garantie')]),
       ('Kiezen', [('/thuisbatterij-keuzehulp/', 'Keuzehulp in 6 vragen'), ('/thuisbatterij/#samenstellen', 'Zelf samenstellen'),
        ('/kennisbank-thuisbatterij-hoeveel-kwh/', 'Hoeveel kWh heeft u nodig?'), ('/kennisbank-sigenergy-thuisbatterij/', 'Sigenergy thuisbatterij'),
        ('/thuisbatterij/#warmtepomp-laadpaal', 'Met warmtepomp of laadpaal')]),
       ('Rekenen', [('/thuisbatterij-terugverdientijd-berekenen/', 'Terugverdientijd berekenen'), ('/salderen-stopt-berekenen/', 'Salderen stopt: wat kost het u?'),
        ('/thuisbatterij-dynamisch-contract-berekenen/', 'Dynamisch contract berekenen')]),
       ('Laten installeren', [('/thuisbatterij/#zo-gaat-de-installatie', 'Zo gaat de installatie'), ('/thuisbatterij/#noodstroom', 'Meterkast en noodstroom'),
        ('/thuisbatterij/#veilig-plaatsen', 'Veilig plaatsen'), ('/thuisbatterij-amersfoort/', 'Thuisbatterij in Amersfoort'), ('/offerte/?dienst=duurzaam', 'Offerte aanvragen')])]

def kcl():
    n = 0
    for f in sorted(os.listdir(C)):
        if not f.endswith('.html') or f.startswith('_'): continue
        p = os.path.join(C, f); s = rd(p)
        m = re.search(r'(<section class="x-sec x-sec--stone kcl tbcl"><div class="c"><div class="x-head"><h2>Alles over uw thuisbatterij</h2></div>)<div class="kc-g">.*?</div></div></section>', s, re.S)
        if not m: continue
        me = '/' + f[:-5] + '/'
        cols = ''.join('<div><h3>' + h + '</h3><ul>' + ''.join(
            ('<li><b>' + t + '</b></li>') if u == me else ('<li><a href="{{U}}' + u + '">' + t + '</a></li>') for u, t in L) + '</ul></div>' for h, L in KCL)
        new = m.group(1) + '<div class="kc-g">' + cols + '</div></div></section>'
        if new != m.group(0):
            s = s.replace(m.group(0), new, 1); wr(p, s); n += 1
    return n

if __name__ == '__main__':
    if 'dd2--tb4' in rd(os.path.join(C, '_header.html')):
        print('menu/kcl: overgenomen door tb_4paginas.py'); kcl = lambda: 0; menu = lambda: []
    print('kcl', kcl())
    print('hub', hub())
    print('menu', menu())
    print('tbw', keuzehulp_js())
    cp = os.path.join(A, 'style.css'); st = rd(cp)
    if '/* tbv5 */' not in st: open(cp, 'a', encoding='utf-8').write(CSS + MENU_CSS)
    print('css ok')
