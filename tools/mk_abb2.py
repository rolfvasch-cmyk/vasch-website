# Meterkast-check: realistischer (schaduwen, multiplex, slimme meter, kabels, ABB-modules met klemmen)
import os, re
R = os.path.dirname(os.path.abspath(__file__)) + '/../vasch-site'
H = R + '/content/meterkast-check.html'; J = R + '/assets/keuzehulp.js'
s = open(H).read()
def rep(a, b):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b, 1)
if 'id="mksh"' not in s:
    rep('<radialGradient id="mklamp"',
        '<pattern id="mkgrain" width="560" height="40" patternUnits="userSpaceOnUse"><path d="M0 8C120 4 220 14 340 9S500 5 560 10M0 22C90 26 200 18 320 24S470 28 560 21M0 34C140 31 260 37 380 33S520 31 560 35" fill="none" stroke="#a9875a" stroke-width="1.2"/></pattern>'
        '<filter id="mksh" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9"/></filter>'
        '<linearGradient id="mkpanelg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2d302f"/><stop offset="1" stop-color="#1a1c1b"/></linearGradient>'
        '<linearGradient id="mkrail" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d5d9db"/><stop offset=".5" stop-color="#9ba1a4"/><stop offset="1" stop-color="#6f7578"/></linearGradient>'
        '<linearGradient id="mklev" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3d3d"/><stop offset="1" stop-color="#0a0b0b"/></linearGradient>'
        '<linearGradient id="mkmet" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f7f7f4"/><stop offset="1" stop-color="#dcdcd6"/></linearGradient>'
        '<linearGradient id="mklcd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c3dcb4"/><stop offset="1" stop-color="#9fc28f"/></linearGradient>'
        '<linearGradient id="mkgrey" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d0d3d1"/><stop offset="1" stop-color="#a9aeac"/></linearGradient>'
        '<linearGradient id="mkkam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#34383a"/><stop offset="1" stop-color="#151718"/></linearGradient>'
        '<linearGradient id="mktop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b2a16" stop-opacity=".45"/><stop offset="1" stop-color="#3b2a16" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="mkleft" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3b2a16" stop-opacity=".35"/><stop offset="1" stop-color="#3b2a16" stop-opacity="0"/></linearGradient>'
        '<radialGradient id="mklamp"')
    rep('<rect x="620" y="110" width="560" height="750" fill="url(#mklamp)"/>',
        '<rect x="620" y="110" width="560" height="750" fill="url(#mkgrain)" opacity=".28"/><rect x="620" y="110" width="560" height="750" fill="url(#mklamp)"/>'
        '<rect x="620" y="110" width="560" height="46" fill="url(#mktop)"/><rect x="620" y="110" width="30" height="750" fill="url(#mkleft)"/>'
        '<g filter="url(#mksh)" opacity=".42"><rect x="662" y="214" width="150" height="182" rx="12" fill="#3b2a17"/><rect x="662" y="534" width="150" height="192" rx="8" fill="#3b2a17"/><rect x="854" y="184" width="304" height="526" rx="8" fill="#24180c"/><rect x="866" y="134" width="266" height="52" fill="#24180c"/></g>')
    # slimme meter
    a = s.index('<g id="mkmeter">'); b = s.index('</g>', a) + 4
    s = s[:a] + ('<g id="mkmeter"><rect x="650" y="200" width="150" height="180" rx="12" fill="url(#mkmet)" stroke="#b9b7ae" stroke-width="2"/>'
        '<rect x="656" y="206" width="138" height="128" rx="8" fill="#ededea"/><rect x="664" y="216" width="122" height="58" rx="6" fill="#26332b"/>'
        '<rect x="668" y="222" width="114" height="46" rx="4" fill="url(#mklcd)"/><rect x="668" y="222" width="114" height="10" rx="4" fill="#fff" opacity=".18"/>'
        '<text id="mkfase" x="725" y="254" text-anchor="middle" font-family="ui-monospace,Menlo,monospace" font-size="24" font-weight="700" fill="#1c2e22">3x230V</text>'
        '<rect x="668" y="280" width="114" height="34" rx="2" fill="#fff" stroke="#d1cec5"/><text x="725" y="302" text-anchor="middle" font-family="Figtree,Arial" font-size="13" font-weight="700" fill="#333" id="mkfase2">3x230/400V</text>'
        '<circle cx="676" cy="324" r="3.5" fill="#e0412f"/><text x="684" y="327" font-family="Arial" font-size="7" fill="#777">1000 imp/kWh</text>'
        '<circle cx="770" cy="324" r="6" fill="#cfcfca" stroke="#9e9e98"/>'
        '<rect x="656" y="340" width="138" height="34" rx="6" fill="#d8d7d1"/><path d="M664 348h122M664 356h122M664 364h122" stroke="#c4c3bc" stroke-width="2"/>'
        '<rect x="668" y="330" width="22" height="8" rx="2" fill="#2f2f2f"/><text x="694" y="337" font-family="Arial" font-size="7" font-weight="700" fill="#555">P1</text>'
        '<circle cx="782" cy="366" r="3" fill="#c8312b"/><path d="M782 366c6 4 6 10 2 14" stroke="#c8312b" stroke-width="1" fill="none"/></g>') + s[b:]
    # aansluitkast netbeheerder
    rep('<g><rect x="650" y="520" width="150" height="190" rx="8" fill="#bfc3c1" stroke="#a5aaa8" stroke-width="3"/>',
        '<g><rect x="650" y="520" width="150" height="190" rx="8" fill="url(#mkgrey)" stroke="#9ba09e" stroke-width="2"/><path d="M660 600h130M660 612h130M660 624h130M660 636h130M660 648h130" stroke="#a3a8a6" stroke-width="2"/><path d="M712 580l-12 20h10l-6 14 16-22h-10l6-12z" fill="#f2c230" stroke="#333" stroke-width="1.5"/>')
    # kabels met volume
    a = s.index('<g stroke-width="7" fill="none" stroke-linecap="round">'); b = s.index('</g>', a) + 4
    paths = re.findall(r'<path d="([^"]+)" stroke="([^"]+)"/>', s[a:b])
    out = '<g fill="none" stroke-linecap="round">'
    for d, c in paths: out += f'<path d="{d}" stroke="#000" stroke-opacity=".35" stroke-width="10"/><path d="{d}" stroke="{c}" stroke-width="7.5"/><path d="{d}" stroke="#fff" stroke-opacity=".22" stroke-width="2" transform="translate(-1.6 -1)"/>'
    s = s[:a] + out + '</g>' + s[b:]
    # draden in de kam
    a = s.index('<g stroke-width="5" fill="none" stroke-linecap="round" opacity=".9">'); b = s.index('</g>', a) + 4
    cols = ['#6b4a2f', '#3d6fb6', '#2b2b2b', '#6b4a2f', '#3d6fb6', '#7a7f82', '#2b2b2b', '#6b4a2f', '#3d6fb6']
    out = '<g fill="none" stroke-linecap="round">'
    for i, x in enumerate(range(870, 1111, 30)):
        d = f'M{x} 132V60'
        out += f'<path d="{d}" stroke="#000" stroke-opacity=".3" stroke-width="8"/><path d="{d}" stroke="{cols[i]}" stroke-width="6"/><path d="{d}" stroke="#fff" stroke-opacity=".25" stroke-width="1.6" transform="translate(-1.4 0)"/>'
    out += '<path d="M1125 132V60" stroke="#000" stroke-opacity=".3" stroke-width="8"/><path d="M1125 132V60" stroke="#c9b72f" stroke-width="6"/><path d="M1125 132V60" stroke="#3c8d3a" stroke-width="6" stroke-dasharray="7 7"/>'
    s = s[:a] + out + '</g>' + s[b:]
    # kam en rails
    rep('<rect x="858" y="124" width="264" height="50" rx="4" fill="#1d201f"/><rect x="858" y="124" width="264" height="8" rx="3" fill="#2c302e"/>',
        '<rect x="858" y="124" width="264" height="50" rx="4" fill="url(#mkkam)"/><rect x="858" y="124" width="264" height="3" rx="2" fill="#4a4f51"/>')
    s = s.replace('<rect class="gkrail" x="852" y="232" width="276" height="6" fill="#8d9396"/><rect class="gkrail" x="852" y="412" width="276" height="6" fill="#8d9396"/>',
                  '<rect class="gkrail" x="852" y="229" width="276" height="9" rx="1" fill="url(#mkrail)"/><rect class="gkrail" x="852" y="409" width="276" height="9" rx="1" fill="url(#mkrail)"/>', 1)
    s = s.replace('<rect id="gkpanel" x="840" y="170" width="300" height="520" rx="6" fill="#222524" stroke="#101211" stroke-width="3"/>',
                  '<rect id="gkpanel" x="840" y="170" width="300" height="520" rx="6" fill="#222524" stroke="#101211" stroke-width="3"/><path id="gkbevel" d="M845 172.5H1135" stroke="#4a4f4d" stroke-width="2"/>', 1)
    s = s.replace('<pattern id="mkpeg" width="22" height="22" patternUnits="userSpaceOnUse"><rect x="7" y="7" width="7" height="7" rx="1" fill="#0f1110"/></pattern>',
                  '<pattern id="mkpeg" width="22" height="22" patternUnits="userSpaceOnUse"><rect x="7" y="7" width="7" height="7" rx="1" fill="#0b0c0c"/><rect x="7" y="13.2" width="7" height="1.3" fill="#3d4240"/></pattern>', 1)
    open(H, 'w').write(s)

j = open(J).read()
if 'var MH=92' not in j:
    a = j.index('  function mod(kind,x,y,w,o){'); b = j.index('  function strip(')
    j = j[:a] + r'''  var MH=92;
  function scr(cx,cy){el('circle',{cx:cx,cy:cy,r:3.4,fill:'#d3d5d1',stroke:'#8b8e8a','stroke-width':.8});el('path',{d:'M'+(cx-2.2)+' '+(cy+1.3)+'l4.4-2.6',stroke:'#666966','stroke-width':1})}
  function mod(kind,x,y,w,o){
    o=o||{}; var body=o.tint||'#f4f4f1', term=OLD?'#e3dfd3':'#e4e4e0';
    if(kind==='e'){el('rect',{x:x,y:y+8,width:w,height:MH-16,rx:2,fill:OLD?'#ecebe6':'#1a1c1b',stroke:OLD?'#d6d3ca':'#0b0c0c'});if(!OLD){el('rect',{x:x+2,y:y+12,width:w-4,height:MH-24,rx:1.5,fill:'#232625'});el('rect',{x:x+2,y:y+12,width:w-4,height:2,fill:'#353938'})}return}
    el('rect',{x:x,y:y,width:w,height:MH,rx:2.5,fill:OLD?body:'url(#mkmod)',stroke:OLD?'#cfcdc5':'#9a9b96','stroke-width':.8});
    el('rect',{x:x+2,y:y+2,width:w-4,height:11,rx:1.5,fill:term});el('rect',{x:x+2,y:y+MH-13,width:w-4,height:11,rx:1.5,fill:term});
    var nt=kind==='m'?1:(kind==='a'?2:4);for(var i=0;i<nt;i++){var cx=x+w*(i+.5)/nt;scr(cx,y+7.5);scr(cx,y+MH-7.5)}
    if(!OLD){el('rect',{x:x+1,y:y+14,width:w-2,height:9,fill:'#d4382c'});var ab=el('text',{x:x+3.5,y:y+21,'font-size':6,'font-weight':900,'font-family':'Arial,sans-serif',fill:'#fff'});ab.textContent='ABB'}
    el('rect',{x:x+4,y:y+26,width:w-8,height:1.5,fill:'#b6b7b2'});el('rect',{x:x+4,y:y+29.5,width:(w-8)*.7,height:1.5,fill:'#c6c7c2'});
    el('rect',{x:x+w-3,y:y+1,width:2.5,height:MH-2,fill:'#000',opacity:.08});el('rect',{x:x+.6,y:y+1,width:1.4,height:MH-2,fill:'#fff',opacity:.7});
    if(kind==='h'){el('rect',{x:x+8,y:y+34,width:w-16,height:38,rx:3,fill:'#121313'});el('rect',{x:x+w/2-24,y:y+37,width:21,height:28,rx:2,fill:'#c8312b','class':'mk-hh'});el('rect',{x:x+w/2+3,y:y+37,width:21,height:28,rx:2,fill:'#c8312b','class':'mk-hh'});el('rect',{x:x+w/2-24,y:y+37,width:45,height:3,fill:'#fff',opacity:.25});var t=el('text',{x:x+w/2,y:y+MH-16,'text-anchor':'middle','font-size':7.5,'font-family':'Arial,sans-serif',fill:'#555'});t.textContent='0 – I';return}
    if(kind==='a'){el('rect',{x:x+4,y:y+34,width:w-22,height:38,rx:2,fill:'#141515'});el('rect',{x:x+7,y:y+(o.trip?54:37),width:w-28,height:16,rx:2,fill:o.trip?'#c8312b':'url(#mklev)'});el('rect',{x:x+7,y:y+(o.trip?54:37),width:w-28,height:2,fill:'#5a5e5d'});
      el('ellipse',{cx:x+w-10,cy:y+42,rx:7,ry:5,fill:'#ececE8',stroke:'#8d8f8b'});var tt=el('text',{x:x+w-10,y:y+44.5,'text-anchor':'middle','font-size':7,'font-weight':700,'font-family':'Arial,sans-serif',fill:'#24408e'});tt.textContent='T';
      var tx=el('text',{x:x+w-10,y:y+58,'text-anchor':'middle','font-size':5.5,'font-family':'Arial,sans-serif',fill:'#666'});tx.textContent='30mA';var t4=el('text',{x:x+w-10,y:y+66,'text-anchor':'middle','font-size':5.5,'font-family':'Arial,sans-serif',fill:'#666'});t4.textContent='40A';return}
    el('rect',{x:x+4,y:y+34,width:w-8,height:34,rx:2,fill:'#141515'});
    el('rect',{x:x+6,y:y+(o.trip?50:37),width:w-12,height:15,rx:2,fill:o.trip?'#c8312b':'url(#mklev)','class':o.demo?'mk-th':''});
    el('rect',{x:x+6,y:y+(o.trip?50:37),width:w-12,height:2,fill:'#5a5e5d'});
    var b16=el('text',{x:x+w/2,y:y+MH-17,'text-anchor':'middle','font-size':6.5,'font-family':'Arial,sans-serif','font-weight':700,fill:'#444'});b16.textContent='B16';
  }
''' + j[b:]
    for a1, b1 in [("y:y+82,width:276,height:14", "y:y+96,width:276,height:14"), ("y:y+93,'text-anchor'", "y:y+107,'text-anchor'"),
                   ("POS.a.w+12,88,6", "POS.a.w+12,MH+12,6"), ("ring(POS.a.x+POS.a.w-11,POS.a.y+14,13)", "ring(POS.a.x+POS.a.w-10,POS.a.y+42,13)"),
                   ("POS.h.w+12,88,6", "POS.h.w+12,MH+12,6"), ("POS.t.w+12,88,6", "POS.t.w+12,MH+12,6"),
                   ("POS.a.y+38,2.4", "POS.a.y+46,2.4"), ("POS.h.y+38,2.5", "POS.h.y+46,2.5"), ("POS.t.y+38,2.5", "POS.t.y+46,2.5"),
                   ("box(850,236,280,(A.type==='stop'?400:290),10)", "box(850,236,280,(A.type==='stop'?420:310),10)"),
                   ("el('rect',{x:862,y:540,width:250,height:110,rx:6,fill:'#3b2f27'});stop(910,595,'#d9553b');stop(990,595,'#3d6fb6');stop(1070,595,'#e2b33a')",
                    "el('rect',{x:862,y:556,width:250,height:110,rx:6,fill:'#3b2f27'});stop(910,611,'#d9553b');stop(990,611,'#3d6fb6');stop(1070,611,'#e2b33a')"),
                   ("panel.style.fill=OLD?'#e9dcb6':(age==='nieuw'?'#1f2221':'#262928');", "panel.style.fill=OLD?'#e9dcb6':'url(#mkpanelg)';var bev=svg.querySelector('#gkbevel');if(bev)bev.style.display=OLD?'none':'';")]:
        assert a1 in j, a1
        j = j.replace(a1, b1)
    open(J, 'w').write(j)
print('ok')
