"""Homepage, korter en in dezelfde stijl als de rest."""
from blocks import reviews, cards, checks, rating_inline
from huis import huis
from header2 import WONING, BEDRIJF
HOME_CARDS = [(i,t,d,u) for i,t,d,u in WONING+BEDRIJF]

def get(g):
    ic, shell, TEL, TELH, URL, pslug = g["ic"], g["shell"], g["TEL"], g["TELH"], g["URL"], g["pslug"]
    from widgets import keuken_beweegt
    from kaarten import regiokaart
    MERKEN, STEPS, FAQ, PLAATSEN, jsonld = g["MERKEN"], g["STEPS"], g["FAQ"], g["PLAATSEN"], g["jsonld"]

    def page():
        import kennis
        KB = "".join(f'<a class="x-card kb-c" href="kennisbank-{a["slug"]}.html"><span class="pj-tag">{a["cat"]}</span><span class="x-card-t"><b>{a["t"]}</b></span>{ic("arrow")}</a>' for a in kennis.A[:3])
        H1 = " ".join(f'<span class="w" style="--i:{i}">{w}</span>' for i,w in enumerate("Goed aangesloten, van meterkast tot keuken.".split()))
        merken = "".join(f'<span class="mk-{k}">{n}</span>' for k,n in MERKEN*4)
        steps = "".join(f'<li><span>{n}</span><b>{t}</b><p>{d}</p></li>' for n,(t,d) in enumerate(STEPS,1))
        faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ[:6])
        chips = "".join(f'<a href="{pslug(p)}.html">{p}</a>' for p in PLAATSEN)
        main = f'''
<section class="hh"><div class="c hh-g">
<div class="hh-t">
<p class="hh-eb"><span class="h2-pulse"></span>Elektricien in Amersfoort en Midden-Nederland</p>
<h1>{H1}</h1>
<p class="hh-sub">Groepenkasten, keukens, storingen en complete installaties. Volgens NEN 1010, met een vaste prijs vooraf en één aanspreekpunt.</p>
<div class="hh-act"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="btn btn-ghost" href="tel:{TELH}">{ic("phone")} {TEL}</a></div>
<div class="hh-rv">{rating_inline()}</div>
</div>
<div class="hh-v">{huis()}</div>
</div>
<div class="c hh-spot">
<a class="hs hs--s" href="storingen.html"><span class="hs-tag"><span class="ct2-dot"></span>Nu bereikbaar, 24/7</span><b>Storing?</b><span class="hs-d">Stroom uitgevallen of aardlek die blijft afslaan? Wij komen eraan.</span><span class="hs-tel">{ic("phone")} {TEL}</span></a>
<a class="hs hs--c" href="meterkast-check.html"><span class="hs-tag">Gratis, 1 minuut</span><b>Meterkast-check</b><span class="hs-d">Is uw groepenkast nog veilig, of is vervangen verstandig?</span><span class="hs-go">Start de check {ic("arrow")}</span></a>
<a class="hs hs--q" href="offerte.html"><span class="hs-tag">Vrijblijvend, binnen 1 werkdag reactie</span><b>Offerte aanvragen</b><span class="hs-d">Kies uw klus, stuur een foto mee en ontvang een vaste prijs.</span><span class="hs-go">Naar de offerte {ic("arrow")}</span></a>
</div></section>
<section class="mk" aria-label="Merken waarmee wij werken"><div class="c mk-g"><p>Merken waarmee wij werken</p>
<div class="mk-v"><div class="mk-t">{merken}</div></div></div></section>

<section class="x-sec"><div class="c">
<div class="x-head"><h2>Waarmee kunnen wij u helpen?</h2><a class="x-headlink" href="diensten.html">Alle diensten {ic("arrow")}</a></div>
{cards(ic, HOME_CARDS)}
</div></section>

{keuken_beweegt(ic)}



<section class="x-sec"><div class="c hm-zk">
<img src="img/graafwerk.jpg" alt="Monteur van Van Asch legt een grondkabel aan" loading="lazy">
<div><h2 class="x-h2">Vaste elektricien voor uw bedrijf</h2>
<p class="x-lead">Voor kantoren, bedrijfsunits, winkels en VvE's. Wij kennen uw installatie, houden hem veilig en zorgen dat u voldoet aan de NEN 3140.</p>
<ul class="x-ticklist x-ticklist--1"><li>NEN 3140-inspectie met rapport</li><li>Storingsdienst met vast aanspreekpunt</li><li>Elektra voor aannemers, nieuwbouw en renovatie</li></ul>
<div class="x-act"><a class="btn btn-dark" href="bedrijfsinstallaties.html">Zakelijke diensten</a><a class="btn btn-line" href="nen-3140-inspectie.html">NEN 3140-inspectie</a></div></div>
</div></section>

<section class="x-sec x-sec--stone"><div class="c">
<div class="x-head"><h2>Zo werken wij</h2><p class="x-lead">Eén aanspreekpunt, van aanvraag tot oplevering.</p></div>
<ol class="sd-st x-steps x-steps--5">{steps}</ol>
</div></section>

{reviews(ic, "Wat klanten zeggen")}

<section class="x-sec"><div class="c hm-ab">
<div><h2 class="x-h2">Elektrotechniek uit Amersfoort</h2>
<p class="x-lead">Van Asch Elektrotechniek B.V. is een installatiebedrijf aan het Bitterkruid in Amersfoort. Wij werken voor particulieren, bedrijven, VvE's en aannemers, volgens NEN 1010 en NEN 3140 en VCA-gecertificeerd.</p>
<p class="x-lead" style="margin-top:12px">Laadpalen installeren wij via ons zusterbedrijf <a href="https://laadpuntsnel.nl">Laadpuntsnel</a>.</p>
<div class="x-act"><a class="btn btn-dark" href="over-ons.html">Over ons</a><a class="btn btn-line" href="contact.html">Contact</a></div></div>
<img src="img/team-bus.jpg" alt="Monteurs van Van Asch Elektrotechniek" loading="lazy">
</div></section>

<section class="x-sec"><div class="c"><div class="x-head"><h2>Uit de kennisbank</h2><a class="x-headlink" href="kennisbank.html">Alle artikelen {ic("arrow")}</a></div>
<div class="x-cards x-cards--3">{KB}</div></div></section>

<section class="x-sec x-sec--stone"><div class="c x-split">
<div><h2>Veelgestelde vragen</h2><p class="x-lead">Staat uw vraag er niet tussen? Bel ons, wij denken graag mee.</p></div><div class="x-faq">{faq}</div>
</div></section>

<section class="x-sec"><div class="c hm-rg2">
<div><h2 class="x-h2">Vanuit Amersfoort, in heel Midden-Nederland</h2><p class="x-lead">Kies uw plaats voor meer informatie over uw wijk.</p><div class="x-chips" style="margin-top:22px">{chips}</div></div>
<div class="hm-map">{regiokaart(ic,"compact")}</div>
</div></section>

<section class="x-cta"><div class="c"><h2>Elektra laten regelen?</h2><div class="x-cta-b"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="x-cta-tel" href="tel:{TELH}">{ic("phone")} {TEL}</a></div></div></section>
'''
        return shell('Elektricien Amersfoort | Van Asch Elektrotechniek | 24/7 storingsdienst',
                     'Elektricien in Amersfoort en Midden-Nederland. Keuken voorbereiden, groepenkast vervangen, kookgroep, storingen (24/7), verlichting en NEN 3140. Vaste prijs vooraf.',
                     '', main, jsonld())
    return {"index.html": page}
