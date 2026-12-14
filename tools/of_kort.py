"""Offertepagina: snelle route bovenaan 'alleen naam en nummer' naar het terugbelformulier (14 dec). Idempotent."""
import os, re
F = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content', 'offerte.html')
h = open(F, encoding='utf-8').read()
if 'id="terugbellen"' not in h:
    h = h.replace('<h2>Liever gebeld worden?</h2>', '<h2 id="terugbellen">Liever gebeld worden?</h2>', 1)
if 'of-snel' not in h:
    i = h.index('</p>', h.index('Het invullen duurt een paar minuten')) + 4
    h = h[:i] + '<p class="of-snel">Weinig tijd? <a href="#terugbellen">Laat alleen uw naam en nummer achter</a>, dan bellen wij u terug.</p>' + h[i:]
open(F, 'w', encoding='utf-8').write(h)
C = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'assets', 'style.css'); c = open(C, encoding='utf-8').read()
if '/* ofsnel */' not in c:
    c = c.rstrip('\n') + '\n/* ofsnel */.of-snel{margin:10px 0 0;font-size:15.5px}.of-snel a{font-weight:700;color:#1b6b4f;text-underline-offset:3px}#terugbellen{scroll-margin-top:90px}\n'
open(C, 'w', encoding='utf-8').write(c)
print('ok')
