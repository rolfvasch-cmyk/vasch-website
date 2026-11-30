"""Homepage, korter en in dezelfde stijl als de rest."""
from blocks import reviews, cards, checks, rating_inline
from huis import huis
from header2 import WONING, BEDRIJF
HOME_CARDS = [(i,t,d,u) for i,t,d,u in WONING] + [x for x in BEDRIJF if x[3]=="bedrijfsinstallaties.html"]

def get(g):
    ic, shell, TEL, TELH, URL, pslug = g["ic"], g["shell"], g["TEL"], g["TELH"], g["URL"], g["pslug"]
    from widgets import keuken_beweegt
    MERKEN, STEPS, FAQ, PLAATSEN, jsonld = g["MERKEN"], g["STEPS"], g["FAQ"], g["PLAATSEN"], g["jsonld"]

    def page():
        import kennis
        KB = "".join(f'<a class="x-card kb-c" href="kennisbank-{a["slug"]}.html"><span class="pj-tag">{a["cat"]}</span><span class="x-card-t"><b>{a["t"]}</b></span>{ic("arrow")}</a>' for a in kennis.A[:3])
        H1 = " ".join(f'<span class="w" style="--i:{i}">{w}</span>' for i,w in enumerate("Elektrotechniek voor woning, bedrijf en bouw".split()))
        merken = "".join(f'<span class="mk-{k}">{n}</span>' for k,n in MERKEN*4)
        steps = "".join(f'<li><span>{n}</span><b>{t}</b><p>{d}</p></li>' for n,(t,d) in enumerate(STEPS,1))
        faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ[:6])
        chips = "".join(f'<a href="{pslug(p)}.html">{p}</a>' for p in PLAATSEN)
        PIJLERS = [
            ("p/groepenkast-nieuw-3fase.jpg","50% 40%","Woning","Elektra in en om huis",
             "Van een nieuwe groepenkast tot de complete elektra bij een verbouwing.",
             [("Meterkast of groepenkast vervangen","groepenkast-vervangen.html"),("Krachtstroom en 3-fase","3-fase-aansluiting.html"),("Elektra aanleggen","elektrotechnische-installaties.html"),("Verlichting","verlichting.html")],"diensten.html"),
            ("p/meterruimte-vve.jpg","35% 45%","Bedrijven en VvE's","Installaties voor bedrijfspanden",
             "Kantoren, bedrijfsunits, winkels en appartementengebouwen: aanleg, onderhoud en keuring.",
             [("Elektricien voor bedrijven","bedrijfsinstallaties.html"),("Beheer en onderhoud, ook VvE","beheer-onderhoud.html"),("NEN 3140-inspectie","nen-3140-inspectie.html"),("Beveiliging","beveiliging.html")],"bedrijfsinstallaties.html"),
            ("p/nieuwbouw-vloer.jpg","50% 55%","Bouw en renovatie","Voor aannemers en opdrachtgevers",
             "Leidingwerk in de vloer, complete installaties volgens tekening en renovatie van bestaande panden.",
             [("Nieuwbouw en renovatie","nieuwbouw-renovatie.html"),("Elektra bij verbouwing","elektrotechnische-installaties.html"),("Groepenkast uitbreiden","groepenkast-uitbreiden.html"),("Projecten bekijken","projecten.html")],"nieuwbouw-renovatie.html"),
        ]
        pij = "".join(f"""<article class="pl3-c"><a class="pl3-img" href="{m}"><img src="img/{f}" alt="{t}: werk van Van Asch Elektrotechniek" loading="lazy" style="object-position:{pos}"></a>
<div class="pl3-b"><p class="pl3-k">{k}</p><h3><a href="{m}">{t}</a></h3><p>{d}</p><ul>{''.join(f'<li><a href="{u}">{n}</a></li>' for n,u in ls)}</ul></div></article>""" for f,pos,k,t,d,ls,m in PIJLERS)
        STRIP = [("p/keuken-donker.jpg","Keuken met kookeiland en railspots"),("p/meterruimte-vve.jpg","Meterruimte met tussenmeters"),
                 ("p/verlichting-nissen.jpg","Ledverlichting in nissen en plafond"),("p/nieuwbouw-leidingen.jpg","Elektra en water in de vloer"),
                 ("p/groepenkast-uitgebreid.jpg","Groepenkast uitgebreid"),("p/batterijopslag-bedrijf.jpg","Energieopslag bij een bedrijf"),
                 ("p/keuken-ruw-2.jpg","Keuken na de sloop, nieuwe leidingen"),("p/verlichting-hal.jpg","Railspots en wandlampen in de hal")]
        strip = "".join(f'<figure><img src="img/{f}" alt="{t}" loading="lazy"><figcaption>{t}</figcaption></figure>' for f,t in STRIP)
        main = f'''
<div class="intro" aria-hidden="true"><span class="intro-bg"></span><video class="intro-v" muted playsinline preload="auto" poster="img/logo-intro.jpg" width="832" height="400"><source src="img/logo-intro.webm" type="video/webm"><source src="img/logo-intro.mp4" type="video/mp4"></video></div>
<script>(function(){{var i=document.currentScript.previousElementSibling,d=document.documentElement,v=i.querySelector('video'),done=0;try{{if(sessionStorage.getItem('vi')||matchMedia('(prefers-reduced-motion:reduce)').matches){{i.remove();return}}sessionStorage.setItem('vi','1')}}catch(e){{}}
d.classList.add('intro-on','vi-hide');scrollTo(0,0);i.classList.add('go');
function fly(){{if(done)return;done=1;var l=document.querySelector('.logo img'),q=v.getBoundingClientRect();if(l){{var r=l.getBoundingClientRect();if(r.width&&r.top>-60){{var s=r.width/(q.width*.903);v.style.transform='translate('+(r.left-q.left-q.width*.048*s)+'px,'+(r.top-q.top-q.height*.128*s)+'px) scale('+s+')'}}}}i.classList.add('fly');d.classList.remove('intro-on');setTimeout(function(){{d.classList.remove('vi-hide');i.remove()}},880)}}
v.addEventListener('ended',function(){{setTimeout(fly,350)}});v.addEventListener('error',fly,true);
var p=v.play();if(p&&p.catch)p.catch(function(){{setTimeout(fly,900)}});setTimeout(fly,4200)}})();</script>
<section class="hh"><div class="c hh-g">
<div class="hh-t">
<h1><span class="hh-eb"><span class="h2-pulse"></span>Elektrotechnisch installatiebedrijf in Amersfoort en Midden-Nederland</span><span class="hh-h1">{H1}</span></h1>
<p class="hh-sub">Van een nieuwe meterkast tot de complete installatie van een bedrijfspand. Volgens NEN 1010 en NEN 3140, met een vaste prijs vooraf en één aanspreekpunt. Vanuit Amersfoort, in Midden-Nederland en landelijk.</p>
<div class="hh-act"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="btn btn-ghost" href="tel:{TELH}">{ic("phone")} {TEL}</a></div>
<ul class="hh-ticks"><li>NEN 1010</li><li>NEN 3140</li><li>VCA</li><li>Storingsdienst 24/7</li></ul>
</div>
<div class="hh-v">{huis()}</div>
</div>
<div class="c hh-spot">
<a class="hs hs--s" href="storingen.html"><span class="hs-tag"><span class="ct2-dot"></span>Nu bereikbaar, 24/7</span><b>Storing?</b><span class="hs-d">Stroom uitgevallen of aardlek die blijft afslaan? Wij komen eraan.</span><span class="hs-tel">{ic("phone")} {TEL}</span></a>
<a class="hs hs--q" href="meterkast-check.html"><span class="hs-tag">Keuzehulp, 1 minuut</span><b>Meterkast-check</b><span class="hs-d">Is uw groepenkast nog veilig, of is vervangen verstandig?</span><span class="hs-go">Start de check {ic("arrow")}</span></a>
<a class="hs hs--q" href="keuken-check.html#start"><span class="hs-tag">Keuzehulp, 1 minuut</span><b>Keuken-check</b><span class="hs-d">Hoeveel groepen heeft uw nieuwe keuken nodig?</span><span class="hs-go">Start de check {ic("arrow")}</span></a>
</div></section>

<section class="x-sec"><div class="c">
<div class="x-head"><h2>Wat wij doen</h2><a class="x-headlink" href="diensten.html">Alle diensten {ic("arrow")}</a></div>
<div class="pl3">{pij}</div>
</div></section>

{keuken_beweegt(ic)}

<section class="x-sec pj-st"><div class="c">
<div class="x-head"><h2>Uit ons eigen werk</h2><a class="x-headlink" href="projecten.html">Alle projecten {ic("arrow")}</a></div>
</div><div class="pj-st-r">{strip}</div></section>

<section class="x-sec x-sec--stone"><div class="c">
<div class="x-head"><h2>Zo werken wij</h2><p class="x-lead">Eén aanspreekpunt, van aanvraag tot oplevering.</p></div>
<ol class="sd-st x-steps x-steps--5">{steps}</ol>
</div></section>

{reviews(ic, "Wat klanten zeggen")}

<section class="x-sec x-sec--stone"><div class="c x-split">
<div><h2>Veelgestelde vragen</h2><p class="x-lead">Staat uw vraag er niet tussen? Bel ons, wij denken graag mee.</p></div><div class="x-faq">{faq}</div>
</div></section>

<section class="x-cta"><div class="c"><h2>Elektra laten regelen?</h2><div class="x-cta-b"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="x-cta-tel" href="tel:{TELH}">{ic("phone")} {TEL}</a></div></div></section>
'''
        return shell('Elektricien Amersfoort | Van Asch Elektrotechniek | 24/7 storingsdienst',
                     'Elektricien in Amersfoort en Midden-Nederland. Keuken voorbereiden, groepenkast vervangen, kookgroep, storingen (24/7), verlichting en NEN 3140. Vaste prijs vooraf.',
                     '', main, jsonld())
    return {"index.html": page}
