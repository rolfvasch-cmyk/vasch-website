/* Keuken-check: schermvullend, één vraag per scherm, de tekening licht op per apparaat */
(function(){
  var root=document.getElementById('check'); if(!root||!root.classList.contains('kc2')) return;
  var H=document.documentElement, card=root.querySelector('.kc2-card'), qs=[].slice.call(root.querySelectorAll('.kq')),
      res=root.querySelector('.kq-res'), back=root.querySelector('.kq-back'), seg=[].slice.call(root.querySelectorAll('.kc2-seg i')),
      svg=root.querySelector('.kl-k'), cur=0, A={};
  var NAMES={inductie:'Kookgroep voor de inductiekookplaat',oven:'Groep oven',combi:'Groep combimagnetron of stoomoven',vaat:'Groep vaatwasser',quooker:'Groep kokendwaterkraan',eiland:'Groep stopcontacten kookeiland'};
  function apps(){return [].map.call(root.querySelectorAll('input[name=app]:checked'),function(i){return i.value})}
  function light(list,all){
    var on={}; list.forEach(function(k){on[k]=1}); if(list.indexOf('combi')>-1)on.oven=1; if(list.length){on.main=1;on.wcd=1}
    svg.querySelectorAll('[data-k]').forEach(function(e){e.classList.toggle('on',!!on[e.dataset.k])});
    svg.classList.toggle('all',!!all);
  }
  /* inzoomen: de tekening schuift per vraag (en per gekozen apparaat) naar het juiste onderdeel */
  var FULL=[0,-10,900,520], VB=FULL.slice(), anim=0, RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var Z={inductie:[420,300,380,220],oven:[390,320,380,220],combi:[390,320,380,220],vaat:[110,300,380,220],quooker:[0,290,380,220],
         koel:[520,170,380,220],kap:[360,-10,380,220],licht:[60,-10,380,220],wcd:[190,190,380,220],kast:[0,96,330,190],eiland:null,full:null};
  function setVB(v){VB=v;svg.setAttribute('viewBox',v.map(function(x){return Math.round(x*10)/10}).join(' '));var z=FULL[2]/v[2];svg.style.setProperty('--kz',z.toFixed(3));svg.style.setProperty('--lbfs',(z>1.05?28/z:17).toFixed(2)+'px')}
  function zoom(k){
    var t=(k&&Z[k])||FULL, f=VB.slice(), t0=null, D=RM?1:850;
    svg.querySelectorAll('.foc').forEach(function(e){e.classList.remove('foc')});
    svg.classList.toggle('zoomed',!!(k&&Z[k]));
    if(k&&Z[k]){svg.querySelectorAll('[data-k="'+(k==='combi'?'oven':k)+'"]').forEach(function(e){e.classList.add('foc','on')})}
    cancelAnimationFrame(anim);
    function step(ts){if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/D),e=p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
      setVB(f.map(function(x,i){return x+(t[i]-x)*e}));if(p<1)anim=requestAnimationFrame(step)}
    anim=requestAnimationFrame(step);
  }
  function lock(on){
    H.classList.toggle('kh-lock',on); root.classList.toggle('is-full',on);
    if(!on){root.dataset.state='intro';root.dataset.f='';card.hidden=true;light([],false);zoom(null)}
  }
  function show(i){
    cur=i; root.dataset.state='q'; card.hidden=false; res.hidden=true;
    qs.forEach(function(q,j){q.hidden=j!==i});
    seg.forEach(function(s,j){s.className=j<i?'done':(j===i?'on':'')});
    back.hidden=i===0; card.scrollTop=0;
    var h=qs[i].querySelector('h2'); h&&h.focus({preventScroll:true});
    light(apps(),false);
    var F=['apps','inductie','kast','kast','kast','all'][i]||'all';
    root.dataset.f=F;
    if(F==='all')light(apps(),true);
    zoom(F==='apps'||F==='all'?null:F);
  }
  function start(){lock(true);show(0)}
  root.querySelector('.kc2-start').addEventListener('click',start);
  root.querySelector('.kc2-stop').addEventListener('click',function(){lock(false)});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&root.classList.contains('is-full'))lock(false)});
  back.addEventListener('click',function(){if(!res.hidden){show(qs.length-1);return}if(cur>0)show(cur-1)});
  root.addEventListener('change',function(e){
    var t=e.target;
    if(t.name==='app'){light(apps(),false);zoom(t.checked?t.value:null);return}
    if(t.type==='radio'){A[t.name]=t.value;setTimeout(function(){show(cur+1)},260)}
  });
  root.querySelectorAll('.kq-next').forEach(function(b){b.addEventListener('click',function(){if(cur<qs.length-1)show(cur+1);else result()})});
  root.querySelector('.kq-nodate').addEventListener('click',function(){root.querySelector('input[name=lever]').value='';result()});
  root.querySelector('.kq-again').addEventListener('click',function(){A={};root.querySelectorAll('input[type=radio]').forEach(function(r){r.checked=false});show(0)});

  function li(ul,t){var e=document.createElement('li');e.textContent=t;ul.appendChild(e)}
  function fmt(d){return d.toLocaleDateString('nl-NL',{weekday:'short',day:'numeric',month:'long'})}
  function add(d,n){var x=new Date(d);x.setDate(x.getDate()+n);return x}
  function wd(d){var g=d.getDay();return g===6?add(d,-1):(g===0?add(d,-2):d)}
  function result(){
    var a=apps(), ded=a.filter(function(k){return NAMES[k]}), wcd=ded.length>=3?2:1, n=ded.length+wcd;
    root.dataset.state='res'; qs.forEach(function(q){q.hidden=true}); res.hidden=false; back.hidden=false; card.scrollTop=0;
    seg.forEach(function(s){s.className='done'});
    light(a,true); zoom(null);
    document.getElementById('kcn').textContent=n;
    var L=document.getElementById('kcl'); L.innerHTML='';
    li(L,wcd===2?'2 groepen stopcontacten boven het werkblad':'Groep stopcontacten boven het werkblad');
    ded.forEach(function(k){li(L,NAMES[k])});
    var kast=A.kast||'?', vrij=A.vrij||'?', fase=A.fase||'?', adv, c;
    if(kast==='stop'){adv='Met draaistoppen kan er geen nieuwe keuken op. Wij adviseren de groepenkast te vervangen.';c='r'}
    else if(vrij==='nee'){adv='Uw groepenkast is vol. Er is een uitbreiding of een nieuwe groepenkast nodig.';c='o'}
    else if(vrij==='ja'&&ded.length<=2){adv='Waarschijnlijk passen de nieuwe groepen in uw huidige kast. Wij controleren dit bij de opname.';c='g'}
    else{adv='Waarschijnlijk moet uw groepenkast worden uitgebreid. Wij kijken wat het beste past.';c='o'}
    if(a.indexOf('inductie')>-1&&fase==='1')adv+=' Op 1-fase is een inductieplaat vaak mogelijk op een 2-fase kookgroep; met veel grote verbruikers is 3-fase verstandiger.';
    var ad=document.getElementById('kcadv'); ad.textContent=adv; ad.className='kc-adv kca-'+c;
    var W=document.getElementById('kcw'); W.innerHTML='';
    li(W,'Oude keuken eruit en leidingen veilig afdoppen');
    if(A.kook==='gas')li(W,'Gasleiding naar de kookplaat afdoppen');
    li(W,'Elektra volgens het leidingschema van uw keukenzaak');
    if(a.indexOf('vaat')>-1||a.indexOf('quooker')>-1)li(W,'Water en afvoer voor spoelbak, vaatwasser en kraan');
    if(a.indexOf('eiland')>-1)li(W,'Leidingen naar het kookeiland via vloer of plafond');
    if(c!=='g')li(W,'Groepenkast uitbreiden of vervangen');
    li(W,'Stucwerk en schilderwerk, klaar voor montage');
    var v=root.querySelector('input[name=lever]').value, P=document.getElementById('kcplan'), PL=document.getElementById('kcpl'); PL.innerHTML='';
    if(v){
      var Ld=new Date(v+'T12:00:00'), s=add(Ld,-14); s=add(s,-((s.getDay()+6)%7));
      [[s,'Start: sloop, uitzetten, elektra en water'],[add(s,3),'Stucwerk'],[add(s,4),'Droogtijd stucwerk'],[wd(add(Ld,-4)),'Schilderwerk en afmonteren'],[Ld,'Uw keuken wordt geleverd']]
        .forEach(function(x){var e=document.createElement('li');e.innerHTML='<b></b><span></span>';e.firstChild.textContent=fmt(x[0]);e.lastChild.textContent=x[1];PL.appendChild(e)});
      if((s-new Date())/864e5<7){var w=document.createElement('li');w.className='kq-warn';w.textContent='Dat is kort dag. Bel ons direct, dan kijken wij wat er nog kan.';PL.appendChild(w)}
      P.hidden=false;
    } else P.hidden=true;
    var u=(window.VB||'')+'/offerte/?dienst=keuken&bron=keuken-check&uitslag='+encodeURIComponent(n+' groepen: '+a.join(', ')+(v?'; levering '+v:''));
    document.getElementById('kccta').href=u;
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
    var L=new Date(inp.value+'T12:00:00'), s=add(L,-14); s=add(s,-((s.getDay()+6)%7));
    var rows=[[s,'Start: sloop, uitzetten, elektra en water'],[add(s,3),'Stucwerk'],[add(s,4),'Droogtijd stucwerk'],[wd(add(L,-4)),'Schilderwerk en afmonteren'],[L,'Uw keuken wordt geleverd']];
    ol.innerHTML='';
    rows.forEach(function(r){var li=document.createElement('li');li.innerHTML='<b></b><span></span>';li.firstChild.textContent=fmt(r[0]);li.lastChild.textContent=r[1];ol.appendChild(li)});
    if((s-new Date())/864e5<7){var w=document.createElement('li');w.className='kv-warn';w.innerHTML='<b>Let op</b><span>Dat is kort dag. Bel ons direct op <a href="tel:+31853039293">085 303 92 93</a>.</span>';ol.appendChild(w)}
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
