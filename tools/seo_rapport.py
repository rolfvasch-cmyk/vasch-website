"""SEO-rapport vasch.nl (zelfde opzet als het rapport van de Laadpuntsnel-bouwer): voor/na per pagina.
Invoer: tools/seo_voor_14dec.json en tools/seo_na_14dec.json (live meting in de browser). Uitvoer: docs/SEO-rapport vasch.nl 14 december 2026.pdf"""
import json, os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import simpleSplit

B = os.path.dirname(__file__)
LIB = '/usr/share/fonts/truetype/liberation/'
pdfmetrics.registerFont(TTFont('R', LIB + 'LiberationSans-Regular.ttf'))
pdfmetrics.registerFont(TTFont('B', LIB + 'LiberationSans-Bold.ttf'))
GROEN, GEEL, INKT, GRIJS, LIJN, ROOD, OK = HexColor('#0f2a22'), HexColor('#f2b705'), HexColor('#16231e'), HexColor('#5d6b66'), HexColor('#dfe7e3'), HexColor('#b3261e'), HexColor('#1b6b4f')
voor = {x['s']: x for x in json.load(open(os.path.join(B, 'seo_voor_14dec.json'), encoding='utf-8'))}
na = {x['s']: x for x in json.load(open(os.path.join(B, 'seo_na_14dec.json'), encoding='utf-8'))}
LAB = {'kTitle': 'Zoekwoord in de paginatitel', 'kDesc': 'Zoekwoord in de omschrijving', 'kH1': 'Zoekwoord in de hoofdkop (H1)',
       'kFirst': 'Zoekwoord in de eerste 100 woorden', 'kH2': 'Zoekwoord in een tussenkop (H2)', 'kAlt': 'Zoekwoord in een alt-tekst',
       'tLen': 'Titel 30 tot 60 tekens', 'dLen': 'Omschrijving 70 tot 155 tekens', 'oneH1': 'Eén hoofdkop (H1)', 'w300': 'Minstens 300 woorden',
       'allAlt': "Alle foto's met alt-tekst", 'canon': 'Canonical-link', 'index': 'Google mag de pagina tonen', 'ld': 'Gestructureerde gegevens', 'og': 'Deelvoorbeeld social media'}
PAGES = ['', 'groepenkast-vervangen', 'groepenkast-vervangen-amersfoort', 'storingen', 'bedrijfsinstallaties', 'keuken-voorbereiden',
         'inductiekookplaat-aansluiten', 'thuisbatterij', 'thuisbatterij-terugverdientijd-berekenen', 'meterkast-check', 'elektricien-zeist', 'nieuwbouw-renovatie']
UTIL = {'bedankt', 'privacyverklaring', 'algemene-voorwaarden', 'sitemap', 'contact', 'offerte'}
W, H = A4; M = 40
OUT = os.path.join(B, '..', 'docs', 'SEO-rapport vasch.nl 14 december 2026.pdf')
c = canvas.Canvas(OUT, pagesize=A4); c.setTitle('SEO-rapport vasch.nl 14 december 2026'); c.setAuthor('Van Asch Elektrotechniek')

def kop(c, links, rechts='14 december 2026'):
    c.setFillColor(GROEN); c.rect(0, H - 34, W, 34, fill=1, stroke=0)
    c.setFillColor(white); c.setFont('B', 10); c.drawString(M, H - 22, links)
    c.setFont('R', 9); c.drawRightString(W - M, H - 22, rechts)
def para(c, txt, x, y, w, font='R', size=9.5, col=INKT, lead=1.32):
    c.setFont(font, size); c.setFillColor(col)
    for line in simpleSplit(txt, font, size, w):
        c.drawString(x, y, line); y -= size * lead
    return y
def snippet(c, x, y, w, url, t, d):
    c.setFillColor(GRIJS); c.setFont('R', 8); c.drawString(x, y, url); y -= 13
    y = para(c, t, x, y, w, 'B', 10.5, HexColor('#1a0dab')) - 1
    return para(c, d, x, y, w, 'R', 8.5, GRIJS)

# --- samenvatting
arr_v = [voor[s]['score'] for s in na if s not in UTIL]; arr_n = [na[s]['score'] for s in na if s not in UTIL]
gv, gn = round(sum(arr_v) / len(arr_v)), round(sum(arr_n) / len(arr_n))
p100v = sum(1 for s in na if s not in UTIL and voor[s]['score'] == 100); p100n = sum(1 for s in na if s not in UTIL and na[s]['score'] == 100)
kop(c, 'SEO-rapport · vasch.nl')
c.setFillColor(INKT); c.setFont('B', 22); c.drawString(M, H - 80, 'On-page SEO vasch.nl')
y = para(c, f'Alle {len(arr_n)} vindbare pagina\'s van vasch.nl gemeten op dezelfde 15 checks als het rapport van laadpuntsnel.nl, vóór en na de on-page ronde van 14 december (avond). Service-pagina\'s zoals bedankt, privacy en algemene voorwaarden tellen niet mee.', M, H - 102, W - 2 * M, size=10)
y -= 10
for i, (lab, a, b) in enumerate([('Gemiddelde score', str(gv), str(gn)), ("Pagina's met 100/100", str(p100v), str(p100n))]):
    x = M + i * 255
    c.setFillColor(HexColor('#f3f8f6')); c.roundRect(x, y - 82, 240, 82, 8, fill=1, stroke=0)
    c.setFillColor(GRIJS); c.setFont('R', 9); c.drawString(x + 14, y - 18, lab)
    c.setFillColor(INKT); c.setFont('B', 30); c.drawString(x + 14, y - 58, a); c.setFont('R', 16); c.drawString(x + 78, y - 52, '→')
    c.setFillColor(OK); c.setFont('B', 30); c.drawString(x + 106, y - 58, b)
    c.setFillColor(GRIJS); c.setFont('R', 8); c.drawString(x + 14, y - 74, 'voor              na')
y -= 104
c.setFillColor(INKT); c.setFont('B', 12); c.drawString(M, y, 'Hoe vaak elke check niet gehaald werd'); y -= 18
from collections import Counter
fv = Counter(f for s in na if s not in UTIL for f in voor[s]['fail']); fn = Counter(f for s in na if s not in UTIL for f in na[s]['fail'])
c.setFont('B', 8.5); c.setFillColor(GRIJS); c.drawString(M, y, 'Check'); c.drawRightString(W - M - 70, y, 'voor'); c.drawRightString(W - M, y, 'na'); y -= 6
for k in LAB:
    y -= 14; c.setStrokeColor(LIJN); c.line(M, y - 4, W - M, y - 4)
    c.setFont('R', 9); c.setFillColor(INKT); c.drawString(M, y, LAB[k])
    c.drawRightString(W - M - 70, y, str(fv.get(k, 0))); c.setFillColor(OK if fn.get(k, 0) < fv.get(k, 0) or fn.get(k, 0) == 0 else INKT)
    c.setFont('B', 9); c.drawRightString(W - M, y, str(fn.get(k, 0)))
y -= 26
c.setFillColor(INKT); c.setFont('B', 12); c.drawString(M, y, 'Goed om te weten'); y -= 16
for t in ['Zoekwoord-checks werken zoals Yoast: kleine woorden als "in", "de" en "voor" tellen niet mee. "Elektricien in Zeist" telt dus als "elektricien Zeist", net als bij Google.',
          f'"Zoekwoord in een alt-tekst" blijft op {fn.get("kAlt", 0)} pagina\'s open. Dat zijn vooral kennisbankartikelen zonder foto. Dat lost u op door eigen foto\'s bij die artikelen te plaatsen.',
          'Een score van 100 betekent dat de pagina technisch en inhoudelijk goed staat. Hoe hoog u in Google komt, hangt daarnaast vooral af van links van andere websites, reviews en de leeftijd van de site.']:
    c.setFillColor(GEEL); c.circle(M + 4, y + 3, 2.5, fill=1, stroke=0); y = para(c, t, M + 14, y, W - 2 * M - 14, size=9) - 6
c.showPage()

# --- per pagina (2 per A4)
def kaart(c, s, top):
    v, n = voor[s], na[s]; url = 'vasch.nl/' + (s + '/' if s else '')
    c.setFillColor(INKT); c.setFont('B', 14); c.drawString(M, top, (n['h1'] or s).split(' / ')[0][:70])
    c.setFillColor(GRIJS); c.setFont('R', 8.5); c.drawString(M, top - 14, f'{url} · zoekwoord: {n["kw"]}')
    y = top - 30
    c.setFillColor(HexColor('#f3f8f6')); c.roundRect(M, y - 50, 150, 50, 6, fill=1, stroke=0)
    c.setFillColor(INKT); c.setFont('B', 22); c.drawString(M + 12, y - 34, str(v['score'])); c.setFont('R', 12); c.drawString(M + 56, y - 31, '→')
    c.setFillColor(OK); c.setFont('B', 22); c.drawString(M + 78, y - 34, str(n['score'])); c.setFillColor(GRIJS); c.setFont('R', 7.5); c.drawString(M + 12, y - 45, 'score voor → na')
    ok_v, ok_n = 15 - len(v['fail']), 15 - len(n['fail'])
    c.setFillColor(INKT); c.setFont('B', 9); c.drawString(M + 165, y - 14, f'Checks {ok_v} → {ok_n} van 15 gehaald')
    fixed = [LAB[f] for f in v['fail'] if f not in n['fail']]; still = [LAB[f] for f in n['fail']]
    yy = y - 28
    if fixed: yy = para(c, 'Opgelost: ' + ' · '.join(fixed), M + 165, yy, W - 2 * M - 165, size=8.5, col=OK)
    if still: yy = para(c, 'Nog open: ' + ' · '.join(still), M + 165, yy, W - 2 * M - 165, size=8.5, col=ROOD)
    y = min(y - 62, yy - 8)
    colw = (W - 2 * M - 20) / 2
    c.setFillColor(GRIJS); c.setFont('B', 8); c.drawString(M, y, 'ZO STOND DE PAGINA IN GOOGLE (VOOR)'); c.drawString(M + colw + 20, y, 'NA')
    y1 = snippet(c, M, y - 14, colw, url, v['t'], v['d'] or '(geen omschrijving)')
    y2 = snippet(c, M + colw + 20, y - 14, colw, url, n['t'], n['d'] or '(geen omschrijving)')
    y = min(y1, y2) - 6
    c.setFillColor(GRIJS); c.setFont('B', 8); c.drawString(M, y, 'HOOFDKOP (H1)'); c.drawString(M + colw + 20, y, 'HOOFDKOP (H1)')
    y1 = para(c, v['h1'], M, y - 13, colw, size=9); y2 = para(c, n['h1'], M + colw + 20, y - 13, colw, size=9, col=OK if n['h1'] != v['h1'] else INKT)
    return min(y1, y2)
for i in range(0, len(PAGES), 2):
    kop(c, 'SEO-rapport · vasch.nl · per pagina')
    y = kaart(c, PAGES[i], H - 70)
    if i + 1 < len(PAGES):
        c.setStrokeColor(LIJN); c.line(M, y - 14, W - M, y - 14); kaart(c, PAGES[i + 1], y - 40)
    c.showPage()

# --- overzicht alle pagina's
rows = sorted([s for s in na if s not in UTIL], key=lambda s: (na[s]['score'], s))
per = 52
for i in range(0, len(rows), per):
    kop(c, "SEO-rapport · vasch.nl · alle pagina's")
    y = H - 60; c.setFont('B', 8); c.setFillColor(GRIJS)
    c.drawString(M, y, 'Pagina'); c.drawString(M + 250, y, 'Zoekwoord'); c.drawRightString(W - M - 40, y, 'voor'); c.drawRightString(W - M, y, 'na'); y -= 4
    for s in rows[i:i + per]:
        y -= 13.4; c.setStrokeColor(LIJN); c.line(M, y - 3.5, W - M, y - 3.5)
        c.setFont('R', 7.8); c.setFillColor(INKT); c.drawString(M, y, ('/' + s + '/') if s else '/ (homepage)')
        c.setFillColor(GRIJS); c.drawString(M + 250, y, na[s]['kw'][:42])
        c.setFillColor(INKT); c.drawRightString(W - M - 40, y, str(voor[s]['score']))
        c.setFillColor(OK if na[s]['score'] == 100 else INKT); c.setFont('B', 7.8); c.drawRightString(W - M, y, str(na[s]['score']))
    c.showPage()
c.save(); print(OUT)
