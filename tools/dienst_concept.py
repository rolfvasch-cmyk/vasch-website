"""Concept dienstpagina met meer beeld (Rolf 15 dec: 'zulke pagina's vind ik saai, alleen tekst').
Maakt /groepenkast-vervangen-concept/ (noindex) met hetzelfde verhaal als /groepenkast-vervangen/,
maar de lange tekst omgezet naar visuele blokken: vergelijkkaarten, waarschuwingskaarten met iconen,
schema aardlek per groep, apparaat-iconen, 1-fase/3-fase, prijsfactoren, tijdlijn en wijk-chips.
Alle tekst blijft staan (SEO). CSS onder /* lfv */. Idempotent."""
import json, os, re
B = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
C = os.path.join(B, 'content'); CSSP = os.path.join(B, 'assets', 'style.css')
SRC, DST = 'groepenkast-vervangen', 'groepenkast-vervangen-concept'
h = open(os.path.join(C, SRC + '.html'), encoding='utf-8').read()

def ic(d, c='ic'): return f'<svg class="{c}" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
I = dict(
 meter='<rect x="4" y="3" width="16" height="18" rx="2"/><circle cx="12" cy="10" r="4"/><path d="M12 10l2-2M8 17h8"/>',
 kast='<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 8v4M10 8v4M13 8v4M16 8v4M6 15.5h12"/>',
 fuse='<rect x="8" y="3" width="8" height="18" rx="3"/><path d="M12 7v10M10 10h4"/>',
 shield='<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 9l6 6M15 9l-6 6"/>',
 stack='<rect x="4" y="4" width="16" height="4" rx="1"/><rect x="4" y="10" width="16" height="4" rx="1"/><rect x="4" y="16" width="16" height="4" rx="1"/>',
 power='<path d="M12 3v8"/><path d="M6.5 7.5a7 7 0 1011 0"/>',
 plus='<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M12 9v6M9 12h6"/>',
 flame='<path d="M12 3c1 3 5 5 5 10a5 5 0 01-10 0c0-2 1-3 2-4 0 2 1 3 2 3 0-3-1-6 1-9z"/>',
 lamp='<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 00-4 10.5c.7.7 1 1.5 1 2.5h6c0-1 .3-1.8 1-2.5A6 6 0 0012 3z"/>',
 wash='<rect x="4" y="3" width="16" height="18" rx="2"/><circle cx="12" cy="13" r="4.5"/><path d="M7 6.5h2"/>',
 oven='<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18"/><rect x="7" y="12" width="10" height="5" rx="1"/>',
 hob='<rect x="3" y="4" width="18" height="16" rx="2.5"/><circle cx="8.5" cy="9.5" r="2.2"/><circle cx="15.5" cy="9.5" r="2.2"/><circle cx="8.5" cy="15.5" r="1.6"/><circle cx="15.5" cy="15.5" r="1.6"/>',
 pump='<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="10" cy="12" r="4"/><path d="M10 8v8M6 12h8M17 9h1M17 12h1M17 15h1"/>',
 bat='<rect x="3" y="7" width="16" height="10" rx="2"/><path d="M21 11v2"/><path d="M11 9l-2 3h4l-2 3"/>',
 free='<rect x="4" y="4" width="16" height="16" rx="3" stroke-dasharray="3 3"/><path d="M12 9v6M9 12h6"/>',
 cable='<path d="M4 18c4 0 4-12 8-12s4 12 8 12"/><circle cx="4" cy="18" r="1.5"/><circle cx="20" cy="18" r="1.5"/>',
 key='<circle cx="8" cy="15" r="4"/><path d="M11 12l8-8M16 4l3 3M14 6l2 2"/>',
 cam='<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7l2-3h4l2 3"/><circle cx="12" cy="13.5" r="3.5"/>',
 off='<path d="M12 3v8"/><path d="M6.5 7.5a7 7 0 1011 0"/>',
 swap='<path d="M4 8h13l-3-3M20 16H7l3 3"/>',
 meterck='<path d="M4 15a8 8 0 0116 0"/><path d="M12 15l4-5"/><circle cx="12" cy="15" r="1.2"/>',
 doc='<path d="M14 3H7a2 2 0 00-2 2v14a2 2 0 002 2h10a2 2 0 002-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
 pin='<path d="M12 21s-7-6.5-7-12a7 7 0 0114 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 arrow='<path d="M5 12h14M13 6l6 6-6 6"/>', check='<path d="M5 12.5l4.5 4.5L19 7"/>',
 wa='<path d="M4 20l1.3-4A8 8 0 1112 20a8 8 0 01-4-1.1z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-1 1c-1-.5-2-1.5-2.5-2.5l1-1-1-2z"/>',
)
U = '{{U}}'
def h2(id_, t, k=None):
    kk = f'<span class="lfv-k">{k}</span>' if k else ''
    return f'<h2 id="{id_}">{kk}{t}</h2>'

A = '<article class="lf-a lfv">'
A += f'<p class="tbc-kb elt-kb"><a class="tbh-calc" href="{U}/groepen-berekenen/">{ic(I["kast"])}Bereken hoeveel groepen u nodig heeft</a></p>'
# 1 verschil
A += h2('wat-is-het-verschil-tussen-meterkast-en-groepenkas', 'Wat is het verschil tussen meterkast en groepenkast?', 'Eerst even helder')
A += '<p class="lfv-lead">In de volksmond heet het allemaal de meterkast. Technisch gezien zijn het twee verschillende dingen.</p>'
A += ('<div class="lfv-cmp"><div class="lfv-c lfv-c--mute"><span class="lfv-ci">' + ic(I['meter']) + '</span><span class="lfv-tag">Van de netbeheerder</span><h3>Meterkast</h3>'
      '<p>De ruimte waar de aansluiting van de netbeheerder binnenkomt: de hoofdkabel, de hoofdzekering en de elektriciteitsmeter. Die onderdelen zijn van de netbeheerder en daar werken wij niet aan.</p></div>'
      '<div class="lfv-c lfv-c--on"><span class="lfv-ci">' + ic(I['kast']) + '</span><span class="lfv-tag lfv-tag--y">Van u, dit vervangen wij</span><h3>Groepenkast</h3>'
      '<p>De groepenkast hangt daarnaast en is van u. Daarin zit de hoofdschakelaar, de aardlekbeveiliging en de groepen die de stroom verdelen over uw woning. Als wij het over vervangen hebben, gaat het om die groepenkast.</p></div></div>')
# 2 wanneer
W = [('fuse', 'Draaistoppen', 'Er zitten nog draaistoppen (smeltzekeringen) in de kast.'),
     ('shield', 'Geen of één aardlek', 'Er is geen aardlekschakelaar, of maar één voor de hele woning.'),
     ('stack', 'Te veel groepen per aardlek', 'Er hangen meer dan vier groepen achter één aardlekschakelaar.'),
     ('power', 'Geen hoofdschakelaar', 'De kast heeft geen hoofdschakelaar.'),
     ('plus', 'Geen ruimte voor uitbreiding', 'Er is geen ruimte voor extra groepen, terwijl er een inductiekookplaat, warmtepomp, thuisbatterij of laadpaal bij komt.'),
     ('flame', 'Warm, verkleurd of brandlucht', 'U ziet verkleuring, ruikt een brandlucht of de kast wordt warm.')]
A += h2('wanneer-moet-u-de-groepenkast-vervangen', 'Wanneer moet u de groepenkast vervangen?', 'Herkent u dit?')
A += '<p class="lfv-lead">Een groepenkast gaat tientallen jaren mee, maar de eisen en het verbruik in huis veranderen. Herkent u een van deze situaties, dan is vervangen meestal de beste keuze:</p>'
A += '<ul class="lfv-warn">' + ''.join(f'<li{" class=\"lfv-hot\"" if k == "flame" else ""}><span class="lfv-wi">{ic(I[k])}</span><b>{t}</b><span>{p}</span></li>' for k, t, p in W) + '</ul>'
A += (f'<div class="lfv-call"><span class="lfv-call-i">{ic(I["meterck"])}</span><div><b>Twijfelt u?</b><p>Met de gratis meterkast-check ziet u in één minuut hoe uw kast ervoor staat. U kunt ons ook een foto sturen; dan kijken wij mee.</p></div>'
      f'<a class="btn btn-cta" href="{U}/meterkast-check/">Start de meterkast-check {ic(I["arrow"])}</a></div>')
# 3 aardlek per groep
def kast(states):
    return '<div class="lfv-kz">' + ''.join(f'<span class="lfv-b lfv-b--{s}"><i></i><em>{n}</em></span>' for s, n in states) + '</div>'
oud = kast([('x', 'Was'), ('x', 'Koel'), ('x', 'Licht'), ('x', 'CV'), ('on', 'Oven'), ('on', 'Boven')])
nieuw = kast([('x', 'Was'), ('on', 'Koel'), ('on', 'Licht'), ('on', 'CV'), ('on', 'Oven'), ('on', 'Boven')])
A += h2('waarom-een-aardlekautomaat-per-groep', 'Waarom een aardlekautomaat per groep?', 'Het grote verschil')
A += ('<div class="lfv-al"><figure class="lfv-al-f"><figcaption><b>Oude kast</b><small>1 aardlek voor meerdere groepen</small></figcaption>' + oud +
      '<p class="lfv-al-r lfv-al-r--x">Wasmachine lekt → halve huis zonder stroom</p></figure>'
      '<figure class="lfv-al-f lfv-al-f--ok"><figcaption><b>Nieuwe kast</b><small>Aardlekautomaat per groep</small></figcaption>' + nieuw +
      '<p class="lfv-al-r">Wasmachine lekt → alleen die groep valt uit</p></figure></div>')
A += ('<p>In oudere kasten valt bij een lekstroom de hele aardlekschakelaar uit, en daarmee vaak de helft van het huis. In een moderne kast krijgt elke groep een eigen aardlekautomaat. '
      'Gaat er iets mis met de wasmachine, dan valt alleen die groep uit. De koelkast, de verwarming en het licht blijven gewoon werken.</p>'
      '<p>Ook zoeken naar de oorzaak gaat dan veel sneller: u ziet direct welke groep het probleem geeft.</p>')
# 4 hoeveel groepen
G = [('lamp', 'Licht en stopcontacten', 'Verdeeld over meerdere groepen per verdieping.'),
     ('wash', 'Witgoed', 'Een eigen groep voor de wasmachine, de droger, de vaatwasser, de oven en de kokendwaterkraan.'),
     ('hob', 'Kookgroep', 'Een kookgroep (vaak met perilex) voor de inductiekookplaat.'),
     ('pump', 'Warmtepomp en zonnepanelen', 'Eigen groepen voor een warmtepomp, thuisbatterij, zonnepanelen of laadpaal.'),
     ('free', 'Vrije plekken', 'Een paar vrije plekken voor later.')]
A += h2('hoeveel-groepen-heeft-u-nodig', 'Hoeveel groepen heeft u nodig?', 'Richtlijn')
A += '<p class="lfv-lead">Dat hangt af van de grootte van de woning en de apparaten. Als richtlijn:</p>'
A += '<ul class="lfv-gr">' + ''.join(f'<li><span class="lfv-gi">{ic(I[k])}</span><b>{t}</b><span>{p}</span></li>' for k, t, p in G) + '</ul>'
A += (f'<p class="lfv-note">{ic(I["check"])}<span>Wij houden bij het vervangen altijd ruimte vrij, zodat u niet over een paar jaar opnieuw moet uitbreiden. '
      f'<a href="{U}/groepen-berekenen/">Reken het zelf uit</a></span></p>')
# 5 fase
A += h2('1-fase-of-3-fase', '1-fase of 3-fase?', 'Aansluiting')
A += ('<div class="lfv-ph"><div class="lfv-p"><span class="lfv-pn">1<small>fase</small></span><div><b>De meeste woningen</b>'
      '<p>De meeste woningen hebben een 1-fase aansluiting. Daarop kunt u prima een moderne groepenkast laten plaatsen.</p></div></div>'
      '<div class="lfv-p lfv-p--3"><span class="lfv-pn">3<small>fase</small></span><div><b>Veel grote verbruikers</b>'
      '<p>Komen er veel grote verbruikers bij, zoals inductie, een warmtepomp en een laadpaal, dan is een 3-fase aansluiting vaak verstandiger. '
      'Die vraagt u aan bij de netbeheerder; in de provincie Utrecht is dat meestal Stedin, in Nijkerk en de Gelderse Vallei vaak Liander.</p></div></div></div>')
A += f'<p>Wij adviseren welke aansluiting bij uw plannen past en plaatsen een groepenkast die daarop is voorbereid. <a href="{U}/3-fase-aansluiting/">Meer over krachtstroom en 3-fase</a></p>'
# 6 prijs
F = [('stack', 'Het aantal groepen en aardlekautomaten.'), ('swap', '1-fase of 3-fase.'),
     ('cable', 'De staat van de bestaande bedrading: is er aarde, zijn de draden goed?'),
     ('hob', 'Extra groepen die direct worden aangelegd, zoals een kookgroep.'), ('key', 'De bereikbaarheid van de meterkast.')]
A += h2('wat-bepaalt-de-prijs-van-een-nieuwe-groepenkast', 'Wat bepaalt de prijs van een nieuwe groepenkast?', 'Vaste prijs vooraf')
A += '<p class="lfv-lead">Wij noemen op de website geen vaste bedragen, omdat elke situatie anders is. U krijgt altijd een vaste prijs vooraf. De prijs hangt vooral af van:</p>'
A += '<ul class="lfv-pf">' + ''.join(f'<li><span class="lfv-gi">{ic(I[k])}</span><span>{p}</span></li>' for k, p in F) + '</ul>'
A += (f'<div class="lfv-call lfv-call--g"><span class="lfv-call-i">{ic(I["cam"])}</span><div><b>Sneller een prijs</b><p>Stuur ons een foto van uw open meterkast, dan kunnen wij vaak al een prijs geven zonder langs te komen.</p></div>'
      f'<a class="btn btn-line" href="{U}/offerte/">Foto meesturen {ic(I["arrow"])}</a></div>')
# 7 verloop
S = [('off', 'Stroom eraf', 'Op de afgesproken dag schakelen wij de stroom uit en vervangen wij de kast.'),
     ('kast', 'Opnieuw aansluiten', 'Bestaande groepen worden opnieuw aangesloten en gelabeld.'),
     ('meterck', 'Doormeten', 'Daarna meten wij de installatie door: werkt elke aardlekautomaat, is de aarding in orde en zijn de groepen goed belast.'),
     ('doc', 'Groepenschema', 'U krijgt een actueel groepenschema in de kast.')]
A += h2('zo-verloopt-het-vervangen', 'Zo verloopt het vervangen', 'Op de dag zelf')
A += '<ol class="lfv-tl">' + ''.join(f'<li><span class="lfv-ti">{ic(I[k])}</span><b>{t}</b><span>{p}</span></li>' for k, t, p in S) + '</ol>'
A += (f'<p class="lfv-note">{ic(I["check"])}<span>U zit een deel van de dag zonder stroom. Wij spreken vooraf af hoe laat dat is, zodat u daar rekening mee kunt houden. '
      '<b>Meestal is alles in één werkdag klaar.</b></span></p>')
# 8 regio
A += h2('groepenkast-vervangen-in-amersfoort-en-midden-nede', 'Groepenkast vervangen in Amersfoort en Midden-Nederland', 'Werkgebied')
A += ('<p>Wij vervangen groepenkasten in heel Midden-Nederland, van Amersfoort, Leusden en Soest tot Utrecht, Zeist, Nieuwegein en Veenendaal. '
      'In oudere wijken zoals het Bergkwartier, Batau of Doorslag komen wij nog veel kasten met draaistoppen tegen. In nieuwere wijken gaat het vaker om uitbreiden voor een warmtepomp of thuisbatterij.</p>')
P = [('groepenkast-vervangen-amersfoort', 'Amersfoort'), ('elektricien-leusden', 'Leusden'), ('elektricien-soest', 'Soest'), ('elektricien-utrecht', 'Utrecht'),
     ('elektricien-zeist', 'Zeist'), ('elektricien-nieuwegein', 'Nieuwegein'), ('elektricien-veenendaal', 'Veenendaal')]
m = json.load(open(os.path.join(C, 'manifest.json'), encoding='utf-8'))
A += '<p class="lfv-pl">' + ''.join(f'<a href="{U}/{s}/">{ic(I["pin"])}{n}</a>' for s, n in P if s in m) + '</p>'
A += '</article>'

art = re.search(r'<article class="lf-a">.*?</article>', h, re.S)
h2_ = h[:art.start()] + A + h[art.end():]
open(os.path.join(C, DST + '.html'), 'w', encoding='utf-8').write(h2_)
e = dict(m[SRC]); e.update({'title': 'Concept dienstpagina | Van Asch', 'desc': 'Testpagina', 'ld': ''})
e['bodycls'] = (e.get('bodycls', '') + ' lfvp').strip()
m[DST] = e
json.dump(m, open(os.path.join(C, 'manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

CSS = """
/* lfv */
.lfv ul>li::before,.lfv ol>li::before{content:none!important;display:none!important}.lfv ul>li,.lfv ol>li{padding-left:0!important;margin:0}.lfv ul,.lfv ol{padding-left:0}
.lfv .lfv-pf li,.lfv .lfv-gr li,.lfv .lfv-warn li{padding:16px!important}.lfv .lfv-warn li{padding:18px!important}
.lfv h2{position:relative;margin-top:64px;padding-top:0}
.lfv h2:first-of-type{margin-top:28px}
.lfv-k{display:block;font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#1d6b55;margin-bottom:8px}
.lfv-lead{font-size:17.5px;color:#33433d}
.lfv h3{font-size:20px;margin:6px 0 6px}
.lfv .ic{fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.lfv-cmp{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:22px 0 8px}
.lfv-c{position:relative;border-radius:18px;padding:24px;border:1px solid #e3ebe7;background:#fff}
.lfv-c p{margin:0;font-size:15.5px}
.lfv-c--mute{background:#f6f8f7}
.lfv-c--on{background:#0b2c22;color:#fff;border-color:#0b2c22;box-shadow:0 18px 40px rgba(11,44,34,.18)}
.lfv-c--on h3{color:#fff}.lfv-c--on p{color:rgba(255,255,255,.78)}
.lfv-ci{display:grid;place-items:center;width:54px;height:54px;border-radius:14px;background:#e9efec;color:#5a6a64;margin-bottom:12px}
.lfv-ci .ic{width:28px;height:28px}
.lfv-c--on .lfv-ci{background:#f2b200;color:#0b2c22}
.lfv-tag{position:absolute;top:22px;right:20px;font-size:12px;font-weight:700;padding:5px 10px;border-radius:999px;background:#e9efec;color:#5a6a64}
.lfv-tag--y{background:rgba(242,178,0,.18);color:#f2b200}
.lfv-warn,.lfv-gr,.lfv-pf{list-style:none;margin:20px 0;padding:0;display:grid;gap:12px}
.lfv-warn{grid-template-columns:repeat(auto-fit,minmax(190px,1fr))}
.lfv-warn li{background:#fff;border:1px solid #e3ebe7;border-radius:16px;padding:18px;display:flex;flex-direction:column;gap:6px;transition:transform .2s,box-shadow .2s}
.lfv-warn li:hover{transform:translateY(-3px);box-shadow:0 14px 30px rgba(22,36,31,.08)}
.lfv-warn b{font-size:16px;color:#16241f}.lfv-warn li>span:last-child{font-size:14.5px;color:#5a6a64;line-height:1.5}
.lfv-wi{display:grid;place-items:center;width:44px;height:44px;border-radius:12px;background:#fff4e0;color:#b77a00;margin-bottom:6px}
.lfv-wi .ic{width:23px;height:23px}
.lfv-hot{border-color:#f5c6c0!important;background:#fff8f7!important}.lfv-hot .lfv-wi{background:#fde3df;color:#c0392b}
.lfv-call{display:flex;align-items:center;gap:18px;margin:22px 0;padding:20px 22px;border-radius:18px;background:#fff8e6;border:1px solid #f6e2a8}
.lfv-call>div{flex:1}.lfv-call b{font-size:17px}.lfv-call p{margin:2px 0 0;font-size:15px}
.lfv-call-i{display:grid;place-items:center;flex:none;width:52px;height:52px;border-radius:14px;background:#f2b200;color:#0b2c22}
.lfv-call-i .ic{width:27px;height:27px}
.lfv-call .btn{white-space:nowrap;display:inline-flex;align-items:center;gap:8px;border-radius:12px}.lfv-call .btn .ic{width:17px;height:17px}
.lfv-call--g{background:#edf7f3;border-color:#cfe6dc}.lfv-call--g .lfv-call-i{background:#1d6b55;color:#fff}
.lfv-al{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:22px 0}
.lfv-al-f{margin:0;border-radius:18px;padding:20px;background:#fff8f7;border:1px solid #f5d5d0}
.lfv-al-f--ok{background:#eef8f3;border-color:#cfe6dc}
.lfv-al-f figcaption b{display:block;font-size:17px}.lfv-al-f figcaption small{color:#5a6a64;font-size:13.5px}
.lfv-al .lfv-kz{display:grid;grid-template-columns:repeat(6,1fr);gap:6px;margin:14px 0 12px;padding:12px;background:#24302c;border-radius:12px;letter-spacing:0;text-transform:none}
.lfv-b{display:flex;flex-direction:column;align-items:center;gap:6px}
.lfv-b i{display:block;width:100%;max-width:30px;height:46px;border-radius:5px;background:#e9efec;position:relative}
.lfv-b i::after{content:"";position:absolute;left:50%;transform:translateX(-50%);width:12px;height:16px;border-radius:3px;top:7px;background:#2fa36b;transition:top .4s}
.lfv-b--x i::after{top:23px;background:#d64535}
.lfv-b em{font-style:normal;font-size:11px;color:#cfd8d4;font-weight:600}
.lfv-al-r{margin:0;font-weight:700;font-size:14.5px;color:#1d6b55}.lfv-al-r--x{color:#c0392b}
.lfv-gr{grid-template-columns:repeat(auto-fit,minmax(180px,1fr))}
.lfv-gr li{border-radius:16px;padding:16px;background:#f6f8f7;display:flex;flex-direction:column;gap:6px}
.lfv-gr b{font-size:15px}.lfv-gr li>span:last-child{font-size:13.5px;color:#5a6a64;line-height:1.45}
.lfv-gi{display:grid;place-items:center;width:42px;height:42px;border-radius:12px;background:#fff;color:#1d6b55;box-shadow:0 2px 8px rgba(22,36,31,.06);margin-bottom:4px}
.lfv-gi .ic{width:22px;height:22px}
.lfv-gr li:last-child .lfv-gi{color:#b77a00}
.lfv-note{display:flex;gap:10px;align-items:flex-start;padding:14px 16px;border-radius:14px;background:#edf7f3;font-size:15px}
.lfv-note>.ic{flex:none;width:20px;height:20px;color:#1d6b55;margin-top:2px}
.lfv-note a{margin-left:6px;font-weight:700}
.lfv-ph{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:22px 0 10px}
.lfv-p{display:flex;gap:18px;align-items:flex-start;border-radius:18px;padding:22px;background:#f6f8f7}
.lfv-p p{margin:4px 0 0;font-size:15px}
.lfv-p--3{background:#0b2c22;color:#fff}.lfv-p--3 p{color:rgba(255,255,255,.78)}
.lfv-pn{flex:none;display:flex;flex-direction:column;align-items:center;justify-content:center;width:72px;height:72px;border-radius:50%;background:#fff;color:#1d6b55;font-size:34px;font-weight:800;line-height:1;border:2px solid #cfe6dc}
.lfv-pn small{font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;margin-top:2px}
.lfv-p--3 .lfv-pn{background:#f2b200;border-color:#f2b200;color:#0b2c22}
.lfv-pf{grid-template-columns:repeat(auto-fit,minmax(180px,1fr))}
.lfv-pf li{border:1px solid #e3ebe7;border-radius:16px;padding:16px;background:#fff;font-size:14.5px;display:flex;flex-direction:column;gap:8px;line-height:1.45}
.lfv-tl{list-style:none;margin:24px 0 14px;padding:0;display:grid;grid-template-columns:repeat(2,1fr);row-gap:26px;gap:14px;counter-reset:t}
.lfv-tl li{position:relative;counter-increment:t;display:flex;flex-direction:column;gap:6px;font-size:14.5px;color:#5a6a64}
.lfv-tl li{display:grid;grid-template-columns:52px 1fr;column-gap:14px}.lfv-tl .lfv-ti{grid-row:1/3;margin:0}
.lfv-tl b{color:#16241f;font-size:16px}
.lfv-ti{display:grid;place-items:center;width:52px;height:52px;border-radius:50%;background:#0b2c22;color:#f2b200;margin-bottom:6px;position:relative;z-index:1}
.lfv-ti .ic{width:24px;height:24px}
.lfv-pl{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.lfv-pl a{display:inline-flex;align-items:center;gap:6px;padding:8px 14px;border-radius:999px;background:#f6f8f7;border:1px solid #e3ebe7;color:#16241f;text-decoration:none;font-weight:600;font-size:14.5px}
.lfv-pl a:hover{background:#0b2c22;color:#fff}.lfv-pl .ic{width:16px;height:16px;color:#1d6b55}.lfv-pl a:hover .ic{color:#f2b200}
.lfvp .lf-g{max-width:1180px}
@media(max-width:1100px){.lfv-gr,.lfv-pf{grid-template-columns:repeat(3,1fr)}}
@media(max-width:760px){.lfv-cmp,.lfv-al,.lfv-ph{grid-template-columns:1fr}.lfv-warn{grid-template-columns:1fr 1fr}.lfv-gr,.lfv-pf{grid-template-columns:1fr 1fr}
.lfv-tl{grid-template-columns:1fr;gap:0}.lfv-tl li{display:grid;grid-template-columns:52px 1fr;column-gap:14px;padding-bottom:18px}.lfv-tl .lfv-ti{grid-row:1/3;margin:0}
.lfv-tl li:not(:last-child)::after{top:56px;bottom:2px;left:25px;right:auto;border-top:0;border-left:2px dashed #b9d8cb}
.lfv-call{flex-wrap:wrap}.lfv-call .btn{width:100%;justify-content:center}}
@media(max-width:480px){.lfv-warn{grid-template-columns:1fr}.lfv-warn li{display:grid;grid-template-columns:44px 1fr;column-gap:12px;row-gap:2px}.lfv-warn .lfv-wi{grid-row:1/3;margin:0}
.lfv-gr li:last-child{grid-column:1/-1}.lfv-pf li:last-child{grid-column:1/-1}.lfv-tag{position:static;display:inline-block;margin-bottom:8px}}
"""
c = open(CSSP, encoding='utf-8').read()
c = re.sub(r'\n/\* lfv \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', c, flags=re.S)
open(CSSP, 'w', encoding='utf-8').write(c.rstrip() + '\n' + CSS)
print('concept dienstpagina klaar')
