(function(){var R=document.querySelector('[data-elt]');if(!R)return;var T=R.getAttribute('data-elt'),f=R.querySelector('form'),$=function(i){return document.getElementById(i)},nl=function(n,d){return n.toLocaleString('nl-NL',{minimumFractionDigits:d||0,maximumFractionDigits:d||0})};
function cta(u){var a=R.querySelector('[data-tbt-cta]');a.href=a.href.split('&uitslag=')[0]+'&uitslag='+encodeURIComponent(u)}
function amp(){var W=Math.max(0,+$('a-w').value||0),fz=(f.querySelector('input[name=f]:checked')||{}).value||'1',h=+$('a-h').value,p=+$('a-p').value/100;
var A=fz==='3'?W/(Math.sqrt(3)*400):W/230,kwh=W/1000,uur=kwh*p,jr=uur*h*365;
$('a-w-o').textContent=nl(W)+' W';$('a-h-o').textContent=(h<1?nl(h*60)+' min':nl(h,h%1?2:0)+' uur');$('a-p-o').textContent='€ '+nl(p,2);
$('a-amp').textContent=nl(A,1);$('a-uur').textContent='€ '+nl(uur,2);$('a-kwh').textContent=nl(kwh,kwh<10?2:1)+' kWh per uur';$('a-jr').textContent='€ '+nl(Math.round(jr/5)*5);$('a-jrs').textContent='bij '+$('a-h-o').textContent+' per dag';
var g;if(fz==='3')g=A<=16?'Past op een 3-fase groep van 3x16 ampère.':A<=25?'Vraagt een zwaardere 3-fase groep, bijvoorbeeld 3x25 ampère.':'Dit is meer dan een gewone woningaansluiting levert.';
else g=A<=10?'Kan op een gewone groep, als er niet te veel andere zware apparaten op staan.':A<=16?'Hoort op een eigen groep van 16 ampère.':A<=20?'Vraagt een eigen groep van 20 ampère.':'Dit is te veel voor één groep op 230 volt: verdelen over 2 of 3 fasen.';
$('a-adv').textContent=g;$('a-f').textContent=fz==='3'?'Berekening: '+nl(W)+' W ÷ (1,73 × 400 V) = '+nl(A,1)+' A per fase':'Berekening: '+nl(W)+' W ÷ 230 V = '+nl(A,1)+' A';
cta('Ampère: '+W+' W, '+(fz==='3'?'3-fase':'1-fase')+', '+nl(A,1)+' A')}
var APP={ind:2,oven:1,combi:1,vaat:1,was:1,droog:1,kwk:1,boiler:1,wp:1,airco:1,lp:1,pv:1,bat:1,vv:1,tuin:1},NM={ind:'Inductie',oven:'Oven',combi:'Combimagnetron',vaat:'Vaatwasser',was:'Wasmachine',droog:'Droger',kwk:'Kokendwaterkraan',boiler:'Boiler',wp:'Warmtepomp',airco:'Airco',lp:'Laadpaal',pv:'Zonnepanelen',bat:'Thuisbatterij',vv:'Vloerverwarming',tuin:'Tuin of schuur'};
function grp(){var m=+$('g-m').value,sel=[].slice.call(f.querySelectorAll('input[name=app]:checked')).map(function(x){return x.value});
var alg=Math.max(4,Math.ceil(m/30)+1),ded=sel.reduce(function(s,k){return s+APP[k]},0),tot=alg+ded,res=Math.max(2,Math.ceil(tot*.2)),kast=tot+res;
var drie=sel.indexOf('ind')>=0&&(sel.indexOf('wp')>=0||sel.indexOf('lp')>=0)||sel.indexOf('lp')>=0||(sel.indexOf('wp')>=0&&sel.indexOf('pv')>=0);
$('g-m-o').textContent=m+' m²';$('g-tot').textContent=tot;$('g-kast').textContent=kast+' groepen';$('g-fase').textContent=drie?'3x25A':(sel.indexOf('ind')>=0?'3x25A':'1-fase kan');$('g-fs').textContent=drie||sel.indexOf('ind')>=0?'advies, aanvragen bij de netbeheerder':'zolang er geen zware apparaten bijkomen';
var b=$('g-bars'),mx=Math.max(alg,ded,1);b.innerHTML='<div><span>Licht en stopcontacten</span><i><em class="b" style="width:'+alg/mx*100+'%"></em></i><b>'+alg+'</b></div><div><span>Eigen groepen apparaten</span><i><em class="c" style="width:'+Math.max(2,ded/mx*100)+'%"></em></i><b>'+ded+'</b></div><div><span>Reserve</span><i><em style="width:'+res/mx*100+'%"></em></i><b>'+res+'</b></div>';
$('g-adv').textContent=(sel.length?'Eigen groepen voor: '+sel.map(function(k){return NM[k]+(APP[k]>1?' ('+APP[k]+')':'')}).join(', ')+'. ':'')+'Met aardlekautomaten heeft elke groep zijn eigen aardlekbeveiliging; met aardlekschakelaars zijn er minimaal '+Math.ceil(tot/4)+' nodig (maximaal 4 groepen per schakelaar).';
cta('Groepen: '+m+' m2, '+sel.join('+')+' -> '+tot+' groepen, kast '+kast)}
var run={'ampere-berekenen':amp,'groepen-berekenen':grp}[T];if(!run)return;
if(T==='ampere-berekenen')f.addEventListener('change',function(e){if(e.target.name==='pre'){$('a-w').value=e.target.value}});
var lv=R.querySelector('.tbt-live'),go=function(){run();var k=R.querySelector('.tbc-r .tbc-k'),b=R.querySelector('.tbc-big b'),sp=R.querySelector('.tbc-big span');if(lv&&k&&b)lv.innerHTML='<span>'+k.textContent+'</span><b>'+b.textContent+' '+(sp?sp.innerHTML.replace(/<br\s*\/?>/g,' '):'')+'</b>'};
f.addEventListener('input',function(e){if(e.target.id==='a-w'){var c=f.querySelector('input[name=pre]:checked');if(c)c.checked=false}go()});f.addEventListener('change',go);go()})();
