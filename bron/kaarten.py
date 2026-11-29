"""Interactieve kaarten: wijkkaart per plaats en regiokaart Midden-Nederland."""
import re, json, html
from geodata import GEO, HL, REGIO, REGIO_SITE

def _centroid(d):
    nums = list(map(float, re.findall(r"-?\d+(?:\.\d+)?", d)))
    xs, ys = nums[0::2], nums[1::2]
    # grootste ring bepaalt het label
    rings = [r for r in d.split("M") if r]
    best = max(rings, key=lambda r: len(r))
    n = list(map(float, re.findall(r"-?\d+(?:\.\d+)?", best)))
    bx, by = n[0::2], n[1::2]
    return round((min(bx)+max(bx))/2), round((min(by)+max(by))/2)

def _slug(p): return "elektricien-" + p.lower().replace(" ", "-")

def wijkkaart(city, ic):
    g = GEO.get(city)
    if not g: return ""
    feats = [f for f in g["f"] if f[2] and f[2] > 50]
    hl = HL.get(city)
    start = max(range(len(feats)), key=lambda i: (feats[i][0] in (hl or []), feats[i][2]))
    paths = ""
    data = []
    for i, (naam, d, inw, won, egw, koop, v2000, _) in enumerate(feats):
        cx, cy = _centroid(d)
        cls = "wk" + (" hl" if hl and naam in hl else "")
        paths += f'<path class="{cls}" d="{d}" data-i="{i}" tabindex="0" role="button" aria-label="{html.escape(naam)}"/>'
        data.append({"n": naam, "x": cx, "y": cy, "inw": inw, "won": won, "egw": egw, "koop": koop, "v": v2000})
    ghost = "".join(f'<path class="wk-x" d="{f[1]}"/>' for f in g["f"] if not (f[2] and f[2] > 50))
    opts = "".join(f'<option value="{i}"{" selected" if i==start else ""}>{html.escape(f["n"])}</option>' for i, f in sorted(enumerate(data), key=lambda t: t[1]["n"]))
    W, H = g["W"], g["H"]
    return f'''<section class="x-sec x-sec--stone wk-sec"><div class="c">
<div class="x-split"><div><h2>Elektricien in uw wijk</h2></div><p class="x-lead">Wij werken in alle wijken van {city}. Klik op uw wijk.</p></div>
<div class="wkm" data-city="{html.escape(city)}">
<div class="wkm-map"><svg viewBox="-10 -10 {W+20} {H+20}" role="group" aria-label="Kaart van {html.escape(city)} met wijken">{ghost}{paths}<g class="wk-lab" aria-hidden="true"><rect rx="12" height="26"/><text></text></g></svg></div>
<div class="wkm-card" aria-live="polite">
<label class="wkm-l" for="wksel-{_slug(city)}">Kies uw wijk</label>
<select class="wkm-sel" id="wksel-{_slug(city)}">{opts}</select>
<h3 class="wkm-h"></h3>
<p class="wkm-adv"></p>
<p class="wkm-dk">Veel gevraagd in deze wijk</p><div class="wkm-do"></div>
<div class="st-b"><a class="btn btn-cta" href="offerte.html">Offerte aanvragen</a><a class="btn btn-line" href="meterkast-check.html">Meterkast-check</a></div>
</div>
</div>
<script type="application/json" class="wkm-data">{json.dumps(data, ensure_ascii=False)}</script>
</div></section>'''

def regiokaart(ic, mode="full", active=None):
    """mode: full (over ons / werkgebied) of compact (homepage)."""
    px, py = REGIO["pin"]
    shapes, labels, lines = "", "", ""
    for naam, d in REGIO["f"]:
        site = REGIO_SITE.get(naam)
        if site:
            cx, cy = _centroid(d)
            cls = "rg on" + (" act" if active == site else "")
            shapes += f'<a href="{_slug(site)}.html" class="rg-a" aria-label="Elektricien {site}"><path class="{cls}" d="{d}"/></a>'
            if naam != "Amersfoort":
                labels += f'<g class="rg-lab" transform="translate({cx} {cy})"><text>{site.replace("Bunschoten-Spakenburg","Bunschoten")}</text></g>'
            if naam != "Amersfoort":
                lines += f'<path class="rg-ln" d="M{px} {py}Q{(px+cx)/2} {min(py,cy)-40} {cx} {cy}"/>'
        else:
            shapes += f'<path class="rg off" d="{d}"/>'
    pin = (f'<g class="rg-pin" transform="translate({px} {py})"><circle r="26" class="rg-pulse"/><circle r="13" fill="#062419"/><circle r="6" fill="#ffb800"/></g>'
           f'<g class="rg-hq" transform="translate({px+14} {py+16})"><rect width="214" height="40" rx="20"/><text x="107" y="26">Van Asch · Amersfoort</text></g>')
    return f'''<div class="rgk rgk-{mode}"><svg viewBox="0 70 820 540" role="group" aria-label="Werkgebied Van Asch Elektrotechniek in Midden-Nederland">
<defs><filter id="rgsh" x="-5%" y="-5%" width="110%" height="110%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#062419" flood-opacity=".18"/></filter></defs>
<g filter="url(#rgsh)">{shapes}</g>{lines}{labels}{pin}</svg></div>'''

def contactkaart(ic):
    """Regiokaart met Amersfoort (Bitterkruid 23) in het midden en afstandsringen."""
    px, py = REGIO["pin"]
    kmpx = 15.2
    shapes, labels = "", ""
    for naam, d in REGIO["f"]:
        site = REGIO_SITE.get(naam)
        if site:
            shapes += f'<a href="{_slug(site)}.html" class="rg-a" aria-label="Elektricien {site}"><path class="rg on{" act" if naam=="Amersfoort" else ""}" d="{d}"/></a>'
            if naam != "Amersfoort":
                cx, cy = _centroid(d)
                labels += f'<g class="rg-lab" transform="translate({cx} {cy})"><text>{site.replace("Bunschoten-Spakenburg","Bunschoten")}</text></g>'
        else:
            shapes += f'<path class="rg off" d="{d}"/>'
    rings = ""
    for km in (5, 10, 15):
        r = km * kmpx
        rings += f'<circle class="ck-r" cx="{px}" cy="{py}" r="{r}"/><text class="ck-rt" x="{px + r*0.707 + 4}" y="{py - r*0.707 - 4}">{km} km</text>'
    pin = (f'<g transform="translate({px} {py})"><circle r="30" class="rg-pulse"/><path d="M0 0c-9-12-15-20-15-28a15 15 0 0 1 30 0c0 8-6 16-15 28z" fill="#071d16" transform="translate(0 2)"/><circle cy="-26" r="6" fill="#f2b200"/></g>'
           f'<g class="ck-tag" transform="translate({px - 120} {py + 18})"><rect width="240" height="54" rx="6"/><text x="120" y="23" class="t1">Van Asch Elektrotechniek</text><text x="120" y="42" class="t2">Bitterkruid 23, Amersfoort</text></g>')
    waves = "".join(f'<circle class="ck-w" cx="{px}" cy="{py}" r="20" style="animation-delay:{i*1.3}s"/>' for i in range(3))
    vans = ""
    i = 0
    for naam, d in REGIO["f"]:
        site = REGIO_SITE.get(naam)
        if site and naam != "Amersfoort":
            cx, cy = _centroid(d)
            vans += (f'<path class="ck-rt2" d="M{px} {py}L{cx:.0f} {cy:.0f}"/>'
                     f'<circle class="ck-van" r="4"><animateMotion dur="3.2s" begin="{i*0.45:.2f}s" repeatCount="indefinite" path="M{px} {py}L{cx:.0f} {cy:.0f}" keyPoints="0;1" keyTimes="0;1" calcMode="spline" keySplines=".4 0 .2 1"/></circle>')
            i += 1
    return (f'<div class="ck"><svg viewBox="{px-330} {py-205} 660 410" role="img" aria-label="Kaart: Van Asch Elektrotechniek aan het Bitterkruid in Amersfoort, met het werkgebied eromheen">'
            f'<rect x="{px-400}" y="{py-300}" width="800" height="600" fill="#f2f5f3"/>'
            f'<g>{shapes}</g>{rings}{waves}{vans}{labels}{pin}</svg></div>')
