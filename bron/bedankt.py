"""Bedankpagina na een offerteaanvraag (zoals bij Laadpuntsnel)."""

WA = "31639246625"


def get(g):
    ic, shell, TEL, TELH = g["ic"], g["shell"], g["TEL"], g["TELH"]

    def page():
        wa = f"https://wa.me/{WA}?text=" + "Hallo%20Van%20Asch%2C%20hierbij%20nog%20aanvullende%20foto%27s%20voor%20mijn%20aanvraag."
        conf = "".join(f'<i style="--x:{x}%;--d:{d}s;--r:{r}deg;--c:{c}"></i>' for x, d, r, c in
                       [(6, .1, 20, "#ffd95a"), (14, .5, -30, "#9fe0c4"), (23, .2, 50, "#fff"), (31, .7, -10, "#ffd95a"), (40, .35, 35, "#9fe0c4"),
                        (52, .05, -45, "#ffd95a"), (61, .6, 15, "#fff"), (70, .25, -25, "#9fe0c4"), (79, .45, 40, "#ffd95a"), (88, .15, -15, "#fff"), (95, .55, 30, "#9fe0c4")])
        check = [("meterkast", "Foto's van uw meterkast", "Met het deurtje open, zodat wij de groepen en de hoofdschakelaar zien."),
                 ("plek", "Foto's van de plek van het werk", "Bijvoorbeeld de keuken, de ruimte of de plek van de nieuwe aansluiting."),
                 ("bouwjaar", "Het bouwjaar van de woning of het pand", "Een schatting is prima."),
                 ("tekening", "Een tekening of leidingschema", "Alleen als u die heeft, bijvoorbeeld van de keukenleverancier.")]
        cl = "".join(f'<li><button type="button" class="bd-ck" aria-pressed="false" data-k="{k}"><span class="bd-box">{ic("check")}</span><span><b>{t}</b><small>{d}</small></span></button></li>' for k, t, d in check)
        fotos = [("p/groepenkast-abb-krachtgroep.jpg", "Groepenkast met krachtgroepen"), ("p/keuken-donker.jpg", "Keuken met kookeiland en railspots"),
                 ("p/renovatie-vloer-leidingen.jpg", "Nieuwe leidingen bij een renovatie"), ("p/verlichting-nissen.jpg", "Ledverlichting in nissen en plafond")]
        fg = "".join(f'<figure><img src="img/{f}" alt="{t}" loading="lazy"><figcaption>{t}</figcaption></figure>' for f, t in fotos)
        main = f'''
<section class="bd-hero"><div class="bd-conf" aria-hidden="true">{conf}</div><div class="c">
<nav class="crumb crumb--l" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Bedankt</span></nav>
<ol class="bd-prog" aria-label="Voortgang"><li class="done">{ic("check")}Ontvangen</li><li class="now"><span></span>Offerte in de maak</li><li><span></span>Uitvoering</li></ol>
<h1>Bedankt voor uw aanvraag<span class="bd-n"></span>!</h1>
<p class="bd-lead">Wij gaan direct voor u aan de slag. U hoort binnen 1 werkdag van ons, met een vaste prijs of een voorstel om eerst bij u te komen kijken.</p>
<p class="bd-sig">Namens het team van Van Asch Elektrotechniek</p>
<ul class="bd-ticks"><li>{ic("check")}<span>Reactie binnen <b>1 werkdag</b></span></li><li>{ic("check")}<span>Vaste prijs vooraf, geen verrassingen</span></li><li>{ic("check")}<span>Een bevestiging staat in uw mailbox</span></li></ul>
<div class="bd-act"><a class="btn btn-cta" href="{wa}">Stuur foto's na via WhatsApp</a><a class="btn bd-ghost" href="index.html">Naar de homepage</a></div>
</div></section>

<section class="x-sec"><div class="c">
<p class="bd-eb">Even belangrijk</p>
<div class="bd-3">
<div class="bd-c"><span class="ad-i">{ic("mail")}</span><b>Check uw mail, ook de spammap</b><p>U krijgt een bevestiging van Van Asch Elektrotechniek. Staat die er niet? Kijk dan even in uw spammap.</p></div>
<div class="bd-c"><span class="ad-i">{ic("phone")}</span><b>Neem op als wij bellen</b><p>Wij bellen mogelijk vanaf {TEL}. Sla het nummer gerust op.</p></div>
<div class="bd-c bd-c--st"><span class="ad-i">{ic("alert")}</span><b>Storing met spoed?</b><p>Wacht dan niet op de offerte. Bel direct <a href="tel:{TELH}">{TEL}</a>, wij zijn 24/7 bereikbaar.</p></div>
</div></div></section>

<section class="x-sec x-sec--stone"><div class="c bd-2">
<div><p class="bd-eb">Tip van de monteur</p><h2>Heeft u alles meegestuurd?</h2>
<p class="x-lead">Met foto's en een paar gegevens maken wij uw offerte zo scherp mogelijk. Tik aan wat u al heeft gestuurd. Mist er nog iets? Stuur het gewoon na.</p>
<p class="bd-tip">💡 Maak de foto van uw meterkast met het deurtje open, zodat wij de groepen en de hoofdschakelaar goed kunnen zien.</p>
<div class="bd-act bd-act--l"><a class="btn btn-cta" href="{wa}">Stuur het na via WhatsApp</a><a class="btn btn-line" href="mailto:info@vasch.nl?subject=Aanvulling%20op%20mijn%20aanvraag">Of per mail</a></div></div>
<ul class="bd-cl">{cl}</ul>
</div></section>

<section class="x-sec"><div class="c">
<div class="x-split"><div><h2>Zo gaat het nu verder</h2></div><p class="x-lead">Stap 1 heeft u al gezet. De rest regelen wij.</p></div>
<ol class="bd-st">
<li class="done"><span>{ic("check")}</span><b>Aanvraag ontvangen</b><p>Wij bekijken uw gegevens en de situatie bij uw woning of pand.</p></li>
<li><span>2</span><b>U ontvangt een offerte</b><p>Binnen 1 werkdag een helder overzicht van het werk en de prijs. Missen wij iets, dan bellen wij u even.</p></li>
<li><span>3</span><b>Akkoord en planning</b><p>Na uw akkoord plannen wij samen een datum die u uitkomt.</p></li>
<li><span>4</span><b>Uitvoering en oplevering</b><p>Wij voeren het werk uit volgens NEN 1010 en leveren op met een groepenschema.</p></li>
</ol></div></section>

<section class="x-sec x-sec--tight"><div class="c">
<div class="x-head"><h2>Zo ziet ons werk eruit</h2><a class="x-headlink" href="projecten.html">Alle projecten</a></div>
<div class="bd-f">{fg}</div>
</div></section>
<script>(function(){{try{{var n=sessionStorage.getItem('vasch_naam');if(n){{document.querySelector('.bd-n').textContent=', '+n.split(' ')[0]}}var d=sessionStorage.getItem('vasch_dienst')||'';if(!/keuken/i.test(d)){{var t=document.querySelector('.bd-ck[data-k=tekening]');t&&t.closest('li').remove()}}}}catch(e){{}}
document.querySelectorAll('.bd-ck').forEach(function(b){{b.addEventListener('click',function(){{b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')!=='true')}})}})}})();</script>
'''
        return shell("Bedankt voor uw aanvraag | Van Asch Elektrotechniek", "Bedankt voor uw aanvraag bij Van Asch Elektrotechniek. U hoort binnen 1 werkdag van ons.",
                     "bedankt.html", main, "{}", '<meta name="robots" content="noindex">', "page-bd")
    return {"bedankt.html": page}
