# Meterkast-check deel 1: opening met lamp, kop/knop, realisme (groepnamen, bundel, aardlektest, display), auto-offerte
import os, re, json
R = os.path.dirname(os.path.abspath(__file__)) + '/../vasch-site'
H = R + '/content/meterkast-check.html'; J = R + '/assets/keuzehulp.js'; C = R + '/assets/style.css'
s = open(H).read()
def rep(a, b, n=1):
    global s
    assert a in s, a[:100]; s = s.replace(a, b, n)
if 'id="mkdark"' not in s:
    rep('<span class="w" style="--i:5">goede</span> <span class="w" style="--i:6">staat?</span>', '<span class="w" style="--i:5">orde?</span>')
    rep('<button type="button" class="btn btn-cta kh-start">Start de meterkast-check ', '<button type="button" class="btn btn-cta kh-start">Doe de check ')
    rep('<a class="kh-more" href="#meer" aria-label="Lees meer over de meterkast-check"><span>Meer uitleg</span>', '<a class="kh-more" href="#gids" aria-label="Lees alles over uw meterkast"><span>Of lees eerst alles over uw meterkast</span>')
    rep('<rect x="620" y="110" width="560" height="750" fill="url(#mklamp)"/>', '<rect id="mklight" x="620" y="110" width="560" height="750" fill="url(#mklamp)"/>')
    # lamp rechtsboven in de kast + donkere laag
    bulb = ('<g id="mkbulb"><path d="M1120 110v14" stroke="#8a8f92" stroke-width="3"/><rect x="1110" y="122" width="20" height="12" rx="2" fill="#e8e4da" stroke="#b9b3a7"/>'
            '<circle id="mkbulbh" cx="1120" cy="146" r="30" fill="#fff3c4" opacity=".45"/><circle id="mkbulbg" cx="1120" cy="144" r="11" fill="#fff8dc" stroke="#e6d9a8"/></g>')
    rep('<g id="mkftu">', bulb + '<g id="mkftu">')
    rep('<g id="mktags">', '<rect id="mkdark" x="592" y="82" width="616" height="786" fill="#0c0a07" opacity="0" pointer-events="none"/><g id="mktags">')
    # display met id's
    rep('>001249.7</text>', ' id="mklcdv">001249.7</text>')
    rep('font-weight="700" fill="#1b2a1f" text-anchor="end" >kWh</text>', 'font-weight="700" fill="#1b2a1f" text-anchor="end" id="mklcdu">kWh</text>')
    rep('text-anchor="start" >T1 ▸</text>', 'text-anchor="start" id="mklcdt">T1 ▸</text>')
    # kabelbundel met bindbandjes en buizen
    rep('<g fill="none" stroke-linecap="round"><path d="M870 104V30"',
        '<path d="M930 70V-120M1060 70V-120" stroke="#5f666a" stroke-width="30" fill="none"/><path d="M930 70V-120M1060 70V-120" stroke="#9aa1a5" stroke-width="26" fill="none"/><path d="M922 70V-120M1052 70V-120" stroke="#c3c9cc" stroke-width="4" fill="none"/>'
        '<g fill="none" stroke-linecap="round"><path d="M870 104V30"')
    i = s.index('<g id="gkkam">')
    s = s[:i] + '<g id="mkties"><rect x="862" y="64" width="84" height="5" rx="2.5" fill="#ececE8" stroke="#bdbdb8"/><rect x="952" y="64" width="84" height="5" rx="2.5" fill="#ececE8" stroke="#bdbdb8"/><rect x="1042" y="64" width="90" height="5" rx="2.5" fill="#ececE8" stroke="#bdbdb8"/><rect x="862" y="42" width="84" height="5" rx="2.5" fill="#ececE8" stroke="#bdbdb8"/><rect x="1042" y="42" width="90" height="5" rx="2.5" fill="#ececE8" stroke="#bdbdb8"/></g>' + s[i:]
    open(H, 'w').write(s)

j = open(J).read()
if 'NAMES=' not in j:
    for a1, b1 in [
        # groepnamen handgeschreven
        ("    if(o.strip&&!OLD){el('rect',{x:X0-1,y:y+MH+5,width:291,height:o.num?14:12,rx:1.5,fill:o.num?'#e9ebe9':'#c4c8c6'});\n      if(o.num)items.forEach(function(it,i){var t=el('text',{x:X0+(i+.5)*UW,y:y+MH+15,'text-anchor':'middle','font-size':6.5,'font-family':'Arial,sans-serif',fill:'#555'});t.textContent=i+1})}",
         "    if(o.strip&&!OLD){el('rect',{x:X0-1,y:y+MH+5,width:291,height:o.num?26:12,rx:1.5,fill:o.num?'#eef0ee':'#c4c8c6'});\n      if(o.num)items.forEach(function(it,i){var t=el('text',{x:X0+(i+.5)*UW,y:y+MH+13,'text-anchor':'middle','font-size':6,'font-family':'Arial,sans-serif',fill:'#666'});t.textContent=i+1;\n        var n=el('text',{x:X0+(i+.5)*UW,y:y+MH+25,'text-anchor':'middle','font-size':5.6,'font-family':'\"Segoe Print\",\"Bradley Hand\",\"Comic Sans MS\",\"Marker Felt\",cursive','font-style':'italic',fill:'#1e3a8a',transform:'rotate(-4 '+(X0+(i+.5)*UW)+' '+(y+MH+23)+')'});n.textContent=NAMES[i]||''})}"),
        ("  var U", "  var NAMES=['keuken','keuken','koken','koken','vaatw.','oven','wasm.','droger','woonk.','boven','zolder','tuin'];\n  var U"),
        # aardlek test-animatie
        ("el('ellipse',{cx:x+11,cy:y+14,rx:7,ry:4.2,fill:'#f2f2ef',stroke:'#8d8f8b','stroke-width':.8});", "el('ellipse',{cx:x+11,cy:y+14,rx:7,ry:4.2,fill:'#f2f2ef',stroke:'#8d8f8b','stroke-width':.8,'class':o.first1?'mk-tb':''});"),
        ("el('rect',{x:x+w*.5+3,y:y+(o.trip?28:17),width:w*.5-10,height:12,rx:1.5,fill:o.trip?'#c8312b':'url(#mklev)'});", "el('rect',{x:x+w*.5+3,y:y+(o.trip?28:17),width:w*.5-10,height:12,rx:1.5,fill:o.trip?'#c8312b':'url(#mklev)','class':o.first1?'mk-al':''});"),
        ("mod(k,x,y,w,{tint:o.tint,trip:o.trip===i,demo:o.first&&i===2,poles:it[2]});", "mod(k,x,y,w,{tint:o.tint,trip:o.trip===i,demo:o.first&&i===2,poles:it[2],first1:k==='a'&&POS.a&&POS.a.x===x});"),
    ]:
        assert a1 in j, a1[:80]
        j = j.replace(a1, b1, 1)
    # opening: lamp + tekst daarna
    for a1, b1 in [
        ("  function hEnd(){HT.forEach(clearTimeout);HT=[];hRun=false;",
         "  var dark=svg.querySelector('#mkdark'),light=svg.querySelector('#mklight'),bg=svg.querySelector('#mkbulbg'),bh=svg.querySelector('#mkbulbh');\n"
         "  function lamp(v){if(dark)dark.setAttribute('opacity',(.78*(1-v)).toFixed(2));if(light)light.setAttribute('opacity',v.toFixed(2));if(bg)bg.setAttribute('fill',v>.5?'#fff8dc':'#d9d6cc');if(bh)bh.setAttribute('opacity',(.45*v).toFixed(2))}\n"
         "  function reveal(){root.classList.remove('kh-wait')}\n"
         "  function hEnd(){HT.forEach(clearTimeout);HT=[];hRun=false;lamp(1);reveal();"),
        ("var mob=scene.clientWidth<820;place(house,[800,520,1],.5);dOpen.style.display='none';door.style.display='';setDoor(0);",
         "var mob=scene.clientWidth<820;place(house,[800,520,1],.5);dOpen.style.display='none';door.style.display='';setDoor(0);lamp(0);"),
        ("setDoor(e);if(t<1)requestAnimationFrame(f);else hEnd()})(t0);",
         "setDoor(e);if(t<1)requestAnimationFrame(f);else{door.style.display='none';dOpen.style.display='';[[120,.75],[220,.15],[330,.65],[430,.2],[600,1]].forEach(function(p){HT.push(setTimeout(function(){lamp(p[1])},p[0]))});HT.push(setTimeout(hEnd,950))}})(t0);"),
        ("  if(house&&!RM&&!window.__khDirect){house.style.visibility='visible';",
         "  if(house&&!RM&&!window.__khDirect&&innerWidth>900)root.classList.add('kh-wait');\n  if(house&&!RM&&!window.__khDirect){lamp(0);house.style.visibility='visible';"),
    ]:
        assert a1 in j, a1[:80]
        j = j.replace(a1, b1, 1)
    # display wisselt zoals een echte slimme meter
    j = j.replace("  /* vanaf de homepage: direct starten met het gekozen antwoord */",
        "  (function(){var v=svg.querySelector('#mklcdv'),u=svg.querySelector('#mklcdu'),t=svg.querySelector('#mklcdt');if(!v||RM)return;var S=[['001249.7','kWh','T1 ▸'],['000812.4','kWh','T2 ▸'],['0.42','kW','◂ ▸']],i=0;\n"
        "    setInterval(function(){if(document.hidden)return;i=(i+1)%S.length;v.textContent=S[i][0];u.textContent=S[i][1];t.textContent=S[i][2]},2600)})();\n"
        "  /* vanaf de homepage: direct starten met het gekozen antwoord */", 1)
    # automatisch naar de offerte
    a1 = "    setView('nu');cam('result');\n  }"
    assert a1 in j
    j = j.replace(a1, "    setView('nu');cam('result');autoGo();\n  }\n"
        "  var AG=0;function agStop(){clearTimeout(AG);AG=0;var e=root.querySelector('.kh-auto');if(e)e.remove()}\n"
        "  function autoGo(){agStop();var go=root.querySelector('.kh-go');var d=document.createElement('div');d.className='kh-auto';\n"
        "    d.innerHTML='<p>U gaat zo naar uw offerte-aanvraag. Uw antwoorden staan er al in.</p><span class=\"kh-auto-b\"><i></i></span><button type=\"button\" class=\"kh-auto-x\">Eerst mijn uitslag lezen</button>';\n"
        "    go.parentNode.insertBefore(d,go.nextSibling);d.querySelector('.kh-auto-x').addEventListener('click',agStop);\n"
        "    requestAnimationFrame(function(){requestAnimationFrame(function(){d.classList.add('run')})});\n"
        "    AG=setTimeout(function(){if(root.dataset.state==='res'&&!res.hidden){try{if(window.gtag)gtag('event','meterkast_check_naar_offerte',{uitslag:res.dataset.r||''})}catch(e){}location.href=offUrl()}},RM?8000:6000)}\n", 1)
    j = j.replace("  back.addEventListener('click',function(){", "  back.addEventListener('click',function(){agStop();", 1)
    j = j.replace("root.querySelector('.kh-again').addEventListener('click',function(){", "root.querySelector('.kh-again').addEventListener('click',function(){agStop();", 1)
    j = j.replace("root.querySelector('.kh-stop').addEventListener('click',function(){intro()});", "root.querySelector('.kh-stop').addEventListener('click',function(){agStop();intro()});", 1)
    open(J, 'w').write(j)

c = open(C).read()
if '.kh-auto{' not in c:
    css = '''
.kh.kh-wait .kh-intro,.kh.kh-wait .kh-more{opacity:0!important;transform:translateY(18px);pointer-events:none}
.kh .kh-intro{transition:opacity .8s ease,transform .8s cubic-bezier(.2,.8,.2,1)}
.kh-auto{margin:14px 0 4px;padding:12px 14px;border-radius:12px;background:#f3f6f4;border:1px solid #dfe7e2}
.kh-auto p{margin:0 0 8px;font-size:14px;color:var(--ink)}
.kh-auto-b{display:block;height:6px;border-radius:6px;background:#dde5e0;overflow:hidden}
.kh-auto-b i{display:block;height:100%;width:0;background:var(--y,#f2b134);border-radius:6px}
.kh-auto.run .kh-auto-b i{width:100%;transition:width 6s linear}
.kh-auto-x{margin-top:8px;background:none;border:0;padding:4px 0;font:600 14px/1.2 inherit;color:var(--leaf,#1f6b4f);text-decoration:underline;cursor:pointer}
.mkscene[data-q="aardlek"] .mk-al{transform-box:fill-box;animation:mkal 3.2s ease-in-out infinite}
.mkscene[data-q="aardlek"] .mk-tb{transform-box:fill-box;transform-origin:center;animation:mktb 3.2s ease-in-out infinite}
@keyframes mkal{0%,30%{transform:none}38%,76%{transform:translateY(11px);fill:#c8312b}86%,100%{transform:none}}
@keyframes mktb{0%,24%{transform:none}29%{transform:scale(.78)}34%,100%{transform:none}}
#mkdark,#mklight{transition:opacity .08s linear}
@media (prefers-reduced-motion:reduce){.mk-al,.mk-tb{animation:none!important}.kh.kh-wait .kh-intro{opacity:1!important}}
'''
    c = c.replace('/* excl-end */', css + '/* excl-end */', 1)
    open(C, 'w').write(c)
print('ok')
