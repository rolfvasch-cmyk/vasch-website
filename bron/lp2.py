"""Strakke, kortere landingspagina's: plaatsen en diensten."""
import json, re
import plaatsen, diensten
from blocks import reviews, cards
import seo_long

def first(s, n=1):
    parts = re.split(r'(?<=[.!?])\s+', s.strip())
    return " ".join(parts[:n])

SVC = [("Keuken voorbereiden","Sloop, elektra, water, stucwerk en schilderwerk.","keukeninstallatie.html"),
       ("Groepenkast vervangen","Nieuwe kast met aardlekautomaten, meestal in één dag.","groepenkast-vervangen.html"),
       ("Storingen 24/7","Dag en nacht bereikbaar bij stroomuitval.","storingen.html"),
       ("Kookgroep en perilex","Klaar voor koken op inductie.","inductiekookplaat-aansluiten.html"),
       ("Verlichting","Binnen, buiten en in de tuin.","verlichting.html"),
       ("Stopcontacten","Bijplaatsen, verplaatsen en aarden.","stopcontacten.html"),
       ("Bedrijfsinstallaties","Aanleg, onderhoud en NEN 3140.","bedrijfsinstallaties.html"),
       ("Thuisbatterij","Opslag voor uw zonnestroom.","thuisbatterij.html")]

def get(g):
    ic, shell, TEL, TELH, URL, pslug = g["ic"], g["shell"], g["TEL"], g["TELH"], g["URL"], g["pslug"]
    from kaarten import wijkkaart

    def rows(items):
        return "".join(f'<a class="x-row" href="{u}"><b>{t}</b><span>{d}</span>{ic("arrow")}</a>' for t,d,u in items)

    def cta(h, of="offerte.html"):
        return f'''<section class="x-cta"><div class="c"><h2>{h}</h2><div class="x-cta-b"><a class="btn btn-cta" href="{of}">Offerte aanvragen</a><a class="x-cta-tel" href="tel:{TELH}">{ic("phone")} {TEL}</a></div></div></section>'''

    def city(c):
        n = c["n"]
        faqs = c["faq"] + [(f"Wat kost een elektricien in {n}?","U krijgt altijd een vaste prijs vooraf, na een opname of op basis van foto's."),
                           (f"Zijn jullie in {n} ook 's nachts bereikbaar?",f"Ja. Bij een storing zijn wij 24/7 bereikbaar op {TEL}.")]
        faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)
        buren = "".join(f'<a href="{pslug(b)}.html">{b}</a>' for b in c["buren"])
        kern = ", ".join(c["kern"][:-1]) + " en " + c["kern"][-1] if len(c["kern"]) > 1 else c["kern"][0]
        main = f'''
<section class="x-hero"><div class="c x-hg">
<div><nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <a href="werkgebied.html">Werkgebied</a> / <span>{n}</span></nav>
<h1>Elektricien in {n}</h1>
<p class="x-lead">{c["intro"][0]}</p>
<div class="x-act"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="btn btn-line" href="tel:{TELH}">{ic("phone")} {TEL}</a></div>
<ul class="x-ticks"><li>24/7 storingsdienst</li><li>Vaste prijs vooraf</li><li>NEN 1010 en NEN 3140</li></ul></div>
<div class="x-img"><img src="img/{c["img"]}" alt="Werk van Van Asch Elektrotechniek, elektricien voor {n}" style="object-position:{c["pos"]}" fetchpriority="high"></div>
</div></section>

<section class="x-sec"><div class="c">
<div class="x-head"><h2>Wat wij doen in {n}</h2><p class="x-lead">Voor woningen en bedrijven in {kern}.</p></div>
{cards(ic)}
</div></section>

{wijkkaart(n, ic)}

<section class="x-sec"><div class="c x-split">
<div><h2>Woningen in {n}</h2></div>
<div><p class="x-lead">{first(c["woon"], 2)}</p>
<a class="x-strip" href="meterkast-check.html"><span class="x-strip-t"><b>Is uw meterkast nog in orde?</b><span>Doe de gratis meterkast-check in 1 minuut.</span></span>{ic("arrow")}</a></div>
</div></section>

{reviews(ic, "Wat klanten zeggen")}
<section class="x-sec x-sec--stone"><div class="c x-split">
<div><h2>Vragen over elektra in {n}</h2></div><div class="x-faq">{faq}</div>
</div></section>

<section class="x-sec x-sec--tight2"><div class="c x-near"><b>Ook actief in</b><div class="x-chips">{buren}<a href="werkgebied.html">Heel het werkgebied</a></div></div></section>
{cta(f"Elektricien nodig in {n}?")}
'''
        page = pslug(n) + ".html"
        ld = json.dumps({"@context":"https://schema.org","@graph":[
            {"@type":"Service","name":f"Elektricien {n}","serviceType":"Elektrotechnische installaties, keukenvoorbereiding en storingen","provider":{"@id":URL+"/#org"},"areaServed":{"@type":"City","name":n},"url":URL+"/"+page},
            {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]},
            {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":URL+"/"},{"@type":"ListItem","position":2,"name":"Werkgebied","item":URL+"/werkgebied.html"},{"@type":"ListItem","position":3,"name":n,"item":URL+"/"+page}]}]},ensure_ascii=False)
        return shell(f"Elektricien {n} | Storing 24/7, groepenkast, keuken | Van Asch",
                     f"Elektricien in {n}: storingen (24/7), groepenkast vervangen, kookgroep, keuken voorbereiden en verlichting. Vaste prijs vooraf. Van Asch Elektrotechniek uit Amersfoort.",
                     page, main, ld, "", "page-lp2")

    def dienst(d):
        signs = "".join(f"<li>{s}</li>" for s in d["signs"])
        steps = "".join(f'<li><span>{n}</span><b>{t}</b><p>{first(x)}</p></li>' for n,(t,x) in enumerate(d["steps"],1))
        faqs = d["faq"] + seo_long.EXTRA_FAQ.get(d["slug"], [])
        faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)
        longhtml = seo_long.html(d["slug"], ic)
        pl = "".join(f'<a href="{pslug(p)}.html">{p}</a>' for p in diensten.PL)
        rel = "".join(f'<a class="x-row" href="{r}.html"><b>{diensten.TITLES.get(r,r)}</b><span></span>{ic("arrow")}</a>' for r in d["rel"])
        of = f'offerte.html?dienst={d["key"]}'
        chk = f'<a class="x-strip" href="meterkast-check.html"><span class="x-strip-t"><b>Twijfelt u over uw meterkast?</b><span>Doe de gratis meterkast-check in 1 minuut.</span></span>{ic("arrow")}</a>' if d.get("check") else ""
        main = f'''
<section class="x-hero"><div class="c x-hg">
<div><nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <a href="diensten.html">Diensten</a> / <span>{d["eb"]}</span></nav>
<h1>{d["h1"]}</h1>
<p class="x-lead">{first(d["sub"], 2)}</p>
<div class="x-act"><a class="btn btn-cta" href="{of}">Offerte aanvragen</a><a class="btn btn-line" href="tel:{TELH}">{ic("phone")} {TEL}</a></div>
<ul class="x-ticks"><li>Vaste prijs vooraf</li><li>Reactie binnen 1 werkdag</li><li>Volgens NEN 1010</li></ul></div>
{hero_visual(d)}
</div></section>

<section class="x-sec"><div class="c x-split">
<div><h2>{d["why_h"]}</h2><p class="x-lead">{first(d["why"])}</p></div>
<div><ul class="x-ticklist">{signs}</ul>{chk}</div>
</div></section>
{__import__("fotos").row(d["slug"])}{__import__("fotos").video_verlichting() if d["slug"]=="verlichting" else ""}
{longhtml}
<section class="x-sec x-sec--stone"><div class="c">
<div class="x-split"><div><h2>Zo werken wij</h2></div><p class="x-lead">Van aanvraag tot oplevering, met één aanspreekpunt.</p></div>
<ol class="sd-st x-steps">{steps}</ol>
</div></section>

{reviews(ic, "Wat klanten zeggen")}
<section class="x-sec"><div class="c x-split">
<div><h2>Veelgestelde vragen</h2></div><div class="x-faq">{faq}</div>
</div></section>

<section class="x-sec x-sec--stone"><div class="c x-split">
<div><h2>Ook interessant</h2></div>
<div><div class="x-rows x-rows--1">{rel}</div><div class="x-near" style="margin-top:28px"><b>{d["eb"]} in</b><div class="x-chips">{pl}</div></div></div>
</div></section>
{cta(f"{d['eb']} nodig?", of)}
'''
        ld = json.dumps({"@context":"https://schema.org","@graph":[
            {"@type":"Service","name":d["eb"],"serviceType":d["eb"],"provider":{"@id":URL+"/#org"},"areaServed":diensten.PL,"url":URL+"/"+d["slug"]+".html"},
            {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]},
            {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":URL+"/"},{"@type":"ListItem","position":2,"name":"Diensten","item":URL+"/diensten.html"},{"@type":"ListItem","position":3,"name":d["eb"],"item":URL+"/"+d["slug"]+".html"}]}]},ensure_ascii=False)
        return shell(d["title"], d["desc"], d["slug"]+".html", main, ld, "", "page-ds2")

    def overzicht():
        from header2 import WONING, BEDRIJF
        def grid(items):
            return '<div class="x-cards x-cards--2">' + "".join(f'<a class="x-card" href="{u}"><span class="lo-badge">{ic(i)}</span><span class="x-card-t"><b>{t}</b><small>{d}</small></span>{ic("arrow")}</a>' for i,t,d,u in items) + '</div>'
        main = f'''
<section class="lo-hero"><div class="c">
<nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Diensten</span></nav>
<h1>Onze diensten</h1>
<p class="lo-lead">Van een nieuwe groepenkast tot de complete elektra van een bedrijfspand. En als specialiteit: uw keuken klaarmaken voor montage.</p>
</div></section>
<section class="x-sec x-sec--tight"><div class="c">
<a class="dv-feat" href="keukeninstallatie.html"><span><small>Onze specialiteit</small><b>Keuken voorbereiden</b><em>Sloop, elektra, water en afvoer, stucwerk en schilderwerk door één partij, volgens het leidingschema.</em></span><span class="mm-go">Bekijk {ic("arrow")}</span></a>
<div class="dv-g"><div><h2 class="dv-h">Voor uw woning</h2>{grid(WONING)}</div><div><h2 class="dv-h">Voor bedrijf en bouw</h2>{grid(BEDRIJF)}</div></div>
<div class="dv-row"><a class="hm-st" href="storingen.html"><span class="ct2-dot"></span><span class="hm-st-t"><b>Storingsdienst 24/7</b><small>Stroom uitgevallen of aardlek die afslaat? Wij komen eraan.</small></span><span class="hm-st-tel">{ic("phone")} {TEL}</span></a>
<a class="dv-lp" href="https://laadpuntsnel.nl"><span class="lo-badge">{ic("car")}</span><span><b>Laadpaal nodig?</b><small>Die installeren wij via ons zusterbedrijf Laadpuntsnel.</small></span>{ic("arrow")}</a></div>
</div></section>
{cta("Weet u niet precies wat u nodig heeft?")}
'''
        return shell("Diensten | Elektrotechniek voor woning en bedrijf | Van Asch Elektrotechniek",
                     "Alle diensten van Van Asch Elektrotechniek: keuken voorbereiden, meterkast en groepenkast, elektra bij verbouwing, nieuwbouw en renovatie, bedrijfsinstallaties, NEN 3140, thuisbatterij, beveiliging en storingsdienst 24/7.",
                     "diensten.html", main, "{}", "", "page-dv")

    def hero_visual(d):
        if d["slug"] == "inductiekookplaat-aansluiten":
            from widgets import inductie_svg
            return f'<div class="x-img x-img--anim">{inductie_svg()}</div>'
        import fotos
        img, pos = fotos.HERO.get(d["slug"], (d["img"], d["pos"]))
        return f'<div class="x-img"><img src="img/{img}" alt="{d["eb"]} door Van Asch Elektrotechniek" style="object-position:{pos}" fetchpriority="high"></div>'

    def redirect(to):
        return f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Doorgestuurd</title><link rel="canonical" href="{URL}/{to}"><meta http-equiv="refresh" content="0; url={to}"><meta name="robots" content="noindex"></head><body><a href="{to}">Ga verder</a></body></html>'
    out = {"diensten.html": overzicht}
    for _o,_n in [("kookgroep-aanleggen","inductiekookplaat-aansluiten"),("van-gas-naar-inductie","inductiekookplaat-aansluiten"),("leidingschema","keukeninstallatie"),("quooker-aansluiten","keukeninstallatie"),("ikea-keuken-voorbereiden","keukeninstallatie")]:
        out[_o+".html"] = (lambda n=_n: redirect(n+".html"))
    for c in plaatsen.CITIES:
        out[pslug(c["n"])+".html"] = (lambda c=c: city(c))
    for d in diensten.D:
        if d["slug"] == "storingen": continue
        out[d["slug"]+".html"] = (lambda d=d: dienst(d))
    return out
