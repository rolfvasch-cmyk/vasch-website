"""Keuzehulp thuisbatterij: openingstekst zoals de meterkast-check.
Pagina staat even vast, de kop komt woord voor woord in beeld, de toren stapelt zich op, daarna verschijnt de rest.
Draai na tb_keuzehulp_page.py."""
import json, re, os
R = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
KP = os.path.join(R, 'content', 'thuisbatterij-keuzehulp.html')
MF = os.path.join(R, 'content', 'manifest.json')
CS = os.path.join(R, 'assets', 'style.css')
JS = os.path.join(R, 'assets', 'tbj.js')

ARW = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def words(txt, start):
    out = []
    for i, w in enumerate(txt.split()):
        out.append(f'<span class="w" style="--i:{start+i}">{w}</span>')
    return ' '.join(out)

big = words('Welke thuisbatterij', 0) + ' <span class="tbki-dim">' + words('past bij uw huis?', 2) + '</span>'
T = '{{T}}/img/sigen-neo/'
hero = ('<section class="tb2-hero tbk-hero tbki" data-tb2 data-tbki><div class="c tbki-g"><div class="tbki-txt">'
 '<nav class="crumb" aria-label="Kruimelpad"><a href="{{U}}/">Home</a> / <a href="{{U}}/thuisbatterij/">Thuisbatterij</a> / <span>Keuzehulp</span></nav>'
 '<h1 class="tb2-eye tbki-r" style="--d:.15s">Keuzehulp thuisbatterij</h1>'
 f'<p class="tb2-big tbki-big">{big}</p>'
 '<p class="tb2-lead tbki-r" style="--d:1.45s">Kies een merk, stapel de modules en zie kwartier voor kwartier wat de batterij in uw huis doet. Uw keuzes gaan direct mee in de offerte.</p>'
 f'<div class="tbki-act tbki-r" style="--d:1.8s"><a class="btn btn-cta tbki-start" href="#stap-1">Start de keuzehulp {ARW}</a></div>'
 '<ul class="tbki-meta tbki-r" style="--d:2.05s"><li><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>2 minuten</li>'
 '<li><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="7" width="17" height="10" rx="2"/><path d="M22 11v2M6 10v4M10 10v4"/></svg>4 merken</li>'
 '<li><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>Offerte met uw keuzes</li></ul>'
 '<ol class="tbk-nav tbki-r" style="--d:2.25s"><li><a href="#stap-1"><b>1</b>Merk</a></li><li><a href="#samenstellen"><b>2</b>Samenstellen</a></li><li><a href="#stap-3"><b>3</b>Zo werkt hij</a></li><li><a href="#stap-4"><b>4</b>Offerte</a></li></ol>'
 '</div><div class="tbki-vis" aria-hidden="true"><div class="tb2-glow"></div><div class="tbki-tw">'
 f'<img src="{T}top.webp" alt="" width="400" height="177" style="--d:1.25s" fetchpriority=high>'
 f'<img src="{T}mod.webp" alt="" width="400" height="149" style="--d:.95s">'
 f'<img src="{T}mod.webp" alt="" width="400" height="149" style="--d:.65s">'
 f'<img src="{T}bot.webp" alt="" width="400" height="177" style="--d:.35s">'
 '</div><div class="tb2-chip c1"><small>Per module</small><b>Stapel hem zelf op</b></div><div class="tb2-chip c3"><small>Betalen</small><b>Pas na installatie</b></div></div></div>'
 '<a class="tbki-more" href="#stap-1" aria-label="Naar stap 1"><span>Begin hier</span><i></i></a></section>')

s = open(KP, encoding='utf-8').read()
s2 = re.sub(r'<section class="tb2-hero tbk-hero[^"]*" data-tb2[^>]*>.*?</section>', lambda m: hero, s, count=1, flags=re.S)
assert s2 != s or 'data-tbki' in s, 'hero niet gevonden'
open(KP, 'w', encoding='utf-8').write(s2)

m = json.load(open(MF, encoding='utf-8'))
e = m['thuisbatterij-keuzehulp'] if isinstance(m, dict) else next(x for x in m if x.get('slug') == 'thuisbatterij-keuzehulp')
if 'tbk-pre' not in e['bodycls']:
    e['bodycls'] += ' tbk-pre'
json.dump(m, open(MF, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

CSS = r'''/* tbki */.tbki{display:flex;flex-direction:column;justify-content:center;min-height:calc(100svh - 126px);max-height:none;padding:18px 0 70px}
.tbki-g{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr);gap:30px;align-items:center;width:100%}
.tbki .tbki-big{font-size:clamp(38px,5vw,66px)}.tbki .tbki-big .w{color:#fff}.tbki .tbki-big .tbki-dim,.tbki .tbki-big .tbki-dim .w{color:rgba(233,241,238,.45)}
.tbki .tbki-big .w{display:inline-block;animation:khrise .75s cubic-bezier(.2,.7,.2,1) both!important;animation-delay:calc(.35s + var(--i)*.12s)!important;opacity:1}
.tbki .tbki-r{animation:khrise .7s cubic-bezier(.2,.7,.2,1) both!important;animation-delay:var(--d)!important}
.tbki .tbki-start{animation:khglow 2.4s ease-in-out 3s infinite!important}
.tbki-act{margin-top:26px}
.tbki-meta{list-style:none;padding:0;margin:20px 0 0;display:flex;gap:20px;flex-wrap:wrap;font-size:15px;color:rgba(233,241,238,.75)}.tbki-meta li{display:flex;align-items:center;gap:7px}.tbki-meta .ic{width:17px;height:17px;color:#3fdc9a}
.tbki .tbk-nav{margin-top:24px}
.tbki-vis{position:relative;height:clamp(380px,44vw,560px)}
.tbki-tw{position:absolute;left:62%;bottom:4%;width:clamp(150px,16vw,200px);transform:translateX(-50%);filter:drop-shadow(0 40px 40px rgba(0,0,0,.55))}
.tbki-tw img{display:block;width:100%;height:auto;animation:tbkiDrop .7s cubic-bezier(.2,.8,.2,1) both!important;animation-delay:var(--d)!important}
@keyframes tbkiDrop{from{opacity:0;transform:translateY(-60px)}60%{opacity:1}to{opacity:1;transform:none}}
.tbki-vis .tb2-chip.c1{left:0;top:18%;animation-delay:1.6s!important}.tbki-vis .tb2-chip.c3{left:0;right:auto;top:64%;animation-delay:1.9s!important}
.tbki-more{position:absolute;left:50%;bottom:16px;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;gap:6px;color:rgba(233,241,238,.8);font-weight:700;font-size:13.5px;text-decoration:none;opacity:0;transition:opacity .6s .2s}
.tbki-more i{width:22px;height:34px;border:2px solid rgba(233,241,238,.8);border-radius:12px;position:relative}
.tbki-more i::after{content:"";position:absolute;left:50%;top:6px;width:4px;height:7px;margin-left:-2px;border-radius:2px;background:#3fdc9a;animation:khwheel 1.6s infinite!important}
body:not(.tbk-pre) .tbki-more{opacity:1!important}
body.tbk-pre main>section:not(.tbki),body.tbk-pre .f2,body.tbk-pre .wa,body.tbk-pre .stick{opacity:0;visibility:hidden;animation:tbkiShow 0s 3.2s forwards}
main>section,.f2{transition:opacity .6s}
@keyframes tbkiShow{to{opacity:1;visibility:visible}}
@media(max-width:900px){.tbki{min-height:0;padding:14px 0 64px}.tbki-g{grid-template-columns:minmax(0,1fr);gap:0}.tbki-vis{order:-1;height:300px;margin-top:6px}.tbki-tw{width:120px;left:50%}.tbki .tbki-big{font-size:38px}.tbki-vis .tb2-chip.c3{display:none}.tbki-more{display:none}.tbki .tb2-eye{margin-top:6px!important}}
@media(prefers-reduced-motion:reduce){.tbki *{animation:none!important;opacity:1!important}}
'''
t = open(CS, encoding='utf-8').read()
t = re.sub(r'\n/\* tbki \*/.*?(?=\n/\* [a-z0-9]+ \*/|\Z)', '', t, flags=re.S)
open(CS, 'w', encoding='utf-8').write(t.rstrip('\n') + '\n' + CSS)

JSX = r'''/* tbki */
(function(){var B=document.body,H=document.documentElement;if(!B.classList.contains('tbk-pre'))return;
if(location.hash||/[?&]merk=/.test(location.search)||matchMedia('(prefers-reduced-motion:reduce)').matches){B.classList.remove('tbk-pre');return}
var on=true;if('scrollRestoration' in history)history.scrollRestoration='manual';scrollTo(0,0);H.classList.add('kh-lock');
function block(e){if(on)e.preventDefault()}
addEventListener('wheel',block,{passive:false});addEventListener('touchmove',block,{passive:false});
addEventListener('keydown',function(e){if(on&&[32,33,34,35,36,38,40].indexOf(e.keyCode)>-1)e.preventDefault()});
function done(){if(!on)return;on=false;B.classList.remove('tbk-pre');H.classList.remove('kh-lock')}
setTimeout(done,2500);
[].forEach.call(document.querySelectorAll('.tbki a[href^="#"]'),function(a){a.addEventListener('click',done)});
})();
'''
j = open(JS, encoding='utf-8').read()
j = re.sub(r'\n?/\* tbki \*/.*\Z', '', j, flags=re.S)
open(JS, 'w', encoding='utf-8').write(j.rstrip('\n') + '\n' + JSX)
print('ok')
