"""22 dec 18:00: rustiger kopbalk op desktop. Menu-items iets lichter, 'Storing 24/7' zonder rand
(alleen rode stip en tekst), iets meer lucht. Alleen CSS, idempotent."""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); cp = os.path.join(R, 'vasch-site', 'assets', 'style.css')
CSS = r'''
/* hdr1 */
@media (min-width:1141px){
 .h2-nav .h2-a{font-weight:500;letter-spacing:0}
 .h2-st2{border-color:transparent!important;background:none!important;padding-left:6px!important;padding-right:6px!important;font-weight:600}
 .h2-st2:hover{text-decoration:underline;text-underline-offset:4px}
 .h2-r{gap:14px}
 .h2-tel{opacity:.85;border-color:transparent!important;background:none!important}
}
'''
st = open(cp, encoding='utf-8').read()
if '/* hdr1 */' in st:
    i = st.index('\n/* hdr1 */'); k = st.find('\n/* ', i + 5); st = st[:i] + (st[k:] if k > 0 else '')
open(cp, 'w', encoding='utf-8').write(st + CSS); print('ok')
