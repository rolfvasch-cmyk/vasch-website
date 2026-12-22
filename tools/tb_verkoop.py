"""22 dec 13:00 (Rolf): configurator vindbaar, 15 jaar garantie, teksten verkoopgericht, rekentool met slim handelen (EPEX),
uitleg EPEX-handel. Draai na tb_sterk.py. Idempotent.
Rekenmodel 'slim handelen' (alleen bij dynamisch contract): op dagen zonder volle batterij van de zon 1 cyclus per dag
(0,9 x kWh) tegen gemiddeld 15 ct prijsverschil; op zonnedagen een halve extra cyclus 's nachts/ochtends (12 ct);
eigen zonnestroom 4 ct meer waard omdat hij op dure uren wordt gebruikt; 10% laadverlies. Onbalansmarkt niet meegerekend.
Bronnen (dec 2026): Tibber, FoxESS, Solvari en Salderingcheck noemen 5 tot 8 jaar bij dynamisch + slim sturen/handelen."""
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
C = os.path.join(R, 'vasch-site', 'content'); A = os.path.join(R, 'vasch-site', 'assets')
def rd(n): return open(os.path.join(C, n), encoding='utf-8').read()
def wr(n, s): open(os.path.join(C, n), 'w', encoding='utf-8').write(s)
def rep(s, a, b, must=True):
    if a not in s:
        if must and b not in s: raise AssertionError(a[:80])
        return s
    return s.replace(a, b, 1)

# ------------------------------------------------------------ rekentool js
def js():
    p = os.path.join(A, 'tb-tools.js'); s = open(p, encoding='utf-8').read()
    if "v('h')" in s: return 'al'
    s = rep(s, "if(dyn)yr+=m.arbK*.12;",
            "var hd=dyn&&v('h')!=='nee',hv=0;if(dyn&&!hd)yr+=m.arbK*.12;"
            "if(hd){var cp=s*.9;hv=Math.max(0,365-m.days)*cp*.15*.9+m.days*cp*.5*.12*.9+m.st*.04;yr+=hv}"
            "var hb=document.getElementById('t-hd');if(hb){hb.hidden=!hd;hb.textContent=hd?'waarvan ca. '+eur(r10(hv))+' door slim handelen':''}"
            "f.querySelectorAll('[data-hd]').forEach(function(e){e.hidden=!dyn});")
    s = rep(s, "(dyn?' en laadt hij daarnaast in goedkope uren.':'.')",
            "(hd?' en handelt hij daarnaast slim op de EPEX-stroommarkt: laden als stroom goedkoop is, gebruiken als hij duur is.':dyn?' en laadt hij daarnaast in goedkope uren.':'.')")
    s = rep(s, "'+(dyn?'dynamisch':'vast')+'", "'+(dyn?'dynamisch'+(hd?' + slim handelen':''):'vast')+'")
    open(p, 'w', encoding='utf-8').write(s); return 'ok'

EPEX3 = '''<ol class="tb7-ep" data-tb3-rv><li><span class="tb7-n">1</span><b>Morgen al bekend</b><p>Op de EPEX-stroommarkt worden elke middag de stroomprijzen voor de volgende dag vastgesteld, per uur of per kwartier.</p></li><li><span class="tb7-n">2</span><b>Laden als het goedkoop is</b><p>Bij veel zon en wind zakt de prijs, soms zelfs onder nul. Dan laadt uw batterij vol, ook vanaf het net.</p></li><li><span class="tb7-n">3</span><b>Gebruiken als het duur is</b><p>In de ochtend- en avondpiek gebruikt u uw eigen opgeslagen stroom, of levert de batterij terug tegen de hoge prijs.</p></li></ol>'''

EPEX_TXT = ('<p>Met een dynamisch energiecontract betaalt u per uur de actuele marktprijs. Het energiebeheer van uw batterij kijkt mee naar die prijzen '
            'en doet de rest automatisch: u hoeft er zelf niets voor te doen. Zo verdient de batterij niet alleen aan uw zonnestroom, maar ook aan '
            'de prijsverschillen over de dag. Juist dat maakt de terugverdientijd een stuk korter.</p>'
            '<p>Sommige leveranciers laten de batterij daarnaast meedoen op de onbalansmarkt, waar de netbeheerder betaalt voor hulp aan het stroomnet. '
            'Dat kan nog extra opleveren; in onze rekentool tellen wij dat bewust niet mee.</p>')

def tool():
    n = 'thuisbatterij-terugverdientijd-berekenen.html'; s = rd(n)
    if 'name="h"' in s: return 'al'
    # handel-keuze in het formulier, na het energiecontract
    k = s.find('<legend>Energiecontract</legend>'); k = s.find('</fieldset>', k) + len('</fieldset>')
    s = s[:k] + ('<fieldset class="tbc-q" data-hd><legend>Slim handelen op de stroommarkt (EPEX)</legend><div class="tbc-chips">'
                 '<label class="tbc-chip"><input type="radio" name="h" value="ja" checked><span>Ja, automatisch</span></label>'
                 '<label class="tbc-chip"><input type="radio" name="h" value="nee"><span>Nee</span></label></div>'
                 '<small>De batterij laadt als stroom goedkoop is en levert als hij duur is. Uw energiebeheer regelt het.</small></fieldset>') + s[k:]
    s = rep(s, '<b id="t-y1">', '<b id="t-y1">')
    s = re.sub(r'(<b id="t-y1">[^<]*</b><small>vanaf 2027</small>)', r'\1<small id="t-hd" class="tbc-hd" hidden></small>', s, count=1)
    # verkoopgerichte kop
    s = rep(s, '<p class="x-lead">Na hoeveel jaar verdient <a href="{{U}}/thuisbatterij/" data-sa>een thuisbatterij</a> zichzelf terug? Vul uw situatie in en zie het direct, jaar voor jaar, nu salderen stopt.</p>',
            '<p class="x-lead">Een <a href="{{U}}/thuisbatterij/" data-sa>thuisbatterij</a> met een dynamisch contract en slim handelen op de stroommarkt verdient zichzelf een stuk sneller terug dan veel mensen denken. Vul uw situatie in en zie direct, jaar voor jaar, wat hij u oplevert.</p>')
    s = rep(s, '<li>Met gemiddelde marktprijzen</li><li>Jaar voor jaar uitgerekend</li>', '<li>Inclusief slim handelen (EPEX)</li><li>Jaar voor jaar uitgerekend</li>')
    s = rep(s, '<li>De batterij levert alleen aan uw eigen huis. Extra handel op de onbalansmarkt rekenen wij niet mee.',
            '<li>Kiest u slim handelen, dan rekenen wij met gemiddeld 15 cent prijsverschil per kWh op de EPEX-stroommarkt, één laadbeurt per dag buiten de zonnige dagen en een halve extra laadbeurt op zonnige dagen. Extra inkomsten uit de onbalansmarkt tellen wij niet mee.')
    s = rep(s, 'Sommige leveranciers laten uw batterij meedoen op de onbalansmarkt. Dat kan extra opleveren, maar is niet gegarandeerd. In deze rekentool rekenen wij daar niet mee.',
            'Met een dynamisch contract koopt u stroom tegen de uurprijs van de EPEX-stroommarkt. De batterij laadt automatisch als stroom goedkoop is en gebruikt of levert hem als hij duur is. Dat noemen we slim handelen; het levert vaak honderden euro\'s per jaar extra op. Meedoen op de onbalansmarkt kan bij sommige leveranciers nog extra opleveren; dat rekenen wij niet mee.')
    # EPEX-uitleg in het blok dynamisch contract
    s = rep(s, '<h2>Dynamisch contract: wat levert de batterij extra op?</h2>', '<h2>Slim handelen op de EPEX-stroommarkt</h2>')
    k = s.find('<section class="x-sec x-sec--stone tb5-sec" id="dynamisch">'); assert k > 0
    k = s.find('</div></div>', s.find('<div class="tbv tbv-dy"', k)); k = s.find('</div>', k + 12) + len('</div>')
    s = s[:k] + '<div class="tb7-w">' + EPEX3 + EPEX_TXT + '</div>' + s[k:]
    # script voor in-beeld-animatie (pagina heeft geen tb3-script)
    if 'data-tb3-rv' in s and 'tb3-rv]' not in s:
        k = s.find('<section class="x-sec x-sec--stone kcl tbcl">'); assert k > 0
        s = s[:k] + "<script>(function(){var els=document.querySelectorAll('[data-tb3-rv]');if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in')});return}var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -12% 0px'});els.forEach(function(e){io.observe(e)})})();</script>\n" + s[k:]
    assert 'tb3-rv]' in s
    wr(n, s); return 'ok'

def hub():
    n = 'thuisbatterij.html'; s = rd(n)
    if 'tb7-ep' in s: return 'al'
    # configurator direct onder de kerncijfers
    m = re.search(r'<section class="[^"]*" id="samenstellen" data-sgc>.*?</section>', s, re.S)
    if not m: m = re.search(r'<section[^>]*id="samenstellen"[^>]*>.*?</section>', s, re.S)
    assert m, 'configurator'
    sgc = m.group(0); s = s.replace(sgc, '', 1)
    sgc = sgc.replace('<p class="eyebrow">Samensteller</p><h2>Stel uw thuisbatterij samen</h2>', '<p class="eyebrow">Configurator</p><h2>Stel uw thuisbatterij samen</h2>', 1)
    k = s.find('<section class="tbx-stats"'); k = s.find('</section>', k) + len('</section>')
    s = s[:k] + '\n' + sgc + s[k:]
    # hero: verkoopgericht + configuratorknop + 15 jaar garantie
    s = rep(s, '<p class="tb3-lead">Wij kiezen met u de batterij die past bij uw zonnepanelen en verbruik, passen waar nodig de groepenkast aan en sluiten alles veilig aan volgens NEN 1010. Eén bedrijf voor batterij, meterkast en aansluiting.</p>',
            '<p class="tb3-lead">Haal het maximale uit uw zonnepanelen, ook na 2027. Wij installeren uw thuisbatterij compleet: de batterij die bij u past, de aanpassingen in uw meterkast en slimme sturing die laadt als stroom goedkoop is en levert als hij duur is. Eén bedrijf, één vaste prijs.</p>')
    s = rep(s, '<a class="tb3-lk" href="#samenstellen">Of stel zelf samen</a>', '<a class="btn tb3-gh tb3-cfg" href="#samenstellen">Naar de configurator</a>')
    s = rep(s, '<ul class="tb3-ticks"><li>Vaste prijs vooraf</li>', '<ul class="tb3-ticks"><li>15 jaar garantie</li><li>Vaste prijs vooraf</li>')
    # garantie
    s = rep(s, 'Garantie verschilt per merk en geldt meestal voor een aantal jaren of een aantal laadbeurten. In de offerte staat precies welke garantie u krijgt, op de batterij, de omvormer en ons werk.',
            'Van ons krijgt u 15 jaar garantie. In de offerte staat precies wat de garantie dekt.')
    s = rep(s, "<span>Instellen, testen en uitleg van de app</span></li>", "<span>Instellen, testen en uitleg van de app</span></li><li><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.4\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"m5 12 5 5 9-10\"/></svg><span>15 jaar garantie</span></li>")
    s = rep(s, "<span>Gecertificeerd volgens NEN 1010, NEN 3140 en VCA</span></li>", "<span>Gecertificeerd volgens NEN 1010, NEN 3140 en VCA, met 15 jaar garantie</span></li>")
    # verkoopgerichte kosten-intro
    s = rep(s, '<p>Dat hangt af van de capaciteit, het merk, of er een nieuwe omvormer nodig is en wat er in de meterkast moet gebeuren. Als indicatie:',
            '<p>Minder dan veel mensen denken, en u verdient hem terug. De prijs hangt af van de capaciteit, het merk, of er een nieuwe omvormer nodig is en wat er in de meterkast moet gebeuren. Als indicatie:')
    # opbrengst: 3 manieren + EPEX
    k = s.find('<figure class="tb3-day"'); assert k > 0
    pre = ('<div class="tb7-3"><p class="tb7-h">Een thuisbatterij levert op drie manieren op</p><ul class="tb7-w3" data-tb3-rv>'
           '<li><b>1. Uw eigen zonnestroom</b><span>Overdag opslaan, \'s avonds zelf gebruiken in plaats van dure netstroom kopen.</span></li>'
           '<li><b>2. Geen terugleverkosten</b><span>Wat in de batterij gaat, levert u niet terug. Vanaf 2027 telt dat extra.</span></li>'
           '<li><b>3. Slim handelen</b><span>Met een dynamisch contract laadt hij als stroom goedkoop is en levert hij als hij duur is.</span></li></ul></div>')
    s = s[:k] + pre + s[k:]
    k = s.find('<h3 id="slim-laden-en-ontladen">'); assert k > 0
    s = s[:k] + ('<h3 id="epex">Slim handelen op de EPEX-stroommarkt</h3>' + EPEX3 + EPEX_TXT +
                 '<p><a class="btn btn-cta" href="{{U}}/thuisbatterij-terugverdientijd-berekenen/#dynamisch">Reken uit wat slim handelen u oplevert</a></p>') + s[k:]
    wr(n, s); return 'ok'

def menu_labels():
    n = 0
    for f in os.listdir(C):
        if not f.endswith('.html'): continue
        s = rd(f); t = s
        t = t.replace('<a href="{{U}}/thuisbatterij/#samenstellen">Zelf samenstellen</a>', '<a href="{{U}}/thuisbatterij/#samenstellen">Configurator: zelf samenstellen</a>')
        t = t.replace('<a href="{{U}}/thuisbatterij/#samenstellen">Samenstellen</a>', '<a href="{{U}}/thuisbatterij/#samenstellen">Configurator</a>')
        t = t.replace('<li><a href="{{U}}/thuisbatterij/#samenstellen">Zelf samenstellen</a></li>', '<li><a href="{{U}}/thuisbatterij/#samenstellen">Configurator</a></li>')
        if t != s: wr(f, t); n += 1
    p = os.path.join(R, 'tools', 'tb_4paginas.py'); x = open(p, encoding='utf-8').read()
    x = x.replace('>Zelf samenstellen</a></li><li><a href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">', '>Configurator: zelf samenstellen</a></li><li><a href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">')
    x = x.replace('<a href="{{U}}/thuisbatterij/#samenstellen">Zelf samenstellen</a><a href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">', '<a href="{{U}}/thuisbatterij/#samenstellen">Configurator: zelf samenstellen</a><a href="{{U}}/thuisbatterij-terugverdientijd-berekenen/">')
    x = x.replace('<a href="{{U}}/thuisbatterij/#samenstellen">Samenstellen</a>', '<a href="{{U}}/thuisbatterij/#samenstellen">Configurator</a>')
    x = x.replace("('/thuisbatterij/#samenstellen', 'Zelf samenstellen')", "('/thuisbatterij/#samenstellen', 'Configurator')")
    open(p, 'w', encoding='utf-8').write(x)
    return n

CSS = r'''
/* tb7 verkoop/epex */
.tb3-cfg{border-color:#ffb800;color:#ffd966}
.tb3-cfg:hover{background:#ffb800;color:#0b3d2c}
.tbc-hd{display:block;margin-top:4px;color:#7fd0ab;font-weight:600}
.tb7-3{margin:0 0 20px}
.tb7-h{margin:0 0 10px;font:700 17px/1.3 var(--f-head);color:#16241f}
.tb7-w3{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.tb7-w3 li{padding:14px 16px;border-radius:14px;background:#f2f8f5;border-left:4px solid #2fa36f;opacity:0;transform:translateY(14px);transition:opacity .5s,transform .5s}
.tb7-w3 li:last-child{border-left-color:#ffb800;background:#fff8e6}
.tb7-w3.in li{opacity:1;transform:none}
.tb7-w3.in li:nth-child(2){transition-delay:.15s}.tb7-w3.in li:nth-child(3){transition-delay:.3s}
.tb7-w3 b{display:block;font-size:15px;color:#16241f;margin-bottom:4px}
.tb7-w3 span{font-size:14px;line-height:1.45;color:#4d5d57}
.tb7-ep{list-style:none;margin:14px 0 18px;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;counter-reset:none}
.tb7-ep li{position:relative;padding:16px;border-radius:14px;background:#fff;border:1px solid #e1e9e6;opacity:0;transform:translateY(16px);transition:opacity .5s,transform .5s}
.tb7-ep.in li{opacity:1;transform:none}
.tb7-ep.in li:nth-child(2){transition-delay:.2s}.tb7-ep.in li:nth-child(3){transition-delay:.4s}
.tb7-ep .tb7-n{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#0b3d2c;color:#ffb800;font-weight:800;margin-bottom:8px}
.tb7-ep.in li:nth-child(2) .tb7-n{animation:tb3pulse 1.6s 1s ease-in-out infinite;background:#2fa36f;color:#fff}
.tb7-ep.in li:nth-child(3) .tb7-n{background:#ffb800;color:#0b3d2c}
.tb7-ep b{display:block;font-size:15.5px;color:#16241f;margin-bottom:4px}
.tb7-ep p{margin:0;font-size:14px;line-height:1.45;color:#4d5d57}
.tb7-w{max-width:60em;margin:6px 0 18px}
@media (max-width:980px){.tb7-w3,.tb7-ep{grid-template-columns:1fr}}
'''

if __name__ == '__main__':
    print('js', js()); print('tool', tool()); print('hub', hub()); print('menu', menu_labels())
    cp = os.path.join(A, 'style.css'); st = open(cp, encoding='utf-8').read()
    if '/* tb7 verkoop/epex */' not in st: open(cp, 'a', encoding='utf-8').write(CSS)
    print('css ok')
