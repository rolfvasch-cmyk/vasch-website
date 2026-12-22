/* Hoofdpagina: aanklikbare punten op de tekening in de bovenkant (22 dec 2026) */
(function(){
  var W=document.querySelector('[data-hh]'); if(!W) return;
  var P=[].slice.call(W.querySelectorAll('.kh-p')), C=W.querySelector('.kh-c'), go=C.querySelector('.kh-add'), nx=C.querySelector('.kh-nx'), cur=0, auto=true, t=null, vis=true;
  var mob=window.matchMedia&&matchMedia('(max-width:760px)').matches;
  function set(i){cur=(i+P.length)%P.length;var b=P[cur];
    P.forEach(function(x){x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b?'true':'false')});
    C.querySelector('b').textContent=b.dataset.t;C.querySelector('p').textContent=b.dataset.d;C.querySelector('.kh-n').textContent=(cur+1)+'/'+P.length;
    go.href=b.dataset.u;go.textContent=b.dataset.l;C.hidden=false;
    C.classList.remove('pop');void C.offsetWidth;C.classList.add('pop');
    W.style.setProperty('--hx',b.style.left);W.style.setProperty('--hy',b.style.top)}
  function stop(){auto=false;clearInterval(t);W.classList.add('kh-user')}
  P.forEach(function(b,i){b.addEventListener('click',function(){stop();W.classList.add('go');set(i);if(window.gtag)gtag('event','hero_punt',{punt:b.dataset.t})})});
  nx.addEventListener('click',function(){stop();set(cur+1)});
  if('IntersectionObserver' in window)new IntersectionObserver(function(es){vis=es[0].isIntersecting}).observe(W);
  var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  C.hidden=true;
  /* pas tonen als de tekening klaar is (na de intro) */
  var H=document.documentElement,n=0;(function wait(){if((H.classList.contains('intro-on')||document.querySelector('.intro:not(.fly)'))&&n++<60)return setTimeout(wait,200);
    setTimeout(function(){W.classList.add('go');if(mob||!auto)return;set(0);if(!rm)t=setInterval(function(){if(auto&&vis&&!document.hidden)set(cur+1)},4200)},rm?0:3400)})();
})();
