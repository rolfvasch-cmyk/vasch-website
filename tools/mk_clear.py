# Meterkast-check duidelijker: plaatje per antwoord, 'Waar kijkt u?' met minikaart, eenvoudiger vragen, gedetailleerde stoppenkast
import os, re
R = os.path.dirname(os.path.abspath(__file__)) + '/../vasch-site'
H = R + '/content/meterkast-check.html'; J = R + '/assets/keuzehulp.js'; C = R + '/assets/style.css'
s = open(H).read()

# ---------- kleine tekenhulpjes (vlakke kleuren, geen id's) ----------
def mod(x, y, w=11, h=30, kind='m', hl=False):
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.2" fill="#f4f4f1" stroke="#a7a8a3" stroke-width=".6"/><rect x="{x+.4}" y="{y+.4}" width="{w-.8}" height="3.2" fill="#d4382c"/>'
    if kind == 'm':
        o += f'<rect x="{x+2}" y="{y+10}" width="{w-4}" height="11" rx="1" fill="#181919"/><rect x="{x+3}" y="{y+11.5}" width="{w-6}" height="5" rx=".8" fill="#3a3d3d"/>'
    elif kind == 'a':
        o += f'<ellipse cx="{x+5.5}" cy="{y+8}" rx="3.6" ry="2.3" fill="#fff" stroke="#8d8f8b" stroke-width=".5"/><text x="{x+5.5}" y="{y+9}" font-size="2.6" font-weight="700" text-anchor="middle" font-family="Arial" fill="#333">TEST</text>'
        o += f'<rect x="{x+w/2+.5}" y="{y+10}" width="{w/2-2.5}" height="12" rx="1" fill="#181919"/><rect x="{x+w/2+1.5}" y="{y+11.5}" width="{w/2-4.5}" height="5.5" rx=".8" fill="#3a3d3d"/>'
        if hl: o += f'<circle cx="{x+5.5}" cy="{y+8}" r="6.5" fill="none" stroke="#f2b134" stroke-width="2"/>'
    elif kind == 'h':
        o += f'<rect x="{x+2}" y="{y+9}" width="{w-4}" height="13" rx="1" fill="#181919"/><rect x="{x+3.5}" y="{y+10.5}" width="{(w-9)/2}" height="9" rx=".8" fill="#c8312b"/><rect x="{x+4.5+(w-9)/2}" y="{y+10.5}" width="{(w-9)/2}" height="9" rx=".8" fill="#c8312b"/>'
        o += f'<text x="{x+w/2}" y="{y+27}" font-size="3.2" text-anchor="middle" font-family="Arial" fill="#555">0 – I</text>'
    if hl and kind != 'a': o += f'<rect x="{x-2}" y="{y-2}" width="{w+4}" height="{h+4}" rx="3" fill="none" stroke="#f2b134" stroke-width="2"/>'
    return o
def panel(inner, bg='#242726'):
    return f'<rect width="120" height="72" fill="#efe9dd"/><rect x="8" y="8" width="104" height="56" rx="4" fill="{bg}"/>' + inner
def row(kinds, y=21, x0=14, hls=()):
    out, x = '', x0
    for i, k in enumerate(kinds):
        w = 11 if k == 'm' else 23
        out += mod(x, y, w, 30, k, i in hls); x += w + 1
    return out
def stopp(cx, cy, c, r=11, amp='16A'):
    o = f'<rect x="{cx-r-3}" y="{cy-r-4}" width="{2*r+6}" height="{2*r+12}" rx="3" fill="#f4efe3" stroke="#c9c2b0" stroke-width=".7"/>'
    o += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#38332f"/><circle cx="{cx}" cy="{cy}" r="{r*.78}" fill="#4a4540"/>'
    o += ''.join(f'<path d="M{cx} {cy-r}v{r*.18}" stroke="#6a645d" stroke-width=".8" transform="rotate({a} {cx} {cy})"/>' for a in range(0, 360, 30))
    o += f'<circle cx="{cx}" cy="{cy}" r="{r*.45}" fill="#dce6e8" stroke="#2a2724" stroke-width=".6"/><circle cx="{cx}" cy="{cy}" r="{r*.22}" fill="{c}"/>'
    o += f'<text x="{cx}" y="{cy+r+6}" font-size="4" font-weight="700" text-anchor="middle" font-family="Arial" fill="#555">{amp}</text>'
    return o
def board(inner):
    return '<rect width="120" height="72" fill="#efe9dd"/><rect x="8" y="6" width="104" height="60" rx="3" fill="#e4d4b0" stroke="#b79a66" stroke-width="1.2"/><path d="M12 14h96M12 40h96M12 58h96" stroke="#d6c39a" stroke-width=".6"/>' + inner
def meter(txt, small, lines):
    return ('<rect width="120" height="72" fill="#efe9dd"/><rect x="30" y="4" width="60" height="64" rx="5" fill="#ececE8" stroke="#a9a79f"/>'
            '<rect x="35" y="9" width="50" height="14" rx="2" fill="#26332b"/><rect x="37" y="11" width="46" height="10" rx="1.5" fill="#b7d4a6"/>'
            '<text x="60" y="19" font-size="6.5" font-weight="700" text-anchor="middle" font-family="ui-monospace,Menlo,monospace" fill="#1b2a1f">001249.7</text>'
            f'<rect x="33" y="27" width="54" height="26" rx="2" fill="#fff" stroke="#f2b134" stroke-width="2"/>'
            f'<text x="60" y="39" font-size="{11 if len(txt)<8 else 8.6}" font-weight="800" text-anchor="middle" font-family="Arial" fill="#111">{txt}</text>'
            f'<text x="60" y="48" font-size="4.6" text-anchor="middle" font-family="Arial" fill="#555">{small}</text>'
            f'<text x="84" y="62" font-size="4.2" text-anchor="end" font-family="Arial" fill="#666">{lines}</text><rect x="36" y="57" width="14" height="7" rx="1" fill="#2fa84f"/><text x="43" y="62.3" font-size="4.2" font-weight="800" text-anchor="middle" font-family="Arial" fill="#fff">P1</text>')
def hak(inner):
    return ('<rect width="120" height="72" fill="#efe9dd"/><rect x="24" y="6" width="72" height="60" rx="4" fill="#bfc4c2" stroke="#878d8b"/>'
            '<rect x="29" y="10" width="62" height="9" rx="1.5" fill="#fff"/><rect x="29" y="10" width="62" height="2.4" fill="#c8312b"/><text x="60" y="17.6" font-size="4.2" font-weight="700" text-anchor="middle" font-family="Arial" fill="#333">Niet openen</text>' + inner
            + '<circle cx="88" cy="60" r="2" fill="#b8b6ae" stroke="#7d7b74" stroke-width=".5"/><path d="M88 60c-4 3-8 4-12 2" stroke="#c8312b" stroke-width=".6" fill="none"/>')
Q = '<rect width="120" height="72" fill="#f4f6f4"/><circle cx="60" cy="36" r="18" fill="#fff" stroke="#c9d1cc" stroke-width="2"/><text x="60" y="44" font-size="22" font-weight="800" text-anchor="middle" font-family="Arial" fill="#1f6b4f">?</text>'
PIC = {
 'fase': {'1': meter('1x230V', '5(60)A 50Hz', 'L1  N'), '3': meter('3x230/400V', '5(80)A 50Hz', 'L1 L2 L3 N'), '?': Q},
 'hak': {'dicht': hak('<rect x="32" y="24" width="56" height="36" rx="2" fill="#aeb3b1"/>' + ''.join(f'<path d="M35 {y}h50" stroke="#9aa09e" stroke-width="1.6"/>' for y in (29, 35, 41, 47, 53))),
         'zek': hak('<rect x="32" y="24" width="56" height="34" rx="2" fill="#3b4140"/>' + ''.join(f'<rect x="{x-6}" y="28" width="12" height="26" rx="1.5" fill="#ece9e1"/><circle cx="{x}" cy="36" r="4" fill="#f7f5ef" stroke="#9e9a91" stroke-width=".5"/><circle cx="{x}" cy="36" r="1.8" fill="#c8312b"/>' for x in (44, 60, 76))),
         'auto': hak('<rect x="32" y="24" width="56" height="34" rx="2" fill="#3b4140"/><rect x="41" y="27" width="38" height="28" rx="1.5" fill="#f3f3f0"/><rect x="41" y="27" width="38" height="3" fill="#2d6fb6"/><rect x="47" y="34" width="26" height="12" rx="1" fill="#151616"/><rect x="49" y="35.5" width="22" height="6" rx=".8" fill="#3a3d3d"/>'),
         '?': Q},
 'type': {'auto': panel(row(['m'] * 8, 21, 13)), 'stop': board(stopp(32, 30, '#8d9194') + stopp(60, 30, '#d9553b', amp='10A') + stopp(88, 30, '#3d6fb6', amp='20A')),
          'mix': board(stopp(30, 30, '#8d9194') + stopp(56, 30, '#d9553b', amp='10A') + '<rect x="72" y="14" width="36" height="44" rx="2" fill="#242726"/>' + mod(75, 21, 9.5, 30) + mod(85.5, 21, 9.5, 30) + mod(96, 21, 9.5, 30)), '?': Q},
 'aardlek': {'0': panel(row(['m'] * 8, 21, 13)), '1': panel(row(['a', 'm', 'm', 'm', 'm', 'm', 'm'], 21, 13, (0,))), '2': panel(row(['a', 'm', 'm', 'a', 'm', 'm'], 21, 13, (0, 3))), '?': Q},
 'hoofd': {'ja': panel(row(['h', 'a', 'm', 'm', 'm', 'm'], 21, 13, (0,))), 'nee': panel(row(['a', 'm', 'm', 'm', 'm', 'm', 'm'], 21, 13) + ''), '?': Q},
}
ZONE = {'fase': 'meter', 'hak': 'hak', 'type': 'gk', 'aardlek': 'gk', 'hoofd': 'gk', 'age': 'gk'}
WHERE = {'fase': 'Midden in de meterkast: de slimme meter, het kastje met het schermpje. Kijk op de witte sticker.',
         'hak': 'Onderin de meterkast: het grijze kastje onder de meter.',
         'type': 'Bovenin de meterkast: de groepenkast, het bord met de rij schakelaartjes of stoppen.',
         'aardlek': 'In de groepenkast: zoek een breder schakelaartje met het knopje TEST.',
         'hoofd': 'In de groepenkast, meestal linksonder of helemaal bovenaan.',
         'age': 'Op of naast de groepenkast: soms zit er een sticker met een datum.'}
def minimap(z):
    c = lambda k: '#f2b134' if k == z else '#d3d9d5'
    return (f'<svg class="kh-map" viewBox="0 0 34 46" aria-hidden="true"><rect x="1" y="1" width="32" height="44" rx="3" fill="#f7f3ea" stroke="#b9b3a7"/>'
            f'<rect x="9" y="4" width="16" height="14" rx="1.5" fill="{c("gk")}"/><rect x="11" y="20" width="12" height="11" rx="1.5" fill="{c("meter")}"/>'
            f'<rect x="12" y="33" width="10" height="7" rx="1.2" fill="{c("hak")}"/><rect x="26" y="26" width="5" height="9" rx="1" fill="#e2e6e3"/><rect x="3" y="7" width="5" height="5" rx="1" fill="#e2e6e3"/></svg>')
# vraagteksten
TXT = {
 'fase': ('Wat staat er op de sticker van de slimme meter?', 'Op de witte sticker van de meter staat 230V of 3x230/400V. Kies wat op uw meter staat.',
          {'1': ('1x230V of 230V', 'Dat is 1-fase'), '3': ('3x230/400V', 'Dat is 3-fase (krachtstroom)'), '?': ('Weet ik niet', 'Wij kijken het na')}),
 'hak': ('Hoe ziet het grijze kastje onder de meter eruit?', 'Daarin zitten de hoofdzekeringen van de netbeheerder. Alleen kijken: dit kastje maakt u niet open.',
         {'dicht': ('Helemaal dicht', 'Grijs, zonder venster'), 'zek': ('Venster met ronde zekeringen', '1 of 3 zekeringen zichtbaar'), 'auto': ('Venster met een schakelaar', 'Een hoofdautomaat met hendel'), '?': ('Weet ik niet', 'Wij kijken het na')}),
 'type': ('Wat ziet u in de groepenkast?', 'Kies het plaatje dat het meest op uw groepenkast lijkt.',
          {'auto': ('Schakelaartjes met een hendeltje', 'Wit, in een rij: automaten'), 'stop': ('Ronde stoppen om in te draaien', 'Een stoppenkast, met een gekleurd stipje'), 'mix': ('Allebei', 'Een deel stoppen, een deel schakelaartjes'), '?': ('Weet ik niet', 'Stuur ons later een foto')}),
 'aardlek': ('Hoeveel schakelaars met een TEST-knopje ziet u?', 'Dat zijn de aardlekschakelaars. Ze zijn breder en hebben een knopje met T of TEST. U hoeft er niet op te drukken.',
             {'0': ('Geen', 'Nergens een TEST-knopje'), '1': ('Eén', 'Eén schakelaar met TEST'), '2': ('Twee of meer', 'Meerdere TEST-knopjes'), '?': ('Weet ik niet', 'Wij kijken het na')}),
 'hoofd': ('Ziet u een brede schakelaar met rode hendels?', 'Dat is de hoofdschakelaar, met 0 en I erop. Daarmee gaat alles in één keer uit. Alleen kijken: zet hem niet om.',
           {'ja': ('Ja, die zie ik', 'Breed, met rode hendels'), 'nee': ('Nee', 'Alleen gewone schakelaartjes'), '?': ('Weet ik niet', 'Wij kijken het na')}),
}
if 'class="kh-pic"' not in s:
    for key, (q, sub, opts) in TXT.items():
        m = re.search(r'<fieldset class="kh-q" data-key="' + key + r'".*?</fieldset>', s, re.S); f = m.group(0)
        f = re.sub(r'<h3 class="fq">.*?</h3>', f'<h3 class="fq">{q}</h3>', f, 1, re.S)
        f = re.sub(r'<p class="kh-sub">.*?</p>', f'<p class="kh-sub">{sub}</p>', f, 1, re.S)
        f = f.replace('</legend>', '</legend>', 1)
        f = re.sub(r'(<p class="kh-sub">.*?</p>)', r'\1' + f'<p class="kh-where">{minimap(ZONE[key])}<span><b>Waar kijkt u?</b> {WHERE[key]}</span></p>', f, 1, re.S)
        for v, (b, sm) in opts.items():
            pat = re.compile(r'(<button type="button" class="kh-o" data-v="' + re.escape(v) + r'">)<span class="kh-oi">.*?</span>\s*<b>.*?</b>\s*<small>.*?</small>', re.S)
            assert pat.search(f), (key, v)
            f = pat.sub(lambda mm: mm.group(1) + f'<span class="kh-pic"><svg viewBox="0 0 120 72" aria-hidden="true">{PIC[key][v]}</svg></span><b>{b}</b><small>{sm}</small>', f, 1)
        f = f.replace('<div class="kh-os', '<div class="kh-os kh-os-pic', 1)
        s = s.replace(m.group(0), f, 1)
    # leeftijd: ook 'waar kijkt u'
    m = re.search(r'<fieldset class="kh-q" data-key="age".*?</fieldset>', s, re.S); f = m.group(0)
    f = re.sub(r'(<p class="kh-sub">.*?</p>)', r'\1' + f'<p class="kh-where">{minimap("gk")}<span><b>Waar kijkt u?</b> {WHERE["age"]}</span></p>', f, 1, re.S)
    s = s.replace(m.group(0), f, 1)
    # labels voor de wijzer in de tekening
    for key, lab in [('fase', 'de sticker op de slimme meter'), ('hak', 'het grijze kastje onder de meter'), ('type', 'de groepenkast, bovenin'), ('aardlek', 'de schakelaars met TEST'), ('hoofd', 'de brede rode schakelaar')]:
        s = re.sub(r'(<fieldset class="kh-q" data-key="' + key + r'"[^>]*data-lab=")[^"]*', r'\g<1>' + lab, s, 1)
    s = s.replace('data-chap="De huisaansluitkast"', 'data-chap="De hoofdzekering"', 1)
    # oude stoffen draden (alleen zichtbaar bij stoppen)
    s = s.replace('<g id="gkkam">', '<g id="gkcloth" style="display:none" fill="none" stroke-linecap="round">' + ''.join(
        f'<path d="M{x} 190C{x} 150 {x+(i%3-1)*8} 120 {x+(i%3-1)*6} 58" stroke="{c}" stroke-width="7"/><path d="M{x} 190C{x} 150 {x+(i%3-1)*8} 120 {x+(i%3-1)*6} 58" stroke="#000" stroke-opacity=".18" stroke-width="7" stroke-dasharray="1.5 2"/>'
        for i, (x, c) in enumerate(zip(range(880, 1110, 29), ['#d8c8a4', '#8a5a3c', '#d8c8a4', '#4d4a45', '#c9b48a', '#8a5a3c', '#d8c8a4', '#6d6a64']))) + '</g><g id="gkkam">', 1)
    open(H, 'w').write(s)

j = open(J).read()
if 'function stopB(' not in j:
    a = j.index('function stop(cx,cy,c){'); b = j.index('\n', a)
    j = j[:a] + r'''function stop(cx,cy,c,amp,blown){
    el('rect',{x:cx-28,y:cy-30,width:56,height:66,rx:6,fill:'#f4efe3',stroke:'#c4bca8','stroke-width':1.4});
    el('circle',{cx:cx-21,cy:cy-23,r:2.4,fill:'#a9a391'});el('circle',{cx:cx+21,cy:cy+29,r:2.4,fill:'#a9a391'});
    el('circle',{cx:cx,cy:cy,r:21,fill:'#35312d'});for(var a=0;a<360;a+=20)el('path',{d:'M'+cx+' '+(cy-21)+'v3.5',stroke:'#6b655e','stroke-width':1.4,transform:'rotate('+a+' '+cx+' '+cy+')'});
    el('circle',{cx:cx,cy:cy,r:16,fill:'#48433e'});el('circle',{cx:cx,cy:cy,r:16,fill:'none',stroke:'#5b554f','stroke-width':1});
    el('circle',{cx:cx,cy:cy,r:9.5,fill:'#d9e4e6',stroke:'#24211e','stroke-width':1.6});
    if(!blown)el('circle',{cx:cx,cy:cy,r:4.6,fill:c});else el('circle',{cx:cx,cy:cy,r:4.6,fill:'#2a2724'});
    el('path',{d:'M'+(cx-6.5)+' '+(cy-3)+'a7 7 0 0 1 5-5',stroke:'#fff','stroke-width':1.6,fill:'none',opacity:.85});
    var t=el('text',{x:cx,y:cy+32,'text-anchor':'middle','font-size':8,'font-weight':700,'font-family':'Arial,sans-serif',fill:'#555'});t.textContent=amp||'16A'}
  function stopB(x,y,w,h){el('rect',{x:x,y:y,width:w,height:h,rx:6,fill:'#e4d4b0',stroke:'#a88c5a','stroke-width':3});
    for(var i=1;i<6;i++)el('path',{d:'M'+(x+8)+' '+(y+i*h/6)+'C'+(x+w*.3)+' '+(y+i*h/6-3)+' '+(x+w*.7)+' '+(y+i*h/6+3)+' '+(x+w-8)+' '+(y+i*h/6),stroke:'#d2bd90','stroke-width':1.2,fill:'none'});
    [[x+10,y+10],[x+w-10,y+10],[x+10,y+h-10],[x+w-10,y+h-10]].forEach(function(p){el('circle',{cx:p[0],cy:p[1],r:4,fill:'#c9c5b8',stroke:'#7d7b74'});el('path',{d:'M'+(p[0]-2.5)+' '+(p[1]+1.5)+'l5-3',stroke:'#666','stroke-width':1})})}''' + j[b:]
    old = """      var cols=['#d9553b','#3d6fb6','#d9553b','#e2b33a','#3d6fb6','#d9553b','#e2b33a','#d9553b'];
      el('rect',{x:852,y:186,width:276,height:206,rx:8,fill:'#3b2f27'});el('rect',{x:852,y:186,width:276,height:206,rx:8,fill:'none',stroke:'#241c17','stroke-width':4});
      for(var i=0;i<8;i++)stop(895+(i%4)*64,240+Math.floor(i/4)*98,cols[i]);"""
    assert old in j
    j = j.replace(old, """      var cols=['#8d9194','#8d9194','#d9553b','#8d9194','#3d6fb6','#8d9194','#d9553b','#e2b33a'],amps=['16A','16A','10A','16A','20A','16A','10A','25A'];
      stopB(846,182,288,236);
      for(var i=0;i<8;i++)stop(880+(i%4)*73,240+Math.floor(i/4)*94,cols[i],amps[i],s.trip&&s.trip!=='nooit'&&i===2);""", 1)
    old2 = "if(type==='mix'){el('rect',{x:862,y:518,width:256,height:74,rx:6,fill:'#3b2f27'});stop(910,555,'#d9553b');stop(990,555,'#3d6fb6');stop(1070,555,'#e2b33a')}"
    assert old2 in j
    j = j.replace(old2, "if(type==='mix'){stopB(846,510,288,96);stop(900,548,'#8d9194','16A');stop(990,548,'#d9553b','10A');stop(1080,548,'#8d9194','16A')}", 1)
    # kam/bandjes weg en stoffen draden bij stoppenkast
    j = j.replace("if(brand)brand.style.display=OLD?'none':'';", "if(brand)brand.style.display=OLD?'none':'';var st_=s.type==='stop';['#gkkam','#mkties'].forEach(function(q){var e=svg.querySelector(q);if(e)e.style.display=st_?'none':''});var cl=svg.querySelector('#gkcloth');if(cl)cl.style.display=st_?'':'none';", 1)
    j = j.replace("else if(k==='type'){gbox(842,248,296,(A.type==='stop'?350:270),10)}", "else if(k==='type'){gbox(840,176,300,(A.type==='stop'?250:190),10)}", 1)
    j = j.replace("else if(k==='trip'&&A.type==='stop'){gbox(846,180,288,218,12)}", "else if(k==='trip'&&A.type==='stop'){gbox(840,176,300,248,12)}", 1)
    j = j.replace("'Geel omlijnd: '", "'Kijk hier: '")
    open(J, 'w').write(j)
    print('geel-omlijnd vervangen:', "'Kijk hier: '" in j)

c = open(C).read()
if '.kh-pic{' not in c:
    c = c.replace('/* excl-end */', '''
.kh-os-pic .kh-o{min-height:0;padding:10px 10px 12px}
.kh-pic{display:block;width:100%;aspect-ratio:5/3;border-radius:12px;overflow:hidden;background:#fff;margin-bottom:9px;box-shadow:inset 0 0 0 1px #dde5e0}
.kh-pic svg{display:block;width:100%;height:100%}
.kh-o.sel .kh-pic{box-shadow:inset 0 0 0 3px #f2b134}
.kh-where{display:flex;gap:10px;align-items:center;margin:12px 0 0;padding:9px 12px;border-radius:12px;background:#fff8e6;border:1px solid #f2dfaa;font-size:14px;line-height:1.4;color:var(--ink)}
.kh-where b{display:block;font-size:13px;color:#8a5a00}
.kh-map{flex:none;width:30px;height:41px}
@media (max-width:820px){.kh-pic{aspect-ratio:2/1}.kh.kh-full .kh-where{font-size:13px;padding:7px 10px}}
/* excl-end */''', 1)
    open(C, 'w').write(c)
print('ok')
