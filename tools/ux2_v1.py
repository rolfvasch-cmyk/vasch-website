"""Rolf 23 dec 06:30: (1) niet 2x 'Offerte' bij openen: onderbalk pas tonen als de knop bovenaan uit beeld is;
(2) bovenkant homepage op mobiel rustiger: tekst + knoppen eerst, tekening daarna, lichte uitlegkaart;
(3) tekst 'Elektricien Amersfoort en omgeving' meer lucht. Idempotent."""
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); S = os.path.join(R, 'vasch-site')
js = os.path.join(S, 'assets', 'site.js'); s = open(js, encoding='utf-8').read()
s = re.sub(r'/\* ux2 \*/.*?/\* ux2-end \*/\n?', '', s, flags=re.S)
s += """/* ux2 */
(function(){var B=document.querySelector('.stick');if(!B||!('IntersectionObserver' in window))return;
var c=document.querySelector('main .nw-act,main .x-act,main .tb3-act,main .hc-act');if(!c)return;var H=document.documentElement;
new IntersectionObserver(function(e){H.classList.toggle('stk-off',e[0].isIntersecting)}).observe(c)})();
/* ux2-end */
"""
open(js, 'w', encoding='utf-8').write(s)
css = os.path.join(S, 'assets', 'style.css'); c = open(css, encoding='utf-8').read()
c = re.sub(r'/\* ux2 \*/.*?/\* ux2-end \*/\n?', '', c, flags=re.S)
c += """/* ux2 */
.stick{transition:transform .25s ease}
html.stk-off .stick{transform:translateY(110%)}
@media (max-width:760px){.wa{transition:bottom .25s ease}html.stk-off .wa{bottom:20px}}
.nw-hero .kh-c{background:#fff;color:var(--nw-ink);border:1px solid #dfe5e1;box-shadow:0 14px 34px rgba(13,34,25,.12)}
.nw-hero .kh-c b{color:var(--nw-kast)}
.nw-hero .kh-c p{color:#3f4d47}
.nw-hero .kh-n{color:#8a9690}
.nw-hero .kh-nx{color:var(--nw-kast)}
@media (max-width:760px){
 .nw .nw-lead{order:2;margin-top:14px}
 .nw-act{order:3}
 .nw-rv{order:4}
 .nw-hero-v{order:5;margin:34px -6px 0}
}
.wk-sec .x-split p{margin:0}
.wk-sec .x-split p+p{margin-top:16px}
.wk-sec .x-split p:last-child{margin-top:20px}
.nw .wkm-h{margin:24px 0 10px;font-size:26px;line-height:1.12}
.nw .wkm-adv{margin:0 0 22px;line-height:1.55}
.nw .wkm-dk{margin:4px 0 6px}
.nw .wkm-do{margin-bottom:24px}
.nw .wkm-l{margin-bottom:8px}
/* ux2-end */
"""
open(css, 'w', encoding='utf-8').write(c); print('ok')
