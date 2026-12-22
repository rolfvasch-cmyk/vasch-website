"""22 dec 13:31 (Rolf: 'pas dit allemaal aan, kijk wat nog beter kan los van foto's, zet live'). Draai na tb_v9.py. Idempotent.
- Mobiel: op /thuisbatterij/ eerst de kop en het korte formulier, daarna de animatie (formulier boven de vouw)
- Rekentool: kort formulier in het slotblok (na het rekenen is het moment om te vragen)
- Keuzehulp: lege H2 voor het advies krijgt een standaardtekst (JS vult hem daarna)
- Amersfoort: H2 van het cijferblok niet meer bijna gelijk aan 'Waarom nu een thuisbatterij in Amersfoort?'"""
import os, importlib.util
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
C = os.path.join(R, 'vasch-site', 'content'); A = os.path.join(R, 'vasch-site', 'assets')
sp = importlib.util.spec_from_file_location('v9', os.path.join(R, 'tools', 'tb_v9.py')); v9 = importlib.util.module_from_spec(sp); sp.loader.exec_module(v9)
def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)

def rekentool():
    p = os.path.join(C, 'thuisbatterij-terugverdientijd-berekenen.html'); s = rd(p)
    if 'data-tb9-qf' in s: return 'al'
    a = '<section class="x-cta"><div class="c"><h2>Wilt u weten wat het bij u oplevert?</h2>'
    assert a in s
    k = s.find('</section>', s.find(a))
    s = s[:k] + '<div class="c tb10-cf">' + v9.qform('rekentool-slot') + '</div>' + s[k:]
    k = s.find('</section>', s.find(a)) + len('</section>')
    s = s[:k] + v9.QJS + s[k:]
    wr(p, s); return 'ok'

def keuzehulp():
    p = os.path.join(C, 'thuisbatterij-keuzehulp.html'); s = rd(p)
    if '<h2 class="tbw-rh"></h2>' not in s: return 'al'
    wr(p, s.replace('<h2 class="tbw-rh"></h2>', '<h2 class="tbw-rh">Ons advies voor uw thuisbatterij</h2>', 1)); return 'ok'

def amersfoort():
    p = os.path.join(C, 'thuisbatterij-amersfoort.html'); s = rd(p)
    o = '<h2>Waarom een thuisbatterij in Amersfoort loont</h2>'
    if o not in s: return 'al'
    wr(p, s.replace(o, '<h2>Thuisbatterij Amersfoort: de cijfers</h2>', 1)); return 'ok'

CSS = r'''
/* tb10 */
@media (max-width:760px){.tb3-hero .tb3-v{order:0;margin-top:22px}}
.tb10-cf{margin-top:8px}.tb10-cf .tb9-qf{margin:20px 0 0}
'''
if __name__ == '__main__':
    print('rekentool', rekentool()); print('keuzehulp', keuzehulp()); print('amersfoort', amersfoort())
    cp = os.path.join(A, 'style.css'); st = rd(cp)
    if '/* tb10 */' not in st: open(cp, 'a', encoding='utf-8').write(CSS)
    print('css ok')
