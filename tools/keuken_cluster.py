"""Keukencluster (21 dec): elke keukenpagina linkt naar alle andere keukenpagina's, gegroepeerd.
Zo staat elke keukenpagina hooguit 2 klikken van de homepage en ziet Google het onderwerp als één geheel.
Idempotent: het blok heeft marker <!--kc--> en wordt bij elke run opnieuw opgebouwd."""
import json, re, os
H = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
C = os.path.join(H, 'content')
m = json.load(open(os.path.join(C, 'manifest.json'), encoding='utf-8'))
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

DIENST = ['keuken-voorbereiden', 'keuken-voorbereiden-amersfoort', 'inductiekookplaat-aansluiten-amersfoort', 'keuken-elektra-aanleggen', 'kookgroep-aanleggen',
          'inductiekookplaat-aansluiten', 'kookeiland-aansluiten', 'leidingwerk-keuken-verleggen', 'keukenzaken']
TOOL = ['keuken-check']
KB = sorted(s for s in m if s.startswith('kennisbank-') and re.search(r'keuken|kook|inductie|perilex|afzuig|vaatwas|oven', s))
ALL = [s for s in DIENST + TOOL + KB if s in m]

def label(s):
    t = re.split(r'\s+\|\s+', m[s]['title'])[0].strip()
    return t

def block(cur):
    def col(h, items):
        li = ''.join(f'<li><b>{esc(label(s))}</b></li>' if s == cur else
                     f'<li><a href="{{{{U}}}}/{s}/">{esc(label(s))}</a></li>' for s in items if s in m)
        return f'<div><h3>{h}</h3><ul>{li}</ul></div>'
    return ('<!--kc--><section class="x-sec x-sec--stone kcl"><div class="c">'
            '<div class="x-head"><h2>Alles over uw keukeninstallatie</h2></div>'
            '<div class="kc-g">' + col('Diensten', DIENST) + col('Keuken-check', TOOL) .replace('<h3>Keuken-check</h3>', '<h3>Hulpmiddel</h3>')
            + col('Kennisbank', KB) + '</div></div></section><!--/kc-->')

n = 0
for s in ALL:
    f = os.path.join(C, s + '.html'); t = open(f, encoding='utf-8').read(); t0 = t
    t = re.sub(r'\n*<!--kc-->.*?<!--/kc-->\n*', '\n', t, flags=re.S).rstrip('\n') + '\n'
    c = t.rfind('<section class="x-cta"')
    b = block(s) + '\n\n'
    t = t[:c] + b + t[c:] if c > 0 else t + b
    if t != t0: open(f, 'w', encoding='utf-8').write(t); n += 1
cp = os.path.join(H, 'assets', 'style.css'); css = open(cp, encoding='utf-8').read()
if '/* kcl */' not in css:
    open(cp, 'a', encoding='utf-8').write(
        '/* kcl */.kc-g{display:grid;grid-template-columns:1fr 1fr 2fr;gap:28px;margin-top:22px}'
        '.kcl h3{font-size:15px;letter-spacing:.04em;text-transform:uppercase;margin:0 0 10px;color:#40504a}'
        '.kcl ul{list-style:none;margin:0;padding:0;display:grid;gap:7px;font-size:15.5px;line-height:1.4}'
        '.kc-g>div:last-child ul{grid-template-columns:1fr 1fr;column-gap:24px}'
        '.kcl a{color:var(--ink);text-decoration:none}.kcl a:hover{text-decoration:underline}.kcl li b{color:#40504a;font-weight:600}'
        '@media(max-width:860px){.kc-g{grid-template-columns:1fr}.kc-g>div:last-child ul{grid-template-columns:1fr}}\n')
print('keukencluster op', len(ALL), 'pagina\'s, gewijzigd', n)
