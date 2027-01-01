# Stoppenkast nog gedetailleerder + (i)-knopjes met uitleg in de tekening
import os
R = os.path.dirname(os.path.abspath(__file__)) + '/../vasch-site'
J = R + '/assets/keuzehulp.js'; C = R + '/assets/style.css'
j = open(J).read()
if 'function info(' not in j:
    old = "      for(var i=0;i<8;i++)stop(880+(i%4)*73,240+Math.floor(i/4)*94,cols[i],amps[i],s.trip&&s.trip!=='nooit'&&i===2);"
    assert old in j
    new = old + r"""
      /* bergmannbuis-eindjes waar de stoffen draden uitkomen */
      for(var i=0;i<4;i++){var bx=884+i*64;el('rect',{x:bx,y:176,width:30,height:14,rx:3,fill:'#8e9396',stroke:'#5f6467'});el('rect',{x:bx+3,y:178,width:24,height:3,fill:'#c3c8ca'})}
      /* groepenverklaring: handgeschreven kaartje met punaise */
      el('rect',{x:1156,y:196,width:190,height:250,rx:3,fill:'#f7f1dc',stroke:'#d7cba4',transform:'rotate(2 1251 321)'});
      el('circle',{cx:1251,cy:206,r:7,fill:'#c8312b'});el('circle',{cx:1249,cy:204,r:2.4,fill:'#f08a7e'});
      var gv=['Groepenverklaring','1  keuken','2  woonkamer','3  boven','4  wasmachine','5  zolder','6  tuin','7  ?','8  reserve'];
      gv.forEach(function(t,i){var e=el('text',{x:1172,y:236+i*24,'font-size':i?14:15,'font-weight':i?400:700,'font-family':'"Segoe Print","Bradley Hand","Comic Sans MS",cursive','font-style':i?'italic':'normal',fill:i?'#1e3a8a':'#333',transform:'rotate(2 1251 321)'});e.textContent=t});
      /* doosje reservestoppen */
      el('rect',{x:1166,y:470,width:150,height:70,rx:4,fill:'#d6a94a',stroke:'#9c7526'});el('rect',{x:1166,y:470,width:150,height:16,rx:4,fill:'#b98b2e'});
      var rb=el('text',{x:1241,y:510,'text-anchor':'middle','font-size':13,'font-weight':700,'font-family':'Arial,sans-serif',fill:'#3a2a0c'});rb.textContent='Smeltpatronen';
      var rb2=el('text',{x:1241,y:528,'text-anchor':'middle','font-size':11,'font-family':'Arial,sans-serif',fill:'#3a2a0c'});rb2.textContent='16A · 10 stuks';
      info(858,232,'Draaistop','Een ouderwetse zekering, ook wel smeltpatroon. Bij te veel stroom smelt het draadje binnenin en valt de groep uit. U draait hem eruit en zet een nieuwe erin.');
      info(1100,226,'Het gekleurde stipje','Dat is de melder. Is het stipje weg of zwart, dan is de stop doorgeslagen. Zo ziet u welke groep uit is.');
      info(1100,372,'Kleur = ampère','Rood is 10A, grijs 16A, blauw 20A, geel 25A. Zet er nooit een zwaardere stop in dan er hoort: dan wordt de draad te warm.');
      info(1010,120,'Stoffen draden','Oude bedrading met een stoffen of rubberen mantel, vaak in metalen buizen. Die mantel wordt bros en er is meestal geen aarddraad.');
      info(1346,214,'Groepenverklaring','Op dit kaartje staat welke stop bij welke ruimte hoort. Bij oude kasten klopt het vaak niet meer.');
      info(1320,470,'Reservestoppen','Handig om in huis te hebben, maar het zegt ook iets: slaan er vaak stoppen door, dan is de installatie aan vervanging toe.');
      if(al===0)info(858,456,'Geen aardlekschakelaar','In deze kast zit geen aardlekschakelaar. Die zet de stroom uit als er stroom weglekt. Zonder kan een schok gevaarlijk zijn.');"""
    j = j.replace(old, new, 1)
    j = j.replace("  function stopB(x,y,w,h){", """  function info(cx,cy,t,d){var g=el('g',{'class':'mk-i','data-t':t,'data-d':d,tabindex:0,role:'button','aria-label':'Uitleg: '+t});
    el('circle',{cx:cx,cy:cy,r:22,fill:'#2d6fb6',opacity:.25,'class':'mk-ip'},g);el('circle',{cx:cx,cy:cy,r:14,fill:'#2d6fb6',stroke:'#fff','stroke-width':3},g);
    var tx=el('text',{x:cx,y:cy+6,'text-anchor':'middle','font-size':17,'font-weight':900,'font-family':'Georgia,serif',fill:'#fff','font-style':'italic'},g);tx.textContent='i'}
  function stopB(x,y,w,h){""", 1)
    # el() moet een ouder kunnen krijgen
    assert "function el(" in j
    # tooltip
    j = j.replace("  /* vanaf de homepage: direct starten met het gekozen antwoord */", r"""  (function(){var tip=document.createElement('div');tip.className='mk-tip';tip.hidden=true;tip.innerHTML='<b></b><p></p><button type="button" aria-label="Sluiten">×</button>';scene.appendChild(tip);
    function open(g){var r=g.getBoundingClientRect(),sr=scene.getBoundingClientRect();tip.querySelector('b').textContent=g.dataset.t;tip.querySelector('p').textContent=g.dataset.d;tip.hidden=false;
      var x=r.left-sr.left+r.width/2,y=r.top-sr.top+r.height/2,w=Math.min(300,sr.width-24);tip.style.width=w+'px';var l=Math.max(12,Math.min(sr.width-w-12,x-w/2));tip.style.left=l+'px';
      var h=tip.offsetHeight;tip.style.top=(y-h-18>8?y-h-18:Math.min(sr.height-h-8,y+18))+'px';try{if(window.gtag)gtag('event','meterkast_info',{onderdeel:g.dataset.t})}catch(e){}}
    svg.addEventListener('click',function(e){var g=e.target.closest&&e.target.closest('.mk-i');if(g){e.stopPropagation();open(g)}else tip.hidden=true});
    svg.addEventListener('keydown',function(e){var g=e.target.closest&&e.target.closest('.mk-i');if(g&&(e.key==='Enter'||e.key===' ')){e.preventDefault();open(g)}});
    tip.querySelector('button').addEventListener('click',function(){tip.hidden=true});document.addEventListener('keydown',function(e){if(e.key==='Escape')tip.hidden=true})})();
  /* vanaf de homepage: direct starten met het gekozen antwoord */""", 1)
    open(J, 'w').write(j)
c = open(C).read()
if '.mk-tip{' not in c:
    c = c.replace('/* excl-end */', '''
.mkscene .mk-i{pointer-events:auto;cursor:pointer}
.mkscene .mk-i .mk-ip{transform-box:fill-box;transform-origin:center;animation:mkip 2.2s ease-out infinite}
@keyframes mkip{0%{transform:scale(.7);opacity:.5}80%,100%{transform:scale(1.5);opacity:0}}
.mkscene .mk-i:focus{outline:none}.mkscene .mk-i:focus-visible circle:nth-child(2){stroke:#f2b134}
.mk-tip{position:absolute;z-index:6;background:#fff;border-radius:14px;padding:12px 34px 12px 14px;box-shadow:0 14px 34px rgba(0,0,0,.28);font-size:14px;line-height:1.45;color:var(--ink)}
.mk-tip b{display:block;font-size:15px;margin-bottom:3px;color:#1d4f86}
.mk-tip p{margin:0;color:#4a5550}
.mk-tip button{position:absolute;right:6px;top:4px;width:28px;height:28px;border:0;background:none;font-size:22px;line-height:1;cursor:pointer;color:#555}
@media (prefers-reduced-motion:reduce){.mkscene .mk-i .mk-ip{animation:none}}
/* excl-end */''', 1)
    open(C, 'w').write(c)
print('ok')
