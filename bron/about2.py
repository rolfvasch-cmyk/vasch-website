"""Over ons en projecten in de nieuwe stijl."""
import json
from blocks import reviews

def get(g):
    ic, shell, TEL, TELH, URL = g["ic"], g["shell"], g["TEL"], g["TELH"], g["URL"]
    from kaarten import contactkaart

    def cta(h):
        return f'<section class="x-cta"><div class="c"><h2>{h}</h2><div class="x-cta-b"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="x-cta-tel" href="tel:{TELH}">{ic("phone")} {TEL}</a></div></div></section>'

    def over():
        waarden = [("euro","Vaste prijs vooraf","U weet wat het kost voordat wij beginnen. Geen verrassingen achteraf."),
                   ("user","Eén aanspreekpunt","Van de eerste vraag tot de oplevering praat u met dezelfde mensen."),
                   ("check","Doorgemeten en opgeleverd","Elke installatie meten wij door volgens NEN 1010, met een actueel groepenschema."),
                   ("home","Netjes werken","Wij beschermen vloeren en ruimen op. U merkt na afloop alleen dat het werkt.")]
        wc = '<div class="x-cards x-cards--4">' + "".join(f'<div class="x-card x-card--s"><span class="lo-badge">{ic(i)}</span><span class="x-card-t"><b>{t}</b><small>{d}</small></span></div>' for i,t,d in waarden) + '</div>'
        main = f'''
<section class="lo-hero"><div class="c ab-hg">
<div><nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Over ons</span></nav>
<h1>Elektrotechniek uit Amersfoort</h1>
<p class="lo-lead">Van Asch Elektrotechniek B.V. is een installatiebedrijf aan het Bitterkruid in Amersfoort. Wij werken voor particulieren, bedrijven, VvE's en aannemers in heel Midden-Nederland.</p>
<ul class="lo-ticks"><li>{ic("check")}NEN 1010 en NEN 3140</li><li>{ic("shield")}VCA-gecertificeerd</li><li>{ic("clock")}Storingsdienst 24/7</li></ul></div>
<img class="ab-img" src="img/team-bus.jpg" alt="Monteurs van Van Asch Elektrotechniek bij de bedrijfsbus" fetchpriority="high">
</div></section>

<section class="x-sec"><div class="c x-split">
<div><h2>Wie wij zijn</h2></div>
<div class="lf-a"><p>Wij zijn vakmensen die hun installatie kennen. Van een nieuwe groepenkast tot de complete elektra van een bedrijfspand, en als specialiteit: keukens klaarmaken voor montage, van sloop tot schilderwerk.</p>
<p>Wij werken met een vaste prijs vooraf en één aanspreekpunt. Bij een storing zijn wij dag en nacht bereikbaar. Laadpalen installeren wij via ons zusterbedrijf Laadpuntsnel.</p></div>
</div></section>

<section class="x-sec x-sec--mint"><div class="c">
<div class="x-head"><h2>Waar u op kunt rekenen</h2></div>
{wc}
</div></section>

<section class="x-sec"><div class="c">
<div class="x-head"><h2>Eén familie van vakmensen</h2></div>
<div class="ab-fam">
<a class="ab-f ab-f--v" href="diensten.html"><img src="img/logo-wit.png" alt="Van Asch Elektrotechniek" loading="lazy"><p>Elektrotechnische installaties, groepenkasten, keukenvoorbereiding, beveiliging, thuisbatterijen en storingen.</p><span class="mm-go">Onze diensten {ic("arrow")}</span></a>
<a class="ab-f ab-f--l" href="https://laadpuntsnel.nl"><b>Laadpuntsnel.nl</b><p>Ons zusterbedrijf voor laadpalen: thuis, bij uw bedrijf en voor VvE's.</p><span class="mm-go">Naar Laadpuntsnel {ic("arrow")}</span></a>
</div></div></section>

{reviews(ic, "Wat klanten zeggen")}

<section class="x-sec"><div class="c ab-loc">
<div><h2 class="x-h2">Zo vindt u ons</h2>
<dl class="ab-dl"><dt>Bedrijf</dt><dd>Van Asch Elektrotechniek B.V.</dd><dt>Adres</dt><dd>Bitterkruid 23, 3824 ND Amersfoort</dd><dt>Telefoon</dt><dd><a href="tel:{TELH}">{TEL}</a></dd><dt>E-mail</dt><dd><a href="mailto:info@vasch.nl">info@vasch.nl</a></dd><dt>KvK</dt><dd>78403855</dd><dt>BTW</dt><dd>NL003329515B66</dd><dt>Openingstijden</dt><dd>Ma t/m vr 08:00–17:00, storing 24/7</dd></dl>
<a class="btn btn-dark" href="contact.html">Contact opnemen</a></div>
<div class="ct2-map">{contactkaart(ic)}</div>
</div></section>
{cta("Kennismaken?")}
'''
        ld = json.dumps({"@context":"https://schema.org","@type":"AboutPage","name":"Over Van Asch Elektrotechniek","url":URL+"/over-ons.html","mainEntity":{"@id":URL+"/#org"}},ensure_ascii=False)
        return shell("Over ons | Van Asch Elektrotechniek, elektricien in Amersfoort",
                     "Van Asch Elektrotechniek B.V. uit Amersfoort: elektricien voor woning en bedrijf in Midden-Nederland. NEN 1010, NEN 3140 en VCA, vaste prijs vooraf en storingsdienst 24/7.",
                     "over-ons.html", main, ld, "", "page-ab")

    def projecten():
        P = [("Groepenkast","Groepenkast vervangen, 3-fase","img/groepenkast-abb.jpg","Kast met draaistoppen vervangen door een 3-fase groepenkast met aardlekautomaten, klaar voor inductie en laadpaal.","50% 30%"),
             ("Uitbreiding","Kookgroep en extra groepen","img/meterkast-installatie.jpg","Kast uitgebreid met een kookgroep voor inductie en eigen groepen voor oven en vaatwasser.","50% 40%"),
             ("Grondkabel","Voeding naar tuinhuis","img/graafwerk.jpg","Grondkabel gelegd naar het tuinhuis, met eigen groep en buitenstopcontacten.","50% 50%"),
             ("Thuisbatterij","Thuisbatterij met eigen groep","img/thuisbatterij-installatie.jpg","Thuisbatterij geplaatst en aangesloten op een eigen groep in de meterkast.","50% 50%"),
             ("Meterkast","Nieuwe meterkast na renovatie","img/meterkast-nieuw.jpg","Meterkast vernieuwd tijdens een renovatie, doorgemeten en opgeleverd met groepenschema.","50% 40%")]
        cats = sorted({p[0] for p in P})
        fil = '<button class="pj-f on" data-f="">Alle</button>' + "".join(f'<button class="pj-f" data-f="{c}">{c}</button>' for c in cats)
        cards = "".join(f'<article class="pj pj2" data-c="{c}"><img src="{img}" alt="{t}" loading="lazy" style="object-position:{op}"><div><span class="pj-tag">{c}</span><h2>{t}</h2><p>{d}</p></div></article>' for c,t,img,d,op in P)
        main = f'''
<section class="lo-hero"><div class="c">
<nav class="crumb" aria-label="Kruimelpad"><a href="index.html">Home</a> / <span>Projecten</span></nav>
<h1>Projecten</h1>
<p class="lo-lead">Een greep uit ons werk in Amersfoort en Midden-Nederland: groepenkasten, keukens, uitbreidingen en duurzame installaties.</p>
</div></section>
<section class="x-sec x-sec--tight"><div class="c">
<div class="pj-fs" role="group" aria-label="Filter projecten">{fil}</div>
<div class="pj-g" id="pjg">{cards}</div>
</div></section>
{cta("Ook zo'n project?")}
'''
        ld = json.dumps({"@context":"https://schema.org","@type":"CollectionPage","name":"Projecten Van Asch Elektrotechniek","url":URL+"/projecten.html"},ensure_ascii=False)
        return shell("Projecten | Van Asch Elektrotechniek Amersfoort",
                     "Projecten van Van Asch Elektrotechniek in Amersfoort en Midden-Nederland: groepenkasten, keukenvoorbereiding, uitbreidingen en thuisbatterijen.",
                     "projecten.html", main, ld, "", "page-pj")
    return {"over-ons.html": over, "projecten.html": projecten}
