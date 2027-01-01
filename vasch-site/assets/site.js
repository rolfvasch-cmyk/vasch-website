/* Eigen teller zonder cookies (22 dec 2026): telt bezoek, bron en klikken. Geen cookies, geen persoonsgegevens. */
(function(){
  if(document.getElementById('wpadminbar')||/^(localhost|127\.)/.test(location.hostname))return;
  var EP=location.origin+'/?rest_route=/vasch/v1/tel';
  function send(o){try{var b=JSON.stringify(o);if(navigator.sendBeacon&&navigator.sendBeacon(EP,new Blob([b],{type:'application/json'})))return;fetch(EP,{method:'POST',body:b,headers:{'Content-Type':'application/json'},keepalive:true,credentials:'omit'})}catch(e){}}
  var seen={};window.vaschTel=function(e){if(seen[e])return;seen[e]=1;send({t:'ev',e:e})};
  var r=document.referrer,h='',s='direct',q=location.search;try{h=r?new URL(r).hostname.replace(/^www\./,''):''}catch(e){}
  var own=h&&h===location.hostname.replace(/^www\./,'');
  if(/utm_campaign=bedrijfsprofiel|utm_source=gbp/.test(q))s='maps';
  else if(/gclid=|gbraid=|wbraid=|utm_medium=cpc/.test(q))s='advertentie';
  else if(/(^|\.)google\./.test(h))s='google';
  else if(/bing\.|duckduckgo|ecosia|yahoo|startpagina/.test(h))s='bing';
  else if(/chatgpt|openai|perplexity|copilot|gemini|claude\.ai/.test(h))s='ai';
  else if(/facebook|instagram|linkedin|(^|\.)t\.co$|twitter|x\.com|whatsapp/.test(h))s='social';
  else if(h&&!own)s='overig';
  send({t:'pv',p:location.pathname,i:own?0:1,s:s,d:matchMedia('(max-width:760px)').matches?'m':'c'});
  document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a[href]');if(!a)return;var u=a.getAttribute('href')||'';
    if(/^tel:/.test(u))vaschTel('klik_tel');else if(/wa\.me|whatsapp/.test(u))vaschTel('klik_whatsapp');else if(/\/offerte\/?/.test(u))vaschTel('klik_offerte')},true);
})();

(function(){var H=document.documentElement,f=function(){H.classList.add('ux');['pointerdown','touchstart','wheel','keydown'].forEach(function(e){removeEventListener(e,f,true)})};['pointerdown','touchstart','wheel','keydown'].forEach(function(e){addEventListener(e,f,{capture:true,passive:true})})})();
(function(){
  var b=document.body, mb=document.querySelector('.menu-btn');
  if(mb) mb.addEventListener('click',function(){var o=b.classList.toggle('open');var n=document.getElementById('mnav');if(o&&n)n.style.top=document.querySelector('.hd').getBoundingClientRect().bottom+'px';mb.setAttribute('aria-expanded',o)});

  // tabs
  var tabs=[].slice.call(document.querySelectorAll('[role=tab]'));
  tabs.forEach(function(t,n){
    t.addEventListener('click',function(){sel(t)});
    t.addEventListener('keydown',function(e){var d=e.key=='ArrowRight'?1:e.key=='ArrowLeft'?-1:0;if(d){var x=tabs[(n+d+tabs.length)%tabs.length];sel(x);x.focus()}});
  });
  function sel(t){tabs.forEach(function(x){var on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;document.getElementById(x.getAttribute('aria-controls')).hidden=!on})}

  // in beeld: stappen + ring
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){
    if(e.target.id=='steps') e.target.classList.add('in');
    if(e.target.id=='ringc') e.target.style.strokeDashoffset='0';
    io.unobserve(e.target)}})},{threshold:.35});
  ['steps'].forEach(function(id){var el=document.getElementById(id);if(el)io.observe(el)});

  var RM=matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- keukentekening ----------
  var kt=document.querySelector('.kt');
  if(kt){
    var kb=[].slice.call(document.querySelectorAll('.kk-s button')), layers=kt.querySelectorAll('.L'),
        st=document.getElementById('kkst'), nm=document.getElementById('kknm'), cap=document.getElementById('kkcap'), cur=0, timer=null, auto=true;
    function kset(n){
      cur=n; kt.dataset.step=n;
      [].forEach.call(layers,function(l){var f=+l.dataset.from,t=l.dataset.to?+l.dataset.to:99;l.classList.toggle('on',n>=f&&n<=t)});
      kb.forEach(function(b,i){var s=i+1;b.classList.toggle('done',s<n);b.classList.remove('run');if(s===n){b.setAttribute('aria-current','step');void b.offsetWidth;if(auto)b.classList.add('run')}else b.removeAttribute('aria-current')});
      st.textContent='Stap '+n+' van '+kb.length; nm.textContent=kb[n-1].querySelector('b').textContent; cap.textContent=kb[n-1].querySelector('small').textContent;
    }
    function play(){clearInterval(timer);timer=setInterval(function(){if(!auto)return;kset(cur%kb.length+1)},3600)}
    kb.forEach(function(b,i){b.addEventListener('click',function(){auto=false;clearInterval(timer);kset(i+1)})});
    if(RM){auto=false;kset(6)}else{
      kset(1);[].forEach.call(layers,function(l){l.classList.remove('on')});
      var ko=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&auto&&!timer){kset(1);play()}})},{threshold:.4});
      ko.observe(kt);
    }
  }

  // ---------- verlichting ----------
  var lr=document.querySelector('.lr');
  if(lr){
    var SC={uit:{lv:{spot:0,pend:0,wall:0,led:0},dim:0,c:'#ffd98a',n:'Uit'},helder:{lv:{spot:1,pend:1,wall:.7,led:.6},dim:100,c:'#fff1d2',n:'Helder'},
            avond:{lv:{spot:.2,pend:.8,wall:1,led:1},dim:55,c:'#ffbf5e',n:'Avond'},film:{lv:{spot:0,pend:0,wall:.25,led:1},dim:35,c:'#ffae4d',n:'Film'}},
        L={scene:'avond',lv:Object.assign({},SC.avond.lv),dim:55,c:SC.avond.c,name:'Avond'},
        W={spot:.4,pend:.25,wall:.15,led:.2},
        dim=document.getElementById('ltdim'),dout=document.getElementById('ltdo'),pc=document.getElementById('ltpc'),sc=document.getElementById('ltsc'),
        sbt=document.querySelectorAll('[data-scene]'),gbt=document.querySelectorAll('.lg');
    function lrender(){
      var d=L.dim/100,tot=0; lr.style.setProperty('--lc',L.c);
      Object.keys(W).forEach(function(g){
        var v=L.lv[g]>0&&d>0?L.lv[g]*(.3+.7*d):0; tot+=v*W[g];
        lr.querySelectorAll('.g-'+g).forEach(function(e){e.style.opacity=v.toFixed(2)});
        lr.querySelectorAll('.b-'+g).forEach(function(e){e.style.opacity=v>0?(.5+.5*v).toFixed(2):0});
      });
      lr.querySelector('.dark').style.opacity=(.92*(1-Math.min(1,tot*1.1))).toFixed(2);
      dout.textContent=pc.textContent=L.dim+'%'; dim.value=L.dim; sc.textContent=L.dim===0?'Uit':L.name;
      sbt.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.scene===L.scene)});
      gbt.forEach(function(b){b.setAttribute('aria-pressed',L.lv[b.dataset.g]>0&&L.dim>0)});
    }
    sbt.forEach(function(b){b.addEventListener('click',function(){var s=SC[b.dataset.scene];L.scene=b.dataset.scene;L.lv=Object.assign({},s.lv);L.dim=s.dim;L.c=s.c;L.name=s.n;lrender()})});
    dim.addEventListener('input',function(){L.dim=+dim.value;if(L.dim>0&&!Object.keys(L.lv).some(function(g){return L.lv[g]>0})){L.lv={spot:1,pend:1,wall:.7,led:.6};L.c=SC.helder.c}L.scene=null;L.name='Eigen instelling';lrender()});
    gbt.forEach(function(b){b.addEventListener('click',function(){var g=b.dataset.g,on=L.lv[g]>0&&L.dim>0;
      if(on)L.lv[g]=0;else{L.lv[g]=1;if(L.dim===0){L.dim=70;Object.keys(L.lv).forEach(function(k){if(k!==g)L.lv[k]=0});L.c=SC.helder.c}}
      L.scene=null;L.name='Eigen instelling';lrender()})});
    lrender();
  }

  // ---------- meterkasttest ----------
  var mq=document.querySelectorAll('.mq');
  if(mq.length){
    var ans=[], qi=0, bar=document.getElementById('mkbar'), res=document.getElementById('mkr'), back=document.getElementById('mkback');
    function mshow(i){qi=i;mq.forEach(function(f,j){f.hidden=j!==i});res.hidden=true;back.hidden=i===0;bar.style.width=(i/mq.length*100)+'%';
      mq[i].querySelectorAll('button').forEach(function(b,k){b.classList.toggle('sel',ans[i]===k)})}
    function mresult(){
      var sc=0,f=[];ans.forEach(function(k,i){var b=mq[i].querySelectorAll('button')[k];sc+=+b.dataset.p;if(b.dataset.f)f.push(b.dataset.f)});
      var r=sc>=5?'slecht':sc>=2?'let':'goed',
          T={slecht:['Vervangen aanbevolen','Uw groepenkast is waarschijnlijk niet meer veilig','Op basis van uw antwoorden raden wij aan uw groepenkast te laten vervangen. Vraag een gratis offerte aan; wij komen kijken en maken een vaste prijs.'],
             let:['Laat hem nakijken','Uw groepenkast verdient aandacht','Er zijn een paar punten die wij graag bekijken. Misschien is uitbreiden genoeg, misschien is vervangen verstandiger. Vraag een gratis offerte aan, dan weet u waar u staat.'],
             goed:['Ziet er goed uit','Uw groepenkast lijkt in orde','Uw antwoorden wijzen op een moderne, veilige groepenkast. Komt er iets bij of heeft u twijfels? Wij denken graag mee.']}[r];
      document.getElementById('mkl').textContent=T[0];document.getElementById('mkh').textContent=T[1];document.getElementById('mkp').textContent=T[2];
      var ul=document.getElementById('mkf');ul.innerHTML='';f.forEach(function(t){var li=document.createElement('li');li.textContent=t;ul.appendChild(li)});
      document.getElementById('mkcta').textContent=r==='goed'?'Vraag vrijblijvend advies aan':'Vraag een gratis offerte aan';
      document.getElementById('mkcta').href=(window.VB||'')+'/offerte/?bron=meterkasttest&uitslag='+r;
      res.dataset.r=r;mq.forEach(function(x){x.hidden=true});res.hidden=false;back.hidden=true;bar.style.width='100%';
    }
    mq.forEach(function(f,i){f.querySelectorAll('button').forEach(function(b,k){b.addEventListener('click',function(){ans[i]=k;b.classList.add('sel');setTimeout(function(){i+1<mq.length?mshow(i+1):mresult()},180)})})});
    back.addEventListener('click',function(){if(qi>0)mshow(qi-1)});
    document.getElementById('mkagain').addEventListener('click',function(){ans=[];mshow(0)});
  }

  // ---------- wijkkaart ----------
  document.querySelectorAll('.wkm').forEach(function(m){
    var data=JSON.parse(m.parentNode.querySelector('.wkm-data').textContent), svg=m.querySelector('svg'),
        paths=m.querySelectorAll('path.wk'), sel=m.querySelector('.wkm-sel'), lab=m.querySelector('.wk-lab'),
        lr=lab.querySelector('rect'), lt=lab.querySelector('text'), city=m.dataset.city, nf=new Intl.NumberFormat('nl-NL');
    function adv(d){
      if(d.v==null) return 'Wij werken in heel '+d.n+'. Vraag gerust advies over uw installatie.';
      if(d.v>=80) return 'In '+d.n+' staan vooral woningen van vóór 2000. Daar zien wij vaak groepenkasten met te weinig aardlekbeveiliging, soms nog draaistoppen, en geen ruimte voor extra groepen.';
      if(d.v>=40) return d.n+' heeft een mix van oudere en nieuwere woningen. Bij de oudere is de groepenkast vaak aan vervanging toe; bij de nieuwere gaat het meestal om uitbreiden.';
      return 'De meeste woningen in '+d.n+' zijn gebouwd vanaf 2000. De groepenkast is meestal modern, maar zit vaak vol zodra er inductie, een warmtepomp, laadpaal of thuisbatterij bij komt.';
    }
    function pick(i,focus){
      var d=data[i]; sel.value=i;
      paths.forEach(function(p){p.classList.toggle('sel',+p.dataset.i===i)});
      var p=m.querySelector('path.wk[data-i="'+i+'"]'); p.parentNode.insertBefore(p,lab);
      lt.textContent=d.n; var w=d.n.length*8.6+24; lr.setAttribute('width',w); lr.setAttribute('x',-w/2); lr.setAttribute('y',-13);
      lt.setAttribute('y',5); lab.setAttribute('transform','translate('+d.x+' '+d.y+')'); lab.style.opacity=1;
      m.querySelector('.wkm-h').textContent='Elektricien in '+d.n;var c=m.querySelector('.wkm-card');c.classList.remove('flash');void c.offsetWidth;c.classList.add('flash');
      m.querySelector('.wkm-adv').textContent=adv(d);
      var L=d.v==null||d.v>=40?[['Groepenkast vervangen',(window.VB||'')+'/groepenkast-vervangen/'],['Kookgroep voor inductie',(window.VB||'')+'/inductiekookplaat-aansluiten/'],['Keuken voorbereiden',(window.VB||'')+'/keuken-voorbereiden/']]:[['Groepen uitbreiden',(window.VB||'')+'/groepenkast-vervangen/'],['Keuken voorbereiden',(window.VB||'')+'/keuken-voorbereiden/'],['Thuisbatterij',(window.VB||'')+'/thuisbatterij/']];
      m.querySelector('.wkm-do').innerHTML=L.map(function(x){return '<a href="'+x[1]+'">'+x[0]+' in '+d.n+'<span aria-hidden="true">→</span></a>'}).join('');
    }
    paths.forEach(function(p){
      p.addEventListener('click',function(){pick(+p.dataset.i)});
      p.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(+p.dataset.i)}});
    });
    sel.addEventListener('change',function(){pick(+sel.value)});
    pick(+sel.value);
  });

  // ---------- keuken lijntekening ----------
  document.querySelectorAll('.kb').forEach(function(k){
    if(!('IntersectionObserver' in window)){k.classList.add('go');return}
    var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){k.classList.add('go');o.disconnect()}})},{threshold:.3});o.observe(k);
  });
})();

/* Projecten filter */
(function(){var g=document.getElementById('pjg');if(!g)return;document.querySelectorAll('.pj-f').forEach(function(b){b.addEventListener('click',function(){document.querySelectorAll('.pj-f').forEach(function(x){x.classList.toggle('on',x===b)});var f=b.dataset.f;g.querySelectorAll('.pj').forEach(function(p){p.hidden=!!f&&p.dataset.c!==f})})})})();
/* Keukenpagina: lijnen 'vijf naar één' tekenen bij in beeld */
(function(){var e=document.querySelector('.kv-1p');if(!e)return;if(!('IntersectionObserver' in window)){e.classList.add('in');return}var o=new IntersectionObserver(function(x){if(x[0].isIntersecting){e.classList.add('in');o.disconnect()}},{threshold:.35});o.observe(e)})();
/* Eenvoudige formulieren (contact): controleren en versturen naar endpoint */
(function(){document.querySelectorAll('form.js-form').forEach(function(f){f.addEventListener('submit',function(e){
  e.preventDefault();var ok=true,err=f.querySelector('.of-err');
  f.querySelectorAll('[required]').forEach(function(i){if(i.closest('[hidden]')&&i.closest('[hidden]')!==f)return;var v=i.value.trim(),g=!!v;if(i.type==='email')g=/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(v);i.classList.toggle('bad',!g);if(!g)ok=false});
  if(!ok){err.textContent='Vul de gemarkeerde velden in.';return}
  function done(){if(window.vaschTel)vaschTel('aanvraag_'+String((f.formulier&&f.formulier.value)||'formulier').toLowerCase().replace(/[^a-z0-9]+/g,''));if(window.gtag)gtag('event','generate_lead',{form_name:(f.formulier&&f.formulier.value)||'formulier',pagina:location.pathname});if(window.vaschConv)vaschConv('generate_lead');f.innerHTML='<div class="ct2-ok"><h3>Bedankt, wij hebben het ontvangen</h3><p>Wij nemen meestal binnen 1 werkdag contact met u op. Bij een storing: bel <a href="tel:+31332022455">033 202 24 55</a>.</p></div>'}
  if(f.website&&f.website.value||!f.dataset.endpoint){done();return}
  fetch(f.dataset.endpoint,{method:'POST',body:new FormData(f)}).then(function(r){if(!r.ok)throw 0;done()}).catch(function(){err.textContent='Versturen lukte niet. Bel ons op 033 202 24 55.'});
})})})();
/* Storingsdienst: zelf-check en stappenbalk */
(function(){var b=document.querySelectorAll('.sd-cb');b.forEach(function(x){x.addEventListener('click',function(){b.forEach(function(y){var on=y===x;y.classList.toggle('on',on);y.setAttribute('aria-pressed',on)});document.querySelectorAll('.sd-ca').forEach(function(p){p.hidden=p.dataset.i!==x.dataset.i})})});
document.querySelectorAll('.sd-st').forEach(function(s){if(!('IntersectionObserver' in window)){s.classList.add('in');return}var o=new IntersectionObserver(function(e){if(e[0].isIntersecting){s.classList.add('in');o.disconnect()}},{threshold:.4});o.observe(s)})})();
/* Nieuw hoofdmenu */
(function(){
  var hd=document.querySelector('.hd.h2'); if(!hd) return;
  var items=[].slice.call(hd.querySelectorAll('.h2-it')).filter(function(i){return i.querySelector('.mm,.dd2')}), t;
  function close(ex){items.forEach(function(i){if(i!==ex){i.classList.remove('open');var b=i.querySelector('button');b&&b.setAttribute('aria-expanded','false')}})}
  items.forEach(function(it){
    var b=it.querySelector('button');
    b.addEventListener('click',function(e){e.stopPropagation();var o=!it.classList.contains('open');close();it.classList.toggle('open',o);b.setAttribute('aria-expanded',o)});
    if(matchMedia('(hover:hover)').matches){
      it.addEventListener('mouseenter',function(){clearTimeout(t);close(it);it.classList.add('open');b.setAttribute('aria-expanded','true')});
      it.addEventListener('mouseleave',function(){t=setTimeout(function(){it.classList.remove('open');b.setAttribute('aria-expanded','false')},160)});
    }
  });
  document.addEventListener('click',function(e){if(!hd.contains(e.target))close()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){close();document.body.classList.remove('open')}});
  var bb=hd.querySelector('.h2-burger');
  bb&&bb.addEventListener('click',function(){var o=document.body.classList.toggle('open');bb.setAttribute('aria-expanded',o)});
  addEventListener('scroll',function(){hd.classList.toggle('scr',scrollY>8)},{passive:true});
})();
/* inhoudsopgave actief kopje */
(function(){var t=document.querySelector('.lf-toc');if(!t||!('IntersectionObserver' in window))return;var L=t.querySelectorAll('a');var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)L.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id)})})},{rootMargin:'-20% 0px -70% 0px'});document.querySelectorAll('.lf-a h2[id]').forEach(function(h){o.observe(h)})})();
/* footer: op mobiel ingeklapt, op desktop altijd open */
(function(){var ds=document.querySelectorAll('.f2-d,.f4-d');if(!ds.length)return;var mob=matchMedia('(max-width:700px)');
function set(){ds.forEach(function(d){d.open=!mob.matches})}set();mob.addEventListener&&mob.addEventListener('change',set);
ds.forEach(function(d){d.querySelector('summary').addEventListener('click',function(e){if(!mob.matches)e.preventDefault()})})})();

(function(){document.querySelectorAll('.rv-sl').forEach(function(w){var t=w.querySelector('.rv-tr'),p=w.querySelector('.rv-prev'),n=w.querySelector('.rv-next');if(!t)return;
function step(){var c=t.querySelector('.rv-c');return c?c.getBoundingClientRect().width+16:300}
function upd(){p.disabled=t.scrollLeft<4;n.disabled=t.scrollLeft+t.clientWidth>=t.scrollWidth-4}
p.addEventListener('click',function(){t.scrollBy({left:-step(),behavior:'smooth'})});n.addEventListener('click',function(){t.scrollBy({left:step(),behavior:'smooth'})});
t.addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);upd()})})();

/* ===== Cookiebanner (zoals Laadpuntsnel) + toestemming voor statistieken ===== */
(function(){
  var K='vasch_consent', D=document, H=D.documentElement, ADS=!!(window.VADS&&window.VADS.id);
  function get(){var m=D.cookie.match(/(?:^|; )vasch_consent=([^;]+)/);return m?decodeURIComponent(m[1]):null}
  function set(v){D.cookie=K+'='+v+';path=/;max-age='+(365*864e2)+';SameSite=Lax'+(location.protocol==='https:'?';Secure':'')}
  function gt(){window.dataLayer=window.dataLayer||[];window.dataLayer.push(arguments)}
  function apply(v){
    var ok=v==='stats'||v==='all',ad=v==='ads'||v==='all';
    gt('consent','update',{analytics_storage:ok?'granted':'denied',ad_storage:ad?'granted':'denied',ad_user_data:ad?'granted':'denied',ad_personalization:'denied'});
    if(ok&&window.VCL&&!window.__vcl){window.__vcl=1;(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src='https://www.clarity.ms/tag/'+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y)})(window,D,'clarity','script',window.VCL);window.clarity('consentv2',{ad_Storage:'denied',analytics_Storage:'granted'})}
    if(!ok&&window.clarity){try{window.clarity('consentv2',{ad_Storage:'denied',analytics_Storage:'denied'})}catch(e){}}
  }
  var cur=get(); if(cur) apply(cur);
  var b;
  function build(){
    H.classList.add('vck-lock');
    if(b){b.hidden=false;b.querySelector('.vck-in').focus({preventScroll:true});return}
    b=D.createElement('div');b.className='vck';b.setAttribute('role','dialog');b.setAttribute('aria-modal','false');b.setAttribute('aria-live','polite');b.setAttribute('aria-labelledby','ckt');
    var priv=(window.VB!==undefined?(window.VB||'')+'/privacyverklaring/':(window.VB||'')+'/privacyverklaring/');
    b.innerHTML='<div class="vck-in" tabindex="-1"><span class="vck-ic" aria-hidden="true">🍪</span><p class="vck-t" id="ckt">Wij gebruiken cookies</p>'+
      '<p class="vck-m">Zo werkt onze website beter. <a href="'+priv+'">Meer info</a></p>'+
      '<div class="vck-pref" hidden><label class="vck-row"><span><b>Functioneel</b><small>Nodig om de website te laten werken</small></span><span class="vck-on">Altijd aan</span></label>'+
      '<label class="vck-row"><span><b>Statistieken</b><small>Anoniem meten hoe de website wordt gebruikt</small></span><input type="checkbox" class="vck-sw" id="ckstat"></label>'+(ADS?'<label class="vck-row"><span><b>Advertenties</b><small>Meten of een aanvraag via onze Google-advertentie binnenkwam</small></span><input type="checkbox" class="vck-sw" id="ckads"></label>':'')+'</div>'+
      '<div class="vck-b"><button type="button" class="vck-acc">Accepteren</button><button type="button" class="vck-den">Weigeren</button></div>'+
      '<button type="button" class="vck-set">Instellen</button><button type="button" class="vck-save" hidden>Voorkeuren opslaan</button></div>';
    D.body.appendChild(b);
    var st=b.querySelector('#ckstat'),sa=b.querySelector('#ckads'); st.checked=/^(stats|all)$/.test(get()||'');if(sa)sa.checked=/^(ads|all)$/.test(get()||'');
    function done(v){set(v);apply(v);b.hidden=true;H.classList.remove('vck-lock')}
    b.addEventListener('keydown',function(e){if(e.key!=='Tab')return;var f=[].slice.call(b.querySelectorAll('button:not([hidden]),a,input')).filter(function(x){return x.offsetParent!==null});if(!f.length)return;var a=f[0],z=f[f.length-1];if(e.shiftKey&&D.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&D.activeElement===z){e.preventDefault();a.focus()}});
    b.querySelector('.vck-acc').onclick=function(){done(ADS?'all':'stats')};
    b.querySelector('.vck-den').onclick=function(){done('none')};
    b.querySelector('.vck-set').onclick=function(){b.querySelector('.vck-pref').hidden=false;this.hidden=true;b.querySelector('.vck-save').hidden=false};
    b.querySelector('.vck-save').onclick=function(){var a=sa&&sa.checked;done(st.checked?(a?'all':'stats'):(a?'ads':'none'))};
    setTimeout(function(){b.querySelector('.vck-in').focus({preventScroll:true})},50);
  }
  function open(){ if(H.classList.contains('intro-on')||D.querySelector('.intro')){setTimeout(open,300);return} build() }
  D.addEventListener('click',function(e){var t=e.target.closest&&e.target.closest('.js-cookie-settings');if(t){e.preventDefault();build();var p=b.querySelector('.vck-pref');p.hidden=false;b.querySelector('.vck-set').hidden=true;b.querySelector('.vck-save').hidden=false;b.querySelector('#ckstat').checked=/^(stats|all)$/.test(get()||'');var x=b.querySelector('#ckads');if(x)x.checked=/^(ads|all)$/.test(get()||'')}});
  if(!cur){ if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',open); else open(); }
})();

/* Meten: klikken op bellen en WhatsApp (alleen zichtbaar na toestemming voor statistieken) */
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a||!window.gtag)return;var h=a.getAttribute('href')||'';
var k=h.indexOf('tel:')===0?'click_tel':/wa\.me|whatsapp/i.test(h)?'click_whatsapp':/\/offerte\//.test(h)?'click_offerte':'';if(k){gtag('event',k,{link_url:h,pagina:location.pathname});if(window.vaschConv)vaschConv(k)}},true);
/* Feestdagen NL: gesloten, alleen storingsdienst 24/7 */
window.VAH=function(y,m,d){function ea(Y){var a=Y%19,b=Math.floor(Y/100),c=Y%100,e=Math.floor(b/4),f=b%4,g=Math.floor((b+8)/25),h=Math.floor((b-g+1)/3),i=(19*a+b-e-h+15)%30,k=Math.floor(c/4),l=c%4,L=(32+2*f+2*k-i-l)%7,q=Math.floor((a+11*i+22*L)/451),M=Math.floor((i+L-7*q+114)/31),D=((i+L-7*q+114)%31)+1;return Date.UTC(Y,M-1,D)}var t=Date.UTC(y,m-1,d),E=ea(y),DY=864e5,kd=new Date(Date.UTC(y,3,27)).getUTCDay()===0?26:27,L={};L[Date.UTC(y,0,1)]='Nieuwjaarsdag';L[E]='Eerste Paasdag';L[E+DY]='Tweede Paasdag';L[Date.UTC(y,3,kd)]='Koningsdag';L[Date.UTC(y,4,5)]='Bevrijdingsdag';L[E+39*DY]='Hemelvaartsdag';L[E+49*DY]='Eerste Pinksterdag';L[E+50*DY]='Tweede Pinksterdag';L[Date.UTC(y,11,25)]='Eerste Kerstdag';L[Date.UTC(y,11,26)]='Tweede Kerstdag';L[Date.UTC(y,11,31)]='Oudejaarsdag';return L[t]||''};
window.VAT=function(){var p=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Amsterdam',year:'numeric',month:'2-digit',day:'2-digit',weekday:'short',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date()),o={};p.forEach(function(x){o[x.type]=x.value});return {y:+o.year,m:+o.month,d:+o.day,wd:o.weekday,min:(+o.hour%24)*60+(+o.minute)}};
(function(){try{var n=VAT();if(VAH(n.y,n.m,n.d))document.querySelectorAll('.f5-fdr').forEach(function(e){e.hidden=false})}catch(e){}})();
(function(){var el=document.querySelector('.f5-fd');if(!el)return;try{var n=VAT(),wd=['zo','ma','di','wo','do','vr','za'],mn=['jan','feb','mrt','apr','mei','jun','jul','aug','sep','okt','nov','dec'],out=[];for(var i=1;i<=14&&out.length<3;i++){var dt=new Date(Date.UTC(n.y,n.m-1,n.d+i)),h=VAH(dt.getUTCFullYear(),dt.getUTCMonth()+1,dt.getUTCDate());if(h)out.push('<span><b>'+h+'</b> '+wd[dt.getUTCDay()]+' '+dt.getUTCDate()+' '+mn[dt.getUTCMonth()]+': gesloten, storingen 24/7</span>')}if(out.length){el.innerHTML=out.join('');el.hidden=false}}catch(e){}})();
/* Footer: nu geopend of gesloten (Amsterdamse tijd) */
(function(){var el=document.querySelector('.f4-now');if(!el)return;try{var p=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Amsterdam',weekday:'short',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date()),o={};p.forEach(function(x){o[x.type]=x.value});var m=(+o.hour%24)*60+(+o.minute),T=VAT(),H=VAH(T.y,T.m,T.d),open=!H&&m>=480&&m<1320;el.classList.toggle('open',open);el.querySelector('b').textContent=H?'Vandaag gesloten ('+H+'), storingen 24/7':open?'Nu geopend':'Nu gesloten, storingen 24/7';el.hidden=false}catch(e){}})();

/* Sleepbare sliders: met de muis vastpakken en schuiven, plus pijltjes */
(function(){
  var sel='.pj-st-r,.rv-tr,.pj-g-strip';
  document.querySelectorAll(sel).forEach(function(el){
    el.classList.add('drag-x');
    var down=false,sx=0,sl=0,moved=0;
    el.addEventListener('pointerdown',function(e){if(e.pointerType!=='mouse'||e.button!==0)return;down=true;moved=0;sx=e.clientX;sl=el.scrollLeft;});
    addEventListener('pointermove',function(e){if(!down)return;var dx=e.clientX-sx;if(Math.abs(dx)>4&&!el.classList.contains('dragging'))el.classList.add('dragging');moved=Math.abs(dx);el.scrollLeft=sl-dx;});
    addEventListener('pointerup',function(){if(!down)return;down=false;if(el.classList.contains('dragging')){var w=(el.firstElementChild||{}).offsetWidth||300;el.classList.remove('dragging');var t=Math.round(el.scrollLeft/(w+14))*(w+14);el.scrollTo({left:t,behavior:'smooth'});}});
    el.addEventListener('click',function(e){if(moved>6){e.preventDefault();e.stopPropagation();moved=0}},true);
    el.addEventListener('dragstart',function(e){e.preventDefault()});
  });
  document.querySelectorAll('.sl-nav[data-for]').forEach(function(n){
    var el=document.getElementById(n.dataset.for);if(!el)return;
    var p=n.querySelector('.prev'),x=n.querySelector('.next');
    function step(d){var w=(el.firstElementChild||{}).offsetWidth||300;el.scrollBy({left:d*(w+14)*2,behavior:'smooth'})}
    function upd(){p.disabled=el.scrollLeft<4;x.disabled=el.scrollLeft+el.clientWidth>=el.scrollWidth-4}
    p.addEventListener('click',function(){step(-1)});x.addEventListener('click',function(){step(1)});
    el.addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);upd();
  });
})();

/* contact: open/gesloten */
(function(){var el=document.querySelector('.c3-now');if(!el)return;try{var p=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Amsterdam',weekday:'short',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date()),o={};p.forEach(function(x){o[x.type]=x.value});var m=(+o.hour%24)*60+(+o.minute),T=VAT(),H=VAH(T.y,T.m,T.d),open=!H&&['Mon','Tue','Wed','Thu','Fri'].indexOf(o.weekday)>-1&&m>=480&&m<1020;el.classList.toggle('open',open);el.querySelector('b').textContent=H?'Vandaag gesloten ('+H+') · storingsdienst 24/7 bereikbaar':open?'Kantoor nu geopend · storingsdienst 24/7':'Kantoor gesloten · storingsdienst 24/7 bereikbaar'}catch(e){}})();
/* Checks: eerst alleen de tekst op een rustig scherm, daarna verschijnt de pagina */
(function(){
  var B=document.body; if(!B||!(B.classList.contains('page-kh')||B.classList.contains('page-kc')||B.classList.contains('tbk')))return;
  var TB=B.classList.contains('tbk');
  if(/[?&](type|start|fase)=/.test(location.search)||(TB&&(/[?&](start|merk)\b/.test(location.search)||location.hash))||window.__khDirect)return;
  var h1=document.querySelector('.kh-intro h1, .kc2 h1, main h1'); if(!h1)return;
  var KC=B.classList.contains('page-kc');var key='ksp:'+location.pathname; if(!KC){try{if(sessionStorage.getItem(key))return;sessionStorage.setItem(key,'1')}catch(e){}}
  var words=(TB?'Welke thuisbatterij past het beste bij u?':h1.textContent.trim()).split(/\s+/);
  var el=document.createElement('div');el.className='ksp';el.setAttribute('role','presentation');
  var sub=TB?'Beantwoord 6 korte vragen en zie direct welke batterij bij u past.':B.classList.contains('page-kh')?'Even kijken in uw meterkast. Het duurt maar 1 minuut.':'Negen korte vragen. Binnen 2 minuten weet u wat uw keuken nodig heeft.';
  el.innerHTML='<div class="ksp-in"><p class="ksp-k">'+(TB?'Gratis thuisbatterij-check':B.classList.contains('page-kh')?'Gratis meterkast-check':'Gratis keuken-check')+'</p><h2>'+words.map(function(w,i){return '<span class="w" style="--i:'+i+'">'+w+'</span>'}).join(' ')+'</h2><p class="ksp-s" style="--d:'+(.35+words.length*.11+.2).toFixed(2)+'s">'+sub+'</p></div>';
  B.appendChild(el);document.documentElement.classList.add('ksp-on');
  var gone=false;function go(){if(gone)return;gone=true;el.classList.add('out');document.documentElement.classList.remove('ksp-on');setTimeout(function(){el.remove()},800)}
  var t=matchMedia('(prefers-reduced-motion:reduce)').matches?900:(.35+words.length*.11+1.6)*1000;
  setTimeout(go,t);el.addEventListener('click',go);addEventListener('keydown',go,{once:true});
})();
/* over ons: vandaag in openingstijden */
(function(){var t=document.querySelector('.ab3-ot');if(!t)return;try{var p=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Amsterdam',weekday:'short',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date()),o={};p.forEach(function(x){o[x.type]=x.value});var d=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'].indexOf(o.weekday)+1,m=(+o.hour%24)*60+(+o.minute),T=VAT(),H=VAH(T.y,T.m,T.d),open=!H&&m>=480&&m<1320;var r=t.querySelector('tr[data-d="'+d+'"]');if(!r)return;r.classList.add('today');var c=r.querySelector('.ab3-now');c.innerHTML='<i></i>'+(H?'Gesloten ('+H+')':open?'Nu geopend':'Nu gesloten');c.classList.toggle('open',open)}catch(e){}})();

/* homepage keukenblok: stap voor stap door het voorbereiden, de tekening verandert mee */
(function(){
  var w=document.querySelector('.kb-play'); if(!w) return;
  var st=w.querySelector('.ks-stage'), bs=[].slice.call(w.querySelectorAll('.kb-st2 button')), d=w.querySelector('.kb-desc'), i=0, t=0, user=false, vis=false,
      rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(!st||!bs.length) return;
  function go(n){
    i=n; bs.forEach(function(b,j){b.classList.toggle('on',j===n);b.setAttribute('aria-pressed',j===n?'true':'false')});
    st.dataset.st=bs[n].dataset.st; d.textContent=bs[n].dataset.d; d.style.animation='none'; void d.offsetWidth; d.style.animation='';
    var b=bs[n]; b.classList.remove('on'); void b.offsetWidth; b.classList.add('on');
  }
  function tick(){clearTimeout(t); if(user||!vis||rm) return; w.classList.add('auto'); t=setTimeout(function(){go((i+1)%bs.length);tick()},3600)}
  bs.forEach(function(b,j){b.addEventListener('click',function(){user=true;clearTimeout(t);w.classList.remove('auto');go(j)})});
  if('IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){vis=e.isIntersecting; if(vis){go(i);tick()} else clearTimeout(t)})},{threshold:.35}).observe(w)}
  go(0);
})();
/* Homepage: salderen-badge telt af tot 1 januari 2027, daarna 'gestopt' */
(function(){var b=document.querySelector('[data-salderen]');if(!b)return;var end=new Date(2027,0,1),now=new Date(),d=Math.ceil((end-now)/864e5);
if(d>1)b.textContent='Salderen stopt over '+d+' dagen';else if(d===1)b.textContent='Salderen stopt morgen';else b.textContent='Salderen is gestopt: sla uw zonnestroom op';})();
/* Merkenslider: pijlen + rustig automatisch doorschuiven als hij in beeld is */
(function(){document.querySelectorAll('[data-mrk]').forEach(function(w){var s=w.querySelector('.mrk-s'),p=w.querySelector('[data-mrk-prev]'),n=w.querySelector('[data-mrk-next]');if(!s)return;
function step(){var c=s.querySelector('.mrk-c');return c?c.getBoundingClientRect().width+20:300}
function go(d){var max=s.scrollWidth-s.clientWidth-2;if(d>0&&s.scrollLeft>=max)s.scrollTo({left:0,behavior:'smooth'});else if(d<0&&s.scrollLeft<=2)s.scrollTo({left:max,behavior:'smooth'});else s.scrollBy({left:d*step(),behavior:'smooth'})}
var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches,t=null,vis=false,hov=false,off=false;
function stop(){clearInterval(t);t=null}
function start(){if(rm||off||t||!vis)return;t=setInterval(function(){if(!hov&&document.visibilityState==='visible')go(1)},4000)}
p&&p.addEventListener('click',function(){off=true;stop();go(-1)});n&&n.addEventListener('click',function(){off=true;stop();go(1)});
s.addEventListener('mouseenter',function(){hov=true});s.addEventListener('mouseleave',function(){hov=false});s.addEventListener('focusin',function(){hov=true});s.addEventListener('focusout',function(){hov=false});s.addEventListener('touchstart',function(){off=true;stop()},{passive:true});
if('IntersectionObserver' in window){new IntersectionObserver(function(e){vis=e[0].isIntersecting;vis?start():stop()},{threshold:.3}).observe(s)}});})();
/* tba */(function(){var S=document.querySelectorAll('[data-tba]');if(!S.length)return;var rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
S.forEach(function(s){s.classList.add('js');var L=s.querySelector('.tba-lvl'),T=s.querySelector('[data-tba-pct]'),N=s.querySelector('.tba-night'),W=s.parentNode,B=[].slice.call(W.querySelectorAll('[data-tba-m]')),on=false,raf=0,ph=null;
B.forEach(function(b){b.addEventListener('click',function(){var f=parseFloat(b.getAttribute('data-tba-m'));s.classList.add('go');if(rm){s.classList.toggle('tba-n',f>.3);T.textContent=f>.3?'40%':'80%';B.forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});return}if(s.getAnimations){s.getAnimations({subtree:true}).forEach(function(a){var e=a.effect&&a.effect.target;if(e&&e.classList&&e.classList.contains('lp'))a.currentTime=-600+f*16000})}if(!on){on=true;tick()}})});
function tick(){var m=getComputedStyle(L).transform,v=.8;if(m&&m!=='none'){var a=m.match(/matrix\(([^)]+)\)/);if(a)v=parseFloat(a[1].split(',')[3])}T.textContent=Math.round(Math.max(0,Math.min(1,v))*100)+'%';var n=parseFloat(getComputedStyle(N).opacity)>.3;if(n!==ph){ph=n;B.forEach(function(b,k){b.setAttribute('aria-pressed',String((k===1)===n))})}if(on)raf=requestAnimationFrame(tick)}
if(rm||!('IntersectionObserver' in window)){s.classList.add('go');if(!rm){on=true;tick()}return}
new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting){s.classList.add('go');if(!on){on=true;tick()}}else{s.classList.remove('go');on=false;cancelAnimationFrame(raf)}})},{threshold:.25}).observe(s)})})();
/* /tba */
/* tbx */(function(){function o(){var h=location.hash.slice(1);if(!h)return;var d=document.getElementById(h);if(d&&d.tagName==='DETAILS'){d.open=true;d.scrollIntoView()}}addEventListener('hashchange',o);o()})();/* /tbx */
/* tbv */(function(){var e=document.querySelectorAll('[data-tbv-days]');if(!e.length)return;var d=Math.max(0,Math.ceil((new Date(2027,0,1)-new Date())/864e5));
e.forEach(function(x){x.textContent=d;var a=x.closest('.tbv-ring');if(a)a.style.setProperty('--p',Math.min(1,d/365))})})();
/* herkomst */(function(){try{var S=sessionStorage,q=new URLSearchParams(location.search);
if(!S.getItem('vland')){var r=document.referrer,h='';try{h=r?new URL(r).hostname:''}catch(e){}
var src=/google\./.test(h)?'Google':/bing\./.test(h)?'Bing':/duckduckgo|ecosia|yahoo/.test(h)?'zoekmachine':/facebook|instagram|linkedin/.test(h)?'social media':(/chatgpt|openai|perplexity|copilot/.test(h)?'AI-chat':(h&&h.indexOf(location.hostname)<0?h:'direct'));
if(q.get('utm_campaign')==='bedrijfsprofiel')src='Google-bedrijfsprofiel';else if(q.get('gclid')||q.get('utm_medium')==='cpc')src='Google Ads';else if(q.get('utm_source'))src=q.get('utm_source');
S.setItem('vland',src+' op '+location.pathname)}
var prev=S.getItem('vcur');if(prev&&prev!==location.pathname)S.setItem('vprev',prev);S.setItem('vcur',location.pathname);
document.addEventListener('submit',function(e){var f=e.target;if(!f||!f.querySelector)return;var i=f.querySelector('input[name=herkomst]');if(!i){i=document.createElement('input');i.type='hidden';i.name='herkomst';f.appendChild(i)}
var p=S.getItem('vprev');i.value='Binnengekomen via '+S.getItem('vland')+(p&&p!==location.pathname?' · daarna o.a. '+p:'')},true)}catch(e){}})();
/* vms */(function(){var S='.tbt-card,.tbx-sz,.tbx-st,.tbh-tools a';var E=document.querySelectorAll(S);if(!E.length||!('IntersectionObserver' in window))return;document.documentElement.classList.add('js-rv');
var g={};E.forEach(function(e){var p=e.parentNode;g[p]=(g[p]||0);e.classList.add('vrv');e.style.setProperty('--i',[].indexOf.call(p.children,e))});
var io=new IntersectionObserver(function(x){x.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}})},{threshold:.15,rootMargin:'0px 0px -40px 0px'});E.forEach(function(e){io.observe(e)})})();/* /vms */
/* Belofteblok: ring tekenen bij in beeld */
(function(){var e=document.querySelector('.hc2-pr');if(!e)return;if(!('IntersectionObserver' in window)){e.classList.add('in');return}var o=new IntersectionObserver(function(x){if(x[0].isIntersecting){e.classList.add('in');o.disconnect()}},{threshold:.35});o.observe(e)})();

/* Veilig/Vakkundig-blok: animatie starten bij in beeld */
(function(){var e=document.querySelector('.hc-vw2');if(!e)return;if(!('IntersectionObserver' in window)){e.classList.add('in');return}var o=new IntersectionObserver(function(x){if(x[0].isIntersecting){e.classList.add('in');o.disconnect()}},{threshold:.25});o.observe(e)})();




/* vsw */
(function(){document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.vsw-a');if(!a)return;try{localStorage.setItem('vside',a.dataset.side)}catch(x){}});if(document.body.classList.contains('zk')&&document.body.getAttribute('data-side')==='mix'){var pf=document.querySelector('.pj-f[data-f="Zakelijk"]');if(pf)setTimeout(function(){pf.click()},0)}})();
/* /vsw */

/* Mobiel: lange uitleg inklappen met 'Lees verder' (22 dec) */
(function(){
  if(!window.matchMedia||!matchMedia('(max-width:760px)').matches||/privacy|voorwaarden|cookie/.test(location.pathname))return;
  var L=[].slice.call(document.querySelectorAll('article.lf-a')).filter(function(a){return !a.closest('details')});
  function open(a){if(!a.classList.contains('fold'))return;a.classList.remove('fold');var b=a.nextElementSibling;if(b&&b.classList.contains('fold-b'))b.remove()}
  L.forEach(function(a){if(a.scrollHeight<1100)return;a.classList.add('fold');var b=document.createElement('button');b.type='button';b.className='fold-b';b.textContent='Lees verder';
    b.addEventListener('click',function(){open(a);if(window.gtag)gtag('event','lees_verder',{pagina:location.pathname})});a.parentNode.insertBefore(b,a.nextSibling)});
  function hash(){var h=location.hash&&document.getElementById(decodeURIComponent(location.hash.slice(1)));if(h){var a=h.closest&&h.closest('article.fold');if(a){open(a);setTimeout(function(){h.scrollIntoView()},30)}}}
  window.addEventListener('hashchange',hash);hash();
  document.addEventListener('click',function(e){var l=e.target.closest&&e.target.closest('a[href^="#"]');if(!l)return;var t=document.getElementById(decodeURIComponent(l.getAttribute('href').slice(1)));if(t){var a=t.closest('article.fold');if(a)open(a)}},true);
})();

/* Lange vragenlijsten: eerst 6 vragen, dan 'Toon alle vragen' (22 dec) */
(function(){
  var seen=[];document.querySelectorAll('details').forEach(function(d){var p=d.parentElement;if(seen.indexOf(p)<0)seen.push(p)});
  seen.forEach(function(p){var D=[].slice.call(p.children).filter(function(c){return c.tagName==='DETAILS'});if(D.length<9||p.closest('.tb5-mb'))return;
    D.slice(6).forEach(function(d){d.classList.add('fq-x')});p.classList.add('fq-c');
    var b=document.createElement('button');b.type='button';b.className='fq-b';b.textContent='Toon alle '+D.length+' vragen';
    b.addEventListener('click',function(){p.classList.remove('fq-c');b.remove()});D[D.length-1].after(b);
    if(location.hash){var t=document.getElementById(location.hash.slice(1));if(t&&p.contains(t))p.classList.remove('fq-c')}});
})();

/* Lange lijsten met links (plaatsen en diensten) op mobiel inkorten (22 dec) */
(function(){
  if(!window.matchMedia||!matchMedia('(max-width:760px)').matches)return;
  document.querySelectorAll('.wk-chips .x-chips').forEach(function(w){var a=w.querySelectorAll('a');if(a.length<9)return;
    for(var i=6;i<a.length;i++)a[i].classList.add('chip-x');w.classList.add('chips-c');
    var b=document.createElement('button');b.type='button';b.className='chips-b';b.textContent='Toon alle '+a.length;b.addEventListener('click',function(){w.classList.remove('chips-c');b.remove()});w.appendChild(b)});
})();
/* ux2 */
(function(){var B=document.querySelector('.stick');if(!B||!('IntersectionObserver' in window))return;
var c=document.querySelector('main .nw-act,main .x-act,main .tb3-act,main .hc-act');if(!c)return;var H=document.documentElement;
new IntersectionObserver(function(e){H.classList.toggle('stk-off',e[0].isIntersecting)}).observe(c)})();
/* ux2-end */
/* rv2 */
(function(){var C=document.querySelector('.rv2-cs');if(!C)return;var N=document.querySelector('.rv2-nav'),pr=N.querySelector('.rv2-pr'),nx=N.querySelector('.rv2-nx');
function st(){var m=C.scrollWidth-C.clientWidth;N.hidden=m<8;pr.disabled=C.scrollLeft<4;nx.disabled=C.scrollLeft>m-4}
function go(d){var c=C.querySelector('.rv2-c');C.scrollBy({left:d*(c?c.offsetWidth+16:300),behavior:'smooth'})}
pr.addEventListener('click',function(){go(-1)});nx.addEventListener('click',function(){go(1)});C.addEventListener('scroll',st,{passive:true});addEventListener('resize',st);st()})();
/* rv2-end */

/* Interactieve meterkast (home) */
(function(){var m=document.querySelector('[data-mk]');if(!m)return;var info=m.querySelector('.vmk-info'),bs=m.querySelectorAll('.vmk-m');
function esc(x){var d=document.createElement('div');d.textContent=x;return d.innerHTML}
bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){if(x!==b){x.classList.remove('on');x.setAttribute('aria-pressed','false')}});
var on=!b.classList.contains('on');b.classList.toggle('on',on);b.setAttribute('aria-pressed',on?'true':'false');
if(b.dataset.k==='st'){b.classList.toggle('vmk-off',!on)}
m.classList.add('vmk-used');
info.innerHTML='<b>'+esc(b.dataset.t)+'</b><p>'+esc(b.dataset.d)+'</p><a href="'+b.dataset.h+'">'+esc(b.dataset.l)+'</a>';
try{if(window.gtag)gtag('event','meterkast_klik',{onderdeel:b.dataset.k})}catch(e){}});});})();

/* Particulier | Zakelijk: schuifje glijdt zichtbaar om voordat de pagina wisselt */
(function(){var sws=document.querySelectorAll('.vsw');if(!sws.length)return;
var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches;
function mark(sw){var z=sw.querySelector('.vsw-a[data-side="zk"]');sw.classList.toggle('at-zk',!!(z&&z.classList.contains('on')))}
sws.forEach(function(sw){sw._o=[].map.call(sw.querySelectorAll('.vsw-a'),function(x){return x.classList.contains('on')});mark(sw);requestAnimationFrame(function(){requestAnimationFrame(function(){sw.classList.add('vsw-ok')})});
sw.addEventListener('click',function(e){var a=e.target.closest('.vsw-a');if(!a||a.classList.contains('on')||e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;
e.preventDefault();var href=a.href;
sw.querySelectorAll('.vsw-a').forEach(function(x){var on=x===a;x.classList.toggle('on',on);if(on)x.setAttribute('aria-current','true');else x.removeAttribute('aria-current')});
sw.classList.toggle('at-zk',a.getAttribute('data-side')==='zk');sw.classList.add('vsw-go');
setTimeout(function(){location.href=href},rm?60:420)})});
window.addEventListener('pageshow',function(e){if(!e.persisted)return;sws.forEach(function(sw){sw.classList.remove('vsw-ok','vsw-go');sw.querySelectorAll('.vsw-a').forEach(function(x,i){x.classList.toggle('on',sw._o[i]);if(sw._o[i])x.setAttribute('aria-current','true');else x.removeAttribute('aria-current')});mark(sw);requestAnimationFrame(function(){requestAnimationFrame(function(){sw.classList.add('vsw-ok')})})})})})();
