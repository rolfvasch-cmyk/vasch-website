"""22 dec 13:24 (Rolf: '5 tot 11 verbeteren'). Draai na tb_v8.py. Idempotent.
5  Kort formulier in de bovenkant (postcode, huisnummer, zonnepanelen) -> offerte ingevuld. Postcode/huisnummer gaan via
   sessionStorage, niet via de URL.
6  Amersfoort-pagina: blok 'Amersfoort in cijfers' (Stedin, vol net station Amersfoort 5 met wijken, 25% -> 60-70% eigen gebruik).
   Bronnen: Stedin congestiemanagementonderzoek Amersfoort 5 (4 juni 2024); RVO Monitor Zon-PV 2025 (TKI).
7  Combi-aanbod: thuisbatterij + groepenkast + laadpaal (Laadpuntsnel) + zonnepanelen aansluiten, aanklikbaar -> offerte.
8  Mobiel korter: kaartrijen als veegrij, vergelijktabel SigenStor/Neo inklapbaar."""
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
C = os.path.join(R, 'vasch-site', 'content'); A = os.path.join(R, 'vasch-site', 'assets')
def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)
CK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg>'

def qform(bron, dark=True):
    return (f'<form class="tb9-qf{"" if dark else " tb9-qf--l"}" action="{{{{U}}}}/offerte/" method="get" data-tb9-qf data-bron="{bron}">'
            '<p class="tb9-qh"><b>Uw vaste prijs aanvragen</b><span>Meestal binnen 1 werkdag reactie</span></p>'
            '<div class="tb9-qr"><label><span>Postcode</span><input name="pc" inputmode="text" autocomplete="postal-code" placeholder="3811 AB" maxlength="7" required></label>'
            '<label class="tb9-hn"><span>Huisnr.</span><input name="hn" inputmode="numeric" autocomplete="address-line2" placeholder="12" maxlength="6" required></label></div>'
            '<fieldset class="tb9-zp"><legend>Heeft u zonnepanelen?</legend>'
            '<label><input type="radio" name="zp" value="ja" checked><span>Ja</span></label>'
            '<label><input type="radio" name="zp" value="komt"><span>Komen er</span></label>'
            '<label><input type="radio" name="zp" value="nee"><span>Nee</span></label></fieldset>'
            '<button class="btn btn-cta" type="submit">Vraag uw prijs aan</button>'
            '<small>Of doe eerst de <a href="{{U}}/thuisbatterij-keuzehulp/">keuzehulp in 6 vragen</a>.</small></form>')

QJS = r'''<script>(function(){document.querySelectorAll('[data-tb9-qf]').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();
var pc=(f.pc.value||'').toUpperCase().replace(/\s+/g,''),hn=(f.hn.value||'').trim(),zp=(f.querySelector('input[name=zp]:checked')||{}).value||'ja';
if(!/^\d{4}[A-Z]{2}$/.test(pc)){f.pc.focus();f.pc.setCustomValidity('Vul een postcode in, bijvoorbeeld 3811AB');f.pc.reportValidity();f.pc.setCustomValidity('');return}
try{sessionStorage.setItem('vaschPre',JSON.stringify({postcode:pc.slice(0,4)+' '+pc.slice(4),huisnummer:hn}))}catch(x){}
if(window.gtag)gtag('event','generate_lead_start',{form:'thuisbatterij_kort'});
location.href=f.getAttribute('action')+'?dienst=duurzaam&dz_wat='+(zp==='komt'?'beide':'batterij')+'&dz_pv='+(zp==='ja'?'ja':'nee')+'&bron='+encodeURIComponent(f.dataset.bron)})})})();</script>'''

def hub_form():
    p = os.path.join(C, 'thuisbatterij.html'); s = rd(p)
    if 'data-tb9-qf' in s: return 'al'
    m = re.search(r'<div class="tb3-q">.*?</small></div>', s, re.S)
    assert m, 'tb3-q'
    s = s.replace(m.group(0), qform('thuisbatterij-bovenkant'), 1)
    s = s.replace('<div class="tb3-act"><a class="btn btn-cta" href="{{U}}/offerte/?dienst=duurzaam">Offerte aanvragen</a>', '<div class="tb3-act">', 1)
    k = s.find('</section>', s.find('<section class="tb3-hero">')) + len('</section>')
    s = s[:k] + QJS + s[k:]
    wr(p, s); return 'ok'

CIJF = ('<section class="x-sec tb9-cijf"><div class="c"><div class="x-head"><p class="eyebrow">Amersfoort in cijfers</p><h2>Waarom een thuisbatterij in Amersfoort loont</h2></div>'
        '<div class="tb9-cg" data-tb3-rv>'
        '<div class="tb9-c"><b>Stedin</b><span>is uw netbeheerder</span><p>Wij regelen de aansluiting en melden de batterij aan. U hoeft zelf niets met Stedin te regelen.</p></div>'
        '<div class="tb9-c"><b data-tb9-n="6">0</b><span>wijken op een vol stroomnet</span><p>Station Amersfoort 5 van Stedin zit aan de grens. Het voedt Vathorst, Hooglanderveen, De Hoef, Zielhorst, Kattebroek en Calveen.</p></div>'
        '<div class="tb9-c"><b><span data-tb9-n="25">0</span>% → <span data-tb9-n="70">0</span>%</b><span>eigen zonnestroom zelf gebruiken</span><p>Zonder batterij gebruikt een huishouden ongeveer een kwart van zijn zonnestroom zelf; met een thuisbatterij 60 tot 70 procent.</p></div>'
        '</div><p class="tb9-src">Bronnen: Stedin, congestieonderzoek Amersfoort 5 (2024); RVO Monitor Zon-PV 2025.</p></div></section>')
CJS = r'''<script>(function(){var w=document.querySelector('.tb9-cg');if(!w)return;function run(){w.querySelectorAll('[data-tb9-n]').forEach(function(e){var n=+e.dataset.tb9N,t0=performance.now();(function f(t){var k=Math.min(1,(t-t0)/1400);e.textContent=Math.round(n*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(f)})(t0)})}
if(!('IntersectionObserver' in window)){w.classList.add('in');run();return}var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){w.classList.add('in');run();io.disconnect()}})},{rootMargin:'0px 0px -15% 0px'});io.observe(w)})();</script>'''

def amersfoort():
    p = os.path.join(C, 'thuisbatterij-amersfoort.html'); s = rd(p)
    if 'tb9-cijf' in s: return 'al'
    a = '<div class="x-act"><a class="btn btn-cta" href="{{U}}/offerte/?dienst=duurzaam">Offerte aanvragen</a>'
    assert a in s
    s = s.replace(a, qform('thuisbatterij-amersfoort') + '<div class="x-act">', 1)
    k = s.find('</section>', s.find('<section class="x-hero">')) + len('</section>')
    s = s[:k] + QJS + s[k:]
    k = s.find('Waarom nu een thuisbatterij in Amersfoort?'); k = s.find('</section>', k) + len('</section>')
    s = s[:k] + '\n' + CIJF + CJS + s[k:]
    wr(p, s); return 'ok'

COMBI = ('<section class="x-sec tb9-combi" id="combinatie"><div class="c tb9-cbg"><div><p class="eyebrow">Alles in één keer</p>'
         '<h2>Thuisbatterij combineren met de rest van uw installatie</h2>'
         '<p class="x-lead">Omdat wij elektrotechnisch installateur zijn, doen wij de batterij en het werk eromheen in dezelfde klus. Eén planning, één keer de meterkast open en één aanspreekpunt. Kies wat u erbij wilt:</p>'
         '<div class="tb9-opts" data-tb9-combi>'
         f'<label class="tb9-o on"><input type="checkbox" checked disabled value="Thuisbatterij"><span class="tb9-oi">{CK}</span><b>Thuisbatterij</b><small>Geplaatst, aangesloten en ingesteld</small></label>'
         f'<label class="tb9-o"><input type="checkbox" value="Groepenkast uitbreiden of vervangen"><span class="tb9-oi">{CK}</span><b>Groepenkast</b><small>Uitbreiden of vervangen, met ruimte voor later</small></label>'
         f'<label class="tb9-o"><input type="checkbox" value="Laadpaal (via Laadpuntsnel)"><span class="tb9-oi">{CK}</span><b>Laadpaal</b><small>Via ons zusterbedrijf Laadpuntsnel, slim gekoppeld aan de batterij</small></label>'
         f'<label class="tb9-o"><input type="checkbox" value="3-fase aansluiting"><span class="tb9-oi">{CK}</span><b>3-fase aansluiting</b><small>Meer vermogen voor batterij, kookplaat en warmtepomp</small></label>'
         f'<label class="tb9-o"><input type="checkbox" value="Zonnepanelen aansluiten"><span class="tb9-oi">{CK}</span><b>Zonnepanelen aansluiten</b><small>Omvormer en eigen groep in de meterkast</small></label>'
         '</div><div class="tb9-cbr"><p><b data-tb9-cnt>1</b> onderdeel in één offerte</p><a class="btn btn-cta" data-tb9-go href="{{U}}/offerte/?dienst=duurzaam&amp;dz_wat=batterij&amp;bron=combinatie">Vraag een offerte voor deze combinatie aan</a></div></div>'
         '<div class="tb9-cbv" aria-hidden="true"><svg viewBox="0 0 320 300"><rect x="20" y="40" width="120" height="220" rx="14" class="k1"/><path d="M40 80h80M40 110h80M40 140h80M40 170h80" class="k2"/>'
         '<rect x="190" y="110" width="90" height="150" rx="12" class="k3"/><path d="M205 150h60M205 190h60M205 230h60" class="k4"/><path class="tb9-fl" d="M140 120C170 120 175 140 190 150"/><path class="tb9-fl tb9-fl2" d="M140 200C170 200 175 210 190 220"/>'
         '<text x="80" y="285" text-anchor="middle">Meterkast</text><text x="235" y="285" text-anchor="middle">Batterij</text></svg></div></div></section>')
COMBIJS = r'''<script>(function(){var w=document.querySelector('[data-tb9-combi]');if(!w)return;var go=document.querySelector('[data-tb9-go]'),cnt=document.querySelector('[data-tb9-cnt]'),base=go.getAttribute('href');
function up(){var v=[].slice.call(w.querySelectorAll('input:checked')).map(function(i){return i.value});w.querySelectorAll('.tb9-o').forEach(function(l){l.classList.toggle('on',l.querySelector('input').checked)});
cnt.textContent=v.length;cnt.nextSibling.textContent=v.length===1?' onderdeel in één offerte':' onderdelen in één offerte';cnt.classList.remove('pop');void cnt.offsetWidth;cnt.classList.add('pop');
go.href=base+'&uitslag='+encodeURIComponent('Combinatie: '+v.join(', '))}w.addEventListener('change',up);up()})();</script>'''

def combi():
    p = os.path.join(C, 'thuisbatterij.html'); s = rd(p)
    if 'tb9-combi' in s: return 'al'
    k = s.find('<section class="x-sec tb6-team"'); assert k > 0
    s = s[:k] + COMBI + COMBIJS + '\n' + s[k:]
    wr(p, s); return 'ok'

def mobiel():
    p = os.path.join(C, 'thuisbatterij.html'); s = rd(p)
    if 'tb9-cmpd' in s: return 'al'
    m = re.search(r'<div class="sgc-cmp"><h3>Verschil tussen SigenStor en SigenStor Neo</h3>(.*?)</div></div></div>(?=</div></section>)', s, re.S)
    if m:
        inner = m.group(1)
        s = s.replace(m.group(0), '<details class="tb5-more tb9-cmpd"><summary>Verschil tussen SigenStor en SigenStor Neo</summary><div class="tb5-mb"><div class="sgc-cmp">' + inner + '</div></div></div></details>', 1)
    wr(p, s); return 'ok' if m else 'tabel niet gevonden'

def offerte_js():
    p = os.path.join(A, 'offerte.js'); s = rd(p)
    if 'vaschPre' in s: return 'al'
    a = '  /* voorinvullen via de URL */'
    assert a in s
    add = ("  /* korte formulieren (thuisbatterij): postcode en huisnummer via sessionStorage, niet via de URL */\n"
           "  try{var vp=JSON.parse(sessionStorage.getItem('vaschPre')||'null');if(vp){sessionStorage.removeItem('vaschPre');setTimeout(function(){"
           "[['ofpc',vp.postcode],['ofhn',vp.huisnummer]].forEach(function(x){var el=document.getElementById(x[0]);if(el&&x[1]&&!el.value){el.value=x[1];"
           "try{el.dispatchEvent(new Event('input',{bubbles:true}))}catch(e){}}});var pc=document.getElementById('ofpc');if(pc)try{pc.dispatchEvent(new Event('blur'))}catch(e){}},50)}}catch(e){}\n")
    s = s.replace(a, add + a, 1); wr(p, s); return 'ok'

CSS = r'''
/* tb9 */
.tb9-qf{margin:24px 0 0;padding:18px 20px;border-radius:16px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.16);max-width:520px;animation:tb3pop .7s .2s both}
.tb9-qh{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:4px 12px;margin:0 0 12px}
.tb9-qh b{color:#fff;font:700 17px/1.2 var(--f-head)}.tb9-qh span{color:#7fd0ab;font-size:13px}
.tb9-qr{display:grid;grid-template-columns:1fr 110px;gap:10px}
.tb9-qf label>span,.tb9-zp legend{display:block;font-size:12.5px;color:#9fbab0;margin-bottom:4px;padding:0}
.tb9-qf input[type=text],.tb9-qf input:not([type]),.tb9-qf input[inputmode]{width:100%;box-sizing:border-box;height:46px;border-radius:10px;border:1px solid rgba(255,255,255,.25);background:#fff;padding:0 12px;font-size:16px;color:#16241f}
.tb9-zp{border:0;margin:12px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.tb9-zp legend{width:100%}
.tb9-zp label{flex:1 1 0;min-width:80px}
.tb9-zp input{position:absolute;opacity:0}
.tb9-zp label span{display:block;text-align:center;padding:10px 8px;border-radius:10px;border:1px solid rgba(255,255,255,.3);color:#fff;font-weight:600;cursor:pointer;transition:background .2s,color .2s,transform .2s}
.tb9-zp input:checked+span{background:#ffb800;border-color:#ffb800;color:#0b3d2c;transform:translateY(-1px)}
.tb9-zp input:focus-visible+span{outline:2px solid #ffd966;outline-offset:2px}
.tb9-qf .btn{width:100%;justify-content:center;margin-top:14px}
.tb9-qf small{display:block;margin-top:10px;color:#9fbab0;font-size:13.5px}.tb9-qf small a{color:#ffd966}
.tb9-qf--l{background:#f2f8f5;border-color:#dcebe4;margin:20px 0 6px}
.tb9-qf--l .tb9-qh b{color:#16241f}.tb9-qf--l .tb9-qh span{color:#2fa36f}
.tb9-qf--l label>span,.tb9-qf--l .tb9-zp legend,.tb9-qf--l small{color:#4d5d57}.tb9-qf--l small a{color:#0b3d2c}
.tb9-qf--l input[inputmode]{border-color:#cfdcd6}
.tb9-qf--l .tb9-zp label span{border-color:#cfdcd6;color:#16241f;background:#fff}
.tb9-qf--l .tb9-zp input:checked+span{background:#ffb800;border-color:#ffb800;color:#0b3d2c}
.tb9-cg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.tb9-c{padding:22px;border-radius:18px;background:#0b3d2c;color:#cfe0d8;opacity:0;transform:translateY(18px);transition:opacity .6s,transform .6s}
.tb9-cg.in .tb9-c{opacity:1;transform:none}.tb9-cg.in .tb9-c:nth-child(2){transition-delay:.15s}.tb9-cg.in .tb9-c:nth-child(3){transition-delay:.3s}
.tb9-c>b{display:block;font:800 clamp(30px,3.4vw,42px)/1 var(--f-head);color:#ffb800;letter-spacing:-.02em}
.tb9-c>span{display:block;margin:6px 0 10px;color:#fff;font-weight:600}
.tb9-c p{margin:0;font-size:14.5px;line-height:1.5}
.tb9-src{margin:12px 0 0;font-size:12.5px;color:#6b7c76}
.tb9-cbg{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:32px 56px;align-items:center}
.tb9-opts{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px;margin:18px 0}
.tb9-o{position:relative;display:block;padding:14px 14px 14px 48px;border-radius:14px;border:1.5px solid #dfe8e4;background:#fff;cursor:pointer;transition:border-color .2s,box-shadow .2s,transform .2s}
.tb9-o input{position:absolute;opacity:0}
.tb9-oi{position:absolute;left:14px;top:15px;width:22px;height:22px;border-radius:6px;border:1.5px solid #b9cac3;display:grid;place-items:center;color:transparent;transition:background .2s,border-color .2s,color .2s}
.tb9-oi svg{width:14px;height:14px}
.tb9-o b{display:block;font-size:15.5px;color:#16241f}.tb9-o small{display:block;margin-top:3px;font-size:13px;color:#5c6b65;line-height:1.4}
.tb9-o.on{border-color:#2fa36f;box-shadow:0 10px 24px rgba(11,61,44,.1)}
.tb9-o.on .tb9-oi{background:#2fa36f;border-color:#2fa36f;color:#fff}
.tb9-o:hover{transform:translateY(-2px)}
.tb9-o:has(input:focus-visible){outline:2px solid #ffb800;outline-offset:2px}
.tb9-cbr{display:flex;flex-wrap:wrap;align-items:center;gap:12px 20px}
.tb9-cbr p{margin:0;color:#4d5d57}.tb9-cbr p b{display:inline-block;font:800 24px/1 var(--f-head);color:#0b3d2c}
.tb9-cbr b.pop{animation:tb9pop .45s ease}
@keyframes tb9pop{40%{transform:scale(1.45);color:#2fa36f}}
.tb9-cbv svg{width:100%;height:auto}
.tb9-cbv .k1,.tb9-cbv .k3{fill:#f2f8f5;stroke:#0b3d2c;stroke-width:3}.tb9-cbv .k2{stroke:#7fd0ab;stroke-width:8;stroke-linecap:round}.tb9-cbv .k4{stroke:#2fa36f;stroke-width:10;stroke-linecap:round}
.tb9-cbv .tb9-fl{fill:none;stroke:#ffb800;stroke-width:5;stroke-linecap:round;stroke-dasharray:2 12;animation:tb3dash .7s linear infinite}
.tb9-cbv .tb9-fl2{animation-direction:reverse}
.tb9-cbv text{font-size:14px;fill:#4d5d57;font-weight:600}
@media (max-width:980px){.tb9-cg{grid-template-columns:1fr}.tb9-cbg{grid-template-columns:1fr}.tb9-cbv{display:none}}
@media (max-width:760px){
 .tbx3 .tbx3-g,.tb3-fx,.tb7-w3,.tb7-ep,.tb6-pr,.tb9-cg{display:flex!important;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;padding-bottom:10px;margin-right:-20px;padding-right:20px;-webkit-overflow-scrolling:touch}
 .tbx3 .tbx3-g>*,.tb3-fx>li,.tb7-w3>li,.tb7-ep>li,.tb6-pr>*,.tb9-cg>*{flex:0 0 82%;scroll-snap-align:start}
 .tbx3 .tbx3-g::-webkit-scrollbar,.tb3-fx::-webkit-scrollbar,.tb7-w3::-webkit-scrollbar,.tb7-ep::-webkit-scrollbar,.tb6-pr::-webkit-scrollbar{height:4px}
 .tb9-veeg{display:block;font-size:12.5px;color:#6b7c76;margin:-4px 0 8px}
}
'''

if __name__ == '__main__':
    print('5 hub', hub_form()); print('5+6 amersfoort', amersfoort()); print('7 combi', combi()); print('8 mobiel', mobiel()); print('offerte.js', offerte_js())
    cp = os.path.join(A, 'style.css'); st = rd(cp)
    if '/* tb9 */' not in st: open(cp, 'a', encoding='utf-8').write(CSS)
    print('css ok')
