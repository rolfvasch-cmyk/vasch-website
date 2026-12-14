"""Bewegende technische tekening (bouwtekening-stijl) voor de hero van /home-concept/.
Woonhuis (doorsnede) + bedrijfspand; lijnen tekenen zichzelf, stroom loopt van straat -> meterkast -> bedrading, lampen gaan aan,
zonnepanelen -> thuisbatterij, bedrijfspand licht verdieping voor verdieping op. Alleen SVG + CSS, geen video."""
def svg():
    S = []  # structuur (wit)
    W = []  # bedrading (groen)
    P = []  # stroompulsen (geel) over bedrading
    def st(d, t): S.append((d, t))
    def wi(d, t, pulse=None):
        W.append((d, t))
        if pulse is not None: P.append((d, pulse))
    # maaiveld en straat
    st('M0 580 H1200', 0.0)
    st('M0 596 H1200', 0.05)
    # woonhuis doorsnede
    st('M150 580 V330 H470 V580', 0.15)
    st('M140 332 L310 200 L480 332', 0.35)
    st('M150 455 H470', 0.5)                       # verdiepingsvloer
    st('M300 335 V455', 0.6)                        # binnenwand boven
    st('M260 455 V580', 0.62)                       # binnenwand beneden
    st('M360 580 V505 H400 V580', 0.7)              # deur
    st('M170 490 H225 V565 H170 Z', 0.75)           # meterkast
    for i, y in enumerate((505, 520, 535, 550)): st(f'M178 {y} H217', 0.8 + i * 0.03)  # groepen
    # zonnepanelen op dakhelling rechts
    for i in range(3):
        x0 = 322 + i * 46; y0 = 209 + i * 35.3
        st(f'M{x0} {y0} L{x0+40} {y0+30.7} L{x0+40-9} {y0+30.7+11} L{x0-9} {y0+11} Z', 0.9 + i * 0.08)
    # thuisbatterij tegen de gevel
    st('M482 500 H520 V580 H482 Z', 1.1)
    st('M490 512 H512 M490 524 H512 M490 536 H512', 1.15)
    # bedrijfspand
    st('M640 580 V250 H1080 V580', 0.3)
    for i, y in enumerate((316, 382, 448, 514)): st(f'M640 {y} H1080', 0.45 + i * 0.05)
    st('M660 580 V520 H730 V580', 0.7)              # technische ruimte
    st('M990 580 V528 H1040 V580', 0.75)            # entree
    for r in range(3):                               # pv-rijen op plat dak
        st(f'M{700 + r*120} 250 L{720 + r*120} 232 H{800 + r*120} L{780 + r*120} 250', 0.95 + r * 0.06)
    # maatvoering
    st('M640 222 V210 M1080 222 V210 M640 216 H1080', 1.3)
    st('M120 330 H112 M120 580 H112 M116 330 V580', 1.35)
    # bedrading woonhuis (vanuit meterkast)
    wi('M0 640 H196 V565', 1.4, 0.0)                         # aansluiting onder de straat
    wi('M198 490 V350 H250 M250 350 V338', 1.6, 0.6)          # naar slaapkamer 1
    wi('M198 360 H390 V338', 1.65, 0.9)                      # naar slaapkamer 2
    wi('M225 500 H330 V460', 1.7, 1.2)                       # naar beneden links
    wi('M225 510 H430 V460', 1.75, 1.5)                      # keuken
    wi('M470 300 Q500 300 500 500', 1.85, 0.3)               # panelen -> batterij
    wi('M482 545 H225', 1.95, 0.8)                           # batterij -> meterkast
    # bedrijfspand: hoofdkabel + stijgleiding + verdeling per verdieping
    wi('M1200 640 H695 V580', 1.5, 0.2)
    wi('M695 520 V270', 1.7, 0.7)
    for i, y in enumerate((300, 366, 432, 498)): wi(f'M695 {y} H1060', 1.8 + i * 0.07, 1.0 + i * 0.35)
    # lampen woonhuis + lichtkegels
    lamps = [(250, 338, 2.6), (390, 338, 2.8), (330, 460, 3.0), (430, 460, 3.15)]
    # ramen bedrijfspand
    wins = []
    for f, y in enumerate((262, 328, 394, 460)):
        for c in range(6):
            wins.append((672 + c * 66, y + 8, 3.2 + (3 - f) * 0.35 + c * 0.06))
    labels = [('01', 'Aansluiting', 18, 604, 2.2), ('02', 'Groepenkast', 36, 470, 2.4), ('03', 'Bedrading', 330, 392, 2.6),
              ('04', 'Zonnepanelen', 400, 162, 2.8), ('05', 'Thuisbatterij', 528, 470, 3.0), ('06', 'Bedrijfspanden', 940, 162, 3.2)]
    o = ['<svg class="hcb" viewBox="0 150 1200 510" role="img" aria-label="Technische tekening: stroom van de straat via de meterkast en bedrading naar een woonhuis en een bedrijfspand, met zonnepanelen en thuisbatterij">',
         '<defs><pattern id="hcbg" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="rgba(233,241,238,.05)" stroke-width="1"/></pattern>'
         '<filter id="hcgl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
         '<radialGradient id="hclc" cx=".5" cy="0" r="1"><stop offset="0" stop-color="#ffd54a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd54a" stop-opacity="0"/></radialGradient></defs>',
         '<rect width="1200" height="680" fill="url(#hcbg)"/>']
    for x, y, d in wins:
        o.append(f'<rect class="hcb-w" x="{x}" y="{y}" width="34" height="40" rx="1" style="--d:{d:.2f}s"/>')
    for x, y, d in lamps:
        o.append(f'<path class="hcb-c" d="M{x-6} {y+4} L{x-34} {y+70} H{x+34} L{x+6} {y+4} Z" style="--d:{d:.2f}s"/>')
    for d, t in S:
        o.append(f'<path class="hcb-s" d="{d}" pathLength="1" style="--d:{t:.2f}s"/>')
    for d, t in W:
        o.append(f'<path class="hcb-k" d="{d}" pathLength="1" style="--d:{t:.2f}s"/>')
    for d, t in P:
        o.append(f'<path class="hcb-p" d="{d}" pathLength="1" style="--d:{3.4 + t:.2f}s"/>')
    for x, y, d in lamps:
        o.append(f'<circle class="hcb-l" cx="{x}" cy="{y+4}" r="5" style="--d:{d:.2f}s"/>')
    o.append('<text class="hcb-t" x="876" y="206" style="--d:1.4s">40 m</text><text class="hcb-t" x="100" y="460" transform="rotate(-90 100 460)" style="--d:1.45s">2 bouwlagen</text>')
    for n, txt, x, y, d in labels:
        w = 30 + len(txt) * 9.6 + 30
        o.append(f'<g class="hcb-lb" style="--d:{d:.2f}s" transform="translate({x} {y})"><rect width="{w:.0f}" height="34" rx="17"/><text x="16" y="23"><tspan class="n">{n}</tspan> {txt}</text></g>')
    o.append('</svg>')
    return ''.join(o)

CSS = r'''/* hcb */.hcb{width:100%;height:auto;display:block;overflow:visible}
.hcb-s{fill:none;stroke:rgba(233,241,238,.62);stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;animation:hcbDraw 1.1s cubic-bezier(.4,0,.2,1) var(--d) forwards}
.hcb-k{fill:none;stroke:#3fdc9a;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;opacity:.85;animation:hcbDraw 1s cubic-bezier(.4,0,.2,1) var(--d) forwards}
.hcb-p{fill:none;stroke:#ffd54a;stroke-width:3;stroke-linecap:round;stroke-dasharray:.05 .95;stroke-dashoffset:1;opacity:0;filter:url(#hcgl);animation:hcbPulse 2.6s linear var(--d) infinite}
.hcb-l{fill:#2a3a35;stroke:rgba(233,241,238,.6);stroke-width:1.2;animation:hcbLamp .4s ease var(--d) forwards}
.hcb-c{fill:url(#hclc);opacity:0;animation:hcbFade .8s ease var(--d) forwards}
.hcb-w{fill:rgba(233,241,238,.04);stroke:rgba(233,241,238,.28);stroke-width:1;animation:hcbWin .6s ease var(--d) forwards}
.hcb-t{fill:rgba(233,241,238,.45);font:600 14px/1 Figtree,Arial,sans-serif;letter-spacing:.08em;opacity:0;animation:hcbFade .6s ease var(--d) forwards}
.hcb-lb{opacity:0;animation:hcbFade .6s ease var(--d) forwards}.hcb-lb rect{fill:rgba(7,28,21,.88);stroke:rgba(233,241,238,.25)}
.hcb-lb text{fill:#fff;font:700 15px/1 Figtree,Arial,sans-serif}.hcb-lb .n{fill:#f2b200}
@keyframes hcbDraw{to{stroke-dashoffset:0}}
@keyframes hcbPulse{0%{stroke-dashoffset:1;opacity:0}8%{opacity:1}85%{opacity:1}100%{stroke-dashoffset:0;opacity:0}}
@keyframes hcbLamp{to{fill:#ffd54a;stroke:#ffd54a}}
@keyframes hcbFade{to{opacity:1}}
@keyframes hcbWin{to{fill:rgba(255,213,74,.5);stroke:rgba(255,213,74,.75)}}
@media(max-width:640px){.hcb-lb,.hcb-t{display:none}.hcb-s{stroke-width:2.4}.hcb-k{stroke-width:2.6}}
@media(prefers-reduced-motion:reduce){.hcb *{animation-duration:.01s!important;animation-delay:0s!important;animation-iteration-count:1!important}.hcb-p{display:none}}
'''
