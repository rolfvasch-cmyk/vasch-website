# Meterkast-check: ABB/Hafonorm-stijl groepenkast + intro (huis -> meterkastdeur gaat open)
import os, re
R = os.path.dirname(os.path.abspath(__file__)) + '/../vasch-site'
H = R + '/content/meterkast-check.html'
J = R + '/assets/keuzehulp.js'
C = R + '/assets/style.css'
s = open(H).read()
if 'id="mkpeg"' not in s:
    s = s.replace('<radialGradient id="mklamp"', '<pattern id="mkpeg" width="22" height="22" patternUnits="userSpaceOnUse"><rect x="7" y="7" width="7" height="7" rx="1" fill="#0f1110"/></pattern><linearGradient id="mkmod" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff"/><stop offset=".8" stop-color="#f1f1ee"/><stop offset="1" stop-color="#dcdcd7"/></linearGradient><linearGradient id="mkdoorg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f7f4ee"/><stop offset="1" stop-color="#ebe6dc"/></linearGradient><radialGradient id="mklamp"', 1)
    s = s.replace('<path d="M1208 82l150 50v700l-150 36z" fill="#faf7f1"/><path d="M1208 82l150 50v700l-150 36z" fill="#000" opacity=".05"/>',
                  '<g id="mkdooropen"><path d="M1208 82l150 50v700l-150 36z" fill="#faf7f1"/><path d="M1208 82l150 50v700l-150 36z" fill="#000" opacity=".05"/></g>', 1)
    old = re.search(r'<g id="gkbox"><rect id="gkpanel"[^>]*/>\s*<rect x="852" y="232"[^>]*/><rect x="852" y="412"[^>]*/>', s).group(0)
    new = ('<g id="gkkam"><rect x="858" y="124" width="264" height="50" rx="4" fill="#1d201f"/><rect x="858" y="124" width="264" height="8" rx="3" fill="#2c302e"/>'
           + ''.join(f'<rect x="{866+i*21}" y="138" width="8" height="30" rx="2" fill="#0d0f0e"/>' for i in range(12))
           + '<circle cx="850" cy="150" r="9" fill="#9aa0a4"/><circle cx="1130" cy="150" r="9" fill="#9aa0a4"/></g>'
           '<g id="gkbox"><rect id="gkpanel" x="840" y="170" width="300" height="520" rx="6" fill="#222524" stroke="#101211" stroke-width="3"/>'
           '<rect id="gkholes" x="842" y="210" width="296" height="478" fill="url(#mkpeg)" opacity=".9"/>'
           '<g id="gkbrand"><rect x="846" y="178" width="288" height="26" rx="3" fill="#c22f25"/><rect x="846" y="200" width="288" height="4" fill="#8f1f18"/>'
           '<text x="878" y="197" font-family="Arial,Helvetica,sans-serif" font-size="17" font-weight="900" fill="#fff" letter-spacing="1">ABB</text>'
           '<text x="1112" y="196" text-anchor="end" font-family="Arial,Helvetica,sans-serif" font-size="13" font-weight="700" fill="#fff" letter-spacing=".5">HAFONORM</text>'
           '<circle cx="860" cy="191" r="7" fill="#d9dcda" stroke="#7d8481"/><path d="M856 194l8-6" stroke="#6b726f" stroke-width="2"/>'
           '<circle cx="1124" cy="191" r="7" fill="#d9dcda" stroke="#7d8481"/><path d="M1120 194l8-6" stroke="#6b726f" stroke-width="2"/></g>'
           '<circle cx="860" cy="670" r="7" fill="#d9dcda" stroke="#7d8481"/><path d="M856 673l8-6" stroke="#6b726f" stroke-width="2"/>'
           '<circle cx="1120" cy="670" r="7" fill="#d9dcda" stroke="#7d8481"/><path d="M1116 673l8-6" stroke="#6b726f" stroke-width="2"/>'
           '<rect class="gkrail" x="852" y="232" width="276" height="6" fill="#8d9396"/><rect class="gkrail" x="852" y="412" width="276" height="6" fill="#8d9396"/>')
    s = s.replace(old, new, 1)
    # dichte meterkastdeur (wordt door JS opengedraaid)
    s = s.replace('<g id="mktags"></g>', '<g id="mktags"></g><g id="mkdoor" style="display:none"></g>', 1)
    # huis (aparte laag, eigen camera)
    bricks = ('<pattern id="mkbrick" width="64" height="26" patternUnits="userSpaceOnUse"><rect width="64" height="26" fill="#d9cbb8"/>'
              '<rect x="1" y="2" width="61" height="10" fill="#a9573c"/><rect x="33" y="15" width="30" height="9" fill="#9b4e35"/><rect x="0" y="15" width="31" height="9" fill="#b0603f"/>'
              '<rect x="10" y="4" width="20" height="3" fill="#b86a4a" opacity=".5"/></pattern>'
              '<linearGradient id="mkglass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c9dbe0"/><stop offset=".55" stop-color="#8fa9b2"/><stop offset="1" stop-color="#6c8791"/></linearGradient>'
              '<linearGradient id="mkdusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".18"/><stop offset=".5" stop-color="#000" stop-opacity="0"/></linearGradient>')
    def win(x, y, w, h):
        g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f3f0ea"/><rect x="{x+18}" y="{y+18}" width="{w-36}" height="{h-36}" fill="url(#mkglass)"/>'
        g += f'<path d="M{x+18} {y+h-60} L{x+w*0.45} {y+18} L{x+w*0.6} {y+18} L{x+18} {y+h-18}z" fill="#fff" opacity=".18"/>'
        g += f'<rect x="{x+w/2-8}" y="{y+18}" width="16" height="{h-36}" fill="#f3f0ea"/>'
        g += f'<path d="M{x+18} {y+18} h{w*0.16} q-12 {h*0.4} 6 {h-36} h-{w*0.16+6}z" fill="#ece4d3" opacity=".95"/><path d="M{x+w-18} {y+18} h-{w*0.16} q12 {h*0.4} -6 {h-36} h{w*0.16+6}z" fill="#ece4d3" opacity=".95"/>'
        return g
    house = ('<svg class="mkhouse" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs>' + bricks + '</defs>'
             '<rect width="1600" height="1000" fill="url(#mkbrick)"/><rect width="1600" height="1000" fill="url(#mkdusk)"/>'
             + win(180, -60, 580, 200) + win(920, -60, 380, 200)
             + '<rect x="160" y="138" width="620" height="16" fill="#cfc8bb"/><rect x="900" y="138" width="420" height="16" fill="#cfc8bb"/>'
             + win(180, 260, 580, 460) + '<rect x="160" y="716" width="620" height="22" rx="3" fill="#e3ded3"/><rect x="160" y="736" width="620" height="8" fill="#000" opacity=".15"/>'
             '<rect y="800" width="1600" height="62" fill="#6f3525"/><rect y="800" width="1600" height="62" fill="url(#mkbrick)" opacity=".35"/>'
             '<rect y="860" width="1600" height="140" fill="#b9b3a8"/>' + ''.join(f'<path d="M{x} 860v140" stroke="#a39d92" stroke-width="3"/>' for x in range(0, 1600, 120)) + '<path d="M0 930h1600" stroke="#a39d92" stroke-width="3"/>'
             '<rect x="940" y="300" width="280" height="562" fill="#f3f0ea"/><rect x="940" y="300" width="280" height="562" fill="url(#mkdusk)" opacity=".4"/>'
             '<rect x="962" y="322" width="236" height="540" fill="#173f31"/>'
             '<rect x="986" y="346" width="188" height="170" rx="4" fill="url(#mkglass)" stroke="#0f2a21" stroke-width="6"/><path d="M1080 346v170" stroke="#0f2a21" stroke-width="5"/>'
             '<rect x="986" y="546" width="188" height="120" rx="3" fill="none" stroke="#0f2a21" stroke-width="5"/><rect x="986" y="690" width="188" height="150" rx="3" fill="none" stroke="#0f2a21" stroke-width="5"/>'
             '<rect x="1020" y="590" width="120" height="22" rx="3" fill="#c9a24a"/><rect x="1026" y="596" width="108" height="6" rx="2" fill="#8a6d2b"/>'
             '<circle cx="1170" cy="620" r="11" fill="#d4b05a"/><rect x="1162" y="640" width="16" height="44" rx="5" fill="#c9a24a"/>'
             '<rect x="1046" y="262" width="68" height="30" rx="4" fill="#fff"/><text x="1080" y="285" text-anchor="middle" font-family="Arial,sans-serif" font-size="22" font-weight="700" fill="#173f31">12</text>'
             '<rect x="924" y="860" width="312" height="22" rx="3" fill="#d4cec2"/><rect x="924" y="880" width="312" height="8" fill="#000" opacity=".15"/>'
             '<rect x="1240" y="600" width="18" height="28" rx="4" fill="#e9e5dc"/><circle cx="1249" cy="614" r="5" fill="#c9a24a"/>'
             '<g><rect x="1262" y="410" width="10" height="40" fill="#1c1c1c"/><path d="M1250 450h58l-6 70h-46z" fill="#1c1c1c"/><path d="M1258 458h42l-4 54h-34z" fill="#ffe7a8" opacity=".9"/></g>'
             '<g><path d="M1300 860l-14-90h108l-14 90z" fill="#3c3a37"/><circle cx="1320" cy="740" r="38" fill="#2f6b4c"/><circle cx="1362" cy="728" r="34" fill="#3b7d59"/><circle cx="1340" cy="700" r="30" fill="#4a8f66"/></g>'
             '</svg>')
    s = s.replace('</svg></div><!--/yx-->', '</svg>' + house + '</div><!--/yx-->', 1) if '</svg></div><!--/yx-->' in s else s
    assert 'class="mkhouse"' in s, 'huis niet geplaatst'
    open(H, 'w').write(s)

j = open(J).read()
if 'ABB-stijl' not in j:
    a = j.index('  function mod(kind,x,y,w,o){'); b = j.index('  function stop(cx,cy,c){')
    j = j[:a] + r'''  /* ABB-stijl modules (wit met rode band), oude kast blijft crème */
  var OLD=false;
  function mod(kind,x,y,w,o){
    o=o||{}; var body=o.tint||'#f4f4f1';
    if(kind==='e'){el('rect',{x:x,y:y,width:w,height:76,rx:2,fill:OLD?'#ecebe6':'#1b1d1c',stroke:OLD?'#d6d3ca':'#0c0d0d'});if(!OLD)el('rect',{x:x+3,y:y+10,width:w-6,height:56,rx:2,fill:'#262928'});return}
    el('rect',{x:x,y:y,width:w,height:76,rx:2,fill:OLD?body:'url(#mkmod)',stroke:OLD?'#cfcdc5':'#a9aaa5'});
    if(!OLD){el('rect',{x:x+1,y:y+1,width:w-2,height:8,fill:'#d4382c'});el('rect',{x:x+1,y:y+64,width:w-2,height:11,fill:'#e6e6e2'})}
    if(kind==='h'){el('rect',{x:x+8,y:y+14,width:w-16,height:44,rx:2,fill:'#171818'});el('rect',{x:x+w/2-24,y:y+18,width:21,height:30,rx:2,fill:'#c8312b','class':'mk-hh'});el('rect',{x:x+w/2+3,y:y+18,width:21,height:30,rx:2,fill:'#c8312b','class':'mk-hh'});var t=el('text',{x:x+w/2,y:y+72,'text-anchor':'middle','font-size':8,'font-family':'Arial,sans-serif',fill:'#555'});t.textContent='0 – I';return}
    if(kind==='a'){el('rect',{x:x+5,y:y+22,width:w-22,height:40,rx:2,fill:'#1d1e1e'});el('rect',{x:x+8,y:y+(o.trip?42:26),width:w-28,height:18,rx:2,fill:o.trip?'#c8312b':'#0b0b0b'});el('ellipse',{cx:x+w-11,cy:y+14,rx:8,ry:5.5,fill:'#e8e8e4',stroke:'#8d8f8b'});var tt=el('text',{x:x+w-11,y:y+16.5,'text-anchor':'middle','font-size':7,'font-weight':700,'font-family':'Arial,sans-serif',fill:'#24408e'});tt.textContent='T';var tx=el('text',{x:x+w-11,y:y+30,'text-anchor':'middle','font-size':5.5,'font-family':'Arial,sans-serif',fill:'#666'});tx.textContent='30mA';return}
    el('rect',{x:x+4,y:y+14,width:w-8,height:42,rx:2,fill:'#1d1e1e'});
    el('rect',{x:x+6,y:y+(o.trip?38:18),width:w-12,height:18,rx:2,fill:o.trip?'#c8312b':'#0b0b0b','class':o.demo?'mk-th':''});
    var b16=el('text',{x:x+w/2,y:y+72,'text-anchor':'middle','font-size':6,'font-family':'Arial,sans-serif','font-weight':700,fill:'#444'});b16.textContent='B16';
  }
  function strip(y,n0,cnt){el('rect',{x:852,y:y+80,width:276,height:14,rx:2,fill:'#eceeec'});}
''' + j[b:]
    # row: label strip met nummers onder elke rij (alleen nieuwe kast)
    j = j.replace("function row(kinds,y,tint,trip,first){var x=862;kinds.forEach(function(k,i){",
                  "var NUM=0;function row(kinds,y,tint,trip,first){var x=862;if(!OLD)el('rect',{x:852,y:y+82,width:276,height:14,rx:2,fill:'#eceeec'});kinds.forEach(function(k,i){if(!OLD&&k==='m'){NUM++;var nt=el('text',{x:x+12.5,y:y+93,'text-anchor':'middle','font-size':8,'font-family':'Arial,sans-serif',fill:'#666'});nt.textContent=NUM}", 1)
    j = j.replace("    panel.style.fill=age==='oud'?'#e9dcb6':(age==='nieuw'?'#fafaf7':'#f5f2ea');",
                  "    NUM=0;OLD=age==='oud'||s.type==='stop';panel.style.fill=OLD?'#e9dcb6':(age==='nieuw'?'#1f2221':'#262928');panel.style.stroke=OLD?'#cfccc3':'#101211';\n    var brand=svg.querySelector('#gkbrand'),holes=svg.querySelector('#gkholes');if(brand)brand.style.display=OLD?'none':'';if(holes)holes.style.display=OLD?'none':'';", 1)
    assert "OLD=age==='oud'" in j
    # intro: huis -> deur open
    intro_js = r'''
  /* ---------- opening: huis, dan gaat de meterkastdeur open ---------- */
  var house=root.querySelector('.mkhouse'), door=svg.querySelector('#mkdoor'), dOpen=svg.querySelector('#mkdooropen'), HT=[], hRun=false;
  function place(e,p,fx){var W=scene.clientWidth,Hh=scene.clientHeight,k0=Math.max(W/1600,Hh/1000),ox=(W-1600*k0)/2,oy=(Hh-1000*k0)/2,s=p[2];
    var tx=W*fx-s*(ox+p[0]*k0),ty=Hh*.5-s*(oy+p[1]*k0),minTx=W-s*(ox+1600*k0),minTy=Hh-s*(oy+1000*k0);if(tx<minTx)tx=minTx;if(tx>-s*ox)tx=-s*ox;if(ty<minTy)ty=minTy;if(ty>-s*oy)ty=-s*oy;
    e.style.transform='translate('+tx.toFixed(1)+'px,'+ty.toFixed(1)+'px) scale('+s+')'}
  function lerp(a,b,t){return a+(b-a)*t}
  function setDoor(t){ /* t 0 = dicht, 1 = open (scharnier rechts) */
    while(door.firstChild)door.removeChild(door.firstChild);
    var te=Math.acos(-.255),th=t*te,c=Math.cos(th),u=(1-c)/(1+.255),
        hx=lerp(1204,1208,u),hy1=lerp(90,82,u),hy2=lerp(864,868,u),fxp=1204-604*c,fy1=lerp(90,132,u),fy2=lerp(864,832,u);
    function P(a,b){/* a 0 = vrije rand, 1 = scharnier; b 0 boven, 1 onder */var x1=lerp(fxp,hx,a),y1=lerp(fy1,hy1,a),y2=lerp(fy2,hy2,a);return [x1,lerp(y1,y2,b)]}
    function poly(pts,f,o){var e=el('polygon',{points:pts.map(function(p){return p[0].toFixed(1)+','+p[1].toFixed(1)}).join(' '),fill:f},door);if(o!=null)e.setAttribute('opacity',o);return e}
    if(t<1)el('rect',{x:592,y:82,width:616,height:786,fill:'#000',opacity:(.22*(1-t)).toFixed(3)},door);
    poly([P(0,0),P(1,0),P(1,1),P(0,1)],c>0?'url(#mkdoorg)':'#faf7f1');
    poly([P(0,0),P(1,0),P(1,1),P(0,1)],'#000',(.04+.18*Math.abs(Math.sin(th))*(c>0?1:.4)).toFixed(3));
    if(c>.05){
      [[.12,.88,.06,.13],[.12,.88,.87,.94]].forEach(function(g){for(var i=0;i<6;i++){var b1=lerp(g[2],g[3],i/6),b2=b1+(g[3]-g[2])/12;poly([P(g[0],b1),P(g[1],b1),P(g[1],b2),P(g[0],b2)],'#cfc8ba')}});
      poly([P(.05,.47),P(.08,.47),P(.08,.56),P(.05,.56)],'#b8b2a6');
      poly([P(.3,.2),P(.7,.2),P(.7,.27),P(.3,.27)],'#fff');poly([P(.3,.2),P(.7,.2),P(.7,.215),P(.3,.215)],'#c8312b');
    }
  }
  function hEnd(){HT.forEach(clearTimeout);HT=[];hRun=false;root.classList.remove('kh-house');if(house){house.style.transition='';house.style.opacity='0';house.style.visibility='hidden'}if(door){door.style.display='none';while(door.firstChild)door.removeChild(door.firstChild)}if(dOpen)dOpen.style.display=''}
  function hStart(){if(!house||RM){hEnd();return}
    hRun=true;root.classList.add('kh-house');house.style.visibility='visible';house.style.opacity='1';house.style.transition='none';
    var mob=scene.clientWidth<820;place(house,[800,520,1],.5);dOpen.style.display='none';door.style.display='';setDoor(0);
    void house.offsetWidth;
    HT.push(setTimeout(function(){house.style.transition='transform 1.7s cubic-bezier(.55,0,.25,1)';place(house,[1080,600,mob?2.2:2.6],mob?.5:.62)},250));
    HT.push(setTimeout(function(){house.style.transition='opacity .55s ease';house.style.opacity='0'},1700));
    HT.push(setTimeout(function(){var t0=performance.now(),D=1150;(function f(n){if(!hRun)return;var t=Math.min(1,(n-t0)/D),e=t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;setDoor(e);if(t<1)requestAnimationFrame(f);else hEnd()})(t0);requestAnimationFrame(function f2(n){})},2150));
  }
  if(house&&!RM&&!window.__khDirect){house.style.visibility='visible';house.style.opacity='1';place(house,[800,520,1],.5);if(dOpen)dOpen.style.display='none';if(door){door.style.display='';setDoor(0)}
    if(document.body.classList.contains('kh-pre'))document.addEventListener('khpre',hStart,{once:true});else setTimeout(hStart,200);
    scene.addEventListener('click',function(){if(hRun)hEnd()});}
  else hEnd();
'''
    j = j.replace("  /* vanaf de homepage: direct starten met het gekozen antwoord */", intro_js + "  /* vanaf de homepage: direct starten met het gekozen antwoord */", 1)
    j = j.replace("root.querySelector('.kh-start').addEventListener('click',function(){full(true);", "root.querySelector('.kh-start').addEventListener('click',function(){if(typeof hEnd==='function')hEnd();full(true);", 1)
    j = j.replace("function done(){if(!on)return;on=false;B.classList.remove('kh-pre');", "function done(){if(!on)return;on=false;B.classList.remove('kh-pre');try{document.dispatchEvent(new Event('khpre'))}catch(e){}", 1)
    j = j.replace("if(pre||U.has('start')){document.body.classList.remove('kh-pre');full(true);", "if(pre||U.has('start')){document.body.classList.remove('kh-pre');if(typeof hEnd==='function')hEnd();full(true);", 1)
    open(J, 'w').write(j)

c = open(C).read()
if '.mkhouse{' not in c:
    css = ('.kh-scene .mkhouse{position:absolute;inset:0;width:100%;height:100%;transform-origin:0 0;visibility:hidden;opacity:0;pointer-events:none;will-change:transform,opacity}\n'
           '.page-kh .kh.kh-house .kh-scene{animation:none}\n'
           '@media (prefers-reduced-motion:reduce){.kh-scene .mkhouse{display:none}}\n')
    c = c.replace('/* excl-end */', css + '/* excl-end */', 1)
    open(C, 'w').write(c)
print('ok')
