#!/usr/bin/env python3
"""Amersfoort-landingspagina's: schematische wijkkaart (alle Amersfoort-pagina's)
en de voor/na-schuif van de groepenkast (groepenkast-vervangen-amersfoort).
Idempotent: blokken staan tussen markers en worden bij opnieuw draaien vervangen."""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from amersfoort_data import AMS

ROOT = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
C = os.path.join(ROOT, 'content')
CSS = os.path.join(ROOT, 'assets', 'style.css')

# (naam, x, y, soort) op een canvas van 640 x 420. Schematisch, niet op schaal.
WIJK = [
    ('Hoogland', 300, 48, 'w'), ('Nieuwland', 428, 58, 'w'), ('Vathorst', 556, 64, 'w'),
    ('Hooglanderveen', 562, 152, 'w'), ('Kattenbroek', 470, 112, 'w'), ('Schothorst', 340, 112, 'w'),
    ('De Isselt', 196, 146, 'b'), ('Zielhorst', 444, 178, 'w'), ('Soesterkwartier', 166, 236, 'w'),
    ('Binnenstad', 316, 226, 'c'), ('Liendert', 446, 228, 'w'), ('Rustenburg', 460, 288, 'w'),
    ('Schuilenburg', 562, 234, 'w'), ('Randenbroek', 420, 330, 'w'), ('Bergkwartier', 300, 312, 'w'),
    ('Leusderkwartier', 262, 366, 'w'), ('De Hoef', 168, 314, 'b'),
]


def pill(n, x, y, k):
    w = round(len(n) * 7.4 + 26)
    cls = {'w': 'awk-w', 'b': 'awk-w awk-b', 'c': 'awk-w awk-c'}[k]
    return (f'<g class="{cls}"><rect x="{x - w / 2:.0f}" y="{y - 15}" width="{w}" height="30" rx="15"/>'
            f'<text x="{x}" y="{y + 5}" text-anchor="middle">{n}</text></g>')


def kaart():
    svg = ['<svg viewBox="0 0 640 420" role="img" aria-label="Schematische kaart van de wijken van Amersfoort, niet op schaal">',
           '<path class="awk-st" d="M118 200C110 120 190 40 300 22c120-18 250 4 318 58 26 90 10 190-30 250-60 70-190 86-300 76C190 398 126 300 118 200Z"/>',
           '<path class="awk-eem" d="M316 226C290 200 262 182 232 168S170 140 120 112 60 76 28 60"/>',
           '<text class="awk-rl" x="70" y="72">Eem</text>']
    svg += [pill(*w) for w in WIJK]
    svg.append('</svg>')
    return ''.join(svg)


def wijkblok():
    return ('<!--amswk--><section class="x-sec awk"><div class="c x-split"><div><span class="lfv-k lfv-kx">Werkgebied</span>'
            '<h2>In elke wijk van Amersfoort</h2><p class="x-lead">Van de Binnenstad tot Vathorst: wij werken in heel Amersfoort, '
            'ook in Hoogland en Hooglanderveen en op de bedrijventerreinen. Vanuit ons adres aan het Bitterkruid zijn wij snel ter plaatse.</p></div>'
            f'<figure class="awk-f">{kaart()}<figcaption><span class="awk-lg awk-lg-w">Wijk</span><span class="awk-lg awk-lg-b">Bedrijventerrein</span>'
            '<span class="awk-n">Schematisch overzicht, niet op schaal.</span></figcaption></figure></div></section><!--/amswk-->')


def slider():
    s = open(os.path.join(C, 'groepenkast-vervangen.html')).read()
    i = s.find('<section class="x-sec fxs">')
    j = s.find('</script>', i) + len('</script>')
    blok = s[i:j]
    old = '<h2>Voor en na</h2><p>Van draaistoppen op een houten plank naar een moderne groepenkast met een aardlekautomaat per groep. Schuif om het verschil te zien.</p>'
    assert old in blok
    blok = blok.replace(old, '<h2>Groepenkast vervangen: voor en na</h2><p>In oudere woningen in Amersfoort komen wij nog regelmatig draaistoppen op een houten plank tegen. '
                        'Zo ziet het verschil eruit met een moderne groepenkast met een aardlekautomaat per groep. Schuif om het verschil te zien.</p>')
    return '<!--amsfx-->' + blok + '<!--/amsfx-->'


def put(s, mark, blok, before):
    s = re.sub(rf'<!--{mark}-->.*?<!--/{mark}-->', '', s, flags=re.S)
    k = s.find(before)
    assert k > 0, before
    return s[:k] + blok + s[k:]


CSSBLOK = """/* awk */.awk .x-split{align-items:center}.awk-f{margin:0;background:var(--mint,#edf7f3);border:1px solid var(--line,#dbe4e0);border-radius:18px;padding:18px}
.awk-f svg{display:block;width:100%;height:auto}.awk-st{fill:#fff;stroke:#b9cfc5;stroke-width:2;stroke-dasharray:6 6}
.awk-eem{fill:none;stroke:#8fc1e3;stroke-width:9;stroke-linecap:round;opacity:.7}.awk-rl{font-size:13px;fill:#4f86ad;font-style:italic}
.awk-w rect{fill:#fff;stroke:#1d6b55;stroke-width:1.5}.awk-w text{font-size:13px;font-weight:600;fill:#16241f}
.awk-b rect{fill:#f4f5f3;stroke:#7f918a;stroke-dasharray:4 3}.awk-c rect{fill:#1d6b55;stroke:#1d6b55}.awk-c text{fill:#fff}
.awk-f figcaption{display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center;margin-top:12px;font-size:13px;color:var(--muted,#5a6a64)}
.awk-lg::before{content:"";display:inline-block;width:18px;height:11px;border-radius:6px;margin-right:6px;vertical-align:-1px;border:1.5px solid #1d6b55;background:#fff}
.awk-lg-b::before{border:1.5px dashed #7f918a;background:#f4f5f3}.awk-n{margin-left:auto}
@media(max-width:700px){.awk-f{padding:10px}.awk-n{margin-left:0}}
/* /awk */
"""


def main():
    pages = [a[0] for a in AMS if a[0]]
    for p in pages:
        f = os.path.join(C, p + '.html')
        s = open(f).read()
        s = put(s, 'amswk', wijkblok(), '<section class="rv-mini">')
        if p == 'groepenkast-vervangen-amersfoort':
            s = put(s, 'amsfx', slider(), '<section class="x-sec pf">')
        open(f, 'w').write(s)
    css = open(CSS).read()
    css = re.sub(r'/\* awk \*/.*?/\* /awk \*/\n', '', css, flags=re.S)
    css = css.rstrip('\n') + '\n' + CSSBLOK
    open(CSS, 'w').write(css)
    print(len(pages), 'pagina\'s')


if __name__ == '__main__':
    main()
