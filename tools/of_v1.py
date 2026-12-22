"""22 dec 18:00: offerteformulier op mobiel sneller in beeld. Foto boven het formulier weg op mobiel,
keuzetegels compacter (2 kolommen, kleiner icoon). Alleen CSS, idempotent."""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); cp = os.path.join(R, 'vasch-site', 'assets', 'style.css')
CSS = r'''
/* of1 */
@media (max-width:760px){
 .page-of2 .seo-figw{display:none}
 .page-of2 .of-tiles{grid-template-columns:1fr 1fr!important;gap:8px!important}
 .page-of2 .of-tile{min-height:0!important;padding:12px!important;gap:8px!important;flex-direction:column;align-items:flex-start!important;border-radius:12px!important}
 .page-of2 .of-ti{width:34px!important;height:34px!important;border-radius:10px!important}
 .page-of2 .of-ti svg{width:18px;height:18px}
 .page-of2 .of-tt b{font-size:15px;line-height:1.25}
 .page-of2 .of-tt small{font-size:12.5px;line-height:1.3}
}
'''
st = open(cp, encoding='utf-8').read()
if '/* of1 */' in st:
    i = st.index('\n/* of1 */'); k = st.find('\n/* ', i + 5); st = st[:i] + (st[k:] if k > 0 else '')
open(cp, 'w', encoding='utf-8').write(st + CSS); print('ok')
