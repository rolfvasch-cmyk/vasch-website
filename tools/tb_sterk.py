"""22 dec (Rolf): sterke punten van andere installateurs die wij nog niet hadden, op /thuisbatterij/. Draai na tb_4paginas.py. Idempotent.
- 'Wat zit er in de prijs?' (inbegrepen / soms extra), zoals Slim van het gas af en Laadbudget hun prijs toelichten.
- Financiering: Energiebespaarlening Nationaal Warmtefonds (zoals Zonneplan en Smart Accu).
- 'Wie installeert uw thuisbatterij?' met eigen monteurs + alles in één keer (zoals Stroom Loods en Laadbudget hun team tonen)."""
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
C = os.path.join(R, 'vasch-site', 'content'); A = os.path.join(R, 'vasch-site', 'assets')
CK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg>'
PL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>'

PRIJS = ('<div class="tb6-pr" data-tb3-rv><div class="tb6-pc"><h3>Altijd in de prijs</h3><ul>'
 + ''.join(f'<li>{CK}<span>{t}</span></li>' for t in [
   'Advies en een blik op uw meterkast en de plek van de batterij',
   'Batterij en omvormer of gateway zoals in de offerte staat',
   'Eigen groep in de groepenkast, volgens NEN 1010',
   'Bekabeling netjes aangelegd',
   'Instellen, testen en uitleg van de app'])
 + '</ul></div><div class="tb6-pc tb6-pc--x"><h3>Soms extra nodig</h3><ul>'
 + ''.join(f'<li>{PL}<span>{t}</span></li>' for t in [
   'Groepenkast uitbreiden of vervangen als er geen ruimte is',
   'Verzwaren naar 3-fase via uw netbeheerder',
   'Een lange kabelroute of extra doorvoeren',
   'Noodstroomvoorziening (gateway of back-upmodule)'])
 + '</ul><p>Dit staat vooraf in uw offerte, zodat u niet voor verrassingen komt te staan.</p></div></div>'
 '<div class="tb6-fin" data-tb3-rv><span class="tb6-fin-i" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10h18M5 10V20M9 10v10M15 10v10M19 10v10M2 20h20M12 3 2 8h20z"/></svg></span>'
 '<div><b>Geen spaargeld nodig?</b><p>Onder voorwaarden kunt u een thuisbatterij financieren met de Energiebespaarlening van het Nationaal Warmtefonds. '
 'Kijk voor de actuele voorwaarden op <a href="https://www.warmtefonds.nl/" rel="noopener" target="_blank">warmtefonds.nl</a>. Onze offerte kunt u gebruiken bij de aanvraag.</p></div></div>')

TEAM = ('<section class="x-sec tb6-team" id="wie-installeert"><div class="c tb6-tg"><div class="tb6-ph" data-tb3-rv><img src="{{T}}/img/team-bus.webp" width="788" height="591" '
 'alt="Monteurs van Van Asch Elektrotechniek die uw thuisbatterij installeren" loading="lazy"><span class="tb6-badge">Eigen monteurs<b>uit Amersfoort</b></span></div>'
 '<div><p class="eyebrow">Wie komt er bij u?</p><h2>Wie installeert uw thuisbatterij?</h2>'
 '<p class="x-lead">Geen batterijverkoper, maar een elektrotechnisch installatiebedrijf uit Amersfoort. Onze eigen monteurs plaatsen de batterij én doen het werk in de meterkast. U heeft één aanspreekpunt, van advies tot nazorg.</p>'
 '<ul class="tb6-one" data-tb3-rv>' + ''.join(f'<li>{CK}<span>{t}</span></li>' for t in [
   'Batterij plaatsen, aansluiten en instellen',
   'Eigen groep en waar nodig een uitgebreide of nieuwe groepenkast',
   '3-fase aansluiting en noodstroom in dezelfde klus',
   'Gecertificeerd volgens NEN 1010, NEN 3140 en VCA',
   'Storing? Onze storingsdienst is 24/7 bereikbaar']) + '</ul>'
 '<div class="tb6-act"><a class="btn btn-cta" href="{{U}}/offerte/?dienst=duurzaam">Offerte aanvragen</a><a class="btn btn-line" href="{{U}}/over-ons/">Over Van Asch</a></div></div></div></section>')

CSS = r'''
/* tb6 sterk */
.tb6-pr{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:8px 0 18px}
.tb6-pc{padding:18px 20px;border-radius:16px;background:#f2f8f5;border:1px solid #dcebe4;opacity:0;transform:translateY(18px);transition:opacity .6s,transform .6s}
.tb6-pc--x{background:#fff8e6;border-color:#f6e2a8;transition-delay:.15s}
.tb6-pr.in .tb6-pc{opacity:1;transform:none}
.tb6-pc h3{margin:0 0 10px;font-size:17px}
.tb6-pc ul,.tb6-one{list-style:none;margin:0;padding:0}
.tb6-pc li,.tb6-one li{display:flex;gap:10px;align-items:flex-start;padding:6px 0;font-size:15px;line-height:1.45}
.tb6-pc svg,.tb6-one svg{flex:none;width:20px;height:20px;padding:3px;border-radius:50%;background:#2fa36f;color:#fff;margin-top:1px}
.tb6-pc--x svg{background:#ffb800;color:#0b3d2c}
.tb6-pc p{margin:10px 0 0;font-size:14px;color:#5c6b65}
.tb6-pr.in .tb6-pc li{animation:tb3pop .5s both}
.tb6-pr.in .tb6-pc li:nth-child(2){animation-delay:.1s}.tb6-pr.in .tb6-pc li:nth-child(3){animation-delay:.2s}.tb6-pr.in .tb6-pc li:nth-child(4){animation-delay:.3s}.tb6-pr.in .tb6-pc li:nth-child(5){animation-delay:.4s}
.tb6-fin{display:flex;gap:16px;align-items:flex-start;padding:18px 20px;margin:0 0 22px;border-radius:16px;background:#0b3d2c;color:#cfe0d8;opacity:0;transform:translateY(18px);transition:opacity .6s .2s,transform .6s .2s}
.tb6-fin.in{opacity:1;transform:none}
.tb6-fin b{display:block;color:#fff;font:700 17px/1.3 var(--f-head);margin-bottom:4px}
.tb6-fin p{margin:0;font-size:15px}
.tb6-fin a{color:#ffd966}
.tb6-fin-i{flex:none;width:46px;height:46px;border-radius:12px;background:#ffb800;color:#0b3d2c;display:grid;place-items:center}
.tb6-fin-i svg{width:26px;height:26px}
.tb6-tg{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:32px 64px;align-items:center}
.tb6-ph{position:relative;border-radius:20px;overflow:hidden;opacity:0;transform:scale(.96);transition:opacity .8s,transform .8s}
.tb6-ph.in{opacity:1;transform:none}
.tb6-ph img{display:block;width:100%;height:auto}
.tb6-badge{position:absolute;left:16px;bottom:16px;padding:10px 14px;border-radius:12px;background:#ffb800;color:#0b3d2c;font-size:13px;line-height:1.2;animation:tb3spin 9s ease-in-out infinite}
.tb6-badge b{display:block;font:800 17px/1.2 var(--f-head)}
.tb6-one{margin:18px 0 22px}
.tb6-one li{opacity:0;transform:translateX(-14px);transition:opacity .5s,transform .5s}
.tb6-one.in li{opacity:1;transform:none}
.tb6-one.in li:nth-child(2){transition-delay:.12s}.tb6-one.in li:nth-child(3){transition-delay:.24s}.tb6-one.in li:nth-child(4){transition-delay:.36s}.tb6-one.in li:nth-child(5){transition-delay:.48s}
.tb6-act{display:flex;flex-wrap:wrap;gap:10px}
@media (max-width:980px){.tb6-pr,.tb6-tg{grid-template-columns:1fr}}
'''

def run():
    p = os.path.join(C, 'thuisbatterij.html'); s = open(p, encoding='utf-8').read()
    if 'tb6-pr' in s: return 'al'
    k = s.find('<div class="tb3-sc"'); assert k > 0
    k = s.find('</small></div>', k) + len('</small></div>')
    s = s[:k] + PRIJS + s[k:]
    k = s.find('<section class="x-sec x-sec--stone tbww">'); assert k > 0
    k = s.find('</section>', k) + len('</section>')
    s = s[:k] + '\n' + TEAM + s[k:]
    # reveal-script dekt alle [data-tb3-rv]; telling controleren
    assert s.count('data-tb3-rv') == 10, s.count('data-tb3-rv')
    open(p, 'w', encoding='utf-8').write(s)
    cp = os.path.join(A, 'style.css'); st = open(cp, encoding='utf-8').read()
    if '/* tb6 sterk */' not in st: open(cp, 'a', encoding='utf-8').write(CSS)
    return 'ok'

if __name__ == '__main__': print(run())
