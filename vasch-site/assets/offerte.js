/* Offerteformulier in 4 stappen, met eigen vragen per dienst */
(function(){
  var f=document.getElementById('offerteform'); if(!f) return;
  var steps=[].slice.call(f.querySelectorAll('.of-s')), cur=1, prev=document.getElementById('ofprev'), next=document.getElementById('ofnext'),
      send=document.getElementById('ofsend'), err=document.getElementById('oferr'), bar=document.getElementById('ofbar'), stl=document.getElementById('ofstl'),
      pr=[].slice.call(f.querySelectorAll('.of2-pr li')), NAMES=JSON.parse(document.getElementById('ofnames').textContent),
      titles=['uw aanvraag','situatie','gegevens','versturen'];
  var ZK=document.body.classList.contains('zk');if(ZK){var fm=f.querySelector('[name=formulier]');if(fm)fm.value='Zakelijke aanvraag'}
  function tname(){var r=f.querySelector('input[name=dienst]:checked');if(!r)return '';var b=r.closest('.of-tile');b=b&&b.querySelector('b');return ZK&&b?b.textContent:(NAMES[r.value]||'')}
  function dienst(){var r=f.querySelector('input[name=dienst]:checked');return r?r.value:''}
  function visible(el){return !el.closest('[hidden]')}
  function apply(){
    var d=dienst();
    f.querySelectorAll('[data-for]').forEach(function(q){var on=q.dataset.for.split(' ').indexOf(d)>-1&&!(ZK&&q.classList.contains('oq-pt'));q.hidden=!on;q.querySelectorAll('input,select,textarea').forEach(function(i){i.disabled=!on})});
    document.getElementById('ofspoed').hidden=d!=='storing';
    var aann=(f.querySelector('input[name=rn_rol]:checked')||{}).value==='aannemer';
    f.querySelector('.of-bedrijf').hidden=!(d==='zakelijk'||aann||ZK);
    var n=tname(); document.getElementById('ofdn').textContent=n; f.querySelectorAll('.ofdn2').forEach(function(e){e.textContent=n});
  }
  function show(n){
    if(window.vaschTel)vaschTel('offerte_stap_'+n);
    cur=n; steps.forEach(function(s){s.hidden=+s.dataset.s!==n});
    pr.forEach(function(li){var s=+li.dataset.s;li.className=s<n?'done':(s===n?'on':'')});
    bar.style.width=(n/4*100)+'%'; stl.textContent='Stap '+n+' van 4: '+titles[n-1];
    prev.hidden=n===1; next.hidden=n===4; send.hidden=n!==4; err.textContent='';
    if(n===4)summary();
    bewaar&&setTimeout(bewaar,0);
    var top=f.getBoundingClientRect().top+scrollY-110; if(scrollY>top+10)scrollTo({top:top,behavior:'smooth'});
    var lg=steps[n-1].querySelector('legend'); if(lg){lg.tabIndex=-1;lg.focus({preventScroll:true})}
  }
  function bad(el,on){el.classList.toggle('bad',on)}
  function valid(n){
    var s=steps[n-1], ok=true;
    if(n===1){if(!dienst()){ok=false;err.textContent='Kies waarvoor u een offerte wilt.'}return ok}
    s.querySelectorAll('fieldset[data-req]').forEach(function(fs){if(!visible(fs))return;var has=!!fs.querySelector('input:checked');bad(fs,!has);if(!has)ok=false});
    s.querySelectorAll('input[required],select[required]').forEach(function(i){
      if(i.disabled||!visible(i))return;
      var v=i.value.trim(), good=!!v;
      if(i.type==='checkbox')good=i.checked;
      if(i.type==='email')good=/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(v);
      if(i.type==='tel')good=(v.replace(/\D/g,'').length>=10);
      if(i.name==='postcode')good=/^[1-9]\d{3}\s?[A-Za-z]{2}$/.test(v);
      bad(i.type==='checkbox'?i.closest('.of-ok'):i,!good); if(!good)ok=false;
    });
    if(n===3){var em=f.email,tl=f.telefoon,ev=em.value.trim(),tv=tl.value.trim(),eg=/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(ev),tg=tv.replace(/\D/g,'').length>=10;
      if(!eg&&!tg){ok=false;bad(em,!!ev||!tv);bad(tl,!!tv||!ev);if(!ev&&!tv){bad(em,true);bad(tl,true)}}else{bad(em,!!ev&&!eg);bad(tl,!!tv&&!tg);if((ev&&!eg)||(tv&&!tg))ok=false}}
    if(!ok)err.textContent=n===3&&!f.naam.classList.contains('bad')?'Vul een geldig telefoonnummer of e-mailadres in.':'Vul de gemarkeerde velden in.';
    var fl=f.querySelector('.bad'); if(!ok&&fl&&fl.scrollIntoView)fl.scrollIntoView({block:'center',behavior:'smooth'});
    return ok;
  }
  f.addEventListener('change',function(e){
    var t=e.target, q=t.closest('.bad'); q&&q.classList.remove('bad'); t.classList.remove('bad'); err.textContent='';
    if(t.name==='dienst'){if(t.dataset.sub){var so=f.querySelector('input[name=zk_wat][value="'+t.dataset.sub+'"]');if(so)so.checked=true}apply();if(cur===1)setTimeout(function(){show(2)},220)}
    if(t.name==='rn_rol')apply();
    if(t.type==='file')files(t);
  });
  next.addEventListener('click',function(){if(valid(cur))show(cur+1)});
  prev.addEventListener('click',function(){show(cur-1)});
  f.addEventListener('click',function(e){var b=e.target.closest('[data-go]');if(b){e.preventDefault();show(+b.dataset.go)}});

  /* foto's */
  function files(inp){
    var all=[].concat.apply([],[].map.call(f.querySelectorAll('input[type=file]:not(:disabled)'),function(i){return [].slice.call(i.files)})),
        size=all.reduce(function(a,x){return a+x.size},0), lab=inp.closest('.of-ph');
    lab.querySelector('em').textContent=inp.files.length?(inp.files.length===1?inp.files[0].name:inp.files.length+' bestanden'):'';
    lab.classList.toggle('has',inp.files.length>0);
    var big=all.filter(function(x){return !SH.test(x.type)}).reduce(function(a,x){return a+x.size},0);
    if(all.length>10||big>10*1024*1024||size>80*1024*1024){err.textContent='Maximaal 10 foto\'s. PDF-bestanden samen maximaal 10 MB.';inp.value='';lab.querySelector('em').textContent='';lab.classList.remove('has')}else err.textContent=''
  }
  /* grote foto's verkleinen voor het versturen (telefoonfoto's zijn vaak 4 tot 6 MB) */
  var SH=/^image\/(jpeg|png|webp)$/;
  function one(x){
    if(!SH.test(x.type)||x.size<900*1024||!window.createImageBitmap||!HTMLCanvasElement.prototype.toBlob)return Promise.resolve(x);
    return createImageBitmap(x).then(function(im){var m=2000,r=Math.min(1,m/Math.max(im.width,im.height)),c=document.createElement('canvas');
      c.width=Math.round(im.width*r);c.height=Math.round(im.height*r);c.getContext('2d').drawImage(im,0,0,c.width,c.height);
      return new Promise(function(ok){c.toBlob(function(b){ok(b&&b.size<x.size?new File([b],x.name.replace(/\.\w+$/,'')+'.jpg',{type:'image/jpeg'}):x)},'image/jpeg',.82)})}).catch(function(){return x})}
  function shrink(fd){var out=new FormData(),job=[];
    fd.forEach(function(v,k){job.push(v instanceof File&&v.size?one(v).then(function(n){return [k,n]}):Promise.resolve([k,v]))});
    return Promise.all(job).then(function(l){l.forEach(function(e){e[1] instanceof File?out.append(e[0],e[1],e[1].name):out.append(e[0],e[1])});return out})}

  /* overzicht */
  function summary(){
    var fd=new FormData(f), box=document.getElementById('ofsum'), html='';
    function lbl(name){var i=f.querySelector('[name="'+name+'"]:not(:disabled)');if(!i)return name;var fs=i.closest('fieldset.oq');if(fs)return fs.querySelector('legend').textContent;var l=i.closest('label');return l?l.childNodes[0].textContent.trim():name}
    function txt(name,v){var i=f.querySelector('[name="'+name+'"][value="'+CSS.escape(v)+'"]');return i&&i.nextElementSibling?i.nextElementSibling.textContent:v}
    var vals={}, order=[];
    fd.forEach(function(v,k){if(v instanceof File||!String(v).trim()||/^(dienst|akkoord|website|bron|uitslag|formulier|overzicht|herkomst)$/.test(k))return;var t=(f.querySelector('[name="'+k+'"]')||{}).type;var s=(t==='radio'||t==='checkbox')?txt(k,v):v;if(!vals[k]){vals[k]=[];order.push(k)}vals[k].push(s)});
    var adr=['straat','huisnummer','toevoeging','postcode','plaats'], geg=['naam','bedrijf','email','telefoon','gevonden'];
    function block(title,go,keys){var rows=keys.filter(function(k){return vals[k]}).map(function(k){return '<dt>'+esc(lbl(k))+'</dt><dd>'+esc(vals[k].join(', '))+'</dd>'}).join('');return '<div class="of2-sb"><div class="of2-sh"><b>'+title+'</b><button type="button" class="of2-edit" data-go="'+go+'">Wijzigen</button></div><dl>'+rows+'</dl></div>'}
    var sit=order.filter(function(k){return adr.indexOf(k)<0&&geg.indexOf(k)<0});
    var nf=[].reduce.call(f.querySelectorAll('input[type=file]:not(:disabled)'),function(a,i){return a+i.files.length},0);
    html+='<div class="of2-sb"><div class="of2-sh"><b>Aanvraag</b><button type="button" class="of2-edit" data-go="1">Wijzigen</button></div><dl><dt>Dienst</dt><dd>'+esc(tname())+'</dd></dl></div>';
    html+=block('Situatie',2,sit).replace('</dl>',nf?'<dt>Foto\'s</dt><dd>'+nf+' toegevoegd</dd></dl>':'</dl>');
    var a=vals; var line=[a.straat,a.huisnummer&&(a.huisnummer+(a.toevoeging?' '+a.toevoeging:''))].filter(Boolean).join(' ')+', '+[a.postcode,a.plaats].filter(Boolean).join(' ');
    html+='<div class="of2-sb"><div class="of2-sh"><b>Adres</b><button type="button" class="of2-edit" data-go="2">Wijzigen</button></div><dl><dt>Adres</dt><dd>'+esc(line)+'</dd></dl></div>';
    html+=block('Contactgegevens',3,geg);
    box.innerHTML=html;
    var rows=[['Dienst',tname()]];sit.forEach(function(k){rows.push([lbl(k),vals[k].join(', ')])});rows.push(['Adres',line]);geg.forEach(function(k){if(vals[k])rows.push([lbl(k),vals[k].join(', ')])});
    var ov=f.querySelector('[name=overzicht]');if(!ov){ov=document.createElement('input');ov.type='hidden';ov.name='overzicht';f.appendChild(ov)}ov.value=JSON.stringify(rows);
  }
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}

  /* onthouden: antwoorden 7 dagen op dit apparaat bewaren */
  var MK='vasch_of';
  function bewaar(){try{var o={t:Date.now(),v:{}};f.querySelectorAll('input,select,textarea').forEach(function(i){if(!i.name||i.type==='file'||i.type==='hidden'||/^(website)$/.test(i.name))return;if(i.type==='radio'||i.type==='checkbox'){if(i.checked)(o.v[i.name]=o.v[i.name]||[]).push(i.value)}else if(i.value)o.v[i.name]=[i.value]});o.s=cur;localStorage.setItem(MK,JSON.stringify(o))}catch(e){}}
  function herstel(){try{var o=JSON.parse(localStorage.getItem(MK)||'null');if(!o||Date.now()-o.t>6048e5){localStorage.removeItem(MK);return 0}
    Object.keys(o.v).forEach(function(k){f.querySelectorAll('[name="'+k.replace(/"/g,'')+'"]').forEach(function(i){if(i.type==='file'||i.type==='hidden')return;if(i.type==='radio'||i.type==='checkbox')i.checked=o.v[k].indexOf(i.value)>-1;else if(!i.value)i.value=o.v[k][0]})});return o.s||1}catch(e){return 0}}
  f.addEventListener('input',bewaar);f.addEventListener('change',bewaar);
  /* versturen */
  f.addEventListener('submit',function(e){
    e.preventDefault();
    if(!valid(4))return;
    function done(){
      try{localStorage.removeItem(MK)}catch(e){}
      if(window.vaschTel)vaschTel('aanvraag_offerte');
      if(window.gtag)gtag('event','generate_lead',{form_name:'Offerte',bron:((document.getElementById('ofbron')||{}).value||'direct'),dienst:((document.querySelector('input[name=dienst]:checked')||{}).value||'')});if(window.vaschConv)vaschConv('generate_lead');
      try{sessionStorage.setItem('vasch_naam',f.naam.value||'');sessionStorage.setItem('vasch_dienst',dienst()||'');var ovi=f.querySelector('[name=overzicht]');sessionStorage.setItem('vasch_ov',ovi?ovi.value:'');var nf=0;f.querySelectorAll('input[type=file]').forEach(function(x){nf+=x.files?x.files.length:0});sessionStorage.setItem('vasch_fotos',String(nf))}catch(e){}
      if(!f.dataset.nobedankt){location.href=(window.VB||'')+'/bedankt/';return}
      var naam=(f.naam.value||'').split(' ')[0];
      f.innerHTML='<div class="of-done"><span class="of-done-i">✓</span><h2>Bedankt'+(naam?', '+esc(naam):'')+'</h2><p>Wij hebben uw aanvraag ontvangen en nemen meestal binnen 1 werkdag contact met u op.</p><p>Heeft u een storing met spoed? Bel dan direct <a href="tel:+31332022455">033 202 24 55</a>.</p><a class="btn btn-dark" href="'+(window.VB||'')+'/">Terug naar de homepage</a></div>';
      scrollTo({top:f.getBoundingClientRect().top+scrollY-120,behavior:'smooth'});
    }
    if(f.website.value){done();return}
    var ep=f.dataset.endpoint;
    if(!ep){done();return} 
    send.disabled=true; send.textContent='Versturen…';
    shrink(new FormData(f)).then(function(fd){return fetch(ep,{method:'POST',body:fd})}).then(function(r){if(!r.ok)throw 0;return r.json().catch(function(){return {}})}).then(function(j){try{if(j&&j.nr)sessionStorage.setItem('vasch_nr',j.nr)}catch(e){}done()}).catch(function(){
      send.disabled=false; send.textContent='Aanvraag versturen';
      err.innerHTML='Versturen lukte niet. Probeer het opnieuw of bel <a href="tel:+31332022455">033 202 24 55</a>.';
    });
  });

  /* adres automatisch aanvullen via PDOK Locatieserver */
  (function(){
    var pc=document.getElementById('ofpc'),hn=document.getElementById('ofhn'),tv=document.getElementById('oftv'),st=document.getElementById('ofstr'),pl=document.getElementById('ofpl'),msg=document.getElementById('ofadrst'),box=document.getElementById('ofadr'),t,last='';
    if(!pc)return;
    function say(x,c){msg.textContent=x;box.className='of-adr'+(c?' '+c:'')}
    function look(){
      var p=pc.value.toUpperCase().replace(/\s/g,''),h=(hn.value.match(/\d+/)||[''])[0],x=tv.value.trim();
      if(p.length>=6&&!/^[1-9]\d{3}[A-Z]{2}$/.test(p)){pc.classList.add('bad');say('Deze postcode klopt niet. Gebruik 4 cijfers en 2 letters, bijvoorbeeld 3824 ND.','err');return}
      pc.classList.remove('bad');
      if(!/^[1-9]\d{3}[A-Z]{2}$/.test(p)||!h)return;
      pc.value=p.slice(0,4)+' '+p.slice(4);
      var key=p+h+x; if(key===last)return; last=key; say('Adres controleren…','busy');
      var q='postcode:'+p+' AND huisnummer:'+h+(x?' AND (huisletter:'+x+' OR huisnummertoevoeging:'+x+')':'');
      fetch('https://api.pdok.nl/bzk/locatieserver/search/v3_1/free?fq=type:adres&rows=1&fl=straatnaam,woonplaatsnaam,weergavenaam&q='+encodeURIComponent(q))
       .then(function(r){return r.json()}).then(function(d){
         var a=d.response&&d.response.docs[0];
         if(!a){say('Wij vinden dit adres niet. Controleer postcode en huisnummer, of vul straat en plaats zelf in.','err');return}
         st.value=a.straatnaam;pl.value=a.woonplaatsnaam;st.classList.remove('bad');pl.classList.remove('bad');
         say('✓ '+a.weergavenaam,'ok');
       }).catch(function(){say('Automatisch aanvullen lukt nu niet. Vul straat en plaats zelf in.','')});
    }
    [pc,hn,tv].forEach(function(i){i.addEventListener('input',function(){clearTimeout(t);t=setTimeout(look,350)})});
    pc.addEventListener('blur',look);
  })();

  /* korte formulieren (thuisbatterij): postcode en huisnummer via sessionStorage, niet via de URL */
  try{var vp=JSON.parse(sessionStorage.getItem('vaschPre')||'null');if(vp){sessionStorage.removeItem('vaschPre');setTimeout(function(){[['ofpc',vp.postcode],['ofhn',vp.huisnummer]].forEach(function(x){var el=document.getElementById(x[0]);if(el&&x[1]&&!el.value){el.value=x[1];try{el.dispatchEvent(new Event('input',{bubbles:true}))}catch(e){}}});var pc=document.getElementById('ofpc');if(pc)try{pc.dispatchEvent(new Event('blur'))}catch(e){}},50)}}catch(e){}
  /* voorinvullen via de URL */
  var q=new URLSearchParams(location.search), map={kookgroep:'kookgroep',keuken:'keuken',groepenkast:'groepenkast',storing:'storing',zakelijk:'zakelijk',duurzaam:'duurzaam',klein:'elektra',verlichting:'elektra',installatie:'renovatie',anders:'elektra'},
      pre=map[q.get('dienst')]||q.get('dienst')||(q.get('type')==='storing'?'storing':'')||(/meterkast/.test(q.get('bron')||'')?'groepenkast':'');
  if(q.get('bron'))document.getElementById('ofbron').value=q.get('bron'); if(q.get('uitslag'))document.getElementById('ofuitslag').value=q.get('uitslag');
  if(q.get('vraag')){var ta=f.querySelector('textarea[name=omschrijving]');if(ta)ta.value='Mijn vraag: '+q.get('vraag')}
  var r=pre&&f.querySelector('input[name=dienst][value="'+pre+'"]');
  var hs=(!pre&&!q.get('bron'))?herstel():0;
  if(r){r.checked=true;apply();show(2)}else if(hs&&dienst()){apply();show(Math.min(hs,3));var nb=document.createElement('p');nb.className='of-terug';nb.innerHTML='Welkom terug, uw eerdere antwoorden staan er nog. <button type="button">Opnieuw beginnen</button>';nb.querySelector('button').onclick=function(){try{localStorage.removeItem(MK)}catch(e){}f.reset();nb.remove();apply();show(1)};f.insertBefore(nb,document.getElementById('ofstl'))}else{apply();show(1)}
  /* antwoorden uit een check overnemen, bijv. ?kk_werk=slopen,elektra&fase=3 */
  q.forEach(function(v,k){if(!v||/^(dienst|bron|uitslag|vraag|type|start|formulier|website|akkoord)$/.test(k))return;
    var els=[].slice.call(f.querySelectorAll('[name="'+k.replace(/"/g,'')+'"]:not(:disabled)'));if(!els.length)return;
    if(els[0].type==='radio'||els[0].type==='checkbox'){var vs=v.split(',');els.forEach(function(i){if(vs.indexOf(i.value)>-1&&!i.checked){i.checked=true;try{i.dispatchEvent(new Event('change',{bubbles:true}))}catch(e){}}})}
    else if(els[0].type!=='file'&&els[0].type!=='hidden'&&!els[0].value)els[0].value=v});
  (function(){var b=q.get('bron')||'',u=q.get('uitslag')||'',C={'keuken-check':['Uw keuken-check','/keuken-check/'],'meterkast-check':['Uw meterkast-check','/meterkast-check/']}[b];if(!C||!u)return;
    var box=document.createElement('div');box.className='of-cfg';box.innerHTML='<span class="of-cfg-i" aria-hidden="true"></span><div><b></b><p></p><small>Uw antwoorden staan hieronder al ingevuld. Controleer ze en vul aan wat nog ontbreekt.</small> <a href="'+(window.VB||'')+C[1]+'">Opnieuw doen</a></div>';
    box.querySelector('b').textContent=C[0];var L=u.split(/;\s*/),P=box.querySelector('p');P.textContent=L.length>1&&b==='meterkast-check'?L.shift():'';
    var ul=document.createElement('ul');ul.className='of-cfg-l';(P.textContent?L:u.split(/;\s*/)).forEach(function(t){if(!t)return;var li=document.createElement('li');li.textContent=t;ul.appendChild(li)});P.after(ul);if(!P.textContent)P.remove();
    f.parentNode.insertBefore(box,f)})();
  /* thuisbatterij-samensteller: samenstelling tonen en velden invullen (of-cfg) */
  (function(){var u=q.get('uitslag')||'';if(!/thuisbatterij/i.test(u))return;var cfg=u.replace(/^[^:]*:\s*/,'');
    var dz=f.querySelector('input[name=dz_wat][value=batterij]');if(dz){dz.checked=true;try{dz.dispatchEvent(new Event('change',{bubbles:true}))}catch(e){}
      var fs=q.get('fase');if(fs){var p=dz;while(p&&!p.querySelector('input[name=fase]'))p=p.parentElement;var fr=p&&p.querySelector('input[name=fase][value="'+fs+'"]');if(fr){fr.checked=true;try{fr.dispatchEvent(new Event('change',{bubbles:true}))}catch(e){}}}}
    var ta=f.querySelector('textarea[name=omschrijving]');if(ta&&!ta.value)ta.value='Mijn samengestelde thuisbatterij: '+cfg;
    var box=document.createElement('div');box.className='of-cfg';box.innerHTML='<span class="of-cfg-i" aria-hidden="true"></span><div><b>Uw samengestelde thuisbatterij</b><p></p><a href="'+(window.VB||'')+'/thuisbatterij-keuzehulp/#samenstellen">Aanpassen</a></div>';
    box.querySelector('p').textContent=cfg;f.parentNode.insertBefore(box,f)})();
})();
