"""22 dec 14:00: Google-score in de bovenkant (5,0 uit 12 Google-reviews, gezien in Bedrijfsprofiel 22 dec 2026). Draai na tb_v10.py.
Bijwerken als het aantal reviews verandert: pas REV hieronder aan en draai opnieuw."""
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); C = os.path.join(R, 'vasch-site', 'content'); A = os.path.join(R, 'vasch-site', 'assets')
REV = '<li class="tb11-g"><span aria-hidden="true">★★★★★</span> 5,0 uit 12 Google-reviews</li>'
def run():
    for f, a in [('thuisbatterij.html', '<ul class="tb3-ticks">'), ('thuisbatterij-amersfoort.html', '<ul class="x-ticks">')]:
        p = os.path.join(C, f); s = open(p, encoding='utf-8').read()
        s = re.sub(r'<li class="tb11-g">.*?</li>', '', s)
        assert a in s; s = s.replace(a, a + REV, 1); open(p, 'w', encoding='utf-8').write(s)
    cp = os.path.join(A, 'style.css'); st = open(cp, encoding='utf-8').read()
    if '/* tb11 */' not in st:
        open(cp, 'a', encoding='utf-8').write('\n/* tb11 */\n.tb11-g{color:#fff;font-weight:600}.tb11-g:before{display:none!important}.tb11-g span{color:#ffb800;letter-spacing:1px;margin-right:4px}\n.x-ticks .tb11-g:before{display:none!important}\n')
def stat():
    p = os.path.join(C, 'thuisbatterij.html'); s = open(p, encoding='utf-8').read()
    s = s.replace('<b>60–80%</b><span>zonnestroom zelf gebruiken</span><small>Met een batterij, tegen ongeveer 30% zonder.</small>',
                  '<b>60–70%</b><span>zonnestroom zelf gebruiken</span><small>Met een batterij, tegen ongeveer 25% zonder (RVO).</small>')
    open(p, 'w', encoding='utf-8').write(s)
run(); stat(); print('ok')
