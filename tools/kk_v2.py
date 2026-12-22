"""22 dec 15:03 (Rolf): ook bovenaan de keukenpagina moet je kunnen klikken en moet het bewegen.
Aanklikbare, pulserende punten op de keukentekening in de bovenkant van /keuken-voorbereiden/, met een kaartje dat
vanzelf rondloopt tot de bezoeker zelf klikt; 'Zet in mijn keukenklus' zet het onderdeel aan in de keukenplanner.
Draai na kk_v1.py. Idempotent."""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); C = os.path.join(R, 'vasch-site', 'content'); A = os.path.join(R, 'vasch-site', 'assets')
H = [  # planner-sleutel, titel, tekst, x, y (in de tekening, viewBox 0 -10 900 520)
 ('licht', 'Hanglampen', 'Lichtpunten boven werkblad of eiland, met een eigen schakelaar.', 250, 70),
 ('kap', 'Afzuigkap', 'Voeding op de juiste hoogte boven de kookplaat, voor recirculatie of afvoer naar buiten.', 545, 40),
 ('wcd', 'Stopcontacten achterwand', 'Op de hoogtes uit het leidingschema, verdeeld over één of twee groepen.', 375, 320),
 ('tegel', 'Tegelwerk achterwand', 'Tegels gezet ná het stucwerk en vóór de montage van de keuken.', 600, 300),
 ('water', 'Spoelbak: water en afvoer', 'Koud en warm water en afvoer op de plek uit het schema, met hoekstopkranen.', 215, 352),
 ('inductie', 'Perilex kookgroep', 'Een eigen groep voor de inductiekookplaat, op 2 of 3 fasen.', 640, 395),
 ('vaat', 'Vaatwasser', 'Een eigen groep, plus water en afvoer onder het aanrecht.', 290, 440),
 ('oven', 'Kolomkast: oven en koelkast', 'Ieder apparaat een eigen groep of stopcontact, achter het apparaat.', 780, 300),
]
def html():
    b = ''.join(f'<button type="button" class="kh-p" data-i="{i}" data-k="{k}" data-t="{t}" data-d="{d}" style="left:{x/9:.2f}%;top:{(y+10)/5.2:.2f}%" aria-label="{t}"><span></span></button>'
                for i, (k, t, d, x, y) in enumerate(H))
    return (b + '<p class="kh-tip">Klik op de punten</p></div><div class="kh-c" aria-live="polite"><span class="kh-n">1/' + str(len(H)) + '</span><b>' + H[0][1] + '</b><p>' + H[0][2] + '</p>'
            '<div class="kh-a"><a class="kh-add" href="#samenstellen" data-kp-pick="' + H[0][0] + '" data-kp-add>+ Zet in mijn keukenklus</a><button type="button" class="kh-nx" aria-label="Volgende onderdeel">Volgende →</button></div></div>')
def run():
    p = os.path.join(C, 'keuken-voorbereiden.html'); s = open(p, encoding='utf-8').read()
    if 'class="kh-w"' in s: return 'al'
    a = '<div class="kb-v"><svg class="kl"'
    assert a in s
    i = s.index(a) + len('<div class="kb-v">'); j = s.index('</svg>', i) + len('</svg>')
    s = s[:i] + '<div class="kh-w" data-kh><div class="kh-s">' + s[i:j] + html() + '</div>' + s[j:]
    open(p, 'w', encoding='utf-8').write(s); return 'ok'

JS = r'''
/* Bovenkant keukenpagina: aanklikbare punten op de tekening, loopt vanzelf rond tot de bezoeker klikt */
(function(){
  var W=document.querySelector('[data-kh]'); if(!W) return;
  var P=[].slice.call(W.querySelectorAll('.kh-p')), C=W.querySelector('.kh-c'), add=C.querySelector('.kh-add'), nx=C.querySelector('.kh-nx'), cur=0, auto=true, t=null, vis=true;
  function set(i){cur=(i+P.length)%P.length;var b=P[cur];
    P.forEach(function(x){x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b?'true':'false')});
    C.querySelector('b').textContent=b.dataset.t;C.querySelector('p').textContent=b.dataset.d;C.querySelector('.kh-n').textContent=(cur+1)+'/'+P.length;
    add.setAttribute('data-kp-pick',b.dataset.k);add.textContent='+ Zet in mijn keukenklus';
    C.classList.remove('pop');void C.offsetWidth;C.classList.add('pop');
    W.style.setProperty('--hx',b.style.left);W.style.setProperty('--hy',b.style.top)}
  function stop(){auto=false;clearInterval(t);W.classList.add('kh-user')}
  P.forEach(function(b,i){b.addEventListener('click',function(){stop();set(i)});b.addEventListener('mouseenter',function(){if(!auto)set(i)})});
  nx.addEventListener('click',function(){stop();set(cur+1)});
  add.addEventListener('click',function(){stop();setTimeout(function(){add.textContent='✓ Toegevoegd'},50)});
  if('IntersectionObserver' in window)new IntersectionObserver(function(es){vis=es[0].isIntersecting}).observe(W);
  var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  set(0); if(!rm) t=setInterval(function(){if(auto&&vis&&!document.hidden)set(cur+1)},3200);
})();
'''
PICK_OLD = "var v=a.getAttribute('data-kp-pick'); if(v==='alles'){all(true)} else {all(false); v.split(',').forEach(function(k){on[k]=true}); upd(); show(v.split(',')[0])}"
PICK_NEW = "var v=a.getAttribute('data-kp-pick'); if(v==='alles'){all(true)} else {if(!a.hasAttribute('data-kp-add'))all(false); v.split(',').forEach(function(k){on[k]=true}); upd(); show(v.split(',')[0])}"
CSS = r'''
/* kk2 */
.kh-w{position:relative}.kh-s{position:relative}
.kh-p{position:absolute;width:30px;height:30px;margin:-15px 0 0 -15px;padding:0;border:0;border-radius:50%;background:transparent;cursor:pointer;z-index:2}
.kh-p span{position:absolute;inset:7px;border-radius:50%;background:#ffb800;box-shadow:0 0 0 3px rgba(7,29,22,.9);transition:transform .25s,background .25s}
.kh-p:before{content:"";position:absolute;inset:0;border-radius:50%;background:#ffb800;opacity:.45;animation:khp 2s ease-out infinite}
.kh-p:nth-child(2n):before{animation-delay:.5s}.kh-p:nth-child(3n):before{animation-delay:1s}
.kh-p:hover span,.kh-p:focus-visible span{transform:scale(1.25)}
.kh-p.on span{background:#fff;transform:scale(1.35)}
.kh-p.on:before{background:#fff;opacity:.6}
.kh-p:focus-visible{outline:2px solid #fff;outline-offset:3px}
@keyframes khp{0%{transform:scale(.6);opacity:.6}100%{transform:scale(2.1);opacity:0}}
.kh-s:after{content:"";position:absolute;left:var(--hx,50%);top:var(--hy,50%);width:120px;height:120px;margin:-60px 0 0 -60px;border-radius:50%;background:radial-gradient(circle,rgba(255,184,0,.32),rgba(255,184,0,0) 70%);pointer-events:none;transition:left .6s ease,top .6s ease}
.kh-c{position:relative;margin:14px 0 0 auto;width:min(420px,100%);padding:14px 16px 12px;border-radius:14px;background:rgba(7,29,22,.94);border:1px solid rgba(255,184,0,.35);color:#dfeae5;box-shadow:0 18px 40px rgba(0,0,0,.35);z-index:3}
.kh-c.pop{animation:tb3pop .4s both}
.kh-c b{display:block;color:#ffb800;font:700 16px/1.3 var(--f-head)}
.kh-c p{margin:4px 0 10px;font-size:14px;line-height:1.45}
.kh-n{position:absolute;right:14px;top:12px;font-size:12px;color:#7f9a8f}
.kh-a{display:flex;align-items:center;justify-content:space-between;gap:10px}
.kh-add{display:inline-block;padding:7px 12px;border-radius:999px;background:#ffb800;color:#071d16;font-weight:700;font-size:13.5px;text-decoration:none}
.kh-add:hover{background:#ffc933}
.kh-nx{border:0;background:none;color:#cfe0d8;font-weight:600;font-size:13.5px;cursor:pointer;padding:6px 2px}
.kh-tip{position:absolute;left:0;top:-6px;margin:0;padding:5px 10px;border-radius:999px;background:rgba(255,184,0,.14);color:#ffd36b;font-size:12.5px;font-weight:600;animation:khtip 2.4s ease-in-out infinite}
.kh-user .kh-tip{display:none}
@keyframes khtip{50%{transform:translateY(-4px)}}
@media (max-width:760px){.kh-c{width:auto}.kh-p{width:34px;height:34px;margin:-17px 0 0 -17px}}
@media (prefers-reduced-motion:reduce){.kh-p:before,.kh-tip{animation:none}}
'''
if __name__ == '__main__':
    print('hero', run())
    j = os.path.join(A, 'kk.js'); s = open(j, encoding='utf-8').read()
    if PICK_OLD in s: s = s.replace(PICK_OLD, PICK_NEW)
    if 'Bovenkant keukenpagina' not in s: s += JS
    open(j, 'w', encoding='utf-8').write(s)
    cp = os.path.join(A, 'style.css'); st = open(cp, encoding='utf-8').read()
    if '/* kk2 */' in st: st = st[:st.index('\n/* kk2 */')]
    open(cp, 'w', encoding='utf-8').write(st + CSS); print('ok')
