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
  var FOCUS={intro:[930,470,1.05],meter:[725,290,2.3],gk:[990,400,1.75],al:[970,290,2.6],hoofd:[905,290,2.7],age:[990,430,1.4],trip:[1005,290,2.5],all:[900,440,1.25],result:[960,430,1.45]};
  var focus='intro';
  function cam(f){
    focus=f||focus;
    var W=scene.clientWidth,H=scene.clientHeight,k0=Math.max(W/1600,H/1000),ox=(W-1600*k0)/2,oy=(H-1000*k0)/2,
        p=FOCUS[focus],mob=W<820,s=mob?Math.min(p[2],1.7):p[2],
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
  var MH=92;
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
  function strip(y,n0,cnt){el('rect',{x:852,y:y+80,width:276,height:14,rx:2,fill:'#eceeec'});}
  function stop(cx,cy,c){el('circle',{cx:cx,cy:cy,r:26,fill:'#1f1814'});el('circle',{cx:cx,cy:cy,r:20,fill:'#ece6da',stroke:'#cfc6b4','stroke-width':2});el('circle',{cx:cx,cy:cy,r:6,fill:c})}
  var POS={};
  var NUM=0;function row(kinds,y,tint,trip,first){var x=862;if(!OLD)el('rect',{x:852,y:y+96,width:276,height:14,rx:2,fill:'#eceeec'});kinds.forEach(function(k,i){if(!OLD&&k==='m'){NUM++;var nt=el('text',{x:x+12.5,y:y+107,'text-anchor':'middle','font-size':8,'font-family':'Arial,sans-serif',fill:'#666'});nt.textContent=NUM}var w=k==='h'?84:(k==='a'?44:25);if(k==='h'&&!POS.h)POS.h={x:x,y:y,w:w};if(k==='a'&&!POS.a)POS.a={x:x,y:y,w:w};if(first&&i===2)POS.t={x:x,y:y,w:w};mod(k,x,y,w,{tint:tint,trip:trip===i,demo:first&&i===2});x+=w+1})}

  var sig='';
  function draw(s){
    POS={};var ns=[s.type,s.aardlek,s.hoofd,s.age,s.trip].join('|');var pop=ns!==sig&&sig!=='';sig=ns;
    while(gk.firstChild)gk.removeChild(gk.firstChild);
    var age=s.age||'mid', tint=age==='oud'?'#ece2c6':(age==='nieuw'?'#f7f7f4':'#f1eee6');
    NUM=0;OLD=age==='oud'||s.type==='stop';panel.style.fill=OLD?'#e9dcb6':'url(#mkpanelg)';var bev=svg.querySelector('#gkbevel');if(bev)bev.style.display=OLD?'none':'';panel.style.stroke=OLD?'#cfccc3':'#101211';
    var brand=svg.querySelector('#gkbrand'),holes=svg.querySelector('#gkholes');if(brand)brand.style.display=OLD?'none':'';if(holes)holes.style.display=OLD?'none':'';
    var type=s.type||'auto', al=s.aardlek==='0'?0:(s.aardlek==='1'?1:2), hoofd=s.hoofd!=='nee',
        trip=s.trip==='vaak'||s.trip==='soms'?2:-1;
        if(type==='stop'){
      var cols=['#d9553b','#3d6fb6','#d9553b','#e2b33a','#3d6fb6','#d9553b','#e2b33a','#d9553b'];
      el('rect',{x:852,y:186,width:276,height:206,rx:8,fill:'#3b2f27'});el('rect',{x:852,y:186,width:276,height:206,rx:8,fill:'none',stroke:'#241c17','stroke-width':4});
      for(var i=0;i<8;i++)stop(895+(i%4)*64,240+Math.floor(i/4)*98,cols[i]);
      if(al>0)row(al>=2?['a','m','m','a','m','m']:['a','m','m'],430,tint,-1);
      if(hoofd)row(['h'],560,tint,-1);
    }else{
      var r1=[],r2=[];
      if(hoofd)r1.push('h');
      if(al>=1)r1.push('a');
      while(r1.length<(hoofd?7:(al>=1?8:10)))r1.push('m');
      if(al>=2)r2.push('a');
      r2=r2.concat(['m','m','m','m','m','m']);
      if(age==='nieuw')r2=r2.concat(['e','e']);else r2=r2.concat(['m','m']);
      row(r1,250,tint,s.trip?trip:-1,true);row(r2,430,tint,-1);
      if(type==='mix'){el('rect',{x:862,y:556,width:250,height:110,rx:6,fill:'#3b2f27'});stop(910,611,'#d9553b');stop(990,611,'#3d6fb6');stop(1070,611,'#e2b33a')}
    }
    gk.classList.toggle('pulse',s.trip==='vaak');
    if(pop&&!RM){[].forEach.call(gk.children,function(c,i){c.style.setProperty('--i',i)});gk.classList.remove('pop');void gk.getBBox;requestAnimationFrame(function(){gk.classList.add('pop')})}
    if(cur>=0&&qs[cur])hilite(qs[cur].dataset.key);
    var m=svg.querySelector('#mkfase'), m2=svg.querySelector('#mkfase2');
    m.textContent=s.fase==='1'?'230V':(s.fase==='?'?'– – –':'3x230V'); m2.textContent=s.fase==='1'?'230V':(s.fase==='?'?'– – –':'3x230/400V');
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
  function hilite(k){
    while(hl.firstChild)hl.removeChild(hl.firstChild);
    svg.setAttribute('data-q',k||'');
    if(root.dataset.state!=='q')return;
    if(k==='fase'){box(660,214,130,62,8);box(660,274,130,46,6).classList.add('mk-hl2')}
    else if(k==='type'){box(850,236,280,(A.type==='stop'?420:310),10)}
    else if(k==='aardlek'&&POS.a){box(POS.a.x-6,POS.a.y-6,POS.a.w+12,MH+12,6);ring(POS.a.x+POS.a.w-10,POS.a.y+42,13)}
    else if(k==='aardlek'){box(850,236,280,200,10)}
    else if(k==='hoofd'&&POS.h){box(POS.h.x-6,POS.h.y-6,POS.h.w+12,MH+12,6)}
    else if(k==='hoofd'){box(850,236,280,120,10)}
    else if(k==='age'){box(836,166,308,528,12)}
    else if(k==='trip'&&A.type==='stop'){box(846,180,288,218,12)}
    else if(k==='trip'&&POS.t){box(POS.t.x-6,POS.t.y-6,POS.t.w+12,MH+12,6)}
  }

  /* camera op het onderdeel zoals het nu getekend is (bij stoppen staat alles anders) */
  function dyn(q){
    var k=q.dataset.key, f=q.dataset.focus, P=null;
    if(k==='aardlek'&&POS.a)P=[POS.a.x+POS.a.w/2,POS.a.y+46,2.4];
    else if(k==='hoofd'&&POS.h)P=[POS.h.x+POS.h.w/2,POS.h.y+46,2.5];
    else if(k==='trip')P=A.type==='stop'?[990,290,1.9]:(POS.t?[POS.t.x+POS.t.w/2,POS.t.y+46,2.5]:null);
    if(!P)return f; FOCUS.dyn=P; return 'dyn';
  }
  function lab(q){return q.dataset.key==='trip'&&A.type==='stop'?'de stoppen (zekeringen)':q.dataset.lab}
  /* ---------- vragen ---------- */
  var adv=0; /* één openstaande stap tegelijk: snel klikken kan de check niet laten vastlopen */
  function show(i){clearTimeout(adv);
    var dw=qs[i].querySelector('.kh-wat'); if(dw&&innerWidth<820&&i>0&&!dw.dataset.t){dw.open=false;dw.dataset.t=1}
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
  back.addEventListener('click',function(){
    if(!form.hidden){form.hidden=true;res.hidden=false;return}
    if(!res.hidden){show(qs.length-1);return}
    if(cur>0)show(cur-1);else intro();
  });
  function full(on){document.documentElement.classList.toggle('kh-lock',on);root.classList.toggle('kh-full',on)}
  root.querySelector('.kh-start').addEventListener('click',function(){if(typeof hEnd==='function')hEnd();full(true);card.hidden=false;show(0)});
  root.querySelector('.kh-stop').addEventListener('click',function(){intro()});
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
    root.querySelector('.kh-go').textContent=r==='goed'&&!ex.length?'Vraag vrijblijvend advies aan':'Vraag een gratis offerte aan';
    root.querySelector('.kh-toggle').hidden=r==='goed';
    document.getElementById('khsum').value=JSON.stringify({uitslag:r,antwoorden:A});
    qs.forEach(function(q){q.hidden=true});res.hidden=false;form.hidden=true;root.dataset.state='res';
    segs.forEach(function(s){s.className='done'});cnt.textContent='Uitslag';
    chapN.textContent='Uw uitslag';chapT.textContent=T[0];root.classList.remove('chap');void root.offsetWidth;root.classList.add('chap');
    setView('nu');cam('result');
  }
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
  root.querySelector('.kh-again').addEventListener('click',function(){A={extra:[]};qs.forEach(function(q){var n=q.querySelector('.kh-next');if(n)n.disabled=true});show(0)});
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
  function hEnd(){HT.forEach(clearTimeout);HT=[];hRun=false;if(house){house.style.transition='';house.style.opacity='0';house.style.visibility='hidden'}if(door){door.style.display='none';while(door.firstChild)door.removeChild(door.firstChild)}if(dOpen)dOpen.style.display=''}
  function hStart(){if(!house||RM){hEnd();return}
    hRun=true;root.classList.add('kh-house');house.style.visibility='visible';house.style.opacity='1';house.style.transition='none';
    var mob=scene.clientWidth<820;place(house,[800,520,1],.5);dOpen.style.display='none';door.style.display='';setDoor(0);
    void house.offsetWidth;
    HT.push(setTimeout(function(){house.style.transition='transform 1.7s cubic-bezier(.55,0,.25,1)';place(house,[1080,600,mob?2.2:2.6],mob?.5:.62)},250));
    HT.push(setTimeout(function(){house.style.transition='opacity .55s ease';house.style.opacity='0'},1700));
    HT.push(setTimeout(function(){var t0=performance.now(),D=1150;(function f(n){if(!hRun)return;var t=Math.min(1,(n-t0)/D),e=t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;setDoor(e);if(t<1)requestAnimationFrame(f);else hEnd()})(t0);0},2150));
  }
  if(house&&!RM&&!window.__khDirect){house.style.visibility='visible';house.style.opacity='1';place(house,[800,520,1],.5);if(dOpen)dOpen.style.display='none';if(door){door.style.display='';setDoor(0)}
    if(document.body.classList.contains('kh-pre'))document.addEventListener('khpre',hStart,{once:true});else setTimeout(hStart,200);
    scene.addEventListener('click',function(){if(hRun)hEnd()});}
  else hEnd();
  /* vanaf de homepage: direct starten met het gekozen antwoord */
  try{var U=new URLSearchParams(location.search),pre=false;
    qs.forEach(function(q){var key=q.dataset.key,v=U.get(key);if(v!==null&&key!=='extra'){A[key]=v;pre=true;(window.__khPre=window.__khPre||{})[key]=1;var r=q.querySelector('input[value="'+v.replace(/"/g,'')+'"]');if(r)r.checked=true}});
    if(pre||U.has('start')){document.body.classList.remove('kh-pre');if(typeof hEnd==='function')hEnd();full(true);card.hidden=false;
      show(0);window.__khDirect=1}}catch(e){}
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
