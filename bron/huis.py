"""Hero-illustratie: doorsnede van een huis waarin de stroom vanuit de meterkast naar elke ruimte loopt."""

def L(d, cls="hl", delay=0):
    return f'<path class="{cls}" pathLength="1" style="--d:{delay}s" d="{d}"/>'

def huis():
    # huis en interieur (lijnen)
    s = ""
    s += L("M0 470H720", "hl hg", 0)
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
    stars = "".join(f'<circle class="hst" style="--d:{(i*.7)%3:.1f}s" cx="{x}" cy="{y}" r="1.4"/>' for i,(x,y) in enumerate([(60,60),(150,30),(620,50),(680,110),(250,90),(560,24),(30,140),(700,30)]))
    return f'''<svg class="hh-svg" viewBox="0 0 720 500" role="img" aria-label="Doorsnede van een huis: vanuit de meterkast loopt de stroom naar keuken, woonkamer en slaapkamer en overal gaat het licht aan">
<defs><radialGradient id="hgg"><stop offset="0" stop-color="#ffd98a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient></defs>
{stars}<g class="hglows">{glows}</g>{wins}{s}{pv}{tree}{wires}{flow}{mk}{bus}</svg>'''
