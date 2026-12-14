"""Mobiele actiebalk onderin: Bellen · WhatsApp · Offerte (14 dec). Losse WhatsApp-knop verdwijnt op mobiel (zit nu in de balk). Idempotent."""
import os, re
R = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
F = os.path.join(R, 'content', '_footer.html'); CS = os.path.join(R, 'assets', 'style.css')
h = open(F, encoding='utf-8').read()
TEL = re.search(r'<div class="stick[^"]*"><a class="btn btn-line" href="tel:\+31853039293">(<svg.*?</svg>)', h, re.S).group(1)
WA = re.search(r'<a class="wa"[^>]*>(<svg.*?</svg>)', h, re.S).group(1)
NEW = ('<div class="stick stick3"><a class="btn btn-line" href="tel:+31853039293">' + TEL + ' Bellen</a>'
       '<a class="btn btn-line st-wa" href="https://wa.me/31639246625?text=Hallo%20Van%20Asch%2C%20ik%20heb%20een%20vraag%20over%20" target="_blank" rel="noopener">' + WA + ' WhatsApp</a>'
       '<a class="btn btn-cta" href="{{U}}/offerte/">Offerte</a></div>')
h = re.sub(r'<div class="stick[^"]*">.*?</div>', NEW, h, count=1, flags=re.S)
open(F, 'w', encoding='utf-8').write(h)
c = open(CS, encoding='utf-8').read()
c = re.sub(r'\n/\* mbar3 \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', c, flags=re.S)
c = c.rstrip('\n') + '''
/* mbar3 */@media (max-width:640px){.stick.stick3{grid-template-columns:1fr 1fr 1.15fr;gap:6px;padding:8px 8px calc(8px + env(safe-area-inset-bottom))}
.stick3 .btn{padding:0 8px;min-height:46px;font-size:15px;gap:6px;white-space:nowrap}.stick3 .btn svg{width:18px;height:18px;flex:none}
.page-of2 .stick.stick3,body.page-sd .stick.stick3{grid-template-columns:1fr 1fr}
.stick3 .st-wa{color:#128c4a;border-color:#bfe8cf}.wa{display:none!important}body.h2-open .stick3{display:none}}
'''
open(CS, 'w', encoding='utf-8').write(c)
print('ok')
