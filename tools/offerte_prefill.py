# Offerteformulier: samengestelde thuisbatterij zichtbaar + velden vooraf ingevuld (wens Rolf 13 dec). Idempotent.
import os,re
A=os.path.join(os.path.dirname(__file__),'..','vasch-site','assets')
f=os.path.join(A,'offerte.js');s=open(f,encoding='utf-8').read()
anchor="  var r=pre&&f.querySelector('input[name=dienst][value=\"'+pre+'\"]');\n  if(r){r.checked=true;apply();show(2)}else{apply();show(1)}"
add=r'''
  /* thuisbatterij-samensteller: samenstelling tonen en velden invullen (of-cfg) */
  (function(){var u=q.get('uitslag')||'';if(!/thuisbatterij/i.test(u))return;var cfg=u.replace(/^[^:]*:\s*/,'');
    var dz=f.querySelector('input[name=dz_wat][value=batterij]');if(dz){dz.checked=true;try{dz.dispatchEvent(new Event('change',{bubbles:true}))}catch(e){}
      var fs=q.get('fase');if(fs){var p=dz;while(p&&!p.querySelector('input[name=fase]'))p=p.parentElement;var fr=p&&p.querySelector('input[name=fase][value="'+fs+'"]');if(fr){fr.checked=true;try{fr.dispatchEvent(new Event('change',{bubbles:true}))}catch(e){}}}}
    var ta=f.querySelector('textarea[name=omschrijving]');if(ta&&!ta.value)ta.value='Mijn samengestelde thuisbatterij: '+cfg;
    var box=document.createElement('div');box.className='of-cfg';box.innerHTML='<span class="of-cfg-i" aria-hidden="true"></span><div><b>Uw samengestelde thuisbatterij</b><p></p><a href="'+(window.VB||'')+'/thuisbatterij/#samenstellen">Aanpassen</a></div>';
    box.querySelector('p').textContent=cfg;f.parentNode.insertBefore(box,f)})();'''
if 'of-cfg' not in s:
    assert anchor in s;s=s.replace(anchor,anchor+add,1);open(f,'w',encoding='utf-8').write(s);print('offerte.js +prefill')
css=os.path.join(A,'style.css');t=open(css,encoding='utf-8').read()
if '/* ofcfg */' not in t:
    open(css,'a',encoding='utf-8').write('\n/* ofcfg */.of-cfg{display:flex;gap:14px;align-items:flex-start;margin:0 0 18px;padding:16px 18px;border-radius:16px;background:#edf7f3;border:1px solid #cfe6dc}.of-cfg-i{flex:none;width:40px;height:40px;border-radius:12px;background:#0b3d2c url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 24 24\' fill=\'none\' stroke=\'%23ffb800\' stroke-width=\'2\'%3E%3Crect x=\'6\' y=\'4\' width=\'12\' height=\'17\' rx=\'2\'/%3E%3Cpath d=\'M10 2h4M9 10h6M9 14h6\'/%3E%3C/svg%3E") center/22px no-repeat}.of-cfg b{display:block}.of-cfg p{margin:4px 0 6px;font-size:14.5px}.of-cfg a{font-weight:700;font-size:14px}\n')
print('ok')
