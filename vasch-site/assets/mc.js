/* Mini-checks: een bestaande lijst op de pagina wordt aanklikbaar, met een kort advies en een ingevulde aanvraag (22 dec 2026) */
(function(){
  var B=window.VB||'';
  var CFG={
    '3fase':{multi:1,hint:'Tik aan wat bij u past',dienst:'groepenkast',bron:'3-fase-check',
      res:function(n){return n===0?['Kies wat bij u past','Dan ziet u of 3-fase voor u verstandig kan zijn.']:
        n===1?['3-fase kan verstandig zijn','Niet elke woning heeft 3-fase nodig. Wij rekenen samen met u uit wat uw apparaten vragen, nu en straks.']:
        ['3-fase is voor u waarschijnlijk verstandig','Als er meerdere grote verbruikers tegelijk aan staan, geeft 3-fase meer ruimte. Het verzwaren vraagt u aan bij de netbeheerder, wij zorgen voor de rest.']},
      btn:'Advies aanvragen'},
    'nen':{multi:0,hint:'Kies uw type pand',dienst:'zakelijk',bron:'nen3140-check',
      res:function(n,sel){if(!n)return['Kies uw type pand','Dan ziet u wat een inspectie voor u betekent.'];
        var hi=/Werkplaats|Bouwplaats/i.test(sel[0]);
        return['NEN 3140 is ook voor uw pand bedoeld','Werkgevers moeten volgens de Arbowet zorgen voor een veilige werkplek. Een periodieke inspectie volgens NEN 3140 is de gangbare manier om dat aan te tonen.'+(hi?' Een werkplaats of bouwplaats vraagt meestal een kortere termijn dan een kantoor.':' De termijn hangt af van het risico; wij adviseren een termijn die bij uw pand past.')]},
      btn:'Inspectie aanvragen'},
    'wcd':{multi:1,hint:'Tik aan wat u wilt laten doen',dienst:'klein',bron:'stopcontacten-kiezer',
      res:function(n){return n?[n===1?'1 klus gekozen':n+' klussen gekozen','Stuur uw keuze mee met de aanvraag. Wij reageren meestal binnen 1 werkdag, met een vaste prijs vooraf.']:['Tik aan wat u wilt laten doen','Uw keuze gaat mee in de aanvraag.']},
      btn:'Offerte aanvragen'},
    'licht':{multi:1,hint:'Tik aan wat u wilt laten aanleggen',dienst:'verlichting',bron:'verlichting-kiezer',
      res:function(n){return n?[n===1?'1 onderdeel gekozen':n+' onderdelen gekozen','Stuur uw keuze mee met de aanvraag. Wij adviseren over plaatsing en lichtkleur, met een vaste prijs vooraf.']:['Tik aan wat u wilt laten aanleggen','Uw keuze gaat mee in de aanvraag.']},
      btn:'Offerte aanvragen'}
  };
  [].forEach.call(document.querySelectorAll('ul[data-mc]'),function(ul){
    var c=CFG[ul.getAttribute('data-mc')];if(!c)return;
    ul.classList.add('mc-l');ul.setAttribute('role',c.multi?'group':'radiogroup');
    var hint=document.createElement('p');hint.className='mc-h';hint.textContent=c.hint;ul.parentNode.insertBefore(hint,ul);
    var lis=[].slice.call(ul.children);
    lis.forEach(function(li){var b=document.createElement('button');b.type='button';b.className='mc-o';b.setAttribute(c.multi?'aria-pressed':'aria-checked','false');if(!c.multi)b.setAttribute('role','radio');
      while(li.firstChild)b.appendChild(li.firstChild);li.appendChild(b);
      b.addEventListener('click',function(){if(!c.multi)lis.forEach(function(x){var o=x.firstChild;o.setAttribute('aria-checked','false');x.classList.remove('on')});
        var on=!li.classList.contains('on')||!c.multi;li.classList.toggle('on',on);b.setAttribute(c.multi?'aria-pressed':'aria-checked',on?'true':'false');upd();
        if(window.gtag)gtag('event','mini_check',{check:c.bron})})});
    var box=document.createElement('div');box.className='mc-r';box.setAttribute('aria-live','polite');
    box.innerHTML='<b></b><p></p><a class="btn btn-cta" href="#"></a>';ul.parentNode.insertBefore(box,ul.nextSibling);
    function upd(){var sel=lis.filter(function(x){return x.classList.contains('on')}).map(function(x){return x.textContent.trim()});
      var r=c.res(sel.length,sel);box.querySelector('b').textContent=r[0];box.querySelector('p').textContent=r[1];
      var a=box.querySelector('a');a.textContent=c.btn;box.classList.toggle('on',sel.length>0);
      a.href=B+'/offerte/?dienst='+c.dienst+'&bron='+c.bron+(sel.length?'&vraag='+encodeURIComponent(sel.join('; '))+'&uitslag='+encodeURIComponent(r[0]+': '+sel.join('; ')):'')}
    upd();
  });
})();
