"""Van Asch Elektrotechniek – informatiebrochures (pdf) voor klanten die een offerte aanvragen.

python3 brochure.py            -> maakt beide brochures in ../vasch-site/assets/img/docs/
Teksten staan hieronder in ALGEMEEN en THUISBATTERIJ; pas ze daar aan en draai opnieuw.
"""
import os, io
from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.utils import ImageReader
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak, NextPageTemplate, Flowable, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.graphics.barcode import qr
from reportlab.graphics.shapes import Drawing
from reportlab.graphics import renderPDF
import offerte as O  # lettertypen, kleuren, bedrijfsgegevens

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = O.IMG; OUT = os.path.join(IMG, 'docs')
GREEN, LEAF, MINT, YEL, YEL50, INK, MUTED, LINE = O.GREEN, O.LEAF, O.MINT, O.YEL, O.YEL50, O.INK, O.MUTED, O.LINE
W, H = A4; M = 18 * mm
B = O.BEDRIJF

def img(path, maxw=1600):
    im = Image.open(os.path.join(IMG, path)).convert('RGB'); im.thumbnail((maxw, maxw))
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=82); buf.seek(0); return ImageReader(buf), im.size

def cover_img(c, path, x, y, w, h):
    ir, (iw, ih) = img(path)
    s = max(w / iw, h / ih); dw, dh = iw * s, ih * s
    c.saveState(); p = c.beginPath(); p.rect(x, y, w, h); c.clipPath(p, stroke=0)
    c.drawImage(ir, x + (w - dw) / 2, y + (h - dh) / 2, dw, dh); c.restoreState()

S = {
    'kick': ParagraphStyle('k', fontName='Arial-Bold', fontSize=9, leading=12, textColor=LEAF, spaceAfter=4),
    'h1': ParagraphStyle('h1', fontName='Arial-Bold', fontSize=22, leading=26, textColor=GREEN, spaceAfter=10),
    'h2': ParagraphStyle('h2', fontName='Arial-Bold', fontSize=13, leading=16, textColor=GREEN, spaceBefore=10, spaceAfter=5),
    'p': ParagraphStyle('p', fontName='Arial', fontSize=10.5, leading=15.5, textColor=INK, spaceAfter=7),
    'lead': ParagraphStyle('l', fontName='Arial', fontSize=12, leading=17.5, textColor=INK, spaceAfter=10),
    'li': ParagraphStyle('li', fontName='Arial', fontSize=10.5, leading=15, textColor=INK, leftIndent=14, spaceAfter=4),
    'cell': ParagraphStyle('c', fontName='Arial', fontSize=10, leading=14, textColor=INK),
    'small': ParagraphStyle('s', fontName='Arial', fontSize=8.5, leading=12, textColor=MUTED),
}

class Photo(Flowable):
    def __init__(self, path, h=62 * mm, caption=None):
        super().__init__(); self.path, self.h, self.caption = path, h, caption
    def wrap(self, aw, ah): self.w = aw; return aw, self.h + 4 * mm
    def draw(self):
        c = self.canv; c.saveState(); p = c.beginPath(); p.roundRect(0, 4 * mm, self.w, self.h, 10); c.clipPath(p, stroke=0)
        ir, (iw, ih) = img(self.path); s = max(self.w / iw, self.h / ih); dw, dh = iw * s, ih * s
        c.drawImage(ir, (self.w - dw) / 2, 4 * mm + (self.h - dh) / 2, dw, dh); c.restoreState()
        if self.caption:
            c.setFillColor(YEL); tw = c.stringWidth(self.caption, 'Arial-Bold', 9) + 16
            c.roundRect(8, 4 * mm + 8, tw, 18, 9, stroke=0, fill=1); c.setFillColor(GREEN); c.setFont('Arial-Bold', 9); c.drawString(16, 4 * mm + 13.5, self.caption)

def steps(items):
    rows = [[Paragraph(f'<font color="#c9a100" size="15"><b>{i + 1:02d}</b></font>', S['cell']), Paragraph(f'<b>{a}</b><br/>{b}', S['cell'])] for i, (a, b) in enumerate(items)]
    t = Table(rows, colWidths=[16 * mm, W - 2 * M - 16 * mm])
    t.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LINEBELOW', (0, 0), (-1, -2), .5, LINE), ('TOPPADDING', (0, 0), (-1, -1), 7), ('BOTTOMPADDING', (0, 0), (-1, -1), 7)]))
    return t

def grid(items, cols=2):
    cells = [Paragraph(f'<b>{a}</b><br/><font color="#5d6b65">{b}</font>', S['cell']) for a, b in items]
    while len(cells) % cols: cells.append('')
    rows = [cells[i:i + cols] for i in range(0, len(cells), cols)]
    cw = (W - 2 * M) / cols
    t = Table(rows, colWidths=[cw] * cols)
    t.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('BOX', (0, 0), (-1, -1), .6, LINE), ('INNERGRID', (0, 0), (-1, -1), .6, LINE),
                           ('TOPPADDING', (0, 0), (-1, -1), 9), ('BOTTOMPADDING', (0, 0), (-1, -1), 9), ('LEFTPADDING', (0, 0), (-1, -1), 10), ('RIGHTPADDING', (0, 0), (-1, -1), 10)]))
    return t

def box(flows, bg=YEL50, line=YEL):
    t = Table([[flows]], colWidths=[W - 2 * M])
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), bg), ('LINEBEFORE', (0, 0), (0, -1), 3, line), ('LEFTPADDING', (0, 0), (-1, -1), 12), ('RIGHTPADDING', (0, 0), (-1, -1), 12), ('TOPPADDING', (0, 0), (-1, -1), 10), ('BOTTOMPADDING', (0, 0), (-1, -1), 10)]))
    return t

def li(items, bullet='•'):
    return [Paragraph(x, S['li'], bulletText=bullet) for x in items]

def make(spec, out):
    def cover(c, doc):
        cover_img(c, spec['cover'], 0, 0, W, H)
        c.setFillColor(GREEN); c.setFillAlpha(.78); c.rect(0, 0, W, H, stroke=0, fill=1); c.setFillAlpha(1)
        c.setFillColor(YEL); c.rect(0, H - 6, W, 6, stroke=0, fill=1)
        c.drawImage(os.path.join(IMG, 'logo-wit.png'), M, H - 40 * mm, width=66 * mm, height=66 * mm * 199 / 792, mask='auto')
        c.setFillColor(YEL); c.setFont('Arial-Bold', 11); c.drawString(M, H * .46, spec['kicker'].upper())
        c.setFillColor(colors.white); c.setFont('Arial-Bold', 32); y = H * .46 - 42
        for line in spec['title'].split('\n'): c.drawString(M, y, line); y -= 38
        c.setFont('Arial', 13); c.setFillColor(colors.HexColor('#d6e6df'))
        for line in spec['sub'].split('\n'): c.drawString(M, y - 6, line); y -= 18
        c.setFont('Arial-Italic', 10.5); c.setFillColor(YEL); c.drawString(M, 24 * mm, B['slogan'])
        c.setFont('Arial', 9); c.setFillColor(colors.HexColor('#cfe0d8'))
        c.drawString(M, 16 * mm, f"{B['naam']} · {B['adres']}, {B['pc']} · {B['tel']} · {B['mail']} · {B['web']}")
    def page(c, doc):
        c.saveState(); c.setFillColor(YEL); c.rect(0, H - 4, W, 4, stroke=0, fill=1)
        c.drawImage(os.path.join(IMG, 'logo.png'), M, H - 18 * mm, width=40 * mm, height=40 * mm * 199 / 792, mask='auto')
        c.setFont('Arial', 8.5); c.setFillColor(MUTED); c.drawRightString(W - M, H - 13 * mm, f"{spec['short']} · pagina {doc.page}")
        c.setStrokeColor(LINE); c.line(M, H - 22 * mm, W - M, H - 22 * mm); c.line(M, 16 * mm, W - M, 16 * mm)
        c.setFont('Arial', 7.8); c.drawString(M, 11 * mm, f"{B['naam']} · {B['adres']}, {B['pc']} · {B['tel']} · {B['mail']} · {B['web']} · storingsdienst 24/7")
        x = W - M
        for f, w in (('nen-3140.png', 12), ('nen-1010.png', 12), ('vca.png', 17)):
            x -= w * mm; c.drawImage(os.path.join(IMG, 'keur', f), x, 5 * mm, width=w * mm - 2 * mm, height=5.5 * mm, mask='auto', preserveAspectRatio=True)
        c.restoreState()
    def back(c, doc):
        c.setFillColor(GREEN); c.rect(0, 0, W, H, stroke=0, fill=1); c.setFillColor(YEL); c.rect(0, H - 6, W, 6, stroke=0, fill=1)
        c.drawImage(os.path.join(IMG, 'logo-wit.png'), M, H - 40 * mm, width=66 * mm, height=66 * mm * 199 / 792, mask='auto')
        c.setFillColor(colors.white); c.setFont('Arial-Bold', 24); c.drawString(M, H * .62, spec['back_title'])
        c.setFont('Arial', 12); c.setFillColor(colors.HexColor('#d6e6df')); y = H * .62 - 26
        for line in spec['back_text'].split('\n'): c.drawString(M, y, line); y -= 18
        y -= 16; c.setFont('Arial-Bold', 13)
        for k, v in (('Telefoon', B['tel'] + '  (storingen 24/7)'), ('E-mail', B['mail']), ('Website', B['web']), ('Adres', f"{B['adres']}, {B['pc']}"), ('Bereikbaar', 'ma t/m zo 08:00–22:00')):
            c.setFillColor(YEL); c.setFont('Arial-Bold', 10); c.drawString(M, y, k); c.setFillColor(colors.white); c.setFont('Arial-Bold', 13); c.drawString(M + 30 * mm, y, v); y -= 22
        q = qr.QrCodeWidget('https://' + spec['qr']); bx = q.getBounds(); sz = 32 * mm
        d = Drawing(sz, sz, transform=[sz / (bx[2] - bx[0]), 0, 0, sz / (bx[3] - bx[1]), 0, 0]); d.add(q)
        c.setFillColor(colors.white); c.roundRect(W - M - sz - 8, 40 * mm - 8, sz + 16, sz + 16, 8, stroke=0, fill=1)
        renderPDF.draw(d, c, W - M - sz, 40 * mm)
        c.setFont('Arial', 9); c.setFillColor(colors.HexColor('#cfe0d8')); c.drawRightString(W - M, 33 * mm, spec['qr'])
        c.setFont('Arial', 8.5); c.drawString(M, 16 * mm, f"KvK {B['kvk']} · btw {B['btw']} · Gecertificeerd: NEN 1010, NEN 3140, VCA")
    doc = BaseDocTemplate(out, pagesize=A4, title=spec['pdf_title'], author=B['naam'])
    fr = Frame(M, 20 * mm, W - 2 * M, H - 46 * mm)
    doc.addPageTemplates([PageTemplate('cover', [Frame(0, 0, W, H)], onPage=cover), PageTemplate('page', [fr], onPage=page), PageTemplate('back', [Frame(0, 0, W, H)], onPage=back)])
    st = [NextPageTemplate('page'), PageBreak()]
    for i, sec in enumerate(spec['pages']):
        st += sec()
        st.append(NextPageTemplate('back' if i == len(spec['pages']) - 1 else 'page')); st.append(PageBreak())
    st.append(Spacer(1, 1))
    doc.build(st); print(out, os.path.getsize(out) // 1024, 'KB')

P = lambda t, s='p': Paragraph(t, S[s])

# ---------------------------------------------------------------- algemene brochure
ALGEMEEN = dict(
    pdf_title='Van Asch Elektrotechniek – informatie bij uw aanvraag', short='Informatie bij uw aanvraag', qr='vasch.nl',
    cover='p/groepenkast-schneider-20.webp', kicker='Informatie bij uw aanvraag', title='Goed geregeld,\nvan aanvraag\ntot oplevering',
    sub='Wie wij zijn, hoe wij werken\nen wat u alvast kunt voorbereiden',
    back_title='Vragen? Wij helpen u graag.', back_text='Bel, app of mail ons. Wij reageren binnen 1 werkdag\nen zijn bij storingen dag en nacht bereikbaar.',
    pages=[
        lambda: [P('WELKOM', 'kick'), P('Bedankt voor uw aanvraag', 'h1'),
                 P('Van Asch Elektrotechniek is een gecertificeerd elektrotechnisch installatiebedrijf uit Amersfoort. Wij werken voor particulieren, bedrijven, VvE\'s, aannemers en keukenzaken in Midden-Nederland, en voor grotere projecten in heel Nederland.', 'lead'),
                 P('Wij werken no-nonsense: korte lijnen, een vaste prijs vooraf en afspraak is afspraak. Onze eigen monteurs werken volgens NEN 1010 en NEN 3140, en wij zijn VCA-gecertificeerd. Bij storingen zijn wij 24 uur per dag, 7 dagen per week bereikbaar.'),
                 Photo('p/keuken-klaar-1.webp', 70 * mm, 'Uit ons eigen werk'),
                 P('In deze brochure', 'h2'), *li(['Zo werken wij: van aanvraag tot oplevering', 'Wat wij doen: alle elektrotechniek onder één dak', 'Wat u alvast kunt voorbereiden', 'Veiligheid, normen en keurmerken'])],
        lambda: [P('WERKWIJZE', 'kick'), P('Zo werken wij', 'h1'),
                 P('Van de eerste vraag tot de oplevering heeft u één aanspreekpunt. U weet vooraf wat het kost en wanneer wij komen.', 'lead'),
                 steps([('Kennismaken', 'U belt, mailt of vraagt online een offerte aan. Wij stellen de juiste vragen en bekijken uw foto\'s.'),
                        ('Opname', 'Waar nodig komen wij kijken en meten wij de bestaande installatie door.'),
                        ('Offerte met vaste prijs', 'Binnen 1 werkdag ontvangt u een heldere offerte, of een voorstel om eerst te komen kijken. Met wat er wel en niet bij zit.'),
                        ('Uitvoering', 'Na uw akkoord plannen wij samen een datum. Onze eigen monteurs voeren het werk netjes uit en ruimen op.'),
                        ('Oplevering', 'Wij meten alles door, leveren op met een groepenschema en leggen uit hoe alles werkt. Ook daarna blijven wij bereikbaar.')]),
                 Spacer(1, 10), box([P('<b>Vaste prijs vooraf.</b> Meerwerk doen wij alleen na uw akkoord. Zo komt u niet voor verrassingen te staan.')], MINT, LEAF),
                 Spacer(1, 10), Photo('p/renovatie-vloer-leidingen.webp', 60 * mm, 'Netjes aangelegd, volgens tekening')],
        lambda: [P('DISCIPLINES', 'kick'), P('Alle elektrotechniek onder één dak', 'h1'),
                 grid([('Elektrotechnische installaties', 'Complete installaties voor woningen, bedrijfspanden en nieuwbouw.'),
                       ('Meterkasten en groepenkasten', 'Vervangen, uitbreiden en krachtstroom (3-fase).'),
                       ('Keukeninstallaties', 'Van sloop tot montageklaar: elektra, water, stucwerk en schilderwerk.'),
                       ('Thuisbatterijen en zonne-energie', 'Advies, installatie en aansluiting op uw groepenkast.'),
                       ('Verlichting en domotica', 'Inbouwspots, dimmers, scènes en slimme schakelaars.'),
                       ('Beveiliging', 'Alarm-, camera- en intercomsystemen.'),
                       ('Keuringen en inspecties', 'NEN 3140-inspecties met rapport en herstel.'),
                       ('Beheer, onderhoud en storingen', 'Vast aanspreekpunt en storingsdienst 24/7.')]),
                 Spacer(1, 12), Photo('p/verlichting-tv-wand.webp', 62 * mm, 'Verlichting op maat'),
                 P('Laadpalen installeren wij via ons eigen merk Laadpuntsnel.', 'small')],
        lambda: [P('VOORBEREIDING', 'kick'), P('Wat u alvast kunt doen', 'h1'),
                 P('Met een paar foto\'s en gegevens kunnen wij sneller en nauwkeuriger een offerte maken.', 'lead'),
                 P('Voor de offerte', 'h2'), *li(['Een foto van de meterkast met het deurtje open, en een close-up van de groepen', 'Foto\'s van de plek waar het werk gebeurt', 'Bij een keuken: het leidingschema van de keukenzaak en de leverdatum', 'Bij een thuisbatterij: uw jaarafrekening en een foto van de omvormer', 'Uw wensen en eventuele deadline']),
                 P('Op de dag zelf', 'h2'), *li(['Zorg dat de meterkast en de werkplek goed bereikbaar zijn', 'U zit vaak een deel van de dag zonder stroom; wij stemmen dat vooraf af', 'Laat ons weten waar wij kunnen parkeren', 'Houd huisdieren even apart']),
                 Spacer(1, 8), box([P('<b>Foto\'s sturen?</b> Dat kan via WhatsApp naar 06 39 24 66 25 of als antwoord op onze bevestigingsmail.')])],
        lambda: [P('VEILIGHEID', 'kick'), P('Normen en keurmerken', 'h1'),
                 P('<b>NEN 1010</b> is de norm voor veilige elektrische installaties in gebouwen. Al onze installaties voldoen hieraan en worden bij oplevering doorgemeten.'),
                 P('<b>NEN 3140</b> gaat over het veilig gebruik en de periodieke inspectie van installaties en arbeidsmiddelen in bedrijven. Wij voeren deze inspecties uit en leveren een rapport.'),
                 P('<b>VCA</b> staat voor veilig werken. Onze monteurs zijn VCA-gecertificeerd.'),
                 P('Na de oplevering', 'h2'), *li(['U krijgt een duidelijk groepenschema in de meterkast', 'Wij leggen uit hoe alles werkt', 'Test de aardlekschakelaar een paar keer per jaar met de testknop', 'Bij een storing zijn wij 24/7 bereikbaar']),
                 Spacer(1, 10), Photo('p/groepenkast-abb-detail.webp', 60 * mm, 'Elke groep gemerkt en doorgemeten')],
    ])

# ---------------------------------------------------------------- thuisbatterij-brochure
THUISBATTERIJ = dict(
    pdf_title='Van Asch Elektrotechniek – brochure thuisbatterij', short='Brochure thuisbatterij', qr='vasch.nl/thuisbatterij',
    cover='p/thuisbatterij-sigenergy-1.webp', kicker='Thuisbatterij', title='Uw eigen\nzonnestroom,\nook \'s avonds',
    sub='Alles over een thuisbatterij:\nwaarom, welke en hoe wij hem installeren',
    back_title='Benieuwd wat het u oplevert?', back_text='Wij rekenen het vooraf eerlijk voor u uit.\nU betaalt pas na de installatie.',
    pages=[
        lambda: [P('WAAROM NU', 'kick'), P('Salderen stopt per 1 januari 2027', 'h1'),
                 P('Zonnepanelen leveren vooral overdag, terwijl u stroom vooral \'s avonds gebruikt. Tot 2027 mag u teruggeleverde stroom wegstrepen tegen uw verbruik. Daarna niet meer, en veel energieleveranciers rekenen nu al terugleverkosten.', 'lead'),
                 P('Met een thuisbatterij slaat u uw overschot op en gebruikt u het later zelf. Zo haalt u meer uit uw zonnepanelen en bent u minder afhankelijk van het net.'),
                 P('Een thuisbatterij is vooral interessant als u', 'h2'), *li(['zonnepanelen heeft en veel terug levert', 'terugleverkosten betaalt', 'een dynamisch energiecontract heeft of overweegt', 'een warmtepomp of elektrische auto krijgt']),
                 Spacer(1, 6), Photo('p/thuisbatterij-sigenergy-2.webp', 62 * mm, 'Door Van Asch geïnstalleerd')],
        lambda: [P('KEUZE', 'kick'), P('Welke thuisbatterij past bij u?', 'h1'),
                 grid([('Opslagcapaciteit (kWh)', 'Hoeveel stroom de batterij bewaart. Afgestemd op uw overschot en avondverbruik.'),
                       ('Vermogen (kW)', 'Hoeveel stroom de batterij tegelijk kan leveren.'),
                       ('1-fase of 3-fase', 'De batterij moet passen bij uw aansluiting.'),
                       ('AC- of DC-gekoppeld', 'Bij bestaande panelen is AC vaak het eenvoudigst; bij nieuwe panelen kan DC efficiënter zijn.'),
                       ('Uitbreidbaar', 'Modulaire systemen kunt u later uitbreiden.'),
                       ('Slim energiebeheer', 'Laden als stroom goedkoop is, gebruiken als hij duur is.')]),
                 P('Merken waarmee wij werken', 'h2'),
                 P('Wij installeren onder meer <b>Sigenergy</b> en <b>Bliq</b>. Sigenergy is modulair: de batterij bestaat uit modules van 8,06 kWh die u kunt stapelen. Wij adviseren een formaat dat past, zonder te groot te kopen.'),
                 Spacer(1, 6), box([P('<b>Eerlijk advies.</b> Niet elke woning heeft baat bij een batterij. Wij rekenen vooraf uit wat het u oplevert, op basis van uw eigen verbruik en opwek. Loont het niet, dan zeggen wij dat ook.')], MINT, LEAF),
                 Spacer(1, 8), Photo('p/thuisbatterij-sigenergy-1.webp', 58 * mm, 'Sigenergy, modulair uit te breiden')],
        lambda: [P('INSTALLATIE', 'kick'), P('Zo installeren wij uw thuisbatterij', 'h1'),
                 steps([('Verbruik bekijken', 'Wij kijken naar uw verbruik, teruglevering, zonnepanelen en aansluiting.'),
                        ('Advies en vaste prijs', 'U krijgt een eerlijk advies over formaat en merk, met een vaste prijs.'),
                        ('Meterkast klaarmaken', 'De batterij krijgt een eigen groep met de juiste beveiliging. Is de kast te klein, dan breiden wij hem uit.'),
                        ('Installeren', 'Wij plaatsen de batterij op een droge, vorstvrije plek en sluiten alles aan volgens NEN 1010 en de voorschriften van de fabrikant. Meestal binnen één dag.'),
                        ('Instellen en uitleggen', 'Wij stellen het energiebeheer in en laten zien hoe u alles in de app volgt.')]),
                 Spacer(1, 10), box([P('<b>U betaalt pas na de installatie,</b> als alles naar wens werkt.')]),
                 P('Wat wij van u nodig hebben', 'h2'), *li(['Uw jaarafrekening of een verbruiksoverzicht', 'Een foto van de meterkast met het deurtje open', 'Een foto van uw omvormer', 'De plek waar de batterij kan komen (garage, berging, technische ruimte)']),
                 Spacer(1, 6), Photo('p/groepenkast-uitgebreid.webp', 52 * mm, 'Eigen groep in de groepenkast')],
        lambda: [P('ZAKELIJK', 'kick'), P('Energieopslag voor bedrijven en VvE\'s', 'h1'),
                 P('Ook voor bedrijfspanden en VvE\'s installeren wij energieopslag. Bijvoorbeeld om zonnestroom op het dak beter te benutten, piekvermogen op een volle aansluiting op te vangen of laadpalen te ondersteunen.', 'lead'),
                 Photo('p/batterijopslag-bedrijf.webp', 70 * mm, 'Energieopslag bij een bedrijfspand'),
                 P('Laadpalen installeren wij via ons eigen merk Laadpuntsnel. Zo heeft u voor elektra, opslag en laden één aanspreekpunt.'),
                 P('Veelgestelde vragen', 'h2'),
                 P('<b>Werkt een thuisbatterij bij een stroomstoring?</b> Alleen als het systeem een noodstroomfunctie heeft. Wij vertellen vooraf wat uw batterij kan.'),
                 P('<b>Kan ik later uitbreiden?</b> Bij modulaire systemen zoals Sigenergy kunt u later modules bijplaatsen.'),
                 P('<b>Heb ik zonnepanelen nodig?</b> Het meeste haalt u eruit met zonnepanelen. Met een dynamisch contract kan een batterij ook goedkope netstroom opslaan.')],
    ])

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    make(ALGEMEEN, os.path.join(OUT, 'van-asch-informatie-bij-uw-aanvraag.pdf'))
    make(THUISBATTERIJ, os.path.join(OUT, 'van-asch-brochure-thuisbatterij.pdf'))
