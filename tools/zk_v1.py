"""22 dec 18:00: zakelijke pagina's en reviews. Pijlen in de lege review-knoppen (waren leeg),
'Zo werken wij' op mobiel 2x2 in plaats van 4 hoge blokken. Alleen CSS, idempotent."""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); cp = os.path.join(R, 'vasch-site', 'assets', 'style.css')
CSS = r'''
/* zk1 */
.rv-b:empty::before{content:"";width:9px;height:9px;border:solid currentColor;border-width:0 2px 2px 0;transform:translateX(2px) rotate(135deg)}
.rv-next:empty::before{transform:translateX(-2px) rotate(-45deg)}
@media (max-width:760px){
 .sd-st.x-steps{display:grid!important;grid-template-columns:1fr 1fr!important;gap:18px 14px!important}
 .sd-st.x-steps>li{padding-top:12px!important;margin:0!important}
 .sd-st.x-steps>li b{font-size:16px}
 .sd-st.x-steps>li p{font-size:14px;line-height:1.45;margin-top:4px}
}
'''
st = open(cp, encoding='utf-8').read()
if '/* zk1 */' in st:
    i = st.index('\n/* zk1 */'); k = st.find('\n/* ', i + 5); st = st[:i] + (st[k:] if k > 0 else '')
open(cp, 'w', encoding='utf-8').write(st + CSS); print('ok')
