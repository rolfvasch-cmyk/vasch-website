/* Keukens: klikbare keukenplanner, kookeiland-routes en verschijnende blokken (22 dec 2026) */
document.documentElement.classList.add('kk-js');
(function(){
  /* verschijnen tijdens scrollen */
  var rv=[].slice.call(document.querySelectorAll('[data-kk-rv]'));
  if(rv.length){
    if(!('IntersectionObserver' in window)){rv.forEach(function(e){e.classList.add('in')})}
    else{var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -12% 0px'});rv.forEach(function(e){io.observe(e)})}
  }
})();

/* Keukenklus samenstellen */
(function(){
  var W=document.querySelector('[data-kp]'); if(!W) return;
  var svg=W.querySelector('.kp-svg'), list=W.querySelector('.kp-l'), info=W.querySelector('.kp-i'), cnt=W.querySelector('[data-kp-n]'),
      go=W.querySelector('[data-kp-go]'), sum=W.querySelector('[data-kp-sum]'), base=go.getAttribute('href');
  var btns=[].slice.call(list.querySelectorAll('button[data-k]'));
  var on={};
  function item(k){return list.querySelector('button[data-k="'+k+'"]')}
  function show(k){
    var b=item(k); if(!b) return;
    info.querySelector('b').textContent=b.querySelector('b').textContent;
    info.querySelector('p').textContent=b.dataset.d;
    info.querySelector('small').textContent=b.dataset.w;
    info.classList.remove('pop'); void info.offsetWidth; info.classList.add('pop');
    W.querySelectorAll('.kp-h').forEach(function(h){h.classList.toggle('cur',h.dataset.k===k)});
  }
  function upd(){
    var ks=Object.keys(on).filter(function(k){return on[k]}), werk={};
    btns.forEach(function(b){var o=!!on[b.dataset.k];b.setAttribute('aria-pressed',o?'true':'false');b.classList.toggle('on',o)});
    W.querySelectorAll('[data-kp-t]').forEach(function(t){
      var keys=t.getAttribute('data-kp-t').split(' '),o=keys.some(function(k){return on[k]});t.classList.toggle('on',o)});
    W.querySelectorAll('.kp-h').forEach(function(h){h.classList.toggle('on',!!on[h.dataset.k])});
    ks.forEach(function(k){(item(k).dataset.kk||'').split(',').forEach(function(w){if(w)werk[w]=1})});
    var names=ks.map(function(k){return item(k).querySelector('b').textContent});
    cnt.textContent=ks.length; cnt.classList.remove('pop'); void cnt.offsetWidth; cnt.classList.add('pop');
    sum.textContent=ks.length?names.join(', '):'Klik op de onderdelen in de keuken of in de lijst.';
    go.classList.toggle('dis',!ks.length);
    go.href=base+(Object.keys(werk).length?'&kk_werk='+Object.keys(werk).join(','):'')+(ks.length?'&uitslag='+encodeURIComponent('Keukenklus: '+names.join(', ')):'');
  }
  function tog(k){on[k]=!on[k];upd();show(k)}
  btns.forEach(function(b){b.addEventListener('click',function(){tog(b.dataset.k)})});
  W.querySelectorAll('.kp-h').forEach(function(h){
    h.addEventListener('click',function(){tog(h.dataset.k)});
    h.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();tog(h.dataset.k)}});
    h.addEventListener('mouseenter',function(){show(h.dataset.k)});
  });
  function all(v){btns.forEach(function(b){on[b.dataset.k]=v});upd();if(v)show('slopen')}
  W.querySelectorAll('[data-kp-all]').forEach(function(a){a.addEventListener('click',function(){all(true)})});
  W.querySelectorAll('[data-kp-none]').forEach(function(a){a.addEventListener('click',function(){all(false)})});
  document.querySelectorAll('[data-kp-pick]').forEach(function(a){a.addEventListener('click',function(e){
    var v=a.getAttribute('data-kp-pick'); if(v==='alles'){all(true)} else {if(!a.hasAttribute('data-kp-add'))all(false); v.split(',').forEach(function(k){on[k]=true}); upd(); show(v.split(',')[0])}
    var t=document.getElementById('samenstellen'); if(t){e.preventDefault(); t.scrollIntoView({behavior:'smooth',block:'start'})}
  })});
  /* demo: de keuken 'tekent' zich bij het eerste in beeld komen */
  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){svg.classList.add('in');io.disconnect()}},{threshold:.25});io.observe(svg)}else svg.classList.add('in');
  var q=new URLSearchParams(location.search).get('klus'); if(q){q.split(',').forEach(function(k){if(item(k))on[k]=true})}
  upd(); show(btns[0].dataset.k);
})();

/* Kookeiland: route en wat er in het eiland komt */
(function(){
  var W=document.querySelector('[data-ke]'); if(!W) return;
  var vl=[].slice.call(W.querySelectorAll('[data-ke-v]')), it=[].slice.call(W.querySelectorAll('[data-ke-i]')),
      txt=W.querySelector('[data-ke-txt]'), stage=W.querySelector('.ke-svg'), go=W.querySelector('[data-ke-go]'), base=go?go.getAttribute('href'):'';
  function upd(){
    var v=(vl.filter(function(b){return b.getAttribute('aria-pressed')==='true'})[0]||vl[0]);
    stage.setAttribute('data-vloer',v.dataset.keV); txt.textContent=v.dataset.d;
    var sel=[];
    it.forEach(function(b){var o=b.getAttribute('aria-pressed')==='true';stage.classList.toggle('k-'+b.dataset.keI,o);if(o)sel.push(b.textContent.trim())});
    if(go)go.href=base+'&uitslag='+encodeURIComponent('Kookeiland ('+v.textContent.trim()+'): '+(sel.join(', ')||'nog niet gekozen'));
  }
  vl.forEach(function(b){b.addEventListener('click',function(){vl.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});upd()})});
  it.forEach(function(b){b.addEventListener('click',function(){b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')==='true'?'false':'true');upd()})});
  upd();
})();

/* Bovenkant keukenpagina: aanklikbare punten op de tekening, loopt vanzelf rond tot de bezoeker klikt */
(function(){
  var W=document.querySelector('[data-kh]'); if(!W) return;
  var P=[].slice.call(W.querySelectorAll('.kh-p')), C=W.querySelector('.kh-c'), add=C.querySelector('.kh-add'), nx=C.querySelector('.kh-nx'), cur=0, auto=true, t=null, vis=true;
  function set(i){cur=(i+P.length)%P.length;var b=P[cur];
    P.forEach(function(x){x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b?'true':'false')});
    C.querySelector('b').textContent=b.dataset.t;C.querySelector('p').textContent=b.dataset.d;C.querySelector('.kh-n').textContent=(cur+1)+'/'+P.length;
    add.setAttribute('data-kp-pick',b.dataset.k);add.textContent='+ Zet in mijn keukenklus';
    C.classList.remove('pop');void C.offsetWidth;C.classList.add('pop');
    W.style.setProperty('--hx',b.style.left);W.style.setProperty('--hy',b.style.top)}
  function stop(){auto=false;clearInterval(t);W.classList.add('kh-user')}
  P.forEach(function(b,i){b.addEventListener('click',function(){stop();set(i)});b.addEventListener('mouseenter',function(){if(!auto)set(i)})});
  nx.addEventListener('click',function(){stop();set(cur+1)});
  add.addEventListener('click',function(){stop();setTimeout(function(){add.textContent='✓ Toegevoegd'},50)});
  if('IntersectionObserver' in window)new IntersectionObserver(function(es){vis=es[0].isIntersecting}).observe(W);
  var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  set(0); if(!rm) t=setInterval(function(){if(auto&&vis&&!document.hidden)set(cur+1)},3200);
})();
