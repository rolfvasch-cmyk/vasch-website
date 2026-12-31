# Meterkast-check: groepenkast exact als ABB Hafonorm-foto (12 groepen, hoofdschakelaar + 3 aardlek), 3-fase = 4-polige hoofdschakelaar
import os, re
R = os.path.dirname(os.path.abspath(__file__)) + '/../vasch-site'
H = R + '/content/meterkast-check.html'; J = R + '/assets/keuzehulp.js'
s = open(H).read()
def rep(a, b, n=1):
    global s
    assert a in s, a[:90]
    s = s.replace(a, b, n)
if 'abb.nl/registratie' not in s:
    rep('<rect id="gkpanel" x="840" y="170" width="300" height="520"', '<rect id="gkpanel" x="840" y="170" width="300" height="445"')
    rep('<rect id="gkholes" x="842" y="210" width="296" height="478"', '<rect id="gkholes" x="842" y="220" width="296" height="392"')
    rep('<circle cx="860" cy="670" r="7"', '<circle cx="858" cy="598" r="7"'); rep('<path d="M856 673l8-6"', '<path d="M854 601l8-6"')
    rep('<circle cx="1120" cy="670" r="7"', '<circle cx="1122" cy="598" r="7"'); rep('<path d="M1116 673l8-6"', '<path d="M1118 601l8-6"')
    s = re.sub(r'<rect class="gkrail"[^>]*/>', '', s)
    rep('<circle cx="1124" cy="191" r="7" fill="#d9dcda" stroke="#7d8481"/><path d="M1120 194l8-6" stroke="#6b726f" stroke-width="2"/></g>',
        '<circle cx="1124" cy="191" r="7" fill="#d9dcda" stroke="#7d8481"/><path d="M1120 194l8-6" stroke="#6b726f" stroke-width="2"/>'
        '<text x="850" y="216" font-family="Arial,sans-serif" font-size="6.5" fill="#d6dad8">Website : www.abb.nl/registratie</text><path d="M850 219h70" stroke="#8d9391" stroke-width=".8"/></g>')
    rep('<rect x="854" y="184" width="304" height="526" rx="8" fill="#24180c"/><rect x="866" y="134" width="266" height="52" fill="#24180c"/>',
        '<rect x="854" y="184" width="304" height="451" rx="8" fill="#24180c"/><rect x="866" y="110" width="266" height="72" fill="#24180c"/>')
    # kam hoger en groter, met beugels
    a = s.index('<g id="gkkam">'); b = s.index('</g>', a) + 4
    kam = ('<g id="gkkam"><rect x="842" y="104" width="18" height="58" rx="3" fill="#8f979a"/><rect x="1120" y="104" width="18" height="58" rx="3" fill="#8f979a"/>'
           '<circle cx="851" cy="118" r="5" fill="#c9cfd1" stroke="#6d7578"/><circle cx="1129" cy="118" r="5" fill="#c9cfd1" stroke="#6d7578"/>'
           '<circle cx="851" cy="150" r="5" fill="#c9cfd1" stroke="#6d7578"/><circle cx="1129" cy="150" r="5" fill="#c9cfd1" stroke="#6d7578"/>'
           '<rect x="860" y="100" width="260" height="72" rx="3" fill="url(#mkkam)"/><rect x="860" y="100" width="260" height="3" rx="2" fill="#4a4f51"/>'
           + ''.join(f'<rect x="{868+i*21.2:.1f}" y="118" width="8" height="48" rx="2" fill="#0b0c0c"/>' for i in range(12))
           + ''.join(f'<rect x="{868+i*21.2:.1f}" y="104" width="8" height="6" rx="1" fill="#0b0c0c"/>' for i in range(12)) + '<circle cx="990" cy="110" r="3" fill="#0b0c0c"/></g>')
    s = s[:a] + kam + s[b:]
    s = re.sub(r'M(\d+) 132V60', lambda m: f'M{m.group(1)} 104V30', s)
    open(H, 'w').write(s)

j = open(J).read()
if 'var U=290/12' not in j:
    a = j.index('  var MH=92;'); b = j.index('  function strip(')
    j = j[:a] + r'''  var MH=66;
  function scr(cx,cy){el('circle',{cx:cx,cy:cy,r:2.6,fill:'#d3d5d1',stroke:'#8b8e8a','stroke-width':.6});el('path',{d:'M'+(cx-1.7)+' '+(cy+1)+'l3.4-2',stroke:'#666966','stroke-width':.8})}
  function mod(kind,x,y,w,o){
    o=o||{}; var body=o.tint||'#f4f4f1';
    if(kind==='e'){el('rect',{x:x,y:y,width:w,height:MH,rx:2,fill:OLD?'#ecebe6':'#151716',stroke:OLD?'#d6d3ca':'#090a0a'});if(!OLD){el('rect',{x:x+2,y:y+3,width:w-4,height:MH-6,rx:1.5,fill:'#1f2221'});el('rect',{x:x+2,y:y+3,width:w-4,height:1.5,fill:'#363a39'})}return}
    el('rect',{x:x,y:y,width:w,height:MH,rx:2,fill:OLD?body:'url(#mkmod)',stroke:OLD?'#cfcdc5':'#9a9b96','stroke-width':.7});
    if(!OLD){el('rect',{x:x+.6,y:y+.6,width:w-1.2,height:7,fill:'#d4382c'});var ab=el('text',{x:x+2.5,y:y+6.2,'font-size':5,'font-weight':900,'font-family':'Arial,sans-serif',fill:'#fff'});ab.textContent='ABB'}
    el('rect',{x:x+.6,y:y+MH-20,width:w-1.2,height:19,fill:OLD?'#e3dfd3':'#e7e7e3'});
    el('path',{d:'M'+(x+1)+' '+(y+MH-14)+'h'+(w-2)+'M'+(x+1)+' '+(y+MH-8)+'h'+(w-2),stroke:'#c9cac5','stroke-width':.8});
    el('rect',{x:x+w-2,y:y+1,width:1.8,height:MH-2,fill:'#000',opacity:.08});el('rect',{x:x+.5,y:y+1,width:1.1,height:MH-2,fill:'#fff',opacity:.7});
    if(kind==='h'){var p=o.poles||2,lw=(w-14)/p;el('rect',{x:x+5,y:y+20,width:w-10,height:22,rx:2,fill:'#121313'});for(var i=0;i<p;i++)el('rect',{x:x+7+i*lw,y:y+22,width:lw-2,height:15,rx:1.5,fill:'#c8312b','class':'mk-hh'});
      el('rect',{x:x+7,y:y+22,width:w-14,height:2,fill:'#fff',opacity:.25});
      el('path',{d:'M'+(x+3)+' '+(y+11)+'h'+(w*.4)+'M'+(x+3)+' '+(y+15)+'h'+(w*.3),stroke:'#555','stroke-width':.8});
      var t=el('text',{x:x+w/2,y:y+MH-10,'text-anchor':'middle','font-size':5.5,'font-family':'Arial,sans-serif',fill:'#555'});t.textContent=(p===4?'4P':'2P')+' 40A  0 – I';return}
    if(kind==='a'){el('ellipse',{cx:x+11,cy:y+14,rx:7,ry:4.2,fill:'#f2f2ef',stroke:'#8d8f8b','stroke-width':.8});var tt=el('text',{x:x+11,y:y+16,'text-anchor':'middle','font-size':4.6,'font-weight':700,'font-family':'Arial,sans-serif',fill:'#333'});tt.textContent='TEST';
      el('path',{d:'M'+(x+3)+' '+(y+24)+'h16M'+(x+3)+' '+(y+28)+'h13M'+(x+3)+' '+(y+32)+'h15M'+(x+3)+' '+(y+36)+'h11',stroke:'#9b9c97','stroke-width':.8});
      var tx=el('text',{x:x+3,y:y+43,'font-size':4.4,'font-family':'Arial,sans-serif',fill:'#666'});tx.textContent='40A 30mA';
      el('rect',{x:x+w*.5,y:y+14,width:w*.5-4,height:28,rx:2,fill:'#141515'});el('rect',{x:x+w*.5+3,y:y+(o.trip?28:17),width:w*.5-10,height:12,rx:1.5,fill:o.trip?'#c8312b':'url(#mklev)'});el('rect',{x:x+w*.5+3,y:y+(o.trip?28:17),width:w*.5-10,height:1.5,fill:'#5a5e5d'});return}
    el('path',{d:'M'+(x+2.5)+' '+(y+11)+'h'+(w-5)+'M'+(x+2.5)+' '+(y+14)+'h'+(w*.6),stroke:'#555','stroke-width':.7});
    var b16=el('text',{x:x+w/2,y:y+20.5,'text-anchor':'middle','font-size':5,'font-family':'Arial,sans-serif','font-weight':700,fill:'#222'});b16.textContent='B16';
    el('rect',{x:x+3,y:y+23,width:w-6,height:22,rx:1.5,fill:'#141515'});
    el('rect',{x:x+4.5,y:y+(o.trip?33:25),width:w-9,height:11,rx:1.5,fill:o.trip?'#c8312b':'url(#mklev)','class':o.demo?'mk-th':''});
    el('rect',{x:x+4.5,y:y+(o.trip?33:25),width:w-9,height:1.5,fill:'#5a5e5d'});
  }
''' + j[b:]
    a = j.index('  var NUM=0;function row('); b = j.index('\n', a)
    j = j[:a] + r'''  var U=290/12,X0=845;
  function row(items,y,o){o=o||{};var x=X0,n=0;
    items.forEach(function(it,i){var k=it[0],u=it[1],w=u*U-1;
      if(k==='h'&&!POS.h)POS.h={x:x,y:y,w:w};if(k==='a'&&!POS.a)POS.a={x:x,y:y,w:w};if(o.first&&i===2)POS.t={x:x,y:y,w:w};
      mod(k,x,y,w,{tint:o.tint,trip:o.trip===i,demo:o.first&&i===2,poles:it[2]});x+=u*U});
    if(o.strip&&!OLD){el('rect',{x:X0-1,y:y+MH+5,width:291,height:o.num?14:12,rx:1.5,fill:o.num?'#e9ebe9':'#c4c8c6'});
      if(o.num)items.forEach(function(it,i){var t=el('text',{x:X0+(i+.5)*U,y:y+MH+15,'text-anchor':'middle','font-size':6.5,'font-family':'Arial,sans-serif',fill:'#555'});t.textContent=i+1})}
  }''' + j[b:]
    a = j.index("        if(type==='stop'){"); b = j.index("    gk.classList.toggle('pulse'")
    j = j[:a] + r'''        var f3=s.fase==='3', hp=f3?4:2;
        if(type==='stop'){
      var cols=['#d9553b','#3d6fb6','#d9553b','#e2b33a','#3d6fb6','#d9553b','#e2b33a','#d9553b'];
      el('rect',{x:852,y:186,width:276,height:206,rx:8,fill:'#3b2f27'});el('rect',{x:852,y:186,width:276,height:206,rx:8,fill:'none',stroke:'#241c17','stroke-width':4});
      for(var i=0;i<8;i++)stop(895+(i%4)*64,240+Math.floor(i/4)*98,cols[i]);
      if(al>0)row(al>=2?[['a',2],['m',1],['m',1],['a',2],['m',1],['m',1]]:[['a',2],['m',1],['m',1]],430,{tint:tint});
      if(hoofd)row([['h',hp,hp]],516,{tint:tint});
    }else{
      var r1=[];for(var i=0;i<12;i++)r1.push(['m',1]);
      row(r1,256,{tint:tint,trip:s.trip?trip:-1,first:true,strip:true,num:true});
      var r2=[hoofd?['h',hp,hp]:['e',hp]], na=al===0?0:(al===1?1:3);
      for(var k=0;k<3;k++){r2.push(k<na?['a',2]:['e',2]);if(!(f3&&k===2))r2.push(['e',1])}
      if(!f3)r2.push(['e',1]);
      row(r2,424,{tint:tint,strip:true});
      if(type==='mix'){el('rect',{x:862,y:518,width:256,height:74,rx:6,fill:'#3b2f27'});stop(910,555,'#d9553b');stop(990,555,'#3d6fb6');stop(1070,555,'#e2b33a')}
    }
''' + j[b:]
    for a1, b1 in [("ring(POS.a.x+POS.a.w-10,POS.a.y+42,13)", "ring(POS.a.x+11,POS.a.y+14,11)"),
                   ("POS.a.y+46,2.4", "POS.a.y+33,2.6"), ("POS.h.y+46,2.5", "POS.h.y+33,2.6"), ("POS.t.y+46,2.5", "POS.t.y+33,2.8"),
                   ("box(850,236,280,(A.type==='stop'?420:310),10)", "box(842,248,296,(A.type==='stop'?350:270),10)"),
                   ("box(836,166,308,528,12)", "box(834,96,312,526,12)"),
                   ("var ns=[s.type,s.aardlek,s.hoofd,s.age,s.trip].join('|')", "var ns=[s.type,s.aardlek,s.hoofd,s.age,s.trip,s.fase].join('|')"),
                   ("gk:[990,400,1.75]", "gk:[990,390,1.75]"), ("age:[990,430,1.4]", "age:[990,370,1.4]")]:
        assert a1 in j, a1
        j = j.replace(a1, b1)
    open(J, 'w').write(j)
print('ok')
