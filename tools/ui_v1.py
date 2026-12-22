"""22 dec 18:00: één stijl voor knoppen en kopjes. Alle knoppen dezelfde ronding (10px), dezelfde letterdikte;
kleine kopjes boven titels niet meer in hoofdletters. Idempotent."""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); cp = os.path.join(R, 'vasch-site', 'assets', 'style.css')
CSS = r'''
/* ui1 */
.btn,.hc-btn,.lo-btn,.f5-btn,.kh-add,.kp-qb,.fq-b,.fold-b,.chips-b,.tb9-qf .btn,.gk-v .btn{border-radius:10px}
.btn-sm{border-radius:8px}
.btn,.hc-btn,.lo-btn,.f5-btn{font-weight:700;letter-spacing:0}
.hc-btn,.lo-btn{font-size:15.5px}
.eyebrow,.hc-eb,.hc-k,.tb3-eb,.bd-eb,.eb2,.kcl h3,.hc-cert span,.tbw-eye,.lfv-k,.tbc-k,.dd2-h,.h2-mh,.av3-k,.mrk-t,.tbx-h,.f4 h3,.ft h4{text-transform:none!important;letter-spacing:0!important}
.hc-eb,.hc-k,.tb3-eb,.bd-eb,.eb2,.tbw-eye,.tbx-h{font-size:14.5px!important;font-weight:600!important}
'''
st = open(cp, encoding='utf-8').read()
if '/* ui1 */' in st:
    i = st.index('\n/* ui1 */'); k = st.find('\n/* ', i + 5); st = st[:i] + (st[k:] if k > 0 else '')
open(cp, 'w', encoding='utf-8').write(st + CSS); print('ok')
