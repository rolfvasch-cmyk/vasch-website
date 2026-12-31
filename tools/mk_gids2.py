# Meterkast-check deel 2: meterkast-gids (interactieve tekening, eigenaar/netbeheerder, NEN 1010, FAQ)
import os, re, json
R = os.path.dirname(os.path.abspath(__file__)) + '/../vasch-site'
H = R + '/content/meterkast-check.html'; J = R + '/assets/keuzehulp.js'; C = R + '/assets/style.css'; M = R + '/content/manifest.json'
HS = {"gk": [50.0, 14.0], "hoofd": [38.4, 33.5], "aardlek": [46.4, 32.3], "groepen": [53.5, 19.7], "meter": [49.7, 52.0], "p1": [42.4, 65.8], "hak": [50.0, 83.0], "gas": [80.8, 79.9], "water": [18.1, 93.5], "ftu": [18.5, 20.6]}
OWN = {'u': ('Van u', 'own-u'), 'n': ('Netbeheerder', 'own-n'), 'w': ('Waterbedrijf', 'own-w'), 'g': ('Glasvezelaanbieder', 'own-g')}
ITEMS = [
 ('gk', 'Groepenkast', 'u', 'Het hart van uw elektrische installatie. Hier komen alle groepen in huis samen, met de hoofdschakelaar, de aardlekschakelaars en de automaten. Alles vanaf de groepenkast is van u: daar werkt de installateur aan.'),
 ('hoofd', 'Hoofdschakelaar', 'u', 'De brede schakelaar met 0 en I. Hiermee zet u het hele huis in één keer zonder stroom, bijvoorbeeld bij een lekkage. Bij 3-fase heeft hij vier polen, bij 1-fase twee.'),
 ('aardlek', 'Aardlekschakelaar', 'u', 'Herkenbaar aan het knopje TEST. Hij zet de stroom uit als er stroom weglekt, bijvoorbeeld via een persoon. Druk een paar keer per jaar op de testknop: de schakelaar hoort dan meteen uit te slaan.'),
 ('groepen', 'Groepen (automaten)', 'u', 'Elke automaat is één stroomkring, zoals de keuken of de zolder. Op de strip eronder staat welke groep waarvoor is. Slaat er een af, dan klapt het hendeltje omlaag.'),
 ('meter', 'Slimme meter', 'n', 'Meet uw stroomverbruik en geeft de standen door aan uw energieleverancier. Op het typeplaatje ziet u of u 1-fase (230V) of 3-fase (3x230/400V) heeft. De meter is van de netbeheerder; in Amersfoort is dat Stedin.'),
 ('p1', 'P1-poort', 'n', 'De groene aansluiting op de slimme meter. Die is bedoeld voor eigen gebruik: hierop sluit u een energiemonitor of een <a href="{{U}}/thuisbatterij/">thuisbatterij</a> aan die meekijkt met uw verbruik.'),
 ('hak', 'Huisaansluitkast', 'n', 'Hier komt de kabel uit de straat binnen. Achter de verzegeling zitten de hoofdzekeringen. Deze kast maakt u niet open: alleen de netbeheerder werkt hieraan.'),
 ('gas', 'Gasmeter en hoofdkraan', 'n', 'De gasmeter en de gele hoofdkraan ervoor zijn van de netbeheerder. Ruikt u gas? Draai de hoofdkraan dicht, open ramen en deuren en bel de netbeheerder.'),
 ('water', 'Watermeter', 'w', 'Meet uw waterverbruik en is van het waterbedrijf. Met de kraan ernaast sluit u het water in huis af.'),
 ('ftu', 'Glasvezelkastje', 'g', 'Het aansluitpunt voor internet. Hier komt de glasvezel binnen en sluit u uw modem aan. Laat de kabel in het kastje zitten.'),
]
s = open(H).read()
if 'id="gids"' not in s:
    hs = ''.join(f'<button type="button" class="mkg-h" style="left:{HS[k][0]}%;top:{HS[k][1]}%" data-i="{i}" aria-label="{t}">{i+1}</button>' for i, (k, t, o, d) in enumerate(ITEMS))
    li = ''.join(f'<li data-i="{i}"><button type="button" class="mkg-t"><span class="mkg-n">{i+1}</span><b>{t}</b><em class="own {OWN[o][1]}">{OWN[o][0]}</em></button><p>{d}</p></li>' for i, (k, t, o, d) in enumerate(ITEMS))
    gids = ('<section class="sec mkg" id="gids"><div class="c">'
            '<div class="mkg-head"><span class="eyebrow">Meterkast uitgelegd</span><h2>Alles over uw meterkast</h2>'
            '<p class="lead">Tik op een nummer in de meterkast en lees wat het is, waar u op let en van wie het is.</p></div>'
            '<div class="mkg-g"><figure class="mkg-f"><img src="{{T}}/img/meterkast-opbouw.webp" width="880" height="1123" alt="Opbouw van een meterkast met groepenkast, slimme meter, huisaansluitkast, gasmeter en watermeter" loading="lazy">' + hs + '</figure>'
            '<ol class="mkg-l">' + li + '</ol></div></div></section>'
            '<section class="sec sec--stone mko"><div class="c"><div class="mkg-head"><span class="eyebrow">Eigendom</span><h2>Van wie is wat in de meterkast?</h2>'
            '<p class="lead">Niet alles in uw meterkast is van u. Zo weet u wie u belt.</p></div><div class="mko-g">'
            '<div class="mko-c"><em class="own own-u">Van u</em><h3>De eigenaar van de woning</h3><p>De groepenkast met hoofdschakelaar, aardlekschakelaars en groepen, alle bedrading in huis en de gasleiding na de meter. Hieraan werkt een erkend installateur, zoals Van Asch Elektrotechniek.</p></div>'
            '<div class="mko-c"><em class="own own-n">Netbeheerder</em><h3>Stedin in Amersfoort</h3><p>De slimme meter, de huisaansluitkast, de gasmeter met hoofdkraan en de kabel en leiding naar de straat. Een zwaardere aansluiting, zoals 3-fase, vraagt u bij de netbeheerder aan. Wij regelen de groepenkast erachter.</p></div>'
            '<div class="mko-c"><em class="own own-w">Water en internet</em><h3>Waterbedrijf en aanbieder</h3><p>De watermeter is van het waterbedrijf, het glasvezelkastje van uw internetaanbieder. Daar komt u alleen aan om uw modem aan te sluiten of het water af te sluiten.</p></div>'
            '</div><p class="sx2-n">Wie uw netbeheerder is, leest u in <a href="{{U}}/kennisbank-netbeheerder-midden-nederland/">wie is mijn netbeheerder</a>. Alles over het display en de P1-poort staat bij <a href="{{U}}/kennisbank-slimme-meter/">de slimme meter</a>.</p></div></section>')
    a = s.index('<section class="sec wiw">'); b = s.index('</section>', a) + len('</section>')
    s = s[:a] + gids + s[b:]
    nen = ('<section class="sec mkn"><div class="c mkn-g"><div><span class="eyebrow">De norm</span><h2>Wat vraagt de NEN 1010 van uw meterkast?</h2>'
           '<p>De NEN 1010 is de norm voor elektrische installaties in Nederland. Voor een bestaande woning gelden de eisen uit het bouwjaar. Plaatsen wij een nieuwe groepenkast, dan werken wij volgens de huidige norm. Kort gezegd:</p>'
           '<ul class="signs ok"><li>Een hoofdschakelaar waarmee alles in één keer uit kan</li><li>Aardlekbeveiliging, verdeeld over meerdere aardlekschakelaars of aardlekautomaten, zodat niet alles tegelijk uitvalt</li>'
           '<li>Zware apparaten zoals de oven, vaatwasser, wasmachine en droger op een eigen groep</li><li>Een groepenverklaring: bij elke groep staat waarvoor hij is</li><li>Na het werk meet de installateur de installatie door</li></ul>'
           '<p>Meer over de ruimte en indeling leest u bij <a href="{{U}}/kennisbank-meterkast-eisen/">de eisen voor een meterkast</a>. Zit uw kast vol? Lees dan <a href="{{U}}/kennisbank-meterkast-vol/">wat u kunt doen als de meterkast vol is</a>.</p>'
           '<div class="st-b"><a class="btn btn-dark" href="#check">Doe de meterkast-check</a></div></div></div></section>')
    a = s.index('<section class="sec sec--stone"><div class="c">\n<div class="head-row"><div><span class="eyebrow">Zo werkt het</span>')
    s = s[:a] + nen + '\n' + s[a:]
    # FAQ uitbreiden
    F = [('Wat is de P1-poort op de slimme meter?', 'De groene aansluiting op de slimme meter. Die is bedoeld voor eigen gebruik: u sluit er een energiemonitor of een thuisbatterij op aan om uw verbruik live te volgen.'),
         ('Van wie is de meterkast?', 'De groepenkast en alles daarna zijn van de eigenaar van de woning. De slimme meter, de huisaansluitkast en de gasmeter zijn van de netbeheerder, de watermeter is van het waterbedrijf.'),
         ('Mag ik de huisaansluitkast openmaken?', 'Nee. De grijze kast onderin is verzegeld en van de netbeheerder. Is er iets mis met de aansluiting, dan belt u de netbeheerder. Voor alles in de groepenkast kunt u ons bellen.')]
    add = ''.join(f'<details><summary><h3 class="fq">{q}</h3></summary><p>{a_}</p></details>' for q, a_ in F)
    a = s.index('<details><summary><h3 class="fq">Wat gebeurt er na de meterkast-check?</h3>')
    s = s[:a] + add + s[a:]
    open(H, 'w').write(s)
    m = json.load(open(M)); p = m['meterkast-check']; ld = json.loads(p['ld'])
    for g in ld['@graph']:
        if g['@type'] == 'FAQPage':
            for q, a_ in F: g['mainEntity'].insert(len(g['mainEntity']) - 1, {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a_}})
    p['ld'] = json.dumps(ld, ensure_ascii=False)
    json.dump(m, open(M, 'w'), ensure_ascii=False, indent=1)

j = open(J).read()
if 'mkg-h' not in j:
    j += r'''
/* Meterkast-gids: nummer in de tekening <-> uitleg */
(function(){var g=document.querySelector('.mkg');if(!g)return;var hs=g.querySelectorAll('.mkg-h'),ls=g.querySelectorAll('.mkg-l li');
  function sel(i,scroll){hs.forEach(function(h){h.classList.toggle('on',h.dataset.i==i);h.setAttribute('aria-pressed',h.dataset.i==i?'true':'false')});ls.forEach(function(l){l.classList.toggle('on',l.dataset.i==i)});
    if(scroll){var l=g.querySelector('.mkg-l li[data-i="'+i+'"]');if(l){var r=l.getBoundingClientRect();if(r.top<80||r.bottom>innerHeight)l.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}}
    try{if(window.gtag)gtag('event','meterkast_gids',{onderdeel:i})}catch(e){}}
  hs.forEach(function(h){h.addEventListener('click',function(){sel(h.dataset.i,true)})});
  ls.forEach(function(l){l.querySelector('.mkg-t').addEventListener('click',function(){sel(l.dataset.i,false)});l.addEventListener('mouseenter',function(){hs.forEach(function(h){h.classList.toggle('hov',h.dataset.i==l.dataset.i)})});l.addEventListener('mouseleave',function(){hs.forEach(function(h){h.classList.remove('hov')})})});
  sel(0,false)})();
'''
    open(J, 'w').write(j)
c = open(C).read()
if '.mkg-g{' not in c:
    css = '''
.mkg-head{max-width:760px;margin-bottom:28px}
.mkg-g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:40px;align-items:start}
.mkg-f{position:relative;margin:0;border-radius:18px;overflow:hidden;box-shadow:0 18px 40px rgba(15,22,19,.14);position:sticky;top:96px}
.mkg-f img{display:block;width:100%;height:auto}
.mkg-h{position:absolute;transform:translate(-50%,-50%);width:30px;height:30px;border-radius:50%;border:2px solid #fff;background:#f2b134;color:#0b241c;font:800 14px/1 Inter,system-ui,sans-serif;cursor:pointer;box-shadow:0 3px 10px rgba(0,0,0,.35);display:grid;place-items:center;padding:0;transition:background .2s,color .2s,transform .2s}
.mkg-h::after{content:"";position:absolute;inset:-2px;border-radius:50%;border:2px solid #f2b134;animation:mkgp 2.2s ease-out infinite;pointer-events:none}
.mkg-h.on,.mkg-h.hov,.mkg-h:hover{background:#0b241c;color:#fff;transform:translate(-50%,-50%) scale(1.12)}
.mkg-h.on::after{border-color:#0b241c}
.mkg-h:focus-visible{outline:3px solid #0b241c;outline-offset:3px}
@keyframes mkgp{0%{transform:scale(1);opacity:.9}80%,100%{transform:scale(1.9);opacity:0}}
.mkg-l{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.mkg-l li{border:1px solid #e3e8e5;border-radius:14px;background:#fff;padding:12px 16px;transition:border-color .2s,box-shadow .2s}
.mkg-l li.on{border-color:#f2b134;box-shadow:0 6px 18px rgba(242,177,52,.18)}
.mkg-t{display:flex;align-items:center;gap:10px;width:100%;background:none;border:0;padding:0;font:inherit;text-align:left;cursor:pointer;color:var(--ink)}
.mkg-t b{font-size:17px;flex:1}
.mkg-n{flex:none;width:26px;height:26px;border-radius:50%;background:#f2b134;color:#0b241c;font-weight:800;font-size:13px;display:grid;place-items:center}
.mkg-l li.on .mkg-n{background:#0b241c;color:#fff}
.mkg-l p{margin:8px 0 0 36px;font-size:15px;line-height:1.55;color:#4a5550}
.own{font-style:normal;font-size:12px;font-weight:700;padding:4px 9px;border-radius:999px;white-space:nowrap}
.own-u{background:#e7f3ec;color:#1f6b4f}.own-n{background:#fff4da;color:#8a5a00}.own-w{background:#e5f0fb;color:#1d4f86}.own-g{background:#efeaf8;color:#5b3f99}
.mko-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.mko-c{background:#fff;border-radius:16px;padding:22px;border:1px solid #e3e8e5}
.mko-c h3{margin:12px 0 8px;font-size:19px}
.mko-c p{margin:0;color:#4a5550;line-height:1.55}
.mkn-g{max-width:820px}
.signs.ok li::before{background:#1f6b4f}
@media (max-width:900px){.mkg-g{grid-template-columns:1fr;gap:22px}.mkg-f{position:relative;top:auto;max-width:520px}.mko-g{grid-template-columns:1fr}.mkg-l p{margin-left:0}}
@media (prefers-reduced-motion:reduce){.mkg-h::after{animation:none}}
'''
    c = c.replace('/* excl-end */', css + '/* excl-end */', 1)
    open(C, 'w').write(c)
print('ok')
