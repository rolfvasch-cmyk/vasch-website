"""22 dec 15:39: keuken-check koppelen aan de klikbare keuken + tegelwerk + planning gelijk aan de keukenpagina (3 weken). Idempotent."""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); C = os.path.join(R, 'vasch-site', 'content'); A = os.path.join(R, 'vasch-site', 'assets')
p = os.path.join(C, 'keuken-check.html'); s = open(p, encoding='utf-8').read()
a = '<label class="kc-a"><input type="checkbox" name="werk" value="stuc"><span><b>Stucwerk</b><small>Wanden strak na het hakwerk</small></span></label>'
if 'value="tegel"' not in s:
    assert a in s
    s = s.replace(a, a + '<label class="kc-a"><input type="checkbox" name="werk" value="tegel"><span><b>Tegelwerk</b><small>Achterwand of vloer, na het stucwerk</small></span></label>', 1)
b = 'id="kccta" href="{{U}}/offerte/?dienst=keuken">Vraag een vaste prijs aan</a>'
if 'id="kckp"' not in s:
    assert b in s
    s = s.replace(b, b + '<a class="btn btn-line kc-kp" id="kckp" href="{{U}}/keuken-voorbereiden/#samenstellen">Bekijk het in de klikbare keuken</a>', 1)
open(p, 'w', encoding='utf-8').write(s)
j = os.path.join(A, 'keuken-check.js'); t = open(j, encoding='utf-8').read()
REP = [
 ("if(w.indexOf('stuc')>-1)li(W,'Stucwerk: wanden strak na het hakwerk');",
  "if(w.indexOf('stuc')>-1)li(W,'Stucwerk: wanden strak na het hakwerk');\n    if(w.indexOf('tegel')>-1)li(W,'Tegelwerk: achterwand of vloer, na het stucwerk');"),
 ("var Ld=new Date(v+'T12:00:00'), s=add(Ld,-14);", "var Ld=new Date(v+'T12:00:00'), s=add(Ld,-21);"),
 ("if(w.indexOf('stuc')>-1)rows.push([add(s,3),'Stucwerk'],[add(s,4),'Droogtijd stucwerk']);",
  "if(w.indexOf('stuc')>-1)rows.push([add(s,7),'Stucwerk, daarna droogtijd']);\n      if(w.indexOf('tegel')>-1)rows.push([wd(add(Ld,-7)),'Tegelwerk']);"),
 ("if(w.indexOf('schilder')>-1)rows.push([wd(add(Ld,-4)),'Schilderwerk en afmonteren']);", "if(w.indexOf('schilder')>-1)rows.push([wd(add(Ld,-3)),'Schilderwerk en afmonteren']);"),
 ("var WM={slopen:'slopen',elektra:'elektra',water:'water',plek:'water',stuc:'stucwerk',schilder:'schilderwerk'},kw=[];",
  "var WM={slopen:'slopen',elektra:'elektra',water:'water',plek:'water',stuc:'stucwerk',tegel:'tegelwerk',schilder:'schilderwerk'},kw=[];"),
 ("document.getElementById('kccta').href=u;",
  "document.getElementById('kccta').href=u;\n    var KP={combi:'oven',eiland:'eiland',inductie:'inductie',kap:'kap',koel:'wcd',licht:'licht',oven:'oven',quooker:'quooker',vaat:'vaat',slopen:'slopen',water:'water',plek:'water',stuc:'stuc',tegel:'tegel',schilder:'verf'},kk=[];\n    a.concat(w).forEach(function(x){var m=KP[x];if(m&&kk.indexOf(m)<0)kk.push(m)});if(n>4&&kk.indexOf('meterkast')<0)kk.push('meterkast');\n    var kp=document.getElementById('kckp');if(kp)kp.href=(window.VB||'')+'/keuken-voorbereiden/?klus='+kk.join(',')+'#samenstellen';"),
]
for o, n in REP:
    if n in t: continue
    assert o in t, o[:60]
    t = t.replace(o, n, 1)
open(j, 'w', encoding='utf-8').write(t)
cp = os.path.join(A, 'style.css'); st = open(cp, encoding='utf-8').read()
if '/* kc1 */' not in st: open(cp, 'a', encoding='utf-8').write('\n/* kc1 */\n.kc-kp{margin-left:10px}@media (max-width:600px){.kc-kp{margin:10px 0 0;width:100%;justify-content:center}}\n')
print('ok')
