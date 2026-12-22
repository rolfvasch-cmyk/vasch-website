(function(){var R=document.querySelector('[data-tbt]');if(!R)return;
var T=R.getAttribute('data-tbt'),PR={};try{PR=JSON.parse(R.getAttribute('data-prijs'))}catch(e){}
var f=R.querySelector('form'),$=function(i){return document.getElementById(i)},nl=function(n){return Math.round(n).toLocaleString('nl-NL')},eur=function(n){return(n<0?'− ':'')+'€ '+nl(Math.abs(n))},r10=function(n){return Math.round(n/10)*10};
function v(n){var x=f.querySelector('input[name='+n+']:checked');return x?x.value:''}
function sun(n,V,dpct,size){var O=n*360,direct=Math.min(O*dpct,V*.35),sur=Math.max(0,O-direct),night=Math.max(0,V-direct),use=size*.9,cap=Math.min(use,night/365),days=cap>0?Math.min(230,sur*.9/cap):0,st=cap*days,capD=Math.min(use,V*.65/365),arbDays=Math.max(0,330-days);return{O:O,direct:direct,sur:sur,night:night,use:use,st:st,days:days,arbK:capD*arbDays}}
function cta(u){var a=R.querySelector('[data-tbt-cta]');a.href=a.href.split('&uitslag=')[0]+'&uitslag='+encodeURIComponent(u)}
function bars(el,items){var mx=Math.max.apply(null,items.map(function(i){return Math.abs(i[1])}))||1;el.innerHTML=items.map(function(i){return'<div><span>'+i[0]+'</span><i><em class="'+(i[2]||'')+'" style="width:'+Math.max(2,Math.abs(i[1])/mx*100)+'%"></em></i><b>'+eur(i[1])+'</b></div>'}).join('')}
var last=null;
function terug(){var s=+v('s'),n=+$('t-pv').value,V=+$('t-v').value,dyn=v('c')==='dyn',net=+v('net'),g=+v('g'),p=.25;
if(last!==s){last=s;$('t-pr').value=PR[s]||6500}
var pr=+$('t-pr').value,m=sun(n,V,.3,s),yr=m.st*p-m.st/.9*net;
var hm=v('h'),hd=dyn&&hm!=='nee',hv=0;if(dyn&&!hd)yr+=m.arbK*.12;if(hd){var cp=s*.9;hv=hm==='actief'?(Math.max(0,365-m.days)*cp*1.5+m.days*cp*.8)*.2*.9+m.st*.04:Math.max(0,365-m.days)*cp*.15*.9+m.days*cp*.5*.12*.9+m.st*.04;yr+=hv}var hb=document.getElementById('t-hd');if(hb){hb.hidden=!hd;hb.textContent=hd?'waarvan ca. '+eur(r10(hv))+(hm==='actief'?' door actief handelen':' door slim handelen'):''}f.querySelectorAll('[data-hd]').forEach(function(e){e.hidden=!dyn});
$('t-pr-o').textContent='€ '+nl(pr);$('t-pv-o').textContent=n;$('t-v-o').textContent=nl(V)+' kWh';
var cum=[-pr],pay=null;for(var k=1;k<=15;k++){var sk=yr*Math.pow(.985,k-1)*Math.pow(1+g,k-1),c=cum[k-1]+sk;if(pay===null&&c>=0&&sk>0)pay=k-1+(-cum[k-1])/sk;cum.push(c)}
$('t-jr').textContent=pay===null?'15+':pay.toFixed(1).replace('.',',');
$('t-y1').textContent=eur(r10(yr));$('t-15').textContent=eur(r10(cum[15]));$('t-15s').textContent=cum[15]>=0?'na aftrek aanschaf':'nog niet terugverdiend';
var W=600,H=240,L=92,B=26,mn=Math.min(0,cum[0]),mx=Math.max(1,cum[15]),X=function(i){return L+(W-L-14)*i/15},Y=function(c){return 12+(H-12-B)*(mx-c)/(mx-mn)};
var d=cum.map(function(c,i){return(i?'L':'M')+X(i).toFixed(1)+' '+Y(c).toFixed(1)}).join(''),z=Y(0),o='';
o+='<line x1="'+L+'" x2="'+(W-14)+'" y1="'+z+'" y2="'+z+'" class="ax0"/>';
for(var i=0;i<=15;i+=5)o+='<text x="'+X(i)+'" y="'+(H-6)+'" text-anchor="'+(i==15?'end':i?'middle':'start')+'">'+(i?'jaar '+i:'start')+'</text>';
o+='<text x="'+(L-8)+'" y="'+(Y(mx)+4)+'" text-anchor="end">'+eur(r10(mx))+'</text><text x="'+(L-8)+'" y="'+(Y(mn)+4)+'" text-anchor="end">'+eur(r10(mn))+'</text>';
var ap=d+'L'+X(15)+' '+z+'L'+X(0)+' '+z+'Z';o+='<clipPath id="t-cp1"><rect x="0" y="0" width="'+W+'" height="'+z+'"/></clipPath><clipPath id="t-cp2"><rect x="0" y="'+z+'" width="'+W+'" height="'+(H-z)+'"/></clipPath><path d="'+ap+'" class="ar ap" clip-path="url(#t-cp1)"/><path d="'+ap+'" class="ar an" clip-path="url(#t-cp2)"/><path d="'+d+'" class="ln"/>';
if(pay!==null){var px=X(pay);o+='<circle cx="'+px+'" cy="'+z+'" r="7" class="pt"/><text x="'+px+'" y="'+(z-14)+'" text-anchor="middle" class="pl">'+pay.toFixed(1).replace('.',',')+' jaar</text>'}
$('t-ch').innerHTML=o;
$('t-adv').textContent=n?('Met '+n+' panelen slaat een batterij van '+s+' kWh ongeveer '+nl(m.st)+' kWh zonnestroom per jaar op'+(hd?(hm==='actief'?' en handelt hij daarnaast actief op de stroommarkt (EPEX en onbalans): meerdere keren per dag goedkoop laden en duur leveren.':' en handelt hij daarnaast slim op de EPEX-stroommarkt: laden als stroom goedkoop is, gebruiken als hij duur is.'):dyn?' en laadt hij daarnaast in goedkope uren.':'.')+' De prijs is een indicatie; de exacte prijs krijgt u in onze offerte.'):'Zonder zonnepanelen verdient een batterij alleen met een dynamisch contract iets op. Kies hierboven \'Dynamisch\'.';
cta('Terugverdientijd: '+s+' kWh, prijs €'+pr+', '+n+' panelen, '+V+' kWh, '+(dyn?'dynamisch'+(hd?' + '+(hm==='actief'?'actief':'slim')+' handelen':''):'vast')+', ca. '+(pay===null?'15+':pay.toFixed(1))+' jaar')}
function sald(){var n=+$('s-pv').value,V=+$('s-v').value,dp=+$('s-d').value/100,net=+v('net'),s=+v('s'),p=.25;
var O=n*360,direct=Math.min(O*dp,V),T=O-direct,I=V-direct;
var c26=I>=T?(I-T)*p:-(T-I)*.07,c27=I*p-T*net;
var m=sun(n,V,dp,s),st=Math.min(m.st,I),c27b=(I-st)*p-(T-st/.9)*net;
$('s-pv-o').textContent=n;$('s-pv-h').textContent='Ongeveer '+nl(O)+' kWh zonnestroom per jaar';$('s-v-o').textContent=nl(V)+' kWh';$('s-d-o').textContent=Math.round(dp*100)+'%';
$('s-extra').textContent=eur(r10(c27-c26));$('s-tl').textContent=nl(T)+' kWh';$('s-win').textContent=eur(r10(c27-c27b));
bars($('s-bars'),[['2026 met salderen',r10(c26),'a'],['2027 zonder batterij',r10(c27),'b'],['2027 met '+s+' kWh',r10(c27b),'c']]);
$('s-adv').textContent='U levert ongeveer '+nl(T)+' kWh per jaar terug. Tot en met 2026 telt die stroom volledig mee; vanaf 2027 levert hij netto nog maar '+(net*100).toLocaleString('nl-NL')+' cent per kWh op. Een batterij van '+s+' kWh slaat ongeveer '+nl(st)+' kWh daarvan op voor de avond.';
cta('Salderen: '+n+' panelen, '+V+' kWh, terug '+Math.round(T)+' kWh, extra ca. €'+r10(c27-c26)+'/jr, batterij '+s+' kWh wint ca. €'+r10(c27-c27b)+'/jr')}
var BASE=[.10,.09,.085,.08,.085,.10,.17,.23,.20,.13,.08,.05,.04,.045,.07,.12,.17,.22,.26,.25,.21,.17,.14,.12];
function dynam(){var s=+v('s'),n=+$('d-pv').value,V=+$('d-v').value,sp=+$('d-sp').value/100,p=.25,net=.015;
var m=sun(n,V,.3,s),sunC=m.days,arbK=m.arbK,sunS=m.st*p-m.st/.9*net,arb=arbK*sp,tot=sunS+arb,pr=PR[s]||6500;
$('d-pv-o').textContent=n;$('d-v-o').textContent=nl(V)+' kWh';$('d-sp-o').textContent=Math.round(sp*100)+' cent';
$('d-tot').textContent=eur(r10(tot));$('d-arb').textContent=eur(r10(arb));$('d-cyc').textContent='op ca. '+Math.round(Math.max(0,330-m.days))+' dagen per jaar';
var tv=tot>0?pr/tot:0;$('d-tvt').textContent=tot>0?('ca. '+(tv>25?'25+':tv.toFixed(1).replace('.',','))+' jaar'):'–';$('d-tvs').textContent='bij gemiddeld € '+nl(pr)+' incl. installatie';
bars($('d-bars'),[['Vast contract',r10(sunS),'b'],['Dynamisch contract',r10(tot),'c']]);
$('d-adv').textContent=(n?'Uw zonnestroom vult de batterij op ongeveer '+Math.round(sunC)+' dagen per jaar. Op de andere dagen laadt hij in goedkope uren.':'Zonder zonnepanelen verdient de batterij alleen aan prijsverschillen.')+' Met een prijsverschil van '+Math.round(sp*100)+' cent levert slim laden ongeveer '+eur(r10(arb))+' per jaar extra op.';
var W=600,H=220,L=40,B=26,mean=.14,pr2=BASE.map(function(x){return Math.max(-.02,mean+(x-mean)*sp/.21)}),mx=.45,mn=-.05,X=function(h){return L+(W-L-10)*h/23},Y=function(c){return 10+(H-10-B)*(mx-c)/(mx-mn)};
var srt=pr2.map(function(x,i){return[x,i]}).sort(function(a,b){return a[0]-b[0]}),lo=srt.slice(0,5).map(function(a){return a[1]}),hi=srt.slice(-5).map(function(a){return a[1]}),o='';
pr2.forEach(function(x,h){var c=lo.indexOf(h)>=0?'lo':hi.indexOf(h)>=0?'hi':'';o+='<rect x="'+(X(h)-9)+'" y="'+Y(x)+'" width="18" height="'+Math.max(1,Y(mn)-Y(x))+'" rx="3" class="'+c+'"/>'});
[0,6,12,18,23].forEach(function(h){o+='<text x="'+X(h)+'" y="'+(H-6)+'" text-anchor="middle">'+(h<10?'0':'')+h+':00</text>'});
[0,.1,.2,.3,.4].forEach(function(c){o+='<text x="'+(L-6)+'" y="'+(Y(c)+4)+'" text-anchor="end">€ '+c.toFixed(2).replace('.',',')+'</text>'});
var ch=$('d-ch');if(ch)ch.innerHTML=o;
cta('Dynamisch: '+s+' kWh, '+n+' panelen, '+V+' kWh, spread '+Math.round(sp*100)+' ct, besparing ca. €'+r10(tot)+'/jr')}
var run={'thuisbatterij-terugverdientijd-berekenen':terug,'salderen-stopt-berekenen':sald,'thuisbatterij-dynamisch-contract-berekenen':dynam}[T];
if(!run)return;var lv=R.querySelector('.tbt-live'),go=function(){run();var k=R.querySelector('.tbc-r .tbc-k'),b=R.querySelector('.tbc-big b'),sp=R.querySelector('.tbc-big span');if(lv&&k&&b)lv.innerHTML='<span>'+k.textContent+'</span><b>'+b.textContent+' '+(sp?sp.innerHTML.replace(/<br\s*\/?>/g,' '):'')+'</b>'};f.addEventListener('input',go);f.addEventListener('change',go);go()})();
