"""Hero-illustratie: doorsnede van een huis waarin de stroom vanuit de meterkast naar elke ruimte loopt."""

def L(d, cls="hl", delay=0):
    return f'<path class="{cls}" pathLength="1" style="--d:{delay}s" d="{d}"/>'

def huis():
    # huis en interieur (lijnen)
    s = ""
    s += L("M0 470H960", "hl hg", 0)
    s += L("M120 470V170H560V470", "hl", .1) + L("M96 182L340 40L584 182", "hl", .2)
    s += L("M120 300H560", "hl", .35) + L("M330 300V470", "hl", .45) + L("M330 170V300", "hl", .5)
    # ramen
    s += L("M170 200h60v50h-60zM200 200v50", "hl", .55) + L("M420 200h80v50h-80zM460 200v50", "hl", .6)
    # keuken links beneden
    s += L("M140 410H310M146 410V470M310 410V470M200 410V470M255 410V470", "hl", .7)
    s += L("M150 330h90v28h-90zM180 330v28M210 330v28", "hl", .8)
    s += L("M258 312v14h20v-14M248 342l10-16h20l10 16z", "hl", .85)
    s += L("M262 420h36v38h-36z", "hl", .9)
    # woonkamer rechts beneden
    s += L("M380 470v-34q0-10 10-10h96q10 0 10 10v34M380 446h116", "hl", .75)
    s += L("M445 300v26M430 326h30l-6 12h-18z", "hl", .8)
    s += L("M528 470v-70M516 400h24l-4-16h-16z", "hl", .85)
    # boven: slaapkamer + werkplek
    s += L("M150 300v-28q0-8 8-8h110q8 0 8 8v28M150 284h126", "hl", .7)
    s += L("M230 170v22M218 192h24l-5 10h-14z", "hl", .75)
    s += L("M390 300v-36h110v36M420 264v-26h50v26M445 238v-6", "hl", .8)
    # zonnepanelen op dak
    pv = "".join(L(f"M{x} {y}l{30} -17l{14} 8l-30 17z", "hl pv", .9 + i*.05) for i,(x,y) in enumerate([(418,104),(452,124),(486,144),(384,84)]))
    # meterkast
    mk = '<g class="mk"><rect x="296" y="318" width="28" height="44" rx="3"/><path d="M301 326h18M301 334h18M301 342h18"/><circle class="mk-led" cx="319" cy="354" r="2.6"/></g>'
    # stroomkringen vanuit de meterkast
    w = [("M310 318V306H160V330", 1.3), ("M310 306H268V312", 1.35), ("M310 318V306H200V410", 1.4),
         ("M324 330H360V306H445V300", 1.45), ("M360 306H528V384", 1.5),
         ("M310 318V180H230V170", 1.55), ("M330 180H445V232", 1.6), ("M432 104L330 100V170", 1.7)]
    wires = "".join(f'<path class="hw" pathLength="1" style="--d:{d}s" d="{p}"/>' for p,d in w)
    flow = "".join(f'<path class="hf" style="--d:{2.4+i*.12}s" d="{p}"/>' for i,(p,d) in enumerate(w))
    # licht in de ruimtes
    glows = ""
    for i,(cx,cy,rx,ry) in enumerate([(268,350,90,70),(445,350,110,80),(230,210,100,70),(445,250,90,60),(528,400,50,50)]):
        glows += f'<ellipse class="hgl" style="--d:{2.6+i*.35}s" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/>'
    wins = '<rect class="hwin" style="--d:3.3s" x="171" y="201" width="58" height="48"/><rect class="hwin" style="--d:3.6s" x="421" y="201" width="78" height="48"/>'
    # bus van Van Asch
    bus = ('<g class="hbus"><path class="hb" d="M592 466h88v-40h-88z"/><path class="hb" d="M680 466h32v-22l-10-18h-22z"/><path class="hbw" d="M684 430h14l8 12h-22z"/>'
           '<path class="hbs" d="M598 450h76"/><circle class="hwh" cx="612" cy="468" r="8"/><circle class="hwh" cx="694" cy="468" r="8"/><text x="636" y="444" text-anchor="middle">VAN ASCH</text></g>')
    tree = L("M54 470V400", "hl", .3) + '<circle class="htr" cx="54" cy="378" r="30"/>'
    stars = "".join(f'<circle class="hst" style="--d:{(i*.7)%3:.1f}s" cx="{x}" cy="{y}" r="1.4"/>' for i,(x,y) in enumerate([(60,60),(150,30),(620,50),(680,110),(250,90),(560,24),(30,140),(700,30),(800,70),(880,40),(930,120),(760,140)]))
    # bedrijfspand rechts: sheddak, verdeelkast, armaturen, stelling, overheaddeur
    b = ""
    b += L("M742 470V262H948V470", "hl", .5)
    b += L("M742 262" + "".join("l34.33 -40v40" for _ in range(6)), "hl", .6)
    b += L("M904 470V392h36V470M904 410h36M904 428h36M904 446h36", "hl", .8)
    b += L("M820 470V370h66V470M820 402h66M820 436h66M842 370v100M864 370v100", "hl", .85)
    b += L("M790 300h30M842 300h30M894 300h30", "hl", .9)
    shed = "".join(f'<path class="hwin" style="--d:{3.0+i*.12}s" d="M{742+i*34.33+4} 258l{26.33} -30.6v{30.6}z"/>' for i in range(6))
    vk = '<g class="mk"><rect x="754" y="330" width="34" height="62" rx="3"/><path d="M760 340h22M760 350h22M760 360h22M760 370h22"/><circle class="mk-led" cx="782" cy="384" r="2.6"/><circle class="mk-led" style="animation-delay:.6s" cx="774" cy="384" r="2.6"/></g>'
    bw = [("M771 330V312H805V300",1.75),("M805 312H857V300",1.8),("M857 312H909V300",1.85),("M788 360H806V420H820",1.9)]
    wires_b = "".join(f'<path class="hw" pathLength="1" style="--d:{d}s" d="{p}"/>' for p,d in bw)
    flow_b = "".join(f'<path class="hf" style="--d:{2.9+i*.12}s" d="{p}"/>' for i,(p,d) in enumerate(bw))
    glow_b = "".join(f'<path class="hbeam" style="--d:{3.1+i*.2}s" d="M{x} 302l-22 70h74l-22 -70z"/>' for i,x in enumerate((790,842,894)))
    # net: kabel onder de grond naar woning en bedrijfspand
    net = (L("M0 488H771", "hl hn", .9) + '<path class="hw" pathLength="1" style="--d:1.1s" d="M310 488V362"/>'
           '<path class="hw" pathLength="1" style="--d:1.2s" d="M771 488V392"/>'
           '<path class="hf hfn" style="--d:1.2s" d="M0 488H771"/>')
    def tag(x, y, t, d, w):
        return f'<g class="htag" style="--d:{d}s"><rect x="{x}" y="{y}" width="{w}" height="22" rx="11"/><circle cx="{x+12}" cy="{y+11}" r="3.5"/><text x="{x+21}" y="{y+15}">{t}</text></g>'
    tags = (tag(212, 372, "Meterkast", 3.6, 86) + tag(150, 432, "Keuken", 3.8, 70)
            + tag(372, 128, "Zonnepanelen", 4.0, 110) + tag(758, 196, "Bedrijfspand", 4.2, 108)
            + tag(746, 402, "Verdeelkast", 4.4, 98))
    return f'''<svg class="hh-svg" viewBox="0 0 960 500" role="img" aria-label="Een woning en een bedrijfspand: vanuit het net loopt de stroom via meterkast en verdeelkast naar keuken, verlichting en machines, en overal gaat het licht aan">
<defs><radialGradient id="hgg"><stop offset="0" stop-color="#ffd98a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient></defs>
{stars}<g class="hglows">{glows}{glow_b}</g>{wins}{shed}{s}{b}{pv}{tree}{net}{wires}{wires_b}{flow}{flow_b}{mk}{vk}{bus}{tags}</svg>'''
