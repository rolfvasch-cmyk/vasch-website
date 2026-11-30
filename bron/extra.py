"""Projecten, sitemap.xml en robots.txt."""
import json, datetime

PROJ = [
 ("groepenkast","Groepenkast","Groepenkast vervangen, 3-fase","Woning, Amersfoort","img/groepenkast-abb.jpg","Oude kast met draaistoppen vervangen door een 3-fase ABB-groepenkast met aardlekautomaten, klaar voor inductie en een laadpaal.","50% 30%"),
 ("uitbreiding","Uitbreiding","Kookgroep en extra groepen","Woning, Leusden","img/meterkast-installatie.jpg","Bestaande kast uitgebreid met een kookgroep voor inductie en aparte groepen voor oven en vaatwasser.","50% 40%"),
 ("grondkabel","Grondkabel","Voeding naar tuinhuis","Woning, Soest","img/graafwerk.jpg","Grondkabel gelegd naar het tuinhuis, met eigen groep en buitenstopcontacten.","50% 50%"),
 ("batterij","Thuisbatterij","Thuisbatterij met eigen groep","Woning, regio Amersfoort","img/thuisbatterij-installatie.jpg","Thuisbatterij geplaatst en aangesloten op een eigen groep in de meterkast.","50% 50%"),
 ("meterkast","Meterkast","Nieuwe meterkast na renovatie","Woning, regio Amersfoort","img/meterkast-nieuw.jpg","Complete meterkast vernieuwd tijdens een renovatie, doorgemeten en opgeleverd met schema.","50% 40%"),
]

def get(g):
    shell, ic, URL, TEL, TELH = g["shell"], g["ic"], g["URL"], g["TEL"], g["TELH"]
    PAGES = g["PAGES"]
    def projecten():
        cats = sorted({p[1] for p in PROJ})
        fil = '<button class="pj-f on" data-f="">Alle</button>' + "".join(f'<button class="pj-f" data-f="{c}">{c}</button>' for c in cats)
        cards = "".join(f'''<article class="pj" data-c="{c}"><img src="{img}" alt="{t}" loading="lazy" style="object-position:{op}"><div><span class="tag">{c}</span><h2>{t}</h2><small>{w}</small><p>{d}</p></div></article>''' for k,c,t,w,img,d,op in PROJ)
        main = f'''
<section class="lp-hero"><div class="c">
<nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Projecten</span></nav>
<p class="eyebrow">Projecten</p><h1>Recent opgeleverd in Amersfoort en omgeving</h1>
<p class="hero-sub" style="max-width:40em">Een greep uit ons werk: groepenkasten, keukens, uitbreidingen en duurzame installaties bij woningen en bedrijven in Midden-Nederland.</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="c">
<div class="pj-fs" role="group" aria-label="Filter projecten">{fil}</div>
<div class="pj-g" id="pjg">{cards}</div>
</div></section>
<section class="sec"><div class="c"><div class="cta"><div><h2>Ook zo'n project?</h2><p style="margin:0">Vraag een offerte aan of bel ons. Wij reageren binnen 1 werkdag.</p></div>
<div class="b"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="btn btn-ghost" href="tel:{TELH}">{ic("phone")} Bel {TEL}</a></div></div></div></section>'''
        ld = json.dumps({"@context":"https://schema.org","@type":"CollectionPage","name":"Projecten Van Asch Elektrotechniek","url":URL+"/projecten.html"},ensure_ascii=False)
        return shell("Projecten | Groepenkasten, keukens en installaties | Van Asch","Bekijk recente projecten van Van Asch Elektrotechniek in Amersfoort en Midden-Nederland: groepenkasten, keukeninstallaties, uitbreidingen en thuisbatterijen.","projecten.html",main,ld)
    def sitemap():
        d = datetime.date.today().isoformat()
        urls = "".join(f"<url><loc>{URL}/{'' if k=='index.html' else k}</loc><lastmod>{d}</lastmod></url>" for k in PAGES if k.endswith(".html") and k not in ("404.html","privacy.html","privacy-policy.html","bedankt.html"))
        return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n'
    def robots():
        return f"User-agent: *\nAllow: /\nDisallow: /wp-admin/\nAllow: /wp-admin/admin-ajax.php\n\nSitemap: {URL}/sitemap.xml\n"
    return {"sitemap.xml": sitemap, "robots.txt": robots}
