# /thuisbatterij/ in productpagina-stijl (wens Rolf 13 dec: "design van Bohm is mooi, ook voor vasch").
# Eigen uitvoering in Van Asch-kleuren: donkergroene hero met echte batterij, zwevende kenmerken,
# merkkaarten die de samensteller instellen, rustige afwisselende secties. Draai NA sigen_config.py. Idempotent.
import json,os,re
C=os.path.join(os.path.dirname(__file__),'..','vasch-site','content');A=os.path.join(C,'..','assets')
F=os.path.join(C,'thuisbatterij.html');M=os.path.join(C,'manifest.json')
s=open(F,encoding='utf-8').read()

i=s.find('<section class="x-hero">')
if i>=0:
    j=s.find('</section>',i)+10;old=s[i:j]
    crumb=re.search(r'<nav class="crumb".*?</nav>',old,re.S).group(0)
    lead=re.search(r'<p class="x-lead">(.*?)</p>',old,re.S).group(1)
    by=(re.search(r'<p class="dp-by" data-dpby>.*?</p>',old,re.S) or [None])[0] or ''
    tel=re.search(r'<a class="btn btn-line" href="tel:.*?</a>',old,re.S).group(0)
    prod=''.join(f'<img src="{{{{T}}}}/img/sigen/{p}.webp" alt="{a}" width="400" height="{h}"{" fetchpriority=high" if p=="top" else ""}>' for p,h,a in [('top',199,'Sigenergy SigenStor thuisbatterij'),('mod',155,''),('mod',155,''),('bot',222,'')])
    brands=''.join(f'<a class="tb2-brand" href="#samenstellen" data-merk="{k}"><b>{b}</b><span>{t}</span></a>' for k,b,t in [('classic','Sigenergy','SigenStor'),('neo','Sigenergy','SigenStor Neo'),('kstar','KSTAR','BlueSpark'),('dyness','Solis + Dyness','Tower')])
    hero=('<section class="tb2-hero" data-tb2><div class="c">'+crumb+
     '<div class="tb2-stage" aria-hidden="true"><div class="tb2-glow"></div><div class="tb2-prod">'+prod+'</div>'
     '<div class="tb2-chip c1"><small>Noodstroom</small><b>Bij een storing</b></div>'
     '<div class="tb2-chip c2"><small>Uitbreidbaar</small><b>Module voor module</b></div>'
     '<div class="tb2-chip c3"><small>Betalen</small><b>Pas na installatie</b></div>'
     '<div class="tb2-dot"><small>Salderen stopt over</small><b data-tb2-days>…</b><span>dagen</span></div></div>'
     '<h1 class="tb2-eye">Thuisbatterij installeren en aansluiten</h1>'
     '<p class="tb2-big">Uw zonnestroom. <span>Ook na zonsondergang.</span></p>'
     f'<p class="tb2-lead">{lead}</p>'
     f'<div class="tb2-brands">{brands}</div>'
     f'<div class="tb2-act"><a class="btn btn-cta" href="#samenstellen">Stel uw batterij samen</a><a class="btn tb2-ghost" href="{{{{U}}}}/offerte/?dienst=duurzaam">Offerte aanvragen</a>{tel.replace("btn btn-line","btn tb2-ghost")}</div>'
     '<ul class="tb2-ticks"><li>Vaste prijs vooraf</li><li>Betalen na installatie</li><li>Volgens NEN 1010</li></ul>'
     +by.replace('class="dp-by"','class="dp-by tb2-by"')+
     '</div></section>')
    s=s[:i]+hero+s[j:]
    open(F,'w',encoding='utf-8').write(s);print('hero vervangen')

m=json.load(open(M,encoding='utf-8'));bc=m['thuisbatterij'].get('bodycls','')
if 'tb2' not in bc.split():m['thuisbatterij']['bodycls']=(bc+' tb2').strip()
json.dump(m,open(M,'w',encoding='utf-8'),ensure_ascii=False,indent=1)

CSS=r'''
/* tb2 */body.tb2{--tbk:#06140f;--tbg:#f5f5f7}
.tb2-hero{position:relative;overflow:hidden;background:radial-gradient(70% 55% at 50% 38%,rgba(29,107,85,.55) 0,rgba(6,20,15,0) 70%),radial-gradient(40% 30% at 78% 72%,rgba(242,178,0,.12) 0,rgba(6,20,15,0) 70%),var(--tbk);color:#e9f1ee;padding:24px 0 72px}
.tb2-hero .crumb,.tb2-hero .crumb a{color:rgba(233,241,238,.6)}
.tb2-stage{position:relative;height:clamp(360px,46vw,520px);margin:10px auto 8px;max-width:900px}
.tb2-glow{position:absolute;left:50%;top:52%;width:520px;height:520px;max-width:90vw;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle,rgba(63,220,154,.22),rgba(63,220,154,0) 65%);animation:tb2Pulse 6s ease-in-out infinite}
@keyframes tb2Pulse{50%{transform:translate(-50%,-50%) scale(1.08);opacity:.75}}
.tb2-prod{position:absolute;left:50%;bottom:0;width:clamp(150px,19vw,210px);transform:translateX(-50%);filter:drop-shadow(0 40px 40px rgba(0,0,0,.55));animation:tb2Float 7s ease-in-out infinite}
.tb2-prod img{display:block;width:100%;height:auto}
@keyframes tb2Float{50%{transform:translateX(-50%) translateY(-10px)}}
.tb2-chip{position:absolute;padding:10px 14px;border-radius:14px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);opacity:0;animation:tb2In .8s cubic-bezier(.2,.8,.2,1) forwards}
.tb2-chip small{display:block;font-size:12px;color:rgba(233,241,238,.6)}.tb2-chip b{font-size:16px;color:#fff;font-weight:700}
.tb2-chip.c1{left:4%;top:16%;animation-delay:.3s}.tb2-chip.c2{left:9%;top:62%;animation-delay:.5s}.tb2-chip.c3{right:2%;top:58%;animation-delay:.7s}
.tb2-dot{position:absolute;right:8%;top:8%;width:132px;height:132px;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;background:radial-gradient(circle at 35% 30%,#2a8f6b,#0e4a37);box-shadow:0 0 50px rgba(63,220,154,.35);transform:rotate(-8deg);opacity:0;animation:tb2In .8s .9s cubic-bezier(.2,.8,.2,1) forwards}
.tb2-dot small{font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:rgba(255,255,255,.75);max-width:96px;line-height:1.2}.tb2-dot b{font-size:36px;line-height:1;color:#fff;letter-spacing:-.03em}.tb2-dot span{font-size:12px;color:#ffd98a;font-weight:700}
@keyframes tb2In{from{opacity:0;transform:translateY(14px)}to{opacity:1}}
.tb2-dot{--r:-8deg}@keyframes tb2In2{}
.tb2-hero h1.tb2-eye{margin:26px 0 10px;font-size:13px!important;line-height:1.5!important;max-width:none;font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:#7fd3b0}
.tb2-big{margin:0;font-size:clamp(34px,5.2vw,64px);line-height:1.02;font-weight:800;letter-spacing:-.04em;color:#fff;max-width:900px}.tb2-big span{color:rgba(233,241,238,.45)}
.tb2-lead{max-width:640px;margin:18px 0 0;font-size:17px;line-height:1.6;color:rgba(233,241,238,.78)}
.tb2-brands{display:flex;flex-wrap:wrap;gap:10px;margin:26px 0 0}
.tb2-brand{display:flex;flex-direction:column;gap:2px;min-width:150px;padding:12px 16px;border-radius:14px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);color:#fff;text-decoration:none;transition:background .2s,border-color .2s,transform .2s}
.tb2-brand b{font-size:15px}.tb2-brand span{font-size:13px;color:rgba(233,241,238,.6)}.tb2-brand:hover{background:rgba(63,220,154,.12);border-color:rgba(63,220,154,.5);transform:translateY(-2px)}
.tb2-act{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}.tb2-ghost{background:transparent;border:1px solid rgba(255,255,255,.3);color:#fff}.tb2-ghost:hover{background:rgba(255,255,255,.08);color:#fff}.tb2-ghost svg{fill:none;stroke:currentColor}
.tb2-ticks{display:flex;flex-wrap:wrap;gap:8px 22px;list-style:none;padding:0;margin:22px 0 0;font-size:14px;color:rgba(233,241,238,.75)}.tb2-ticks li::before{content:"✓";color:#3fdc9a;font-weight:800;margin-right:8px}
.tb2-by{margin-top:22px;color:rgba(233,241,238,.8)}.tb2-by small{color:rgba(233,241,238,.55)}.tb2-by .dp-by-a{background:#1d6b55}
/* rustige secties zoals een productpagina */
body.tb2 .x-sec h2,body.tb2 .tbx-stats h2{font-size:clamp(30px,4vw,48px);line-height:1.05;letter-spacing:-.035em;font-weight:800}
body.tb2 .tbx-stats{background:var(--tbg)}body.tb2 .sgc{background:var(--tbg)}body.tb2 .pf{background:var(--tbg)}body.tb2 .tbx-faq{background:#fff}
body.tb2 .x-sec{padding-top:clamp(56px,7vw,96px);padding-bottom:clamp(56px,7vw,96px)}
body.tb2 .sgc-card,body.tb2 .tbt-card,body.tb2 .tbx-sz{border:0;border-radius:22px;box-shadow:0 1px 2px rgba(0,0,0,.04),0 10px 30px rgba(11,61,44,.06)}
body.tb2 .sgc-stage{border:0;border-radius:26px}
@media(max-width:700px){.tb2-chip{background:rgba(6,20,15,.72);padding:8px 11px}.tb2-chip b{font-size:14px}.tb2-chip.c1{left:0;top:4%}.tb2-chip.c2,.tb2-chip.c3{display:none}.tb2-stage{height:340px}.tb2-dot{right:0;top:0;width:104px;height:104px}.tb2-dot b{font-size:28px}.tb2-brand{min-width:0;flex:1 1 calc(50% - 10px)}.tb2-act .btn{flex:1 1 100%;justify-content:center}}
@media(prefers-reduced-motion:reduce){.tb2-hero *{animation:none!important;opacity:1!important}}
'''
css=os.path.join(A,'style.css');t=open(css,encoding='utf-8').read()
t=re.sub(r'\n/\* tb2 \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)','',t,flags=re.S);open(css,'w',encoding='utf-8').write(t.rstrip('\n')+'\n'+CSS)

JS=r'''
/* tb2 */(function(){var d=document.querySelector('[data-tb2-days]');if(d){var n=Math.ceil((new Date(2027,0,1)-new Date())/864e5);if(n>0)d.textContent=n;else{d.parentNode.querySelector('small').textContent='Salderen is';d.textContent='gestopt';d.parentNode.querySelector('span').textContent=''}}
document.addEventListener('click',function(e){var a=e.target.closest('[data-merk]');if(!a)return;var b=document.querySelector('[data-k=model] [data-v="'+a.dataset.merk+'"]');if(b)b.click()})})();
'''
sj=os.path.join(A,'sgc.js');t=open(sj,encoding='utf-8').read()
t=re.sub(r'\n/\* tb2 \*/.*\Z','',t,flags=re.S);open(sj,'w',encoding='utf-8').write(t.rstrip('\n')+'\n'+JS)
print('tb2 ok')
