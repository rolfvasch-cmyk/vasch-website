"""22 dec 18:00 (Rolf: 'pas dit allemaal aan'): hoofdpagina. Aanklikbare punten op de tekening in de bovenkant
(aansluiting, groepenkast, bedrading, zonnepanelen, thuisbatterij, bedrijfspanden) met uitleg en een link naar de dienst;
op desktop loopt het kaartje vanzelf rond na de tekenanimatie, op mobiel pas na een tik (anders zakt de kop te ver weg).
Korter op mobiel: 'Van woonhuis tot bedrijfspand' als veegrij, kaart van Amersfoort lager. Idempotent."""
import os, json
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); C = os.path.join(R, 'vasch-site', 'content'); A = os.path.join(R, 'vasch-site', 'assets')
H = [  # titel, uitleg, link, linktekst, x, y in de tekening (viewBox 0 150 1200 510)
 ('Aansluiting en 3-fase', 'Meer vermogen nodig voor inductie, warmtepomp of laadpaal? Wij regelen de zwaardere aansluiting met de netbeheerder en sluiten hem aan.', '/3-fase-aansluiting/', 'Over 3-fase', 48, 626),
 ('Groepenkast', 'Vervangen of uitbreiden, met een aardlekautomaat per groep en ruimte voor later.', '/groepenkast-vervangen/#check', 'Doe de groepenkast-check', 66, 492),
 ('Bedrading', 'Nieuwe groepen, stopcontacten en verlichting, volgens NEN 1010 en doorgemeten bij oplevering.', '/elektrotechnische-installaties/', 'Over elektra aanleggen', 360, 414),
 ('Zonnepanelen', 'De omvormer op een eigen groep in de meterkast, veilig aangesloten.', '/zonnepanelen-aansluiten/', 'Over zonnepanelen aansluiten', 430, 184),
 ('Thuisbatterij', 'Uw zonnestroom zelf gebruiken en slim handelen op de stroommarkt. Wij plaatsen hem compleet.', '/thuisbatterij/', 'Naar de thuisbatterij', 558, 492),
 ('Bedrijfspanden', 'Installaties, beheer en onderhoud en NEN 3140-inspecties voor panden en units.', '/bedrijfsinstallaties/', 'Voor bedrijven', 970, 184),
]
def html():
    b = ''.join(f'<button type="button" class="kh-p" data-t="{t}" data-d="{d}" data-u="{{{{U}}}}{u}" data-l="{l}" style="left:{x/12:.2f}%;top:{(y-150)/5.1:.2f}%" aria-label="{t}"><span></span></button>' for t, d, u, l, x, y in H)
    return (b + '<p class="kh-tip">Klik op de punten</p></div><div class="kh-c" aria-live="polite"><span class="kh-n">1/' + str(len(H)) + '</span><b>' + H[0][0] + '</b><p>' + H[0][1] + '</p>'
            '<div class="kh-a"><a class="kh-add" href="{{U}}' + H[0][2] + '">' + H[0][3] + '</a><button type="button" class="kh-nx" aria-label="Volgende onderdeel">Volgende</button></div></div>')
def run():
    p = os.path.join(C, 'index.html'); s = open(p, encoding='utf-8').read()
    if 'data-hh' in s: return 'al'
    a = '<div class="hc-bp-v"><svg class="hcb"'
    assert a in s
    i = s.index(a) + len('<div class="hc-bp-v">'); j = s.index('</svg>', i) + len('</svg>')
    s = s[:i] + '<div class="kh-w hcx" data-hh><div class="kh-s">' + s[i:j] + html() + '</div>' + s[j:]
    open(p, 'w', encoding='utf-8').write(s)
    M = os.path.join(C, 'manifest.json'); m = json.load(open(M, encoding='utf-8'))
    sc = m[''].setdefault('scripts', [])
    if 'hh.js' not in sc: sc.append('hh.js'); json.dump(m, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return 'ok'
CSS = r'''
/* home1 */
.hcx .kh-p span{box-shadow:0 0 0 3px rgba(6,20,15,.9)}
.hcx .kh-c{margin-top:8px}
.hcx .kh-c[hidden]{display:none}
.hcx .kh-tip{top:4px;left:4px}
.hcx .kh-add{white-space:nowrap}
.hcx .kh-p,.hcx .kh-tip{opacity:0;transition:opacity .6s ease}
.hcx.go .kh-p,.hcx.go .kh-tip{opacity:1}
.hcx:not(.go) .kh-s:after{opacity:0}
.hcx.go .hcb-lb .n{fill:transparent}
.hcx .kh-p{width:26px;height:26px;margin:-13px 0 0 -13px}
.hcx .kh-p span{inset:6px}
@media (max-width:760px){
 .hc-mg{display:flex!important;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px!important;margin-right:-20px;padding-right:20px;padding-bottom:6px;grid-template-columns:none!important}
 .hc-mg>.hc-mc{flex:0 0 64%;scroll-snap-align:start}
 .hc-mg .hc-mc-i,.hc-mg .hc-mc-i img{aspect-ratio:4/3!important;height:auto!important;object-fit:cover}
 .wkm-map svg{max-height:280px;width:100%}.wkm-map{padding:12px!important}
}
'''
if __name__ == '__main__':
    print(run())
    cp = os.path.join(A, 'style.css'); st = open(cp, encoding='utf-8').read()
    if '/* home1 */' in st:
        i = st.index('\n/* home1 */'); k = st.find('\n/* ', i + 5); st = st[:i] + (st[k:] if k > 0 else '')
    open(cp, 'w', encoding='utf-8').write(st + CSS); print('css ok')
