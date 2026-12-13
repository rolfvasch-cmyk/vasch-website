(function(){var R=document.querySelector('[data-tbc]');if(!R)return;
var P={};try{P=JSON.parse(R.getAttribute('data-prijzen')||'{}')}catch(e){}
var $=function(i){return document.getElementById(i)},f=R.querySelector('form'),nl=function(n){return Math.round(n).toLocaleString('nl-NL')},r10=function(n){return Math.round(n/10)*10};
function val(n){var x=f.querySelector('input[name='+n+']:checked');return x?x.value:''}
function calc(){var n=+$('tbc-pv').value,V=+$('tbc-v').value,dyn=val('c')==='dyn',fa=val('f'),nood=val('n')==='ja';
var O=n*360,direct=Math.min(O*.3,V*.35),sur=Math.max(0,O-direct),night=V*.55,need=0;
if(O>0)need=Math.min(sur/200,night/365*1.1);if(dyn)need=Math.max(need,night/365*.9);
var S=[5,10,15,20],size=0;if(need>0){size=20;for(var i=0;i<S.length;i++){if(S[i]>=need*.85){size=S[i];break}}}
var use=size*.9,cap=Math.min(use,Math.max(0,V-direct)/365),days=cap>0?Math.min(230,sur*.9/cap):0,st=cap*days,cyc=0,lo=0,hi=0;
if(size){lo=st*.2;hi=st*.25;if(dyn){cyc=Math.min(use,V*.65/365)*Math.max(0,330-days);lo+=cyc*.08;hi+=cyc*.14}}
$('tbc-pvo').textContent=n;$('tbc-pvh').textContent=n?'Ongeveer '+nl(O)+' kWh zonnestroom per jaar':'Geen zonnepanelen';
$('tbc-vo').textContent=nl(V)+' kWh';
var p0=O?Math.round(direct/O*100):0,p1=O?Math.min(95,Math.round((direct+st/.9)/O*100)):0;
$('tbc-b0').style.width=p0+'%';$('tbc-b1').style.width=p1+'%';$('tbc-p0').textContent=O?p0+'%':'–';$('tbc-p1').textContent=O?p1+'%':'–';
$('tbc-kwh').textContent=size||'–';
$('tbc-eur').textContent=size?'€ '+nl(r10(lo))+' – € '+nl(r10(hi)):'Weinig';
var pr=size&&P[String(size)];
if(pr){$('tbc-prijs').textContent='ca. € '+nl(pr);var a=Math.round(pr/hi),b=Math.round(pr/lo);$('tbc-tvt').textContent='gemiddelde marktprijs incl. installatie'+(hi>0?' · terugverdiend in ca. '+a+(b>a?'–'+b:'')+' jaar':'')}
else{$('tbc-prijs').textContent='Op aanvraag';$('tbc-tvt').textContent='vaste prijs vooraf, incl. installatie'}
var t;if(!size)t='Zonder zonnepanelen en zonder dynamisch contract levert een thuisbatterij weinig op. Overweeg eerst zonnepanelen of een dynamisch contract, of bel ons voor advies.';
else{t='Een batterij van ongeveer '+size+' kWh past bij uw situatie.';
if(fa==='3')t+=' Met uw 3-fase aansluiting adviseren wij een 3-fase hybride omvormer, bijvoorbeeld Sigenergy of Solis.';else if(fa==='1')t+=' Op een 1-fase aansluiting is een 1-fase systeem voldoende.';else t+=' Of u 1-fase of 3-fase heeft, kijken wij bij u in de meterkast na.';
if(nood)t+=' Voor noodstroom leggen wij een aparte noodstroomgroep aan, zodat de belangrijkste apparaten blijven werken bij een storing.';
if(dyn)t+=' Met uw dynamische contract laadt de batterij ook als stroom goedkoop is.'}
$('tbc-adv').textContent=t;
var u='Advies '+(size?size+' kWh':'geen batterij')+'; '+n+' panelen; '+V+' kWh/jaar; '+(dyn?'dynamisch':'vast/variabel')+'; fase '+fa+'; noodstroom '+(nood?'ja':'nee')+(size?'; besparing ca. €'+r10(lo)+'-'+r10(hi):'');
$('tbc-cta').href=$('tbc-cta').href.split('&uitslag=')[0]+'&uitslag='+encodeURIComponent(u)}
f.addEventListener('input',calc);f.addEventListener('change',calc);calc()})();
