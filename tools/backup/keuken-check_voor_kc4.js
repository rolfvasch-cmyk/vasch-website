/* Keuken-check: schermvullend, één vraag per scherm, de tekening zoomt per vraag in */
(function(){
  var root=document.getElementById('check'); if(!root||!root.classList.contains('kc2')) return;
  var H=document.documentElement, card=root.querySelector('.kc2-card'), qs=[].slice.call(root.querySelectorAll('.kq')),
      res=root.querySelector('.kq-res'), back=root.querySelector('.kq-back'), seg=[].slice.call(root.querySelectorAll('.kc2-seg i')),
      svg=root.querySelector('.kl-k'), cap=root.querySelector('.kc2-cap'), cur=0, A={};
  var NAMES={inductie:'Kookgroep voor de inductiekookplaat',oven:'Groep oven',combi:'Groep combimagnetron of stoomoven',vaat:'Groep vaatwasser',quooker:'Groep kokendwaterkraan',eiland:'Groep stopcontacten kookeiland'};
  var CAP={inductie:'Perilex-aansluiting voor de kookplaat, op een eigen kookgroep',oven:'Oven op een eigen groep',combi:'Combimagnetron of stoomoven op een eigen groep',
    vaat:'Vaatwasser op een eigen groep',quooker:'Kokendwaterkraan: stopcontact in het onderkastje',koel:'Stopcontact voor koelkast en vriezer',
    kap:'Aansluiting voor de afzuigkap',licht:'Verlichting boven werkblad of eiland',eiland:'Kookeiland: voeding via vloer of plafond',
    wcd:'Stopcontacten boven het werkblad',water:'Koud en warm water en de afvoer onder de spoelbak',kast:'Groepenkast: hier komen de nieuwe groepen bij',
    full:'Klik op een onderdeel in de tekening. Elke gele lijn is een eigen groep vanuit de groepenkast.'};
  function vals(n){return [].map.call(root.querySelectorAll('input[name='+n+']:checked'),function(i){return i.value})}
  function apps(){return vals('app')}
  function light(list,all){
    var on={}; list.forEach(function(k){on[k]=1}); if(list.indexOf('combi')>-1)on.oven=1; if(list.length){on.main=1;on.wcd=1}
    var w=vals('werk'); if(w.indexOf('water')>-1||w.indexOf('plek')>-1||list.indexOf('vaat')>-1||list.indexOf('quooker')>-1)on.water=1; on.kast=1;
    svg.querySelectorAll('[data-k]').forEach(function(e){e.classList.toggle('on',!!on[e.dataset.k])});
    svg.classList.toggle('all',!!all);
  }
  /* inzoomen: de tekening schuift per vraag (en per keuze) naar het juiste onderdeel */
  var FULL=[0,-10,900,520], VB=FULL.slice(), anim=0, RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var Z={inductie:[440,300,360,210],oven:[372,320,360,210],combi:[372,320,360,210],vaat:[120,300,360,210],quooker:[20,300,360,210],
         koel:[540,190,360,210],kap:[380,-10,360,210],licht:[60,-10,380,220],wcd:[200,200,360,210],kast:[0,96,300,176],water:[110,320,330,192],eiland:null,full:null};
  function setVB(v){VB=v;svg.setAttribute('viewBox',v.map(function(x){return Math.round(x*10)/10}).join(' '));var z=FULL[2]/v[2];svg.style.setProperty('--kz',z.toFixed(3));svg.style.setProperty('--lbfs',(z>1.05?26/z:20).toFixed(2)+'px')}
  function zoom(k){
    var t=(k&&Z[k])||FULL, f=VB.slice(), t0=null, D=RM?1:850;
    svg.querySelectorAll('.foc').forEach(function(e){e.classList.remove('foc')});
    svg.classList.toggle('zoomed',!!(k&&Z[k]));
    if(k&&Z[k]){svg.querySelectorAll('[data-k="'+(k==='combi'?'oven':k)+'"]').forEach(function(e){e.classList.add('foc','on')})}
    if(cap){cap.textContent=CAP[k]||CAP.full;cap.classList.toggle('z',!!(k&&Z[k]))}
    cancelAnimationFrame(anim);
    function step(ts){if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/D),e=p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
      setVB(f.map(function(x,i){return x+(t[i]-x)*e}));if(p<1)anim=requestAnimationFrame(step)}
    anim=requestAnimationFrame(step);
  }
  function lock(on){
    H.classList.toggle('kh-lock',on); root.classList.toggle('is-full',on);
    if(!on){root.dataset.state='intro';root.dataset.f='';card.hidden=true;light([],false);zoom(null)}
  }
  /* per vraag: waar zoomt de tekening op in */
  var FOC={koop:'all',lever:'all',tek:'all',werk:'all',app:'apps',kook:'inductie',kast:'kast'};
  /* wie nog oriënteert, krijgt geen vragen over leverdatum en tekening: teller en balk tellen mee */
  function seq(){return qs.map(function(q,j){return j}).filter(function(j){var n=qs[j].dataset.q;return !(A.koop==='orient'&&(n==='lever'||n==='tek'))})}
  function nxt(i){var o=seq(),k=o.indexOf(i);return k<0?o.filter(function(j){return j>i})[0]:o[k+1]}
  function prv(i){var o=seq(),k=o.indexOf(i);return k>0?o[k-1]:o.filter(function(j){return j<i}).pop()}
  var adv=0; /* één openstaande stap tegelijk: snel klikken slaat geen vraag over */
  function show(i){clearTimeout(adv);
    sel=null;svg.querySelectorAll('.hit.sel').forEach(function(h){h.classList.remove('sel')});
    cur=i; root.dataset.state='q'; card.hidden=false; res.hidden=true;
    qs.forEach(function(q,j){q.hidden=j!==i});
    var o=seq(),k=o.indexOf(i),N=o.length,nn=qs[i].querySelector('.kq-n'); if(nn)nn.textContent='Vraag '+(k+1)+' van '+N;
    seg.forEach(function(s,j){s.hidden=j>=N;s.className=j<k?'done':(j===k?'on':'')});
    back.hidden=i===0; card.scrollTop=0;
    var h=qs[i].querySelector('h2'); h&&h.focus({preventScroll:true});
    var F=FOC[qs[i].dataset.q==='apps'?'app':qs[i].dataset.q]||'all';
    root.dataset.f=F;
    light(apps(),F==='all');
    zoom(F==='apps'||F==='all'?null:F);
  }
  function start(){lock(true);show(0)}
  root.querySelector('.kc2-start').addEventListener('click',start);
  root.querySelector('.kc2-stop').addEventListener('click',function(){lock(false)});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&root.classList.contains('is-full'))lock(false)});
  back.addEventListener('click',function(){if(!res.hidden){show(qs.length-1);return}var j=prv(cur);if(j!=null)show(j)});
  root.addEventListener('change',function(e){
    var t=e.target;
    if(t.name==='app'){light(apps(),false);zoom(t.checked?t.value:null);return}
    if(t.name==='werk'){light(apps(),true);var m={water:'water',plek:'water',elektra:'kast',stuc:'wcd',schilder:'wcd'};zoom(t.checked?(m[t.value]||null):null);return}
    if(t.type==='radio'){A[t.name]=t.value;if(t.name==='koop'&&t.value==='orient'){delete A.tek;root.querySelectorAll('input[name=tek]').forEach(function(r){r.checked=false});root.querySelector('input[name=lever]').value=''}var c=cur;clearTimeout(adv);adv=setTimeout(function(){if(cur!==c||root.dataset.state!=='q')return;var j=nxt(c);j!=null?show(j):result()},260)}
  });
  /* hetzelfde antwoord nog eens aanklikken (bijv. na 'terug'): dan gewoon door naar de volgende vraag */
  root.addEventListener('click',function(e){var t=e.target;if(t.type!=='radio'||A[t.name]!==t.value||root.dataset.state!=='q'||!qs[cur]||!qs[cur].contains(t))return;
    var c=cur;clearTimeout(adv);adv=setTimeout(function(){if(cur!==c||root.dataset.state!=='q')return;var j=nxt(c);j!=null?show(j):result()},260)});
  /* klikken in de tekening: uitleg en inzoomen; bij de apparatenvraag ook aan- of uitvinken */
  var sel=null;
  function hit(k){
    if(!root.classList.contains('is-full')){start();return}
    var q=root.dataset.state==='q'&&qs[cur]?qs[cur].dataset.q:'';
    var box=q==='apps'?root.querySelector('input[name=app][value="'+k+'"]'):(q==='werk'&&k==='water'?root.querySelector('input[name=werk][value=water]'):null);
    svg.querySelectorAll('.hit.sel').forEach(function(h){h.classList.remove('sel')});
    if(box){box.click();sel=null;return}
    if(sel===k){sel=null;var F=root.dataset.state==='res'?'all':root.dataset.f;light(apps(),F==='all');zoom(F==='apps'||F==='all'?null:F);return}
    sel=k;var h=svg.querySelector('.hit[data-h="'+k+'"]');h&&h.classList.add('sel');
    light(apps(),root.dataset.state==='res'||root.dataset.f==='all');
    svg.querySelectorAll('[data-k="'+k+'"]').forEach(function(e){e.classList.add('on')});
    zoom(k);
  }
  svg.querySelectorAll('.hit').forEach(function(h){
    h.addEventListener('click',function(){hit(h.dataset.h);h.blur()});
    h.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();hit(h.dataset.h)}});
  });
  root.querySelectorAll('.kq-next').forEach(function(b){b.addEventListener('click',function(){var j=nxt(cur);if(j!=null)show(j);else result()})});
  root.querySelector('.kq-nodate').addEventListener('click',function(){root.querySelector('input[name=lever]').value='';show(nxt(cur))});
  root.querySelector('.kq-again').addEventListener('click',function(){A={};root.querySelectorAll('input[type=radio]').forEach(function(r){r.checked=false});show(0)});

  function li(ul,t){var e=document.createElement('li');e.textContent=t;ul.appendChild(e)}
  function fmt(d){return d.toLocaleDateString('nl-NL',{weekday:'short',day:'numeric',month:'long'})}
  function add(d,n){var x=new Date(d);x.setDate(x.getDate()+n);return x}
  function wd(d){var g=d.getDay();return g===6?add(d,-1):(g===0?add(d,-2):d)}
  function result(){clearTimeout(adv);
    var a=apps(), w=vals('werk'), ded=a.filter(function(k){return NAMES[k]}), wcd=ded.length>=3?2:1, n=ded.length+wcd;
    root.dataset.state='res'; root.dataset.f='all'; qs.forEach(function(q){q.hidden=true}); res.hidden=false; back.hidden=false; card.scrollTop=0;
    seg.forEach(function(s){s.className='done'});
    light(a,true); zoom(null);
    document.getElementById('kcn').textContent=n;
    var L=document.getElementById('kcl'); L.innerHTML='';
    li(L,wcd===2?'2 groepen stopcontacten boven het werkblad':'Groep stopcontacten boven het werkblad');
    ded.forEach(function(k){li(L,NAMES[k])});
    var kast=A.kast||'?', adv, c;
    if(kast==='stop'){adv='Met draaistoppen kan er geen nieuwe keuken op. Wij adviseren de groepenkast te vervangen.';c='r'}
    else if(kast==='vol'){adv='Uw groepenkast is vol. Er is een uitbreiding of een nieuwe groepenkast nodig.';c='o'}
    else if(kast==='ruim'&&ded.length<=2){adv='Waarschijnlijk passen de nieuwe groepen in uw huidige kast. Wij controleren dit bij de opname.';c='g'}
    else{adv='Waarschijnlijk moet uw groepenkast worden uitgebreid. Wij kijken wat het beste past.';c='o'}
    if(A.tek==='nee')adv+=' Vraag uw keukenzaak alvast om de installatietekening. Daarop staan alle aansluitpunten en hoogtes.';
    else if(A.tek==='plat')adv+=' Vraag uw keukenzaak ook om de installatietekening met de maten van stopcontacten, water en afvoer.';
    if(A.koop==='orient')adv+=' Nog aan het oriënteren? Wij denken graag mee over de indeling voordat u bestelt.';
    var ad=document.getElementById('kcadv'); ad.textContent=adv; ad.className='kc-adv kca-'+c;
    var W=document.getElementById('kcw'); W.innerHTML='';
    if(w.indexOf('slopen')>-1)li(W,'Oude keuken slopen en afvoeren, leidingen veilig afdoppen');
    if(A.kook==='gas')li(W,'Gasleiding naar de kookplaat afdoppen');
    if(w.indexOf('plek')>-1)li(W,'Leidingen verleggen naar de nieuwe plek'+(a.indexOf('eiland')>-1?' en het kookeiland':''));
    else if(a.indexOf('eiland')>-1)li(W,'Leidingen naar het kookeiland via vloer of plafond');
    if(w.indexOf('elektra')>-1)li(W,'Elektra aanleggen volgens de installatietekening');
    if(w.indexOf('water')>-1)li(W,'Water en afvoer voor spoelbak'+(a.indexOf('vaat')>-1?', vaatwasser':'')+(a.indexOf('quooker')>-1?' en kokendwaterkraan':''));
    if(c!=='g')li(W,'Groepenkast uitbreiden of vervangen');
    if(w.indexOf('stuc')>-1)li(W,'Stucwerk: wanden strak na het hakwerk');
    if(w.indexOf('tegel')>-1)li(W,'Tegelwerk: achterwand of vloer, na het stucwerk');
    if(w.indexOf('schilder')>-1)li(W,'Schilderwerk, klaar voor de montage');
    var v=root.querySelector('input[name=lever]').value, P=document.getElementById('kcplan'), PL=document.getElementById('kcpl'); PL.innerHTML='';
    if(v){
      var Ld=new Date(v+'T12:00:00'), s=add(Ld,-21); s=add(s,-((s.getDay()+6)%7));var rows=[[s,'Start: '+(w.indexOf('slopen')>-1?'sloop, ':'')+'uitzetten, elektra en water']];
      if(w.indexOf('stuc')>-1)rows.push([add(s,7),'Stucwerk, daarna droogtijd']);
      if(w.indexOf('tegel')>-1)rows.push([wd(add(Ld,-7)),'Tegelwerk']);
      if(w.indexOf('schilder')>-1)rows.push([wd(add(Ld,-3)),'Schilderwerk en afmonteren']);
      rows.push([Ld,'Uw keuken wordt geleverd']);
      rows.forEach(function(x){var e=document.createElement('li');e.innerHTML='<b></b><span></span>';e.firstChild.textContent=fmt(x[0]);e.lastChild.textContent=x[1];PL.appendChild(e)});
      if((s-new Date())/864e5<7){var x=document.createElement('li');x.className='kq-warn';x.textContent='Dat is kort dag. Bel ons direct, dan kijken wij wat er nog kan.';PL.appendChild(x)}
      P.hidden=false;
    } else P.hidden=true;
    var KO={ja:'keuken besteld',bijna:'kiest binnenkort',orient:'orienteert nog'}, TE={ja:'installatietekening is er',plat:'alleen een ontwerp',nee:'nog geen tekening'};
    function nm(k,x){var i=root.querySelector('input[name='+k+'][value="'+x+'"]'),b=i&&i.parentNode.querySelector('b');return b?b.textContent.toLowerCase():x}
    var u=(window.VB||'')+'/offerte/?dienst=keuken&bron=keuken-check&uitslag='+encodeURIComponent(n+' eigen groepen: '+a.map(function(x){return nm('app',x)}).join(', ')+(w.length?'; werk: '+w.map(function(x){return nm('werk',x)}).join(', '):'')+(A.koop?'; '+KO[A.koop]:'')+(A.tek?'; '+TE[A.tek]:'')+(v?'; levering '+new Date(v+'T12:00:00').toLocaleDateString('nl-NL',{day:'numeric',month:'long',year:'numeric'}):''));
    var WM={slopen:'slopen',elektra:'elektra',water:'water',plek:'water',stuc:'stucwerk',tegel:'tegelwerk',schilder:'schilderwerk'},kw=[];
    w.forEach(function(x){var m=WM[x];if(m&&kw.indexOf(m)<0)kw.push(m)});
    if(kw.length)u+='&kk_werk='+kw.join(',');
    if(A.tek)u+='&kk_schema='+(A.tek==='ja'?'ja':'nog-niet');
    if(A.kook)u+='&kk_kook='+({elek:'elektrisch',gas:'gas',nieuw:'nieuw'}[A.kook]||'');
    if(v)u+='&leverdatum='+encodeURIComponent(new Date(v+'T12:00:00').toLocaleDateString('nl-NL',{day:'numeric',month:'long',year:'numeric'}));
    document.getElementById('kccta').href=u;
    var KP={combi:'oven',eiland:'eiland',inductie:'inductie',kap:'kap',koel:'wcd',licht:'licht',oven:'oven',quooker:'quooker',vaat:'vaat',slopen:'slopen',water:'water',plek:'water',stuc:'stuc',tegel:'tegel',schilder:'verf'},kk=[];
    a.concat(w).forEach(function(x){var m=KP[x];if(m&&kk.indexOf(m)<0)kk.push(m)});if(n>4&&kk.indexOf('meterkast')<0)kk.push('meterkast');
    var kp=document.getElementById('kckp');if(kp)kp.href=(window.VB||'')+'/keuken-voorbereiden/?klus='+kk.join(',')+'#samenstellen';
    var h=res.querySelector('.kc-n'); h&&h.setAttribute('tabindex','-1'); h&&h.focus({preventScroll:true});
  }
  if(location.hash==='#start')start();
})();

/* Keukenpagina: wat wij aanleggen (tekening licht op per onderdeel) */
(function(){
  var sec=document.querySelector('.kv-ex'); if(!sec) return;
  var svg=sec.querySelector('.kl-k'), btns=[].slice.call(sec.querySelectorAll('[data-k]')).filter(function(b){return b.tagName==='BUTTON'});
  function set(k){
    btns.forEach(function(b){b.classList.toggle('on',b.dataset.k===k);b.setAttribute('aria-pressed',b.dataset.k===k)});
    svg.querySelectorAll('[data-k]').forEach(function(e){var x=e.dataset.k;e.classList.toggle('on',x===k||x==='main')});
  }
  btns.forEach(function(b){['click','mouseenter','focus'].forEach(function(ev){b.addEventListener(ev,function(){set(b.dataset.k)})})});
  set(btns[0].dataset.k);
})();

/* Keukenpagina: planning terugrekenen vanaf leverdatum */
(function(){
  var inp=document.getElementById('kvpd'), ol=document.getElementById('kvtl'); if(!inp||!ol) return;
  function add(d,n){var x=new Date(d);x.setDate(x.getDate()+n);return x}
  function wd(d){var g=d.getDay();return g===6?add(d,-1):(g===0?add(d,-2):d)}
  function fmt(d){return d.toLocaleDateString('nl-NL',{weekday:'long',day:'numeric',month:'long'})}
  inp.addEventListener('change',function(){
    if(!inp.value)return;
    var L=new Date(inp.value+'T12:00:00'), s=add(L,-21); s=add(s,-((s.getDay()+6)%7));
    var rows=[[s,'Sloop en afvoer'],[add(s,1),'Uitzetten, elektra, water en afvoer'],[add(s,7),'Stucwerk, daarna droogtijd'],[wd(add(L,-7)),'Tegelwerk'],[wd(add(L,-3)),'Schilderwerk en afmonteren'],[L,'Uw keuken wordt geleverd']];
    ol.innerHTML='';
    rows.forEach(function(r){var li=document.createElement('li');li.innerHTML='<b></b><span></span>';li.firstChild.textContent=fmt(r[0]);li.lastChild.textContent=r[1];ol.appendChild(li)});
    if((s-new Date())/864e5<7){var w=document.createElement('li');w.className='kv-warn';w.innerHTML='<b>Let op</b><span>Dat is kort dag. Bel ons direct op <a href="tel:+31332022455">033 202 24 55</a>.</span>';ol.appendChild(w)}
    ol.classList.add('set');
  });
})();

/* Keukenpagina: werkwijze, tekening verandert per stap tijdens scrollen */
(function(){
  var stage=document.querySelector('.ks-stage'); if(!stage) return;
  var items=[].slice.call(document.querySelectorAll('.ks-steps li')), cap=document.getElementById('kscap');
  function set(li){
    if(stage.dataset.st===li.dataset.st)return;
    stage.dataset.st=li.dataset.st; items.forEach(function(x){x.classList.toggle('on',x===li)});
    cap.textContent='Stap '+li.dataset.st+': '+li.querySelector('b').textContent;
    cap.style.animation='none'; void cap.offsetWidth; cap.style.animation='';
  }
  items[0].classList.add('on');
  if(!('IntersectionObserver' in window))return;
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)set(e.target)})},{rootMargin:'-45% 0px -50% 0px'});
  items.forEach(function(li){io.observe(li)});
})();
