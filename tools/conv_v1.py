"""22 dec 20:30 (Rolf: 'die 4 verbeterpunten aanpassen'). Meer aanvragen uit dezelfde bezoekers:
- Terugbelformulier van één stap (naam + telefoon) onderin elke pagina (beide footers).
- Cookiemelding blokkeert de pagina niet meer: geen waas, scrollen kan, knoppen blijven zichtbaar.
  (Keuze blijft echt: wie weigert krijgt geen Analytics-cookies. De eigen teller werkt zonder cookies.)
Backups: tools/backup/_footer_voor_conv1.html, _footer_zk_voor_conv1.html. Idempotent."""
import os, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); C = os.path.join(R, 'vasch-site', 'content'); BK = os.path.join(R, 'tools', 'backup')
FORM = ('<form class="f5-cb js-form" method="post" data-endpoint="{{REST}}" novalidate data-conv1>'
        '<input type="hidden" name="formulier" value="Terugbelverzoek"><input type="hidden" name="bron" value="Terugbelformulier onderaan de pagina">'
        '<div class="hp" aria-hidden="true"><label>Laat dit veld leeg<input name="website" tabindex="-1" autocomplete="off"></label></div>'
        '<p class="f5-cbk">Liever teruggebeld?</p><div class="f5-cbr">'
        '<label class="vh" for="fcbn">Naam</label><input id="fcbn" name="naam" autocomplete="name" placeholder="Naam" required>'
        '<label class="vh" for="fcbt">Telefoonnummer</label><input id="fcbt" name="telefoon" type="tel" autocomplete="tel" placeholder="Telefoonnummer" required>'
        '<button type="submit" class="f5-btn f5-btn--y">Bel mij terug</button></div><input type="hidden" name="akkoord" value="ja">'
        '<p class="of-err" role="alert"></p><p class="f5-cbp">Wij gebruiken uw nummer alleen om u terug te bellen. <a href="{{U}}/privacyverklaring/">Privacy</a></p></form>')
ANK = '>WhatsApp</a></div></div></div>'
for f in ['_footer.html', '_footer_zk.html']:
    p = os.path.join(C, f); b = os.path.join(BK, f[:-5] + '_voor_conv1.html')
    if not os.path.exists(b): shutil.copy(p, b)
    s = open(b, encoding='utf-8').read()
    assert ANK in s, f
    s = s.replace(ANK, '>WhatsApp</a></div>' + FORM + '</div></div>', 1)
    open(p, 'w', encoding='utf-8').write(s)
CSS = r'''
/* conv1 */
.f5-cb{margin-top:16px}
.f5-cbk{margin:0 0 8px;font-weight:700;color:#fff}
.f5-cbr{display:flex;flex-wrap:wrap;gap:8px}
.f5-cbr input{flex:1 1 150px;min-width:0;height:46px;box-sizing:border-box;border-radius:10px;border:1px solid rgba(255,255,255,.28);background:rgba(255,255,255,.08);color:#fff;padding:0 12px;font:inherit;font-size:16px}
.f5-cbr input::placeholder{color:rgba(233,241,238,.6)}
.f5-cbr input:focus{outline:2px solid #ffb800;outline-offset:1px}
.f5-cbr input.bad{border-color:#ff8a7a}
.f5-cbr .f5-btn{height:46px;border:0;cursor:pointer}
.f5-cb .of-err{margin:6px 0 0;color:#ffb4a8;font-size:14px}
.f5-cb .of-err:empty{display:none}
.f5-cbp{margin:6px 0 0;font-size:12.5px;color:rgba(233,241,238,.62)}
.f5-cbp a{color:inherit}
.f5 .ct2-ok h3{margin:14px 0 4px;color:#fff;font-size:17px}
.f5 .ct2-ok p{margin:0;color:#cfe0d8}
.f5 .ct2-ok a{color:#ffd36b}
/* cookiemelding blokkeert de pagina niet meer */
html.vck-lock{overflow:visible!important;overscroll-behavior:auto}html.vck-lock body{overflow:visible!important;overflow-x:clip!important;overscroll-behavior:auto}
html.vck-lock .wa,html.vck-lock .stick{visibility:visible}
.vck{inset:auto 0 0 0!important;display:block!important;padding:0 12px 12px!important;background:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important;pointer-events:none!important;animation:none!important}.vck[hidden]{display:none!important}
.vck-in{margin:0 auto 0 0;width:min(420px,100%)!important;padding:16px 18px 14px!important;border-radius:14px!important}
.vck-ic{display:none}
.vck-t{font-size:16px!important;margin:0 0 4px!important}
@media (max-width:760px){.vck{padding:0 8px 84px!important}.vck-in{margin:0 auto}}
'''
cp = os.path.join(R, 'vasch-site', 'assets', 'style.css'); st = open(cp, encoding='utf-8').read()
if '/* conv1 */' in st:
    i = st.index('\n/* conv1 */'); e = st.index('/* conv1-end */\n') + len('/* conv1-end */\n'); st = st[:i] + st[e:]
open(cp, 'w', encoding='utf-8').write(st + CSS + '/* conv1-end */\n'); print('ok')
