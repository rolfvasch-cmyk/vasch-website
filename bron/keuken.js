/* Keukenpagina: illustratie die in 6 stappen wordt opgebouwd */
(function(){
  var svg=document.querySelector('.ksc[data-mode=player]'); if(!svg) return;
  var L={oud:[1,1],kaal:[2,9],water:[3,9],stuc:[4,9],verf:[5,9],nieuw:[6,9]},
      layers=svg.querySelectorAll('.ky'), btn=[].slice.call(document.querySelectorAll('.kp-s button')),
      st=document.getElementById('kpst'), nm=document.getElementById('kpnm'), cap=document.getElementById('kpcap'),
      cur=1, auto=true, timer=null, RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  function set(n){
    cur=n; svg.dataset.step=n;
    [].forEach.call(layers,function(l){var r=L[l.dataset.l];l.classList.toggle('on',n>=r[0]&&n<=r[1])});
    btn.forEach(function(b,i){var s=i+1;b.classList.toggle('done',s<n);b.classList.remove('run');
      if(s===n){b.setAttribute('aria-current','step');void b.offsetWidth;if(auto)b.classList.add('run')}else b.removeAttribute('aria-current')});
    st.textContent='Stap '+n+' van '+btn.length; nm.textContent=btn[n-1].querySelector('b').textContent; cap.textContent=btn[n-1].querySelector('small').textContent;
  }
  btn.forEach(function(b,i){b.addEventListener('click',function(){auto=false;clearInterval(timer);set(i+1)})});
  if(RM){auto=false;set(6);return}
  set(1);
  var io=new IntersectionObserver(function(es){es.forEach(function(e){
    if(e.isIntersecting&&auto&&!timer){set(1);timer=setInterval(function(){if(auto)set(cur%btn.length+1)},3800)}
  })},{threshold:.35});
  io.observe(svg);
})();
