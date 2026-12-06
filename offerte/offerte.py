"""Van Asch Elektrotechniek – offerte als pdf (ReportLab).

Gebruik:  python3 offerte.py voorbeeld.json  ->  maakt <offertenummer>.pdf naast het json-bestand
Alle bedragen in de json zijn excl. btw; subtotaal, btw en totaal worden berekend.
"""
import json, os, sys, datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                NextPageTemplate, PageBreak, KeepTogether)
from reportlab.lib.styles import ParagraphStyle

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, '..', 'vasch-site', 'assets', 'img')
F = '/usr/share/fonts/truetype/liberation/'
pdfmetrics.registerFont(TTFont('Arial', F + 'LiberationSans-Regular.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Bold', F + 'LiberationSans-Bold.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Italic', F + 'LiberationSans-Italic.ttf'))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily('Arial', normal='Arial', bold='Arial-Bold', italic='Arial-Italic', boldItalic='Arial-Bold')

GREEN = colors.HexColor('#0b2c22'); LEAF = colors.HexColor('#1d6b55'); MINT = colors.HexColor('#eaf4ef')
YEL = colors.HexColor('#f2b400'); YEL50 = colors.HexColor('#fff6d6'); INK = colors.HexColor('#16241f')
MUTED = colors.HexColor('#5d6b65'); LINE = colors.HexColor('#dfe7e3')
W, H = A4; M = 18 * mm

BEDRIJF = {
    'naam': 'Van Asch Elektrotechniek B.V.', 'adres': 'Bitterkruid 23', 'pc': '3824 ND Amersfoort',
    'tel': '085 303 92 93', 'mail': 'info@vasch.nl', 'web': 'vasch.nl', 'kvk': '78403855', 'btw': 'NL003329515B66',
    'slogan': 'Gebouwd op techniek. Gedreven door zekerheid.',
}

def euro(x):
    s = f'{x:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return '€ ' + s

S = {
    'h1': ParagraphStyle('h1', fontName='Arial-Bold', fontSize=20, leading=24, textColor=GREEN, spaceAfter=6),
    'h2': ParagraphStyle('h2', fontName='Arial-Bold', fontSize=13.5, leading=17, textColor=GREEN, spaceBefore=14, spaceAfter=6),
    'p': ParagraphStyle('p', fontName='Arial', fontSize=10, leading=14.5, textColor=INK, spaceAfter=5),
    'small': ParagraphStyle('s', fontName='Arial', fontSize=8.5, leading=12, textColor=MUTED),
    'li': ParagraphStyle('li', fontName='Arial', fontSize=10, leading=14, textColor=INK, leftIndent=12, bulletIndent=0, spaceAfter=2),
    'cell': ParagraphStyle('c', fontName='Arial', fontSize=9.5, leading=12.5, textColor=INK),
    'cellb': ParagraphStyle('cb', fontName='Arial-Bold', fontSize=9.5, leading=12.5, textColor=INK),
    'th': ParagraphStyle('th', fontName='Arial-Bold', fontSize=9, leading=11, textColor=colors.white),
}

def cover(c, doc):
    d = doc.data
    c.saveState()
    c.setFillColor(GREEN); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(colors.HexColor('#16463a')); c.circle(W * .92, H * .82, 220, stroke=0, fill=1)
    c.setFillColor(YEL); c.rect(0, H - 6, W, 6, stroke=0, fill=1)
    c.drawImage(os.path.join(IMG, 'logo-wit.png'), M, H - 42 * mm, width=70 * mm, height=70 * mm * 199 / 792, mask='auto')
    c.setFillColor(YEL); c.setFont('Arial-Bold', 11); c.drawString(M, H * .58, 'OFFERTE')
    c.setFillColor(colors.white); c.setFont('Arial-Bold', 30)
    y = H * .58 - 40
    for line in d['titel'].split('\n'):
        c.drawString(M, y, line); y -= 36
    c.setFont('Arial', 13); c.setFillColor(colors.HexColor('#cfe0d8'))
    c.drawString(M, y - 4, d.get('subtitel', ''))
    # gegevensblok
    yb = 62 * mm
    c.setStrokeColor(colors.HexColor('#2f5a4c')); c.line(M, yb + 30 * mm, W - M, yb + 30 * mm)
    rows = [('Voor', d['klant']['naam']), ('Adres', d['klant'].get('adres', '') + (', ' + d['klant']['plaats'] if d['klant'].get('plaats') else '')),
            ('Offertenummer', d['nummer']), ('Datum', d['datum']), ('Geldig tot', d['geldig_tot'])]
    x2 = M + 38 * mm; yy = yb + 22 * mm
    for k, v in rows:
        c.setFont('Arial', 9.5); c.setFillColor(colors.HexColor('#9fc2b4')); c.drawString(M, yy, k)
        c.setFont('Arial-Bold', 10.5); c.setFillColor(colors.white); c.drawString(x2, yy, v); yy -= 6.2 * mm
    c.setFont('Arial-Italic', 10); c.setFillColor(YEL); c.drawString(M, 22 * mm, BEDRIJF['slogan'])
    c.setFont('Arial', 8.5); c.setFillColor(colors.HexColor('#9fc2b4'))
    c.drawString(M, 14 * mm, f"{BEDRIJF['naam']} · {BEDRIJF['adres']}, {BEDRIJF['pc']} · {BEDRIJF['tel']} · {BEDRIJF['mail']} · {BEDRIJF['web']}")
    c.restoreState()

def page(c, doc):
    d = doc.data
    c.saveState()
    c.setFillColor(YEL); c.rect(0, H - 4, W, 4, stroke=0, fill=1)
    c.drawImage(os.path.join(IMG, 'logo.png'), M, H - 19 * mm, width=42 * mm, height=42 * mm * 199 / 792, mask='auto')
    c.setFont('Arial', 8.5); c.setFillColor(MUTED)
    c.drawRightString(W - M, H - 13 * mm, f"Offerte {d['nummer']} · {d['datum']} · pagina {doc.page}")
    c.setStrokeColor(LINE); c.line(M, H - 23 * mm, W - M, H - 23 * mm)
    c.line(M, 17 * mm, W - M, 17 * mm)
    c.setFont('Arial', 7.8)
    c.drawString(M, 12 * mm, f"{BEDRIJF['naam']} · {BEDRIJF['adres']}, {BEDRIJF['pc']} · KvK {BEDRIJF['kvk']} · btw {BEDRIJF['btw']}")
    c.drawString(M, 8.5 * mm, f"{BEDRIJF['tel']} · {BEDRIJF['mail']} · {BEDRIJF['web']} · storingsdienst 24/7")
    x = W - M
    for f, w in (('nen-3140.png', 13), ('nen-1010.png', 13), ('vca.png', 19)):
        x -= w * mm; c.drawImage(os.path.join(IMG, 'keur', f), x, 5.5 * mm, width=w * mm - 2 * mm, height=6.5 * mm, mask='auto', preserveAspectRatio=True)
    c.restoreState()

def box(flow, bg, border, pad=10):
    t = Table([[flow]], colWidths=[W - 2 * M])
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), bg), ('LINEBEFORE', (0, 0), (0, -1), 3, border),
                           ('LEFTPADDING', (0, 0), (-1, -1), pad + 2), ('RIGHTPADDING', (0, 0), (-1, -1), pad),
                           ('TOPPADDING', (0, 0), (-1, -1), pad), ('BOTTOMPADDING', (0, 0), (-1, -1), pad)]))
    return t

def build(data, out):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M, topMargin=30 * mm, bottomMargin=24 * mm,
                          title=f"Offerte {data['nummer']} – {data['titel'].replace(chr(10), ' ')}", author=BEDRIJF['naam'])
    doc.data = data
    fr = Frame(M, 24 * mm, W - 2 * M, H - 54 * mm, id='f')
    doc.addPageTemplates([PageTemplate('cover', frames=[Frame(0, 0, W, H)], onPage=cover), PageTemplate('page', frames=[fr], onPage=page)])
    st = [NextPageTemplate('page'), PageBreak()]
    k = data['klant']
    st.append(Paragraph(f"Beste {k.get('aanhef', k['naam'])},", S['p']))
    for p in data['inleiding']: st.append(Paragraph(p, S['p']))
    if data.get('situatie'):
        st.append(Paragraph('Huidige situatie', S['h2']))
        for p in data['situatie']: st.append(Paragraph(p, S['p']))
    st.append(Paragraph('Wat wij voor u doen', S['h2']))
    for w in data['werkzaamheden']: st.append(Paragraph(w, S['li'], bulletText='•'))
    # prijs
    st.append(Paragraph('Prijsspecificatie', S['h2']))
    rows = [[Paragraph(x, S['th']) for x in ('Omschrijving', 'Aantal', 'Prijs', 'Totaal')]]
    sub = 0
    for r in data['posten']:
        tot = r['aantal'] * r['prijs']; sub += tot
        oms = f"<b>{r['omschrijving']}</b>" + (f"<br/><font color='#5d6b65' size='8.5'>{r['toelichting']}</font>" if r.get('toelichting') else '')
        rows.append([Paragraph(oms, S['cell']), Paragraph(f"{r['aantal']:g} {r.get('eenheid', 'st')}", S['cell']), Paragraph(euro(r['prijs']), S['cell']), Paragraph(euro(tot), S['cell'])])
    btw = round(sub * data.get('btw', 21) / 100, 2)
    n = len(rows)
    rr = ParagraphStyle('r', parent=S['cell'], alignment=2)
    rows += [['', Paragraph('Subtotaal excl. btw', rr), '', Paragraph(euro(sub), S['cell'])],
             ['', Paragraph(f"Btw {data.get('btw', 21)}%", rr), '', Paragraph(euro(btw), S['cell'])],
             ['', Paragraph('<b>Totaal incl. btw</b>', rr), '', Paragraph(f'<b>{euro(sub + btw)}</b>', S['cell'])]]
    cw = [W - 2 * M - 22 * mm - 30 * mm - 30 * mm, 22 * mm, 30 * mm, 30 * mm]
    t = Table(rows, colWidths=cw, repeatRows=1)
    ts = [('BACKGROUND', (0, 0), (-1, 0), GREEN), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
          ('LINEBELOW', (0, 1), (-1, n - 1), .5, LINE), ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
          ('ALIGN', (2, 0), (-1, -1), 'RIGHT'), ('BACKGROUND', (1, n + 2), (-1, n + 2), YEL50), ('LINEABOVE', (1, n + 2), (-1, n + 2), 1, YEL),
          ('SPAN', (1, n), (2, n)), ('SPAN', (1, n + 1), (2, n + 1)), ('SPAN', (1, n + 2), (2, n + 2))]
    for i in range(1, n):
        if i % 2 == 0: ts.append(('BACKGROUND', (0, i), (-1, i), colors.HexColor('#f7faf8')))
    t.setStyle(TableStyle(ts)); st.append(t)
    st.append(Spacer(1, 4)); st.append(Paragraph('Vaste prijs: de genoemde prijs is inclusief arbeid, materiaal en voorrijden, tenzij hieronder anders vermeld.', S['small']))
    # niet inbegrepen
    ex = [Paragraph('<b>Niet inbegrepen</b>', ParagraphStyle('x', parent=S['p'], textColor=colors.HexColor('#8a5d00')))]
    ex += [Paragraph(x, S['li'], bulletText='–') for x in data['niet_inbegrepen']]
    st.append(Spacer(1, 10)); st.append(KeepTogether(box(ex, YEL50, YEL)))
    # planning
    plan_h = Paragraph('Planning en werkwijze', S['h2'])
    stappen = data.get('stappen') or [
        ('Akkoord', 'U geeft akkoord op deze offerte, per mail of door te tekenen.'),
        ('Planning', 'Wij plannen samen een datum die u uitkomt' + (f" ({data['doorlooptijd']})." if data.get('doorlooptijd') else '.')),
        ('Uitvoering', 'Onze eigen monteurs voeren het werk uit volgens NEN 1010.'),
        ('Oplevering', 'Wij meten alles door, leveren op met groepenschema en leggen het uit.')]
    sr = [[Paragraph(f'<font color="#c9a100"><b>{i + 1:02d}</b></font>', S['cellb']), Paragraph(f'<b>{a}</b><br/>{b}', S['cell'])] for i, (a, b) in enumerate(stappen)]
    t2 = Table(sr, colWidths=[12 * mm, W - 2 * M - 12 * mm])
    t2.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LINEBELOW', (0, 0), (-1, -2), .5, LINE), ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5)]))
    st.append(KeepTogether([plan_h, t2]))
    st.append(Paragraph('Betaling en voorwaarden', S['h2']))
    for p in data['betaling']: st.append(Paragraph(p, S['li'], bulletText='•'))
    st.append(Paragraph(f"Deze offerte is geldig tot {data['geldig_tot']}. Op al onze offertes en opdrachten zijn de algemene voorwaarden van Van Asch Elektrotechniek van toepassing; u vindt ze op vasch.nl/algemene-voorwaarden.", S['p']))
    # akkoord
    ak = Table([[Paragraph('<b>Akkoord opdrachtgever</b>', S['cell']), Paragraph('<b>Namens Van Asch Elektrotechniek</b>', S['cell'])],
                [Paragraph(f"Naam: {k['naam']}<br/><br/>Datum: ____________________<br/><br/>Handtekening:<br/><br/><br/>", S['cell']),
                 Paragraph(f"{data['contact']['naam']}<br/>{data['contact'].get('functie', '')}<br/>{BEDRIJF['tel']} · {data['contact'].get('mail', BEDRIJF['mail'])}", S['cell'])]],
               colWidths=[(W - 2 * M) / 2] * 2)
    ak.setStyle(TableStyle([('BOX', (0, 0), (-1, -1), .8, LINE), ('INNERGRID', (0, 0), (-1, -1), .5, LINE), ('BACKGROUND', (0, 0), (-1, 0), MINT),
                            ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('TOPPADDING', (0, 0), (-1, -1), 8), ('BOTTOMPADDING', (0, 0), (-1, -1), 8), ('LEFTPADDING', (0, 0), (-1, -1), 10)]))
    st.append(Spacer(1, 12)); st.append(KeepTogether([Paragraph('Akkoord', S['h2']), Paragraph('Gaat u akkoord? Antwoord op de mail met "akkoord" of stuur deze pagina getekend terug.', S['p']), ak]))
    doc.build(st)

if __name__ == '__main__':
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'voorbeeld.json')
    data = json.load(open(src))
    out = os.path.join(os.path.dirname(os.path.abspath(src)), f"Offerte {data['nummer']} Van Asch Elektrotechniek.pdf")
    build(data, out); print(out)
