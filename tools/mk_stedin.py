# Meterkast-check: opbouw zoals een echte meterkast (groepenkast boven, slimme meter, huisaansluitkast, gasmeter + hoofdkraan, watermeter)
import os, re
R = os.path.dirname(os.path.abspath(__file__)) + '/../vasch-site'
H = R + '/content/meterkast-check.html'; J = R + '/assets/keuzehulp.js'
s = open(H).read()
GS, GX, GY = .6, 306, 73
def gx(x): return GX + x * GS
def gy(y): return GY + y * GS
if 'id="gkwrap"' not in s:
    a = s.index('<g id="mkmeter">'); b = s.index('<g id="mktags">')
    seg = s[a:b]
    tw = seg[seg.index('<g fill="none" stroke-linecap="round"><path d="M870 104V30"'):]
    tw = tw[:tw.index('</g>') + 4]
    kam = seg[seg.index('<g id="gkkam">'):]; kam = kam[:kam.index('</g>') + 4]
    box = seg[seg.index('<g id="gkbox">'):]
    T = lambda x, y, t, sz, w='400', f='#333', anc='start', fam='Arial,Helvetica,sans-serif', extra='': f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{sz}" font-weight="{w}" fill="{f}" text-anchor="{anc}" {extra}>{t}</text>'
    # ---- slimme meter (x 822-978, y 452-660)
    m = ['<g id="mkmeter">',
         '<rect x="822" y="452" width="156" height="208" rx="11" fill="url(#mkmet)" stroke="#a9a79f" stroke-width="2"/>',
         '<rect x="826" y="456" width="148" height="4" rx="2" fill="#fff" opacity=".7"/>',
         # transparante kap bovenste deel
         '<rect x="830" y="462" width="140" height="122" rx="7" fill="#f6f6f3" stroke="#c9c7bf"/>',
         '<rect x="830" y="462" width="140" height="122" rx="7" fill="url(#mkcap)"/>',
         # display
         '<rect x="838" y="470" width="124" height="36" rx="4" fill="#2a2f2c"/>',
         '<rect x="841" y="473" width="118" height="30" rx="2.5" fill="url(#mklcd)"/>',
         T(898, 495, '001249.7', 15, '700', '#1b2a1f', 'middle', 'ui-monospace,Menlo,monospace'),
         T(955, 495, 'kWh', 5.5, '700', '#1b2a1f', 'end'),
         T(845, 480, 'T1 ▸', 4.5, '700', '#1b2a1f'), T(955, 480, 'L1 L2 L3', 4.5, '700', '#1b2a1f', 'end'),
         # led + knop + optische poort
         '<circle cx="848" cy="516" r="3.3" fill="#d83a2c"/><circle cx="848" cy="516" r="6" fill="#d83a2c" opacity=".18"/>',
         T(855, 518.5, '1000 imp/kWh', 5, '400', '#666'),
         '<circle cx="944" cy="520" r="9" fill="#cfd2d4" stroke="#8d9194"/><circle cx="944" cy="520" r="5.5" fill="#2f3335"/><circle cx="942.5" cy="518.5" r="1.5" fill="#888"/>',
         '<rect x="912" y="512" width="14" height="14" rx="7" fill="#3f6fb0" stroke="#284d80"/><path d="M917 516.5l5 2.5-5 2.5z" fill="#fff"/>',
         # typeplaatje + barcode
         '<rect x="838" y="531" width="124" height="48" rx="3" fill="#fff" stroke="#d4d2ca"/>',
         T(844, 543, '3x230V', 11, '700', '#222', 'start', 'Arial,Helvetica,sans-serif', 'id="mkfase"'),
         T(844, 553, '3x230/400V 5(80)A 50Hz', 6, '700', '#444', 'start', 'Arial,Helvetica,sans-serif', 'id="mkfase2"'),
         T(844, 561, 'Kl. B  ·  M24 0122  ·  -25°C..+55°C', 4.4, '400', '#666'),
         ''.join(f'<rect x="{844+i*2.1:.1f}" y="565" width="{[1,1.6,.8,1.2][i%4]}" height="9" fill="#222"/>' for i in range(30)),
         T(910, 572, 'Eigendom', 5, '700', '#444'), T(910, 578, 'netbeheerder', 5, '400', '#444'),
         '<rect x="950" y="534" width="9" height="9" rx="1" fill="none" stroke="#555"/>', T(954.5, 541, 'CE', 4.6, '700', '#555', 'middle'),
         # P1-poort met klepje
         '<rect x="830" y="588" width="140" height="22" rx="3" fill="#e2e2dd"/>',
         '<rect x="836" y="591" width="34" height="16" rx="2" fill="#2fa84f"/>', T(853, 602, 'P1', 9, '900', '#fff', 'middle'),
         '<rect x="874" y="591" width="22" height="16" rx="2" fill="#1d1f20"/><rect x="878" y="594" width="14" height="8" rx="1" fill="#0b0c0c"/>' + ''.join(f'<rect x="{879.3+i*2:.1f}" y="594.5" width="1" height="2.5" fill="#c9a24a"/>' for i in range(6)),
         T(900, 600, 'Slimme meter', 5.5, '700', '#555'), T(900, 607, 'gebruikerspoort', 4.6, '400', '#666'),
         # klemmenkap onder met zegels
         '<path d="M830 614h140v38a6 6 0 0 1-6 6H836a6 6 0 0 1-6-6z" fill="#d5d4ce" stroke="#b3b1aa"/>',
         '<path d="M838 624h124M838 632h124" stroke="#c3c2bb" stroke-width="1.5"/>',
         '<path d="M872 650l9-16 9 16z" fill="#f2c230" stroke="#333" stroke-width="1"/><path d="M881 639v6M881 647v1" stroke="#222" stroke-width="1.4"/>',
         '<circle cx="840" cy="645" r="3.5" fill="#b8b6ae" stroke="#7d7b74"/><circle cx="960" cy="645" r="3.5" fill="#b8b6ae" stroke="#7d7b74"/>',
         '<path d="M840 645c10 8 18 10 26 6" stroke="#c8312b" stroke-width="1" fill="none"/><rect x="864" y="648" width="7" height="5" rx="1" fill="#9aa0a4"/>',
         T(960, 657, 'L1 L2 L3 N', 4.4, '400', '#666', 'end'),
         '</g>']
    # ---- huisaansluitkast (x 832-968, y 676-784), zekeringen 1 of 3
    def fuse(cx, idn):
        return (f'<g id="{idn}"><rect x="{cx-11}" y="716" width="22" height="34" rx="3" fill="#ece9e1" stroke="#a7a39a"/>'
                f'<circle cx="{cx}" cy="727" r="7" fill="#f7f5ef" stroke="#9e9a91"/><circle cx="{cx}" cy="727" r="3" fill="#c8312b"/>'
                f'<rect x="{cx-6}" y="738" width="12" height="7" rx="1" fill="#cfcac0"/></g>')
    k = ['<g id="mkhak">',
         '<rect x="832" y="676" width="136" height="108" rx="7" fill="url(#mkgrey)" stroke="#878d8b" stroke-width="2"/>',
         '<rect x="836" y="680" width="128" height="3" rx="1.5" fill="#fff" opacity=".5"/>',
         '<rect x="842" y="686" width="116" height="16" rx="2" fill="#fff"/><rect x="842" y="686" width="116" height="4" rx="2" fill="#c8312b"/>',
         T(900, 699, 'Niet openen  ·  eigendom netbeheerder', 5.2, '700', '#333', 'middle'),
         '<rect x="852" y="708" width="96" height="50" rx="4" fill="#3b4140"/><rect x="855" y="711" width="90" height="44" rx="3" fill="#59605e" opacity=".9"/>',
         fuse(900, 'mkf2'), fuse(872, 'mkf1'), fuse(928, 'mkf3'),
         '<rect x="852" y="708" width="96" height="14" rx="4" fill="#fff" opacity=".12"/>',
         '<path d="M842 772l8-14 8 14z" fill="#f2c230" stroke="#333" stroke-width="1"/><path d="M851 762l-3 5h3l-2 4" stroke="#222" stroke-width="1" fill="none"/>',
         '<circle cx="956" cy="768" r="3.5" fill="#b8b6ae" stroke="#7d7b74"/><path d="M956 768c-6 6-14 8-20 4" stroke="#c8312b" stroke-width="1" fill="none"/><rect x="932" y="770" width="7" height="5" rx="1" fill="#9aa0a4"/>',
         '<rect x="868" y="784" width="64" height="8" rx="2" fill="#6f7573"/>',
         '</g>']
    # ---- kabels
    def cab(d, c, w=7.5):
        return f'<path d="{d}" stroke="#000" stroke-opacity=".35" stroke-width="{w+2.5}"/><path d="{d}" stroke="{c}" stroke-width="{w}"/><path d="{d}" stroke="#fff" stroke-opacity=".22" stroke-width="2" transform="translate(-1.5 -1)"/>'
    cables = ('<g fill="none" stroke-linecap="round">'
              + cab('M888 792V862', '#1e1e1e', 11) + cab('M912 792V862', '#1e1e1e', 11)
              + cab('M876 676V660', '#2b2b2b') + cab('M900 676V660', '#2b2b2b') + cab('M924 676V660', '#2b2b2b')
              + cab('M884 452V440', '#6b4a2f', 6) + cab('M900 452V440', '#2b2b2b', 6) + cab('M916 452V440', '#3d6fb6', 6)
              + '</g>')
    # ---- gas: hoofdkraan + gasmeter (links), watermeter (rechtsonder)
    Y = '#e2bd3c'; YD = '#b8952a'
    def pipe(d, c, cd, w=12):
        return f'<path d="{d}" stroke="{cd}" stroke-width="{w+3}" fill="none" stroke-linejoin="round"/><path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linejoin="round"/><path d="{d}" stroke="#fff" stroke-opacity=".35" stroke-width="3" fill="none" transform="translate(-3 -2)"/>'
    gas = ('<g id="mkgas">' + pipe('M690 862V748', Y, YD) + pipe('M690 600V560H640', Y, YD)
           + '<rect x="676" y="784" width="28" height="22" rx="4" fill="#cfa83a" stroke="#8a6d2b"/><path d="M690 795h-44" stroke="#f2c230" stroke-width="9" stroke-linecap="round"/><path d="M690 795h-44" stroke="#9e7a1f" stroke-width="1.5" stroke-linecap="round" transform="translate(0 4)" opacity=".6"/><circle cx="690" cy="795" r="5" fill="#8a6d2b"/>'
           + '<rect x="644" y="602" width="152" height="146" rx="8" fill="#d8d6cf" stroke="#9e9b93" stroke-width="2"/>'
           + '<rect x="652" y="612" width="80" height="128" rx="5" fill="#c9c7bf"/><circle cx="668" cy="728" r="5" fill="#b3b0a7"/>'
           + '<rect x="740" y="612" width="48" height="128" rx="5" fill="#ecebe6" stroke="#b9b7ae"/>'
           + '<rect x="660" y="626" width="64" height="20" rx="2" fill="#1d1f1e"/>'
           + ''.join(f'<rect x="{662+i*10.2:.1f}" y="628" width="9" height="16" fill="{"#fff" if i<5 else "#c8312b"}"/><text x="{666.5+i*10.2:.1f}" y="640.5" font-family="ui-monospace,Menlo,monospace" font-size="11" font-weight="700" fill="{"#111" if i<5 else "#fff"}" text-anchor="middle">{"00412"[i] if i<5 else "6"}</text>' for i in range(6))
           + T(692, 656, 'm³', 7, '700', '#333', 'middle') + '<rect x="748" y="628" width="32" height="5" fill="#c8312b"/><circle cx="756" cy="652" r="6" fill="#c8312b"/>'
           + '<rect x="748" y="676" width="32" height="18" rx="2" fill="#d6d4cd"/>' + T(764, 712, 'G4', 9, '900', '#555', 'middle')
           + '</g>')
    B = '#3d78c2'; BD = '#28568f'
    water = ('<g id="mkwater">' + pipe('M1000 862V826H1180', '#8a9aa6', '#5d6c76', 11)
             + '<rect x="1046" y="806" width="74" height="40" rx="8" fill="#2d6fb6" stroke="#1d4f86" stroke-width="2"/>'
             + '<circle cx="1083" cy="826" r="15" fill="#f3f3ee" stroke="#9aa0a4"/><path d="M1083 826l8-7" stroke="#c8312b" stroke-width="2"/>'
             + '<rect x="1071" y="816" width="24" height="7" rx="1" fill="#222"/>' + T(1083, 822, '00347', 5.5, '700', '#fff', 'middle', 'ui-monospace,Menlo,monospace')
             + '<rect x="1004" y="816" width="14" height="20" rx="3" fill="#2d6fb6"/><path d="M1011 816v-14" stroke="#2d6fb6" stroke-width="6" stroke-linecap="round"/>'
             + '</g>')
    wrap = f'<g id="gkwrap" transform="matrix({GS} 0 0 {GS} {GX} {GY})">' + tw + kam + box + '</g>'
    s = s[:a] + ''.join(m) + ''.join(k) + gas + water + cables + wrap + s[b:]
    # oude aansluitkast/kabels zitten niet meer in seg-vervanging? -> seg omvatte meter..gkbox, dus alles vervangen
    # schaduwen opnieuw
    a = s.index('<g filter="url(#mksh)" opacity=".42">'); b = s.index('</g>', a) + 4
    sh = ('<g filter="url(#mksh)" opacity=".42">'
          f'<rect x="{gx(854):.0f}" y="{gy(184):.0f}" width="{304*GS:.0f}" height="{451*GS:.0f}" rx="6" fill="#24180c"/>'
          f'<rect x="{gx(866):.0f}" y="{gy(110):.0f}" width="{266*GS:.0f}" height="{72*GS:.0f}" fill="#24180c"/>'
          '<rect x="832" y="464" width="156" height="208" rx="11" fill="#3b2a17"/><rect x="842" y="688" width="136" height="108" rx="7" fill="#3b2a17"/>'
          '<rect x="654" y="614" width="152" height="146" rx="8" fill="#3b2a17"/></g>')
    s = s[:a] + sh + s[b:]
    s = s.replace('<radialGradient id="mklamp"', '<linearGradient id="mkcap" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".35" stop-color="#fff" stop-opacity="0"/><stop offset=".6" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><radialGradient id="mklamp"', 1)
    assert s.count('id="gkbox"') == 1 and s.count('id="mkmeter"') == 1
    open(H, 'w').write(s)

j = open(J).read()
if 'var GS=' not in j:
    j = j.replace("  function hilite(k){", f"  var GS={GS},GX={GX},GY={GY};function gx(x){{return GX+x*GS}}function gy(y){{return GY+y*GS}}\n  function gbox(x,y,w,h,r){{return box(gx(x),gy(y),w*GS,h*GS,(r||8)*GS)}}function gring(cx,cy,r){{ring(gx(cx),gy(cy),r*GS)}}\n  function hilite(k){{", 1)
    a = j.index("    if(k==='fase'){"); b = j.index("\n  }", a)
    hb = j[a:b]
    hb = hb.replace("if(k==='fase'){box(660,214,130,62,8);box(660,274,130,46,6).classList.add('mk-hl2')}",
                    "if(k==='fase'){box(834,527,132,56,6);box(834,467,132,42,6).classList.add('mk-hl2')}")
    hb = re.sub(r'(?<![g.])box\(', 'gbox(', hb).replace('gbox(834,527', 'box(834,527').replace('gbox(834,467', 'box(834,467')
    hb = re.sub(r'(?<!g)ring\(', 'gring(', hb)
    j = j[:a] + hb + j[b:]
    for a1, b1 in [("if(k==='aardlek'&&POS.a)P=[POS.a.x+POS.a.w/2,POS.a.y+33,2.6];", "if(k==='aardlek'&&POS.a)P=[gx(POS.a.x+POS.a.w/2),gy(POS.a.y+33),3.6];"),
                   ("else if(k==='hoofd'&&POS.h)P=[POS.h.x+POS.h.w/2,POS.h.y+33,2.6];", "else if(k==='hoofd'&&POS.h)P=[gx(POS.h.x+POS.h.w/2),gy(POS.h.y+33),3.6];"),
                   ("P=A.type==='stop'?[990,290,1.9]:(POS.t?[POS.t.x+POS.t.w/2,POS.t.y+33,2.8]:null);", "P=A.type==='stop'?[gx(990),gy(290),2.8]:(POS.t?[gx(POS.t.x+POS.t.w/2),gy(POS.t.y+33),3.8]:null);"),
                   ("mob=W<820,s=mob?Math.min(p[2],1.7):p[2]", "mob=W<820,s=mob?Math.min(p[2],2.6):p[2]")]:
        assert a1 in j, a1
        j = j.replace(a1, b1)
    j = re.sub(r"var FOCUS=\{[^}]*\};", "var FOCUS={intro:[900,480,1.05],meter:[900,556,2.7],gk:[900,300,2.5],al:[900,330,3.4],hoofd:[870,330,3.4],age:[900,290,2.2],trip:[900,250,3.6],all:[900,520,1.2],result:[900,480,1.35]};", j, 1)
    # zekeringen: 1 bij 1-fase, 3 bij 3-fase
    j = j.replace("    var m=svg.querySelector('#mkfase'), m2=svg.querySelector('#mkfase2');",
                  "    var f1=svg.querySelector('#mkf1'),f3=svg.querySelector('#mkf3');if(f1){f1.style.display=s.fase==='1'?'none':'';f3.style.display=s.fase==='1'?'none':''}\n    var m=svg.querySelector('#mkfase'), m2=svg.querySelector('#mkfase2');", 1)
    j = j.replace("m2.textContent=s.fase==='1'?'230V':(s.fase==='?'?'– – –':'3x230/400V');", "m2.textContent=s.fase==='1'?'1x230V 5(60)A 50Hz':(s.fase==='?'?'– – –':'3x230/400V 5(80)A 50Hz');", 1)
    open(J, 'w').write(j)
print('ok')
