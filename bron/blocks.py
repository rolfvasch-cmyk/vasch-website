"""Gedeelde blokken: reviews, dienstkaarten, keuzehulpen."""

REV_URL = "https://share.google/sDWwsvbrtWpIWtB0k"
REVIEWS = [
 ("Vincent Kok", "Na bij een paar partijen een offerte te hebben opgevraagd, sprong Laadpuntsnel er in positieve zin uit door de goede offerte en duidelijke communicatie. Binnen een week na akkoord hing de nieuwe Zaptec Go 2 al aan de paal!"),
 ("R. van der Poel", "Professioneel, kwaliteit, eerlijk en top service. Geen verrassingen. Hebben ook veel verstand van electra. Gelukkig heb ik vanaf heden daar nu ook een goed adres voor."),
 ("Martijn Jansen", "Service tijdens proces was zeer professioneel. Offerte was er snel en ook installatie was snel geregeld."),
]

DIENSTEN = [
 ("home","Keuken voorbereiden","Sloop, elektra, water, stucwerk en schilderwerk.","keukeninstallatie.html"),
 ("panel","Meterkast en groepenkast","Vervangen of uitbreiden, ook voor inductie.","groepenkast-vervangen.html"),
 ("alert","Storingsdienst 24/7","Dag en nacht bereikbaar bij stroomuitval.","storingen.html"),
 ("cable","Elektra bij verbouwing","Herbedraden, aanbouw en renovatie.","elektrotechnische-installaties.html"),
 ("helmet","Nieuwbouw en renovatie","Voor aannemers en particulieren.","nieuwbouw-renovatie.html"),
 ("build","Bedrijfsinstallaties","Aanleg, onderhoud en NEN 3140.","bedrijfsinstallaties.html"),
 ("battery","Thuisbatterij en zonnepanelen","Opslag en aansluiting op uw meterkast.","thuisbatterij.html"),
 ("shield","Beveiliging","Camera, alarm en intercom.","beveiliging.html"),
]

def stars():
    return '<span class="rv-st" aria-hidden="true">★★★★★</span>'

def reviews(ic, title="Wat klanten zeggen", sub=""):
    cards = "".join(f'<article class="rv-c"><header><span class="rv-av">{n[0]}</span><span><b>{n}</b><small>Google-review</small></span></header>{stars()}<p>“{t}”</p></article>' for n,t in REVIEWS)
    return f'''<section class="rv"><div class="c rv-g">
<div class="rv-sum"><h2>{title}</h2>{f"<p>{sub}</p>" if sub else ""}
<div class="rv-score"><b>4,9</b><span>{stars()}<small>Gemiddeld uit 77 Google-reviews</small></span></div>
<p class="rv-src">Reviews van onze installaties via Laadpuntsnel, het zusterbedrijf van Van Asch Elektrotechniek.</p>
<a class="lo-btn" href="{REV_URL}" target="_blank" rel="noopener">Lees alle reviews</a></div>
<div class="rv-sl"><div class="rv-tr" tabindex="0" aria-label="Google-reviews">{cards}</div>
<div class="rv-nav"><button type="button" class="rv-b rv-prev" aria-label="Vorige review">{ic("arrow")}</button><button type="button" class="rv-b rv-next" aria-label="Volgende review">{ic("arrow")}</button></div></div>
</div></section>'''

def rating_inline():
    return f'<a class="rv-in" href="{REV_URL}" target="_blank" rel="noopener">{stars()}<span><b>4,9</b> uit 77 Google-reviews</span></a>'

def cards(ic, items=DIENSTEN, plaats=None):
    suf = f" in {plaats}" if plaats else ""
    return '<div class="x-cards">' + "".join(f'<a class="x-card" href="{u}"><span class="lo-badge">{ic(i)}</span><span class="x-card-t"><b>{t}</b><small>{d}</small></span>{ic("arrow")}</a>' for i,t,d,u in items) + '</div>'

def checks(ic):
    return f'''<div class="x-chk2">
<a class="x-chk" href="meterkast-check.html"><span class="lo-badge lo-badge--lg">{ic("panel")}</span><span><small>Gratis meterkast-check</small><b>Is uw groepenkast nog veilig?</b><em>7 vragen, direct advies</em></span>{ic("arrow")}</a>
<a class="x-chk" href="keuken-check.html"><span class="lo-badge lo-badge--lg">{ic("home")}</span><span><small>Gratis keuken-check</small><b>Hoeveel groepen heeft uw keuken nodig?</b><em>6 vragen, met planning</em></span>{ic("arrow")}</a>
</div>'''
