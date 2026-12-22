"""22 dec 15:39 (Rolf: 'verbeter alles'): reviews gelijktrekken. Overal de Van Asch-score (5,0 uit 12 Google-reviews,
gezien in Bedrijfsprofiel 22 dec 2026) met echte Van Asch-reviews; de 4,9 uit 77 van Laadpuntsnel blijft als tweede regel.
Bijwerken: pas SCORE/AANTAL en Q aan en draai opnieuw. Idempotent."""
import os, re, glob
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); C = os.path.join(R, 'vasch-site', 'content')
SCORE, AANTAL = '5,0', 12
LINK = 'https://g.page/r/CUSOZhNLhjOJEBE'
LP = 'https://share.google/sDWwsvbrtWpIWtB0k'
Q = {  # echte Google-reviews van Van Asch Elektrotechniek
 'roland': ('Roland van der Poel', 'Nieuwe meterkast geplaatst en nieuwe groep. Vakmanschap en zeer betrouwbaar.'),
 'xavier': ('Xavier', 'Meterkast laten plaatsen, reageert snel en komt zijn afspraken na.'),
 'valerie': ('Valerie Jehee', 'Wat fijn dat er snel hulp kwam. Fijn in de omgang en snelle communicatie.'),
 'megan': ('Megan Solomon', 'Fijne communicatie, snel langsgekomen en goede service.'),
 'bk': ('B. K.', 'Hij heeft me buitenverlichting aangelegd en goed over de mogelijkheden geadviseerd.'),
}
def pick(slug):
    if re.search(r'groepenkast|meterkast|aardlek|3-fase|krachtstroom|ampere|groepen|aardpen', slug): return 'roland'
    if re.search(r'storing|spoed|stroomuitval', slug): return 'valerie'
    if re.search(r'verlichting|tuin|buiten', slug): return 'bk'
    if slug.startswith('elektricien-'): return 'xavier'
    return 'megan'
def mini(slug):
    n, t = Q[pick(slug)]
    return ('<section class="rv-mini"><div class="c"><div class="rv-mini-b"><div class="rv-mini-s"><b>' + SCORE + '</b><span><span class="rv-st" aria-hidden="true">★★★★★</span><small>uit ' + str(AANTAL) + ' Google-reviews</small></span></div>'
            '<blockquote class="rv-mini-q"><p>“' + t + '”</p><cite>' + n + ', Google-review</cite></blockquote>'
            '<div class="rv-mini-a"><a class="lo-btn" href="' + LINK + '" target="_blank" rel="noopener">Lees alle reviews</a><small>Plus 4,9 uit 77 reviews voor laadpalen via zusterbedrijf <a href="' + LP + '" target="_blank" rel="noopener">Laadpuntsnel</a>.</small></div></div></div></section>')
def card(k):
    n, t = Q[k]
    return f'<article class="rv-c"><header><span class="rv-av">{n[0]}</span><span><b>{n}</b><small>Google-review</small></span></header><span class="rv-st" aria-hidden="true">★★★★★</span><p>“{t}”</p></article>'
RV = ('<section class="rv"><div class="c rv-g">\n<div class="rv-sum"><h2>Wat klanten zeggen</h2>\n'
      '<div class="rv-score"><b>' + SCORE + '</b><span><span class="rv-st" aria-hidden="true">★★★★★</span><small>Gemiddeld uit ' + str(AANTAL) + ' Google-reviews</small></span></div>\n'
      '<p class="rv-src">Google-reviews van Van Asch Elektrotechniek. Plus 4,9 uit 77 reviews voor laadpalen via zusterbedrijf <a href="' + LP + '" target="_blank" rel="noopener">Laadpuntsnel</a>.</p>\n'
      '<a class="lo-btn" href="' + LINK + '" target="_blank" rel="noopener">Lees alle reviews</a></div>\n'
      '<div class="rv-sl"><div class="rv-tr" tabindex="0" aria-label="Google-reviews">' + ''.join(card(k) for k in ['roland', 'megan', 'valerie', 'xavier', 'bk']) + '</div>\n'
      '<div class="rv-nav"><button type="button" class="rv-b rv-prev" aria-label="Vorige review"></button><button type="button" class="rv-b rv-next" aria-label="Volgende review"></button></div></div>\n</div></section>')
def run():
    n = {'mini': 0, 'rv': 0, 'offerte': 0}
    for f in glob.glob(os.path.join(C, '*.html')):
        slug = os.path.basename(f)[:-5]
        if slug.startswith('_') or slug == 'home-concept': continue
        s = open(f, encoding='utf-8').read(); t = s
        t, k = re.subn(r'<section class="rv-mini">.*?</section>', lambda m: mini(slug), t, flags=re.S); n['mini'] += k
        t, k = re.subn(r'<section class="rv"><div class="c rv-g">.*?</section>', lambda m: RV, t, flags=re.S); n['rv'] += k
        t2 = t.replace('<span><b>4,9</b> uit 77 Google-reviews</span>', '<span><b>' + SCORE + '</b> uit ' + str(AANTAL) + ' Google-reviews</span>').replace('href="' + LP + '" target="_blank" rel="noopener"><span class="rv-st"', 'href="' + LINK + '" target="_blank" rel="noopener"><span class="rv-st"')
        if t2 != t: n['offerte'] += 1; t = t2
        if t != s: open(f, 'w', encoding='utf-8').write(t)
    return n
if __name__ == '__main__':
    print(run())
    left = [os.path.basename(f) for f in glob.glob(os.path.join(C, '*.html')) if '77 Google' in open(f, encoding='utf-8').read() and 'home-concept' not in f]
    print('nog 77 over in:', left)
