"""22 dec: kleine designcorrecties na controle van de inhoudspagina's. Idempotent."""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); cp = os.path.join(R, 'vasch-site', 'assets', 'style.css')
CSS = r'''
/* qa1 */
.hc-br li{color:#6f7d77}
.rv-mini-a small a,.rv-src a{color:inherit;text-decoration:underline;text-underline-offset:2px}
'''
st = open(cp, encoding='utf-8').read()
if '/* qa1 */' in st:
    i = st.index('\n/* qa1 */'); j = st.find('\n/* ', i + 5); st = st[:i] + (st[j:] if j > 0 else '')
open(cp, 'w', encoding='utf-8').write(st + CSS); print('ok')
