# Meterkast-check: kleine meter + 1 zekering bij 1-fase, nieuwe vraag over de huisaansluitkast (dicht / zekeringen / automaat)
import os, re
R = os.path.dirname(os.path.abspath(__file__)) + '/../vasch-site'
H = R + '/content/meterkast-check.html'; J = R + '/assets/keuzehulp.js'; C = R + '/assets/style.css'
s = open(H).read()
def rep(a, b):
    global s
    assert a in s, a[:90]; s = s.replace(a, b, 1)
if 'data-key="hak"' not in s:
    # kabels achter de meter leggen en verlengen
    a = s.index('<g fill="none" stroke-linecap="round"><path d="M888 792V862"'); b = s.index('<g id="gkwrap"')
    cab = s[a:b]; s = s[:a] + s[b:]
    cab = cab.replace('M876 676V660', 'M876 690V636').replace('M900 676V660', 'M900 690V636').replace('M924 676V660', 'M924 690V636')
    cab = cab.replace('M884 452V440', 'M884 484V440').replace('M900 452V440', 'M900 484V440').replace('M916 452V440', 'M916 484V440')
    rep('<g id="mkmeter">', cab + '<g id="mkmeter">')
    rep('text-anchor="end" >L1 L2 L3</text>', 'text-anchor="end" id="mkl">L1 L2 L3</text>')
    rep('text-anchor="end" >L1 L2 L3 N</text>', 'text-anchor="end" id="mkl2">L1 L2 L3 N</text>')
    # zekeringen groeperen + dichte kap + automaat
    rep('<g id="mkf2">', '<g id="mkfz"><g id="mkf2">')
    i = s.index('<g id="mkf3">'); k = s.index('</g>', i) + 4; s = s[:k] + '</g>' + s[k:]
    def amod(x, idn):
        return (f'<g id="{idn}"><rect x="{x}" y="714" width="22" height="38" rx="2" fill="#f3f3f0" stroke="#9a9b96"/><rect x="{x+1}" y="715" width="20" height="5" fill="#2d6fb6"/>'
                f'<rect x="{x+4}" y="724" width="14" height="16" rx="1.5" fill="#151616"/><rect x="{x+6}" y="726" width="10" height="8" rx="1" fill="#0a0a0a"/><rect x="{x+6}" y="726" width="10" height="1.5" fill="#555"/>'
                f'<path d="M{x+3} 745h16M{x+3} 748h12" stroke="#bbb" stroke-width=".8"/></g>')
    auto = '<g id="mkha" style="display:none">' + amod(889, 'mka2') + amod(866, 'mka1') + amod(912, 'mka3') + '<text x="900" y="711.5" font-family="Arial,sans-serif" font-size="4.5" fill="#ddd" text-anchor="middle">aansluitautomaat</text></g>'
    dicht = ('<g id="mkhd" style="display:none"><rect x="850" y="706" width="100" height="54" rx="4" fill="url(#mkgrey)" stroke="#878d8b"/>'
             '<path d="M858 716h84M858 724h84M858 732h84M858 740h84M858 748h84" stroke="#a3a8a6" stroke-width="2"/><circle cx="900" cy="754" r="3" fill="#b8b6ae" stroke="#7d7b74"/></g>')
    rep('<rect x="852" y="708" width="96" height="14" rx="4" fill="#fff" opacity=".12"/>', auto + '<rect x="852" y="708" width="96" height="14" rx="4" fill="#fff" opacity=".12"/>' + dicht)
    # nieuwe vraag na de aansluiting
    q = ('<fieldset class="kh-q" data-key="hak" data-focus="hak" data-chap="De huisaansluitkast" data-lab="de huisaansluitkast" hidden><legend><h3 class="fq">Wat ziet u onderin de meterkast?</h3></legend>'
         '<p class="kh-sub">Onder de meter zit de kast van de netbeheerder. Kijken is genoeg: deze kast maakt u niet open.</p>'
         '<details class="kh-wat" open><summary><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4M12 17h.01"/></svg>Wat is de huisaansluitkast?</summary>'
         '<p>Hier komt de stroomkabel van de straat binnen. Vaak is het een <b>gesloten grijze kast</b>. Soms ziet u de <b>zekeringen achter een venstertje</b>, en soms een <b>automaat met een hendel</b>. Alles in deze kast is van de netbeheerder: die maakt u niet open.</p></details>'
         '<div class="kh-os">'
         '<button type="button" class="kh-o" data-v="dicht"><span class="kh-oi"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="2"/><path d="M8 9h8M8 12h8M8 15h8"/></svg></span><b>Een gesloten kast</b><small>Grijs, zonder venster</small></button>'
         '<button type="button" class="kh-o" data-v="zek"><span class="kh-oi"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8" cy="12" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="16" cy="12" r="2"/></svg></span><b>Zekeringen achter een venster</b><small>Ronde of witte zekeringen</small></button>'
         '<button type="button" class="kh-o" data-v="auto"><span class="kh-oi"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="7" y="2" width="10" height="20" rx="2"/><rect x="10" y="7" width="4" height="6" rx="1"/></svg></span><b>Een automaat met hendel</b><small>Zoals een schakelaar in de groepenkast</small></button>'
         '<button type="button" class="kh-o" data-v="?"><span class="kh-oi"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3M12 17h.01"/></svg></span><b>Weet ik niet</b><small>Wij kijken het na</small></button>'
         '</div></fieldset>')
    rep('</fieldset><fieldset class="kh-q" data-key="type"', '</fieldset>' + q + '<fieldset class="kh-q" data-key="type"')
    rep('<div class="kh-seg"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>', '<div class="kh-seg"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>')
    s = s.replace('7 korte vragen', '8 korte vragen').replace('Vraag 1 van 7', 'Vraag 1 van 8')
    open(H, 'w').write(s)

j = open(J).read()
if "s.hak" not in j:
    for a1, b1 in [
        ("var ns=[s.type,s.aardlek,s.hoofd,s.age,s.trip,s.fase].join('|')", "var ns=[s.type,s.aardlek,s.hoofd,s.age,s.trip,s.fase,s.hak].join('|')"),
        ("    var f1=svg.querySelector('#mkf1'),f3=svg.querySelector('#mkf3');if(f1){f1.style.display=s.fase==='1'?'none':'';f3.style.display=s.fase==='1'?'none':''}",
         "    var one=s.fase==='1',$=function(q){return svg.querySelector(q)};['#mkf1','#mkf3','#mka1','#mka3'].forEach(function(q){var e=$(q);if(e)e.style.display=one?'none':''});\n"
         "    var hk=s.hak||'zek';if($('#mkhd')){$('#mkhd').style.display=hk==='dicht'?'':'none';$('#mkha').style.display=hk==='auto'?'':'none';$('#mkfz').style.display=(hk==='dicht'||hk==='auto')?'none':''}\n"
         "    var mt=$('#mkmeter');if(mt)mt.style.transform=one?'scale(.8)':'';if($('#mkl'))$('#mkl').textContent=one?'L1':'L1 L2 L3';if($('#mkl2'))$('#mkl2').textContent=one?'L N':'L1 L2 L3 N';"),
        ("if(k==='fase'){box(834,527,132,56,6);box(834,467,132,42,6).classList.add('mk-hl2')}",
         "if(k==='fase'){var f=A.fase==='1'?.8:1,M=function(x,y,w,h,r){return box(900+(x-900)*f,556+(y-556)*f,w*f,h*f,r)};M(834,527,132,56,6);M(834,467,132,42,6).classList.add('mk-hl2')}\n    else if(k==='hak'){box(824,668,152,126,8)}"),
        ("var FOCUS={intro:", "var FOCUS={hak:[900,730,2.9],intro:")]:
        assert a1 in j, a1
        j = j.replace(a1, b1, 1)
    open(J, 'w').write(j)
c = open(C).read()
if '#mkmeter{transition' not in c:
    c = c.replace('/* excl-end */', '#mkmeter{transform-origin:900px 556px;transition:transform .6s cubic-bezier(.3,.9,.3,1)}\n@media (prefers-reduced-motion:reduce){#mkmeter{transition:none}}\n/* excl-end */', 1)
    open(C, 'w').write(c)
print('ok')
