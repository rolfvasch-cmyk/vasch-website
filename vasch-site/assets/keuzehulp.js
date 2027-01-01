/* Meterkast-check – keuzehulp met meebewegende illustratie */
(function(){
  var root=document.getElementById('check'); if(!root) return;
  var svg=root.querySelector('.mkscene'), scene=root.querySelector('.kh-scene'), card=root.querySelector('.kh-card'),
      qs=[].slice.call(root.querySelectorAll('.kh-q')), segs=root.querySelectorAll('.kh-seg i'),
      cnt=document.getElementById('khcnt'), chapN=document.getElementById('khcn'), chapT=document.getElementById('khct'),
      res=root.querySelector('.kh-res'), form=root.querySelector('.kh-form'), back=root.querySelector('.kh-back'),
      NS='http://www.w3.org/2000/svg', A={extra:[]}, cur=-1, view='nu',
      RM=matchMedia('(prefers-reduced-motion: reduce)').matches,
      cap=root.querySelector('.kh-cap'), capT=cap&&cap.querySelector('b');

  /* ---------- camera ---------- */
  var FOCUS={hak:[900,730,2.9],intro:[900,480,1.05],meter:[900,556,2.7],gk:[900,300,2.5],al:[900,330,3.4],hoofd:[870,330,3.4],age:[900,290,2.2],trip:[900,250,3.6],all:[900,520,1.2],result:[900,480,1.35]};
  var focus='intro';
  function cam(f){
    focus=f||focus;
    var W=scene.clientWidth,H=scene.clientHeight,k0=Math.max(W/1600,H/1000),ox=(W-1600*k0)/2,oy=(H-1000*k0)/2,
        p=FOCUS[focus],mob=W<820,s=mob?Math.min(p[2],4):p[2],
        fx=mob?.5:(focus==='intro'?.68:.33),fy=.5;
    if(mob&&focus==='intro')s=1.15;
    var tx=W*fx-s*(ox+p[0]*k0),ty=H*fy-s*(oy+p[1]*k0);
    var minTx=W-s*(ox+1600*k0); if(tx<minTx)tx=minTx; if(tx>-s*ox)tx=-s*ox;
    var minTy=H-s*(oy+1000*k0); if(ty<minTy)ty=minTy; if(ty>-s*oy)ty=-s*oy;
    svg.style.transform='translate('+tx.toFixed(1)+'px,'+ty.toFixed(1)+'px) scale('+s+')';
  }
  addEventListener('resize',function(){cam()});

  /* ---------- groepenkast tekenen ---------- */
  function el(t,a,p){var e=document.createElementNS(NS,t);for(var k in a)e.setAttribute(k,a[k]);(p||gk).appendChild(e);return e}
  var gk=svg.querySelector('#gk'), old=svg.querySelector('#gkold'), panel=svg.querySelector('#gkpanel'), tags=svg.querySelector('#mktags');
  /* ABB-stijl modules (wit met rode band), oude kast blijft crème */
  var OLD=false;
  var MH=66;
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
    if(kind==='a'){el('ellipse',{cx:x+11,cy:y+14,rx:7,ry:4.2,fill:'#f2f2ef',stroke:'#8d8f8b','stroke-width':.8,'class':o.first1?'mk-tb':''});var tt=el('text',{x:x+11,y:y+16,'text-anchor':'middle','font-size':4.6,'font-weight':700,'font-family':'Arial,sans-serif',fill:'#333'});tt.textContent='TEST';
      el('path',{d:'M'+(x+3)+' '+(y+24)+'h16M'+(x+3)+' '+(y+28)+'h13M'+(x+3)+' '+(y+32)+'h15M'+(x+3)+' '+(y+36)+'h11',stroke:'#9b9c97','stroke-width':.8});
      var tx=el('text',{x:x+3,y:y+43,'font-size':4.4,'font-family':'Arial,sans-serif',fill:'#666'});tx.textContent='40A 30mA';
      el('rect',{x:x+w*.5,y:y+14,width:w*.5-4,height:28,rx:2,fill:'#141515'});el('rect',{x:x+w*.5+3,y:y+(o.trip?28:17),width:w*.5-10,height:12,rx:1.5,fill:o.trip?'#c8312b':'url(#mklev)','class':o.first1?'mk-al':''});el('rect',{x:x+w*.5+3,y:y+(o.trip?28:17),width:w*.5-10,height:1.5,fill:'#5a5e5d'});return}
    el('path',{d:'M'+(x+2.5)+' '+(y+11)+'h'+(w-5)+'M'+(x+2.5)+' '+(y+14)+'h'+(w*.6),stroke:'#555','stroke-width':.7});
    var b16=el('text',{x:x+w/2,y:y+20.5,'text-anchor':'middle','font-size':5,'font-family':'Arial,sans-serif','font-weight':700,fill:'#222'});b16.textContent='B16';
    el('rect',{x:x+3,y:y+23,width:w-6,height:22,rx:1.5,fill:'#141515'});
    el('rect',{x:x+4.5,y:y+(o.trip?33:25),width:w-9,height:11,rx:1.5,fill:o.trip?'#c8312b':'url(#mklev)','class':o.demo?'mk-th':''});
    el('rect',{x:x+4.5,y:y+(o.trip?33:25),width:w-9,height:1.5,fill:'#5a5e5d'});
  }
  function strip(y,n0,cnt){el('rect',{x:852,y:y+80,width:276,height:14,rx:2,fill:'#eceeec'});}
  function stop(cx,cy,c,amp,blown){
    el('rect',{x:cx-28,y:cy-30,width:56,height:66,rx:6,fill:'#f4efe3',stroke:'#c4bca8','stroke-width':1.4});
    el('circle',{cx:cx-21,cy:cy-23,r:2.4,fill:'#a9a391'});el('circle',{cx:cx+21,cy:cy+29,r:2.4,fill:'#a9a391'});
    el('circle',{cx:cx,cy:cy,r:21,fill:'#35312d'});for(var a=0;a<360;a+=20)el('path',{d:'M'+cx+' '+(cy-21)+'v3.5',stroke:'#6b655e','stroke-width':1.4,transform:'rotate('+a+' '+cx+' '+cy+')'});
    el('circle',{cx:cx,cy:cy,r:16,fill:'#48433e'});el('circle',{cx:cx,cy:cy,r:16,fill:'none',stroke:'#5b554f','stroke-width':1});
    el('circle',{cx:cx,cy:cy,r:9.5,fill:'#d9e4e6',stroke:'#24211e','stroke-width':1.6});
    if(!blown)el('circle',{cx:cx,cy:cy,r:4.6,fill:c});else el('circle',{cx:cx,cy:cy,r:4.6,fill:'#2a2724'});
    el('path',{d:'M'+(cx-6.5)+' '+(cy-3)+'a7 7 0 0 1 5-5',stroke:'#fff','stroke-width':1.6,fill:'none',opacity:.85});
    var t=el('text',{x:cx,y:cy+32,'text-anchor':'middle','font-size':8,'font-weight':700,'font-family':'Arial,sans-serif',fill:'#555'});t.textContent=amp||'16A'}
  function info(cx,cy,t,d){var g=el('g',{'class':'mk-i','data-t':t,'data-d':d,tabindex:0,role:'button','aria-label':'Uitleg: '+t});
    el('circle',{cx:cx,cy:cy,r:19,fill:'#2d6fb6',opacity:.25,'class':'mk-ip'},g);el('circle',{cx:cx,cy:cy,r:12,fill:'#2d6fb6',stroke:'#fff','stroke-width':3},g);
    var tx=el('text',{x:cx,y:cy+5,'text-anchor':'middle','font-size':15,'font-weight':900,'font-family':'Georgia,serif',fill:'#fff','font-style':'italic'},g);tx.textContent='i'}
  function stopB(x,y,w,h){el('rect',{x:x,y:y,width:w,height:h,rx:6,fill:'#e4d4b0',stroke:'#a88c5a','stroke-width':3});
    for(var i=1;i<6;i++)el('path',{d:'M'+(x+8)+' '+(y+i*h/6)+'C'+(x+w*.3)+' '+(y+i*h/6-3)+' '+(x+w*.7)+' '+(y+i*h/6+3)+' '+(x+w-8)+' '+(y+i*h/6),stroke:'#d2bd90','stroke-width':1.2,fill:'none'});
    [[x+10,y+10],[x+w-10,y+10],[x+10,y+h-10],[x+w-10,y+h-10]].forEach(function(p){el('circle',{cx:p[0],cy:p[1],r:4,fill:'#c9c5b8',stroke:'#7d7b74'});el('path',{d:'M'+(p[0]-2.5)+' '+(p[1]+1.5)+'l5-3',stroke:'#666','stroke-width':1})})}
  var POS={};
  var NAMES=['keuken','keuken','koken','koken','vaatw.','oven','wasm.','droger','woonk.','boven','zolder','tuin'];
  var UW=290/12,X0=845;
  function row(items,y,o){o=o||{};var x=X0,n=0;
    items.forEach(function(it,i){var k=it[0],u=it[1],w=u*UW-1;
      if(k==='h'&&!POS.h)POS.h={x:x,y:y,w:w};if(k==='a'&&!POS.a)POS.a={x:x,y:y,w:w};if(o.first&&i===2)POS.t={x:x,y:y,w:w};
      mod(k,x,y,w,{tint:o.tint,trip:o.trip===i,demo:o.first&&i===2,poles:it[2],first1:k==='a'&&POS.a&&POS.a.x===x});x+=u*UW});
    if(o.strip&&!OLD){el('rect',{x:X0-1,y:y+MH+5,width:291,height:o.num?26:12,rx:1.5,fill:o.num?'#eef0ee':'#c4c8c6'});
      if(o.num)items.forEach(function(it,i){var t=el('text',{x:X0+(i+.5)*UW,y:y+MH+13,'text-anchor':'middle','font-size':6,'font-family':'Arial,sans-serif',fill:'#666'});t.textContent=i+1;
        var n=el('text',{x:X0+(i+.5)*UW,y:y+MH+25,'text-anchor':'middle','font-size':5.6,'font-family':'"Segoe Print","Bradley Hand","Comic Sans MS","Marker Felt",cursive','font-style':'italic',fill:'#1e3a8a',transform:'rotate(-4 '+(X0+(i+.5)*UW)+' '+(y+MH+23)+')'});n.textContent=NAMES[i]||''})}
  }

  var sig='';
  function draw(s){
    POS={};var ns=[s.type,s.aardlek,s.hoofd,s.age,s.trip,s.fase,s.hak].join('|');var pop=ns!==sig&&sig!=='';sig=ns;
    while(gk.firstChild)gk.removeChild(gk.firstChild);
    var age=s.age||'mid', tint=age==='oud'?'#ece2c6':(age==='nieuw'?'#f7f7f4':'#f1eee6');
    NUM=0;OLD=age==='oud'||s.type==='stop';panel.style.fill=OLD?'#e9dcb6':'url(#mkpanelg)';var bev=svg.querySelector('#gkbevel');if(bev)bev.style.display=OLD?'none':'';panel.style.stroke=OLD?'#cfccc3':'#101211';
    var brand=svg.querySelector('#gkbrand'),holes=svg.querySelector('#gkholes');if(brand)brand.style.display=OLD?'none':'';var st_=s.type==='stop';['#gkkam','#mkties','#gkwires'].forEach(function(q){var e=svg.querySelector(q);if(e)e.style.display=st_?'none':''});var cl=svg.querySelector('#gkcloth');if(cl)cl.style.display=st_?'':'none';if(holes)holes.style.display=OLD?'none':'';
    var type=s.type||'auto', al=s.aardlek==='0'?0:(s.aardlek==='1'?1:2), hoofd=s.hoofd!=='nee',
        trip=s.trip==='vaak'||s.trip==='soms'?2:-1;
        var f3=s.fase==='3', hp=f3?4:2;
        if(type==='stop'){
      var cols=['#8d9194','#8d9194','#d9553b','#8d9194','#3d6fb6','#8d9194','#d9553b','#e2b33a'],amps=['16A','16A','10A','16A','20A','16A','10A','25A'];
      stopB(846,182,288,236);
      for(var i=0;i<8;i++)stop(880+(i%4)*73,240+Math.floor(i/4)*94,cols[i],amps[i],s.trip&&s.trip!=='nooit'&&i===2);
      /* bergmannbuis-eindjes waar de stoffen draden uitkomen */
      for(var i=0;i<4;i++){var bx=884+i*64;el('rect',{x:bx,y:176,width:30,height:14,rx:3,fill:'#8e9396',stroke:'#5f6467'});el('rect',{x:bx+3,y:178,width:24,height:3,fill:'#c3c8ca'})}
      /* groepenverklaring: handgeschreven kaartje met punaise */
      el('rect',{x:1172,y:196,width:190,height:250,rx:3,fill:'#f7f1dc',stroke:'#d7cba4',transform:'rotate(2 1267 321)'});
      el('circle',{cx:1267,cy:206,r:7,fill:'#c8312b'});el('circle',{cx:1265,cy:204,r:2.4,fill:'#f08a7e'});
      var gv=['Groepenverklaring','1  keuken','2  woonkamer','3  boven','4  wasmachine','5  zolder','6  tuin','7  ?','8  reserve'];
      gv.forEach(function(t,i){var e=el('text',{x:1188,y:236+i*24,'font-size':i?14:15,'font-weight':i?400:700,'font-family':'"Segoe Print","Bradley Hand","Comic Sans MS",cursive','font-style':i?'italic':'normal',fill:i?'#1e3a8a':'#333',transform:'rotate(2 1267 321)'});e.textContent=t});
      /* doosje reservestoppen */
      el('rect',{x:1182,y:470,width:150,height:70,rx:4,fill:'#d6a94a',stroke:'#9c7526'});el('rect',{x:1182,y:470,width:150,height:16,rx:4,fill:'#b98b2e'});
      var rb=el('text',{x:1257,y:510,'text-anchor':'middle','font-size':13,'font-weight':700,'font-family':'Arial,sans-serif',fill:'#3a2a0c'});rb.textContent='Smeltpatronen';
      var rb2=el('text',{x:1257,y:528,'text-anchor':'middle','font-size':11,'font-family':'Arial,sans-serif',fill:'#3a2a0c'});rb2.textContent='16A · 10 stuks';
      info(836,240,'Draaistop','Een ouderwetse zekering, ook wel smeltpatroon. Bij te veel stroom smelt het draadje binnenin en valt de groep uit. U draait hem eruit en zet een nieuwe erin.');
      info(1146,240,'Het gekleurde stipje','Dat is de melder. Is het stipje weg of zwart, dan is de stop doorgeslagen. Zo ziet u welke groep uit is.');
      info(1146,334,'Kleur = ampère','Rood is 10A, grijs 16A, blauw 20A, geel 25A. Zet er nooit een zwaardere stop in dan er hoort: dan wordt de draad te warm.');
      info(1010,120,'Stoffen draden','Oude bedrading met een stoffen of rubberen mantel, vaak in metalen buizen. Die mantel wordt bros en er is meestal geen aarddraad.');
      info(1364,214,'Groepenverklaring','Op dit kaartje staat welke stop bij welke ruimte hoort. Bij oude kasten klopt het vaak niet meer.');
      info(1340,474,'Reservestoppen','Handig om in huis te hebben, maar het zegt ook iets: slaan er vaak stoppen door, dan is de installatie aan vervanging toe.');
      if(al===0)info(858,456,'Geen aardlekschakelaar','In deze kast zit geen aardlekschakelaar. Die zet de stroom uit als er stroom weglekt. Zonder kan een schok gevaarlijk zijn.');
      if(al>0)row(al>=2?[['a',2],['m',1],['m',1],['a',2],['m',1],['m',1]]:[['a',2],['m',1],['m',1]],430,{tint:tint});
      if(hoofd)row([['h',hp,hp]],516,{tint:tint});
    }else{
      var r1=[];for(var i=0;i<12;i++)r1.push(['m',1]);
      row(r1,256,{tint:tint,trip:s.trip?trip:-1,first:true,strip:true,num:true});
      var r2=[hoofd?['h',hp,hp]:['e',hp]], na=al===0?0:(al===1?1:3);
      for(var k=0;k<3;k++){r2.push(k<na?['a',2]:['e',2]);if(!(f3&&k===2))r2.push(['e',1])}
      if(!f3)r2.push(['e',1]);
      row(r2,424,{tint:tint,strip:true});
      if(type==='mix'){stopB(846,510,288,96);stop(900,548,'#8d9194','16A');stop(990,548,'#d9553b','10A');stop(1080,548,'#8d9194','16A')}
    }
    gk.classList.toggle('pulse',s.trip==='vaak');
    if(pop&&!RM){[].forEach.call(gk.children,function(c,i){c.style.setProperty('--i',i)});gk.classList.remove('pop');void gk.getBBox;requestAnimationFrame(function(){gk.classList.add('pop')})}
    if(cur>=0&&qs[cur])hilite(qs[cur].dataset.key);
    var one=s.fase==='1',$=function(q){return svg.querySelector(q)};['#mkf1','#mkf3','#mka1','#mka3'].forEach(function(q){var e=$(q);if(e)e.style.display=one?'none':''});
    var hk=s.hak||'zek';if($('#mkhd')){$('#mkhd').style.display=hk==='dicht'?'':'none';$('#mkha').style.display=hk==='auto'?'':'none';$('#mkfz').style.display=(hk==='dicht'||hk==='auto')?'none':''}
    var mt=$('#mkmeter');if(mt)mt.style.transform=one?'scale(.8)':'';if($('#mkl'))$('#mkl').textContent=one?'L1':'L1 L2 L3';if($('#mkl2'))$('#mkl2').textContent=one?'L N':'L1 L2 L3 N';
    var m=svg.querySelector('#mkfase'), m2=svg.querySelector('#mkfase2');
    m.textContent=s.fase==='1'?'230V':(s.fase==='?'?'– – –':'3x230V'); m2.textContent=s.fase==='1'?'1x230V 5(60)A 50Hz':(s.fase==='?'?'– – –':'3x230/400V 5(80)A 50Hz');
    while(tags.firstChild)tags.removeChild(tags.firstChild);
    var L={inductie:'Inductie koken',wp:'Warmtepomp',laadpaal:'Laadpaal',batterij:'Thuisbatterij'};
    (s.extra||[]).filter(function(x){return L[x]}).forEach(function(x,i){
      var g=el('g',{transform:'translate(120 '+(540+i*62)+')'},tags);
      el('rect',{width:230,height:48,rx:24,fill:'#062419'},g);el('circle',{cx:26,cy:24,r:10,fill:'#ffb800'},g);
      var t=el('text',{x:48,y:31,'font-family':'Figtree,Arial','font-size':19,'font-weight':600,fill:'#fff'},g);t.textContent='+ '+L[x];
    });
  }

  /* ---------- per vraag een eigen beweging ---------- */
  var hl=document.createElementNS(NS,'g');hl.setAttribute('id','mkhl');svg.appendChild(hl);
  function box(x,y,w,h,r){var e=document.createElementNS(NS,'rect');e.setAttribute('x',x);e.setAttribute('y',y);e.setAttribute('width',w);e.setAttribute('height',h);e.setAttribute('rx',r||8);e.setAttribute('class','mk-hl');hl.appendChild(e);return e}
  function ring(cx,cy,r){var e=document.createElementNS(NS,'circle');e.setAttribute('cx',cx);e.setAttribute('cy',cy);e.setAttribute('r',r);e.setAttribute('class','mk-ring');hl.appendChild(e)}
  var GS=0.6,GX=306,GY=73;function gx(x){return GX+x*GS}function gy(y){return GY+y*GS}
  function gbox(x,y,w,h,r){return box(gx(x),gy(y),w*GS,h*GS,(r||8)*GS)}function gring(cx,cy,r){ring(gx(cx),gy(cy),r*GS)}
  function hilite(k){
    while(hl.firstChild)hl.removeChild(hl.firstChild);
    svg.setAttribute('data-q',k||'');
    if(root.dataset.state!=='q')return;
    if(k==='fase'){var f=A.fase==='1'?.8:1,M=function(x,y,w,h,r){return box(900+(x-900)*f,556+(y-556)*f,w*f,h*f,r)};M(834,527,132,56,6);M(834,467,132,42,6).classList.add('mk-hl2')}
    else if(k==='hak'){box(824,668,152,126,8)}
    else if(k==='type'){gbox(840,176,300,(A.type==='stop'?250:190),10)}
    else if(k==='aardlek'&&POS.a){gbox(POS.a.x-6,POS.a.y-6,POS.a.w+12,MH+12,6);gring(POS.a.x+11,POS.a.y+14,11)}
    else if(k==='aardlek'){gbox(850,236,280,200,10)}
    else if(k==='hoofd'&&POS.h){gbox(POS.h.x-6,POS.h.y-6,POS.h.w+12,MH+12,6)}
    else if(k==='hoofd'){gbox(850,236,280,120,10)}
    else if(k==='age'){gbox(834,96,312,526,12)}
    else if(k==='trip'&&A.type==='stop'){gbox(840,176,300,248,12)}
    else if(k==='trip'&&POS.t){gbox(POS.t.x-6,POS.t.y-6,POS.t.w+12,MH+12,6)}
  }

  /* camera op het onderdeel zoals het nu getekend is (bij stoppen staat alles anders) */
  function dyn(q){
    var k=q.dataset.key, f=q.dataset.focus, P=null;
    if(k==='aardlek'&&POS.a)P=[gx(POS.a.x+POS.a.w/2),gy(POS.a.y+33),3.6];
    else if(k==='hoofd'&&POS.h)P=[gx(POS.h.x+POS.h.w/2),gy(POS.h.y+33),3.6];
    else if(k==='trip')P=A.type==='stop'?[gx(990),gy(290),2.8]:(POS.t?[gx(POS.t.x+POS.t.w/2),gy(POS.t.y+33),3.8]:null);
    if(!P)return f; FOCUS.dyn=P; return 'dyn';
  }
  function lab(q){return q.dataset.key==='trip'&&A.type==='stop'?'de stoppen (zekeringen)':q.dataset.lab}
  /* ---------- vragen ---------- */
  var adv=0; /* één openstaande stap tegelijk: snel klikken kan de check niet laten vastlopen */
  function show(i){clearTimeout(adv);
    var dw=qs[i].querySelector('.kh-wat'); if(dw&&innerWidth<820&&!dw.dataset.t){dw.open=false;dw.dataset.t=1}
    cur=i; root.dataset.state='q';
    qs.forEach(function(q,j){q.hidden=j!==i});res.hidden=true;form.hidden=true;card.scrollTop=0;
    var q=qs[i]; segs.forEach(function(s,j){s.className=j<i?'done':(j===i?'on':'')});
    cnt.textContent=(i+1)+'/'+qs.length; back.style.visibility='visible';
    chapN.textContent='Vraag '+(i+1)+' van '+qs.length; chapT.textContent=q.dataset.chap;
    root.classList.remove('chap');void root.offsetWidth;root.classList.add('chap');
    var k=q.dataset.key, v=A[k];
    q.querySelectorAll('.kh-o').forEach(function(b){b.classList.toggle('sel',q.hasAttribute('data-multi')?A.extra.indexOf(b.dataset.v)>-1:b.dataset.v===v)});
    draw(A); cam(dyn(q)); if(cap){capT.textContent=lab(q);cap.hidden=false;cap.classList.remove('in');void cap.offsetWidth;cap.classList.add('in')}
    var f=q.querySelector('.kh-o.sel')||q.querySelector('.kh-o'); if(f&&i>0)f.focus({preventScroll:true});
  }
  qs.forEach(function(q,i){
    var multi=q.hasAttribute('data-multi'), key=q.dataset.key, nxt=q.querySelector('.kh-next');
    q.querySelectorAll('.kh-o').forEach(function(b){b.addEventListener('click',function(){
      if(multi){
        var v=b.dataset.v, a=A.extra;
        if(v==='niets'){A.extra=a.indexOf('niets')>-1?[]:['niets']}else{a=a.filter(function(x){return x!=='niets'});var p=a.indexOf(v);p>-1?a.splice(p,1):a.push(v);A.extra=a}
        q.querySelectorAll('.kh-o').forEach(function(x){x.classList.toggle('sel',A.extra.indexOf(x.dataset.v)>-1)});
        nxt.disabled=!A.extra.length; draw(A); return;
      }
      if(cur!==i||root.dataset.state!=='q')return;
      A[key]=b.dataset.v; q.querySelectorAll('.kh-o').forEach(function(x){x.classList.toggle('sel',x===b)}); draw(A);
      clearTimeout(adv);adv=setTimeout(function(){if(cur!==i||root.dataset.state!=='q')return;var n=i+1;while(n<qs.length&&window.__khPre&&window.__khPre[qs[n].dataset.key]){delete window.__khPre[qs[n].dataset.key];n++}n<qs.length?show(n):result()},RM?0:420);
    })});
    if(nxt)nxt.addEventListener('click',function(){if(cur===i&&root.dataset.state==='q')result()});
  });
  back.addEventListener('click',function(){agStop();
    if(!form.hidden){form.hidden=true;res.hidden=false;return}
    if(!res.hidden){show(qs.length-1);return}
    if(cur>0)show(cur-1);else intro();
  });
  function full(on){document.documentElement.classList.toggle('kh-lock',on);root.classList.toggle('kh-full',on)}
  root.querySelector('.kh-start').addEventListener('click',function(){if(typeof hEnd==='function')hEnd();full(true);card.hidden=false;show(0)});
  root.querySelector('.kh-stop').addEventListener('click',function(){agStop();intro()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&root.classList.contains('kh-full'))intro()});
  function intro(){clearTimeout(adv);if(cap)cap.hidden=true;full(false);root.dataset.state='intro';card.hidden=true;cam('intro');draw({type:'auto',aardlek:'2',hoofd:'ja',age:'nieuw',fase:'3'})}

  /* ---------- uitslag ---------- */
  var P={fase:{'?':0},type:{stop:3,mix:2,'?':1},aardlek:{'0':3,'1':2,'?':1},hoofd:{nee:2,'?':1},age:{oud:2,mid:1,'?':1},trip:{vaak:2,soms:1}},
      F={type:{stop:'Er zitten nog draaistoppen in. Die beschermen minder goed dan moderne schakelaartjes.',mix:'Er zitten nog deels draaistoppen in.'},
         aardlek:{'0':'Er is geen aardlekschakelaar. Dan bent u niet beschermd tegen een elektrische schok.','1':'Er is maar één aardlekschakelaar. Bij een storing valt dan een groot deel van het huis uit.'},
         hoofd:{nee:'Er is geen hoofdschakelaar om alles in één keer uit te zetten.'},
         age:{oud:'De kast is ouder dan 30 jaar en voldoet waarschijnlijk niet meer aan de huidige eisen (NEN 1010).'},
         trip:{vaak:'De stroom valt regelmatig uit. Daar zit een oorzaak achter die gevonden moet worden.',soms:'De stroom valt af en toe uit in een deel van het huis.'}};
  function result(){clearTimeout(adv);
    if(cap)cap.hidden=true;
    var sc=0,f=[],u=0;
    Object.keys(P).forEach(function(k){if(A[k]==='?'){if(k!=='fase')u++;return}sc+=(P[k][A[k]]||0);if(F[k]&&F[k][A[k]])f.push(F[k][A[k]])});
    var ex=A.extra.filter(function(x){return x!=='niets'});
    if(ex.length){sc+=ex.length>1?2:1;f.push('Er komt een apparaat bij dat veel stroom gebruikt. Daarvoor zijn extra groepen nodig'+(A.fase==='1'?', en waarschijnlijk een 3-fase aansluiting.':'.'))}
    var r=sc>=5?'slecht':sc>=2?'let':'goed'; if(r==='goed'&&u>=2)r='let';
    if(u)f.push(u===1?'Eén onderdeel weet u niet zeker. Dat kijken wij bij de opname voor u na.':'Een paar onderdelen weet u niet zeker. Die kijken wij bij de opname voor u na.');
    var T=
{slecht:['Vervangen aanbevolen','Uw groepenkast is waarschijnlijk niet meer veilig','Op basis van uw antwoorden raden wij aan de groepenkast te vervangen.','Een nieuwe groepenkast, met per groep een eigen beveiliging tegen een schok en ruimte voor extra groepen. Meestal in één dag geplaatst, met een vaste prijs vooraf.'],
           let:['Laat hem nakijken','Uw groepenkast verdient aandacht','Er zijn een paar punten die wij graag bekijken.','Misschien is uitbreiden genoeg, misschien is vervangen verstandiger. Bij een opname meten wij uw installatie door en krijgt u een vaste prijs.'],
           goed:['Ziet er goed uit','Uw groepenkast lijkt in orde','Uw antwoorden wijzen op een moderne, veilige groepenkast.','Er is nu niets nodig. Komt er later iets bij, zoals inductie of een warmtepomp? Dan breiden wij uw kast uit met een extra groep.']}[r];
    if(r==='goed'&&ex.length){T=T.slice();T[1]='Uw groepenkast lijkt in orde, er komt wel iets bij';T[2]='Uw antwoorden wijzen op een moderne groepenkast.';
      T[3]='Voor de nieuwe verbruiker komt er een eigen groep bij'+(A.fase==='1'?', en waarschijnlijk een 3-fase aansluiting':'')+'. Bij de opname kijken wij of er ruimte is in uw kast of dat uitbreiden nodig is.'}
    res.dataset.r=r;
    document.getElementById('khpill').textContent=T[0];document.getElementById('khh').textContent=T[1];
    document.getElementById('khp').textContent=T[2];document.getElementById('khadv').textContent=T[3];
    var ul=document.getElementById('khf');ul.innerHTML='';f.forEach(function(t){var li=document.createElement('li');li.textContent=t;ul.appendChild(li)});
    root.querySelector('.kh-go').innerHTML=(r==='goed'&&!ex.length?'Vraag vrijblijvend advies aan':'Vraag een gratis offerte aan')+'<small>Uw antwoorden staan er al in</small>';
    root.querySelector('.kh-toggle').hidden=r==='goed';
    document.getElementById('khsum').value=JSON.stringify({uitslag:r,antwoorden:A});
    qs.forEach(function(q){q.hidden=true});res.hidden=false;form.hidden=true;root.dataset.state='res';
    segs.forEach(function(s){s.className='done'});cnt.textContent='Uitslag';
    chapN.textContent='Uw uitslag';chapT.textContent=T[0];root.classList.remove('chap');void root.offsetWidth;root.classList.add('chap');
    setView('nu');cam('result');autoGo();
  }
  var AG=0;function agStop(){clearTimeout(AG);AG=0;var e=root.querySelector('.kh-auto');if(e)e.remove()}
  function autoGo(){return;agStop();var go=root.querySelector('.kh-go');var d=document.createElement('div');d.className='kh-auto';
    d.innerHTML='<p>U gaat zo naar uw offerte-aanvraag. Uw antwoorden staan er al in.</p><span class="kh-auto-b"><i></i></span><button type="button" class="kh-auto-x">Eerst mijn uitslag lezen</button>';
    var at=document.getElementById('khp');at.parentNode.insertBefore(d,at.nextSibling);d.querySelector('.kh-auto-x').addEventListener('click',agStop);
    requestAnimationFrame(function(){requestAnimationFrame(function(){d.classList.add('run')})});
    AG=setTimeout(function(){if(root.dataset.state==='res'&&!res.hidden){try{if(window.gtag)gtag('event','meterkast_check_naar_offerte',{uitslag:res.dataset.r||''})}catch(e){}location.href=offUrl()}},RM?8000:6000)}

  function setView(v){view=v;root.querySelectorAll('.kh-toggle button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.view===v)});
    draw(v==='na'?{type:'auto',aardlek:'2',hoofd:'ja',age:'nieuw',fase:A.fase==='1'&&A.extra.some(function(x){return x!=='niets'})?'3':A.fase,extra:A.extra}:A)}
  root.querySelectorAll('.kh-toggle button').forEach(function(b){b.addEventListener('click',function(){setView(b.dataset.view)})});
  /* naar de offertepagina, met alle antwoorden al ingevuld */
  function offUrl(){
    var r=res.dataset.r||'let', t=[document.getElementById('khpill').textContent];
    qs.forEach(function(q){var k=q.dataset.key,v=k==='extra'?A.extra:[A[k]];if(!v.length||v[0]==null)return;
      var w=v.map(function(x){var b=q.querySelector('.kh-o[data-v="'+x+'"] b');return b?b.textContent:x});
      t.push(q.querySelector('legend').textContent.replace(/\?$/,'')+': '+w.join(', '))});
    var gk=r==='slecht'?'vervangen':(A.extra.some(function(x){return x!=='niets'})?'uitbreiden':'advies'),
        nu={auto:'automaten',stop:'stoppen',mix:'stoppen','?':'?'}[A.type]||'',
        u=(window.VB||'')+'/offerte/?dienst=groepenkast&bron=meterkast-check&gk_wat='+gk+(nu?'&gk_nu='+encodeURIComponent(nu):'')+(A.fase?'&fase='+encodeURIComponent(A.fase):'')+'&uitslag='+encodeURIComponent(t.join('; '));
    return u}
  root.querySelector('.kh-go').addEventListener('click',function(){location.href=offUrl()});
  root.querySelector('.kh-again').addEventListener('click',function(){agStop();A={extra:[]};qs.forEach(function(q){var n=q.querySelector('.kh-next');if(n)n.disabled=true});show(0)});
  /* Formulier: koppelen aan het formulier van de WordPress-site (bijv. Gravity Forms / WPForms). */

  intro();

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
  var dark=svg.querySelector('#mkdark'),light=svg.querySelector('#mklight'),bg=svg.querySelector('#mkbulbg'),bh=svg.querySelector('#mkbulbh');
  function lamp(v){if(dark)dark.setAttribute('opacity',(.78*(1-v)).toFixed(2));if(light)light.setAttribute('opacity',v.toFixed(2));if(bg)bg.setAttribute('fill',v>.5?'#fff8dc':'#d9d6cc');if(bh)bh.setAttribute('opacity',(.45*v).toFixed(2))}
  function reveal(){root.classList.remove('kh-wait')}
  function hEnd(){HT.forEach(clearTimeout);HT=[];hRun=false;lamp(1);reveal();if(house){house.style.transition='';house.style.opacity='0';house.style.visibility='hidden'}if(door){door.style.display='none';while(door.firstChild)door.removeChild(door.firstChild)}if(dOpen)dOpen.style.display=''}
  function hStart(){if(!house||RM){hEnd();return}
    hRun=true;root.classList.add('kh-house');house.style.visibility='visible';house.style.opacity='1';house.style.transition='none';
    var mob=scene.clientWidth<820;place(house,[800,520,1],.5);dOpen.style.display='none';door.style.display='';setDoor(0);lamp(0);
    void house.offsetWidth;
    HT.push(setTimeout(function(){house.style.transition='transform 1.7s cubic-bezier(.55,0,.25,1)';place(house,[1080,600,mob?2.2:2.6],mob?.5:.62)},250));
    HT.push(setTimeout(function(){house.style.transition='opacity .55s ease';house.style.opacity='0'},1700));
    HT.push(setTimeout(function(){var t0=performance.now(),D=1150;(function f(n){if(!hRun)return;var t=Math.min(1,(n-t0)/D),e=t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;setDoor(e);if(t<1)requestAnimationFrame(f);else{door.style.display='none';dOpen.style.display='';[[120,.75],[220,.15],[330,.65],[430,.2],[600,1]].forEach(function(p){HT.push(setTimeout(function(){lamp(p[1])},p[0]))});HT.push(setTimeout(hEnd,950))}})(t0);0},2150));
  }
  if(house&&!RM&&!window.__khDirect&&innerWidth>900)root.classList.add('kh-wait');
  if(house&&!RM&&!window.__khDirect){lamp(0);house.style.visibility='visible';house.style.opacity='1';place(house,[800,520,1],.5);if(dOpen)dOpen.style.display='none';if(door){door.style.display='';setDoor(0)}
    if(document.body.classList.contains('kh-pre'))document.addEventListener('khpre',hStart,{once:true});else setTimeout(hStart,200);
    scene.addEventListener('click',function(){if(hRun)hEnd()});}
  else hEnd();
  (function(){var v=svg.querySelector('#mklcdv'),u=svg.querySelector('#mklcdu'),t=svg.querySelector('#mklcdt');if(!v||RM)return;var S=[['001249.7','kWh','T1 ▸'],['000812.4','kWh','T2 ▸'],['0.42','kW','◂ ▸']],i=0;
    setInterval(function(){if(document.hidden)return;i=(i+1)%S.length;v.textContent=S[i][0];u.textContent=S[i][1];t.textContent=S[i][2]},2600)})();
  (function(){var tip=document.createElement('div');tip.className='mk-tip';tip.hidden=true;tip.innerHTML='<b></b><p></p><button type="button" aria-label="Sluiten">×</button>';scene.appendChild(tip);
    function open(g){var r=g.getBoundingClientRect(),sr=scene.getBoundingClientRect();tip.querySelector('b').textContent=g.dataset.t;tip.querySelector('p').textContent=g.dataset.d;tip.hidden=false;
      var x=r.left-sr.left+r.width/2,y=r.top-sr.top+r.height/2,w=Math.min(300,sr.width-24);tip.style.width=w+'px';var l=Math.max(12,Math.min(sr.width-w-12,x-w/2));tip.style.left=l+'px';
      var h=tip.offsetHeight;tip.style.top=(y-h-18>8?y-h-18:Math.min(sr.height-h-8,y+18))+'px';try{if(window.gtag)gtag('event','meterkast_info',{onderdeel:g.dataset.t})}catch(e){}}
    svg.addEventListener('click',function(e){var g=e.target.closest&&e.target.closest('.mk-i');if(g){e.stopPropagation();open(g)}else tip.hidden=true});
    svg.addEventListener('keydown',function(e){var g=e.target.closest&&e.target.closest('.mk-i');if(g&&(e.key==='Enter'||e.key===' ')){e.preventDefault();open(g)}});
    tip.querySelector('button').addEventListener('click',function(){tip.hidden=true});document.addEventListener('keydown',function(e){if(e.key==='Escape')tip.hidden=true})})();
  /* vanaf de homepage: direct starten met het gekozen antwoord */
  try{var U=new URLSearchParams(location.search),pre=false;
    qs.forEach(function(q){var key=q.dataset.key,v=U.get(key);if(v!==null&&key!=='extra'){A[key]=v;pre=true;(window.__khPre=window.__khPre||{})[key]=1;var r=q.querySelector('input[value="'+v.replace(/"/g,'')+'"]');if(r)r.checked=true}});
    if(pre||U.has('start')){document.body.classList.remove('kh-pre');if(typeof hEnd==='function')hEnd();full(true);card.hidden=false;
      var st=0;while(st<qs.length-1&&window.__khPre&&window.__khPre[qs[st].dataset.key]){delete window.__khPre[qs[st].dataset.key];st++}draw(A);show(st);window.__khDirect=1;
      try{if(window.gtag&&U.get('fase')!==null)gtag('event','meterkast_check_start',{bron:'voorpagina',fase:U.get('fase')})}catch(e){}}}catch(e){}
})();

/* Openingstekst: pagina staat even vast, daarna komt de rest tevoorschijn (zoals Laadpuntsnel) */
(function(){
  var B=document.body,H=document.documentElement; if(!B.classList.contains('kh-pre')||window.__khDirect) return;
  var on=true;
  if('scrollRestoration' in history)history.scrollRestoration='manual';
  scrollTo(0,0); H.classList.add('kh-lock');
  function block(e){if(on)e.preventDefault()}
  addEventListener('wheel',block,{passive:false}); addEventListener('touchmove',block,{passive:false});
  addEventListener('keydown',function(e){if(on&&[32,33,34,35,36,38,40].indexOf(e.keyCode)>-1)e.preventDefault()});
  function done(){if(!on)return;on=false;B.classList.remove('kh-pre');try{document.dispatchEvent(new Event('khpre'))}catch(e){}if(!document.querySelector('.kh.kh-full'))H.classList.remove('kh-lock')}
  var reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
  setTimeout(done,reduce?200:2500);
  var st=document.querySelector('.kh-start'); st&&st.addEventListener('click',function(){on=false;B.classList.remove('kh-pre')});
})();

/* Meterkast-gids: nummer in de tekening <-> uitleg */
(function(){var g=document.querySelector('.mkg');if(!g)return;var hs=g.querySelectorAll('.mkg-h'),ls=g.querySelectorAll('.mkg-l li');
  function sel(i,scroll){hs.forEach(function(h){h.classList.toggle('on',h.dataset.i==i);h.setAttribute('aria-pressed',h.dataset.i==i?'true':'false')});ls.forEach(function(l){l.classList.toggle('on',l.dataset.i==i)});
    if(scroll){var l=g.querySelector('.mkg-l li[data-i="'+i+'"]');if(l){var r=l.getBoundingClientRect();if(r.top<80||r.bottom>innerHeight)l.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}}
    try{if(window.gtag)gtag('event','meterkast_gids',{onderdeel:i})}catch(e){}}
  hs.forEach(function(h){h.addEventListener('click',function(){sel(h.dataset.i,true)})});
  ls.forEach(function(l){l.querySelector('.mkg-t').addEventListener('click',function(){sel(l.dataset.i,false)});l.addEventListener('mouseenter',function(){hs.forEach(function(h){h.classList.toggle('hov',h.dataset.i==l.dataset.i)})});l.addEventListener('mouseleave',function(){hs.forEach(function(h){h.classList.remove('hov')})})});
  sel(0,false)})();
