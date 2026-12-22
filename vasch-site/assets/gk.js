/* Groepenkast vervangen: klikbare meterkast met direct advies (22 dec 2026) */
(function(){
  var W=document.querySelector('[data-gk]'); if(!W) return;
  var S={zek:'automaten',al:'1',hs:'ja',ruimte:'ja',plan:{}};
  var svg=W.querySelector('.gk-svg'), adv=W.querySelector('.gk-adv'), go=W.querySelector('[data-gk-go]'), base=go.getAttribute('href');
  var PL={inductie:'Inductie',warmtepomp:'Warmtepomp',laadpaal:'Laadpaal',batterij:'Thuisbatterij'};
  function q(n){return [].slice.call(W.querySelectorAll('[data-gk-o="'+n+'"]'))}
  function draw(){
    /* groepen: 8 plekken; stoppen of automaten */
    var g=svg.querySelector('.gk-g'), h='', n=8, al=+S.al, used=S.ruimte==='ja'?5:8, x0=36, pl=Object.keys(S.plan).filter(function(k){return S.plan[k]});
    for(var i=0;i<n;i++){var x=x0+i*34, y=150;
      if(i>=used){ var p=pl[i-used]; h+= p?'<g class="gk-new" style="--i:'+(i-used)+'"><rect x="'+x+'" y="'+y+'" width="28" height="58" rx="3"/><text x="'+(x+14)+'" y="'+(y+((i-used)%2?94:75))+'">'+PL[p]+'</text></g>':'<rect class="gk-free" x="'+x+'" y="'+y+'" width="28" height="58" rx="3"/>'; continue }
      h+= S.zek==='stoppen' ? '<g class="gk-st"><circle cx="'+(x+14)+'" cy="'+(y+29)+'" r="13"/><circle cx="'+(x+14)+'" cy="'+(y+29)+'" r="5"/></g>'
                            : '<g class="gk-au"><rect x="'+x+'" y="'+y+'" width="28" height="58" rx="3"/><rect class="gk-lv" x="'+(x+9)+'" y="'+(y+14)+'" width="10" height="16" rx="2"/></g>';
    }
    if(S.ruimte!=='ja'&&pl.length){h+='<text class="gk-vol" x="172" y="250">Geen plek voor: '+pl.map(function(k){return PL[k]}).join(', ')+'</text>'}
    g.innerHTML=h;
    var a=svg.querySelector('.gk-al'), ah='';
    for(var j=0;j<Math.min(al,3);j++){var ax=36+j*92; ah+='<g class="gk-alm" style="--i:'+j+'"><rect x="'+ax+'" y="70" width="80" height="58" rx="4"/><rect class="gk-lv" x="'+(ax+8)+'" y="82" width="12" height="18" rx="2"/><circle cx="'+(ax+62)+'" cy="88" r="7"/><text x="'+(ax+62)+'" y="92">T</text></g>'}
    if(!al) ah='<text class="gk-none" x="36" y="104">Geen aardlekschakelaar</text>';
    a.innerHTML=ah;
    svg.querySelector('.gk-hs').classList.toggle('on',S.hs==='ja');
    svg.classList.toggle('gk-old',S.zek==='stoppen');
    advise(pl);
  }
  var started=false;
  function advise(pl){
    if(!started){adv.className='gk-adv gk-0';adv.querySelector('b').textContent='Klik aan wat u in uw meterkast ziet';adv.querySelector('ul').innerHTML='<li>Na uw eerste keuze ziet u hier direct ons advies.</li>';go.textContent='Vraag een vaste prijs aan';go.href=base;var m0=W.querySelector('.gk-m i');if(m0)m0.style.width='0';return}
    var why=[], wat;
    if(S.zek==='stoppen') why.push('Er zitten nog draaistoppen (smeltzekeringen) in');
    if(S.al==='0') why.push('Er is geen aardlekschakelaar');
    if(S.al==='1') why.push('Er is maar één aardlekschakelaar');
    if(S.hs==='nee') why.push('Er is geen hoofdschakelaar');
    if(S.ruimte!=='ja'&&pl.length) why.push('Er is geen ruimte voor een extra groep');
    if(why.length){wat='vervangen'}
    else if(pl.length){wat='uitbreiden'; why.push('Er is ruimte voor '+pl.length+' extra '+(pl.length>1?'groepen':'groep')+': '+pl.map(function(k){return PL[k]}).join(', '))}
    else {wat='advies'; why.push('Uw groepenkast lijkt in orde. Twijfelt u? Stuur ons een foto, dan kijken wij mee.')}
    var T={vervangen:['Vervangen is verstandig','gk-r'],uitbreiden:['Uitbreiden kan waarschijnlijk','gk-o'],advies:['Geen directe actie nodig','gk-g2']}[wat];
    adv.className='gk-adv '+T[1]; adv.querySelector('b').textContent=T[0];
    adv.querySelector('ul').innerHTML=why.map(function(w){return '<li>'+w+'</li>'}).join('');
    adv.classList.remove('pop'); void adv.offsetWidth; adv.classList.add('pop');
    var ms=W.querySelector('.gk-m i'); if(ms) ms.style.width=({vervangen:'92%',uitbreiden:'55%',advies:'18%'})[wat];
    go.textContent=wat==='advies'?'Stuur een foto voor advies':(wat==='vervangen'?'Vraag een vaste prijs voor vervangen aan':'Vraag een vaste prijs voor uitbreiden aan');
    go.href=base+'&gk_wat='+wat+'&gk_nu='+S.zek+'&uitslag='+encodeURIComponent('Groepenkast-check: '+T[0]+'. '+why.join('; '));
  }
  W.addEventListener('click',function(e){
    var b=e.target.closest('[data-gk-o]'); if(!b) return;
    var n=b.getAttribute('data-gk-o'), v=b.getAttribute('data-v');
    started=true;
    if(n==='plan'){S.plan[v]=!S.plan[v]; b.setAttribute('aria-pressed',S.plan[v]?'true':'false')}
    else {S[n]=v; q(n).forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')})}
    if(window.gtag) gtag('event','check_change',{check_name:'groepenkast',veld:n,waarde:v});
    draw();
  });
  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){svg.classList.add('in');io.disconnect()}},{threshold:.3});io.observe(svg)} else svg.classList.add('in');
  draw();
})();
