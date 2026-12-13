(function(){document.querySelectorAll('[data-sgx-wrap]').forEach(function(w){
var fig=w.querySelector('.sgx-fig'),tabs=[].slice.call(w.querySelectorAll('.sgx-tab')),hs=[].slice.call(w.querySelectorAll('.sgx-hs')),
cards=[].slice.call(w.querySelectorAll('.sgx-card')),prog=w.querySelector('.sgx-prog'),ids=tabs.map(function(t){return t.dataset.sgx}),cur=0,timer=0,auto=!matchMedia('(prefers-reduced-motion:reduce)').matches,seen=0;
function show(i,user){cur=(i+ids.length)%ids.length;var id=ids[cur];fig.dataset.state=id;
tabs.forEach(function(t){t.setAttribute('aria-pressed',t.dataset.sgx===id)});hs.forEach(function(h){h.classList.toggle('on',h.dataset.sgx===id)});
cards.forEach(function(c){c.hidden=c.dataset.sgx!==id});
if(user){auto=false;clearTimeout(timer);prog.classList.remove('run');var t=tabs[cur];if(t&&t.scrollIntoView&&innerWidth<900)t.scrollIntoView({block:'nearest',inline:'center',behavior:'smooth'})}
else if(auto&&seen){prog.classList.remove('run');void prog.offsetWidth;prog.classList.add('run');clearTimeout(timer);timer=setTimeout(function(){show(cur+1)},6000)}}
tabs.concat(hs).forEach(function(b){b.addEventListener('click',function(){show(ids.indexOf(b.dataset.sgx),1)})});
w.querySelector('.sgx-tabs').addEventListener('keydown',function(e){if(e.key==='ArrowRight'||e.key==='ArrowLeft'){show(cur+(e.key==='ArrowRight'?1:-1),1);tabs[cur].focus()}});
show(0);if('IntersectionObserver'in window){new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&!seen){seen=1;show(cur)}})},{threshold:.35}).observe(w)}else{seen=1;show(0)}
})})();