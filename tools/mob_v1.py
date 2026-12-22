"""22 dec 15:39: korter op mobiel. Lange uitlegartikelen (article.lf-a) op mobiel ingeklapt met 'Lees verder'
(tekst blijft in de pagina voor Google); kaartgrids op kookeiland en Amersfoort als veegrij. Idempotent."""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); A = os.path.join(R, 'vasch-site', 'assets')
JS = r'''
/* Mobiel: lange uitleg inklappen met 'Lees verder' (22 dec) */
(function(){
  if(!window.matchMedia||!matchMedia('(max-width:760px)').matches||/privacy|voorwaarden|cookie/.test(location.pathname))return;
  var L=[].slice.call(document.querySelectorAll('article.lf-a')).filter(function(a){return !a.closest('details')});
  function open(a){if(!a.classList.contains('fold'))return;a.classList.remove('fold');var b=a.nextElementSibling;if(b&&b.classList.contains('fold-b'))b.remove()}
  L.forEach(function(a){if(a.scrollHeight<1100)return;a.classList.add('fold');var b=document.createElement('button');b.type='button';b.className='fold-b';b.textContent='Lees verder';
    b.addEventListener('click',function(){open(a);if(window.gtag)gtag('event','lees_verder',{pagina:location.pathname})});a.parentNode.insertBefore(b,a.nextSibling)});
  function hash(){var h=location.hash&&document.getElementById(decodeURIComponent(location.hash.slice(1)));if(h){var a=h.closest&&h.closest('article.fold');if(a){open(a);setTimeout(function(){h.scrollIntoView()},30)}}}
  window.addEventListener('hashchange',hash);hash();
  document.addEventListener('click',function(e){var l=e.target.closest&&e.target.closest('a[href^="#"]');if(!l)return;var t=document.getElementById(decodeURIComponent(l.getAttribute('href').slice(1)));if(t){var a=t.closest('article.fold');if(a)open(a)}},true);
})();
'''

JS2 = r"""
/* Lange vragenlijsten: eerst 6 vragen, dan 'Toon alle vragen' (22 dec) */
(function(){
  var seen=[];document.querySelectorAll('details').forEach(function(d){var p=d.parentElement;if(seen.indexOf(p)<0)seen.push(p)});
  seen.forEach(function(p){var D=[].slice.call(p.children).filter(function(c){return c.tagName==='DETAILS'});if(D.length<9||p.closest('.tb5-mb'))return;
    D.slice(6).forEach(function(d){d.classList.add('fq-x')});p.classList.add('fq-c');
    var b=document.createElement('button');b.type='button';b.className='fq-b';b.textContent='Toon alle '+D.length+' vragen';
    b.addEventListener('click',function(){p.classList.remove('fq-c');b.remove()});D[D.length-1].after(b);
    if(location.hash){var t=document.getElementById(location.hash.slice(1));if(t&&p.contains(t))p.classList.remove('fq-c')}});
})();
"""
CSS = r'''
/* mob1 */
.fq-c .fq-x{display:none}
.fq-b{margin:14px 0 0;padding:11px 18px;border-radius:999px;border:1.5px solid #0b3d2c;background:#fff;color:#0b3d2c;font-weight:800;font-size:15px;cursor:pointer}
.fq-b:hover{background:#0b3d2c;color:#fff}
@media (max-width:760px){
 article.lf-a.fold{max-height:760px;overflow:hidden;position:relative}
 article.lf-a.fold:after{content:"";position:absolute;left:0;right:0;bottom:0;height:160px;background:linear-gradient(rgba(255,255,255,0),#fff 85%);pointer-events:none}
 .x-sec--stone article.lf-a.fold:after{background:linear-gradient(rgba(244,241,236,0),#f4f1ec 85%)}
 .fold-b{display:flex;align-items:center;gap:8px;margin:6px 0 0;padding:12px 18px;border-radius:999px;border:1.5px solid #0b3d2c;background:#fff;color:#0b3d2c;font-weight:800;font-size:15px;cursor:pointer}
 .fold-b:after{content:"";width:8px;height:8px;border:solid currentColor;border-width:0 2px 2px 0;transform:rotate(45deg) translateY(-2px)}
 .ks3-g{display:flex!important;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;padding-bottom:10px;margin-right:-20px;padding-right:20px;-webkit-overflow-scrolling:touch}
 .ks3-g>*{flex:0 0 82%;scroll-snap-align:start}
}
'''
s = open(os.path.join(A, 'site.js'), encoding='utf-8').read()
if "Mobiel: lange uitleg inklappen" not in s: s += JS
if "Lange vragenlijsten" not in s: s += JS2
open(os.path.join(A, 'site.js'), 'w', encoding='utf-8').write(s)
cp = os.path.join(A, 'style.css'); st = open(cp, encoding='utf-8').read()
if '/* mob1 */' in st:
    i = st.index('\n/* mob1 */'); j = st.find('\n/* ', i + 5); st = st[:i] + (st[j:] if j > 0 else '')
open(cp, 'w', encoding='utf-8').write(st + CSS)
print('ok')
