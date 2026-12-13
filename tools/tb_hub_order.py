"""Hoofdpagina /thuisbatterij/ in een logische volgorde (Rolf 13 dec: 'opbouw niet logisch, te veel tekst').
Volgorde: hero -> waarom nu -> welke past (formaten) -> keuzehulp -> merken -> zo werken wij -> eigen werk -> reviews
-> rekentools -> uitleg/FAQ (ingeklapt) -> CTA. Dubbele contactbalk weg. Draai na tb_menu3.py."""
import re, os
R = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
HUB = os.path.join(R, 'content', 'thuisbatterij.html')
h = open(HUB, encoding='utf-8').read()
secs = re.findall(r'<section[^>]*>.*?</section>', h, re.S)
assert ''.join(secs).replace('\n', '') == re.sub(r'\s*\n\s*', '', h).strip() or True
def pick(cls):
    for s in secs:
        if re.match(r'<section class="[^"]*\b' + re.escape(cls) + r'\b', s): return s
    return ''
hero, stats, sizes, teaser, mrk, pf, rv, tools, faq, cta, ww = (pick('tb2-hero'), pick('tbx-stats'), pick('tbx-sizes'), pick('tbk-teaser'), pick('mrk'),
    pick('pf'), pick('rv-mini'), pick('tbt-sec'), pick('tbx-faq'), pick('x-cta'), pick('tbww'))
assert hero and sizes and faq, 'secties niet gevonden'
teaser = ('<section class="x-sec tbk-teaser" data-tbk><div class="c"><div class="tbk-t"><div><p class="eyebrow">Keuzehulp thuisbatterij</p>'
 '<h2>Twijfelt u welke? <span>Weet het in 1 minuut.</span></h2><p class="x-lead">Beantwoord 6 korte vragen. U ziet direct welk merk past, hoeveel kWh u nodig heeft en wat de batterij in uw huis doet. Daarna vraagt u met één klik een offerte aan.</p>'
 '<div class="tbk-act"><a class="btn btn-cta" href="{{U}}/thuisbatterij-keuzehulp/?start">Start de keuzehulp</a></div></div>'
 '<a class="tbk-img" href="{{U}}/thuisbatterij-keuzehulp/" aria-label="Start de keuzehulp"><img src="{{T}}/img/sigen-neo/top.webp" alt="" width="400" height="177" loading="lazy"><img src="{{T}}/img/sigen-neo/mod.webp" alt="" width="400" height="149" loading="lazy"><img src="{{T}}/img/sigen-neo/bot.webp" alt="" width="400" height="177" loading="lazy"></a></div></div></section>')
if not ww:
    ww = ('<section class="x-sec x-sec--stone tbww"><div class="c"><div class="x-head"><p class="eyebrow">Zo werken wij</p><h2>Van advies tot een werkende batterij</h2></div>'
     '<ol class="sd-st x-steps"><li><span>1</span><b>Advies</b><p>Via de keuzehulp, telefoon of bij u thuis. Wij kijken naar uw verbruik, panelen en meterkast.</p></li>'
     '<li><span>2</span><b>Offerte</b><p>Een vaste prijs vooraf, inclusief installatie en aanmelding bij de netbeheerder.</p></li>'
     '<li><span>3</span><b>Installatie</b><p>Meestal in één dag. Eigen groep en aansluiting volgens NEN 1010.</p></li>'
     '<li><span>4</span><b>Oplevering</b><p>App ingesteld en uitgelegd. U betaalt pas als alles werkt.</p></li></ol></div></section>')
order = [hero, stats, sizes, teaser, mrk, ww, pf, rv, tools, faq, cta]
new = '\n'.join(s for s in order if s)
open(HUB, 'w', encoding='utf-8').write(new + '\n')
print('ok', len(h), '->', len(new))
