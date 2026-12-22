"""22 dec 15:39 (Rolf: 'verbeter alles'): klikbare meterkast op /groepenkast-vervangen/ met direct advies
(vervangen / uitbreiden / geen actie), gebaseerd op de bestaande lijst 'Wanneer is vervangen verstandig?'. Idempotent."""
import os, json
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); C = os.path.join(R, 'vasch-site', 'content'); A = os.path.join(R, 'vasch-site', 'assets')
def opt(n, v, t, on=False): return f'<button type="button" data-gk-o="{n}" data-v="{v}" aria-pressed="{"true" if on else "false"}">{t}</button>'
SVG = ('<svg class="gk-svg" viewBox="0 0 340 270" role="img" aria-label="Uw groepenkast: verandert mee met wat u aanklikt">'
       '<rect class="gk-box" x="12" y="12" width="316" height="246" rx="10"/><rect class="gk-rail" x="26" y="140" width="288" height="4"/><rect class="gk-rail" x="26" y="62" width="288" height="4"/>'
       '<g class="gk-hs"><rect x="248" y="70" width="64" height="58" rx="4"/><rect class="gk-hsl" x="262" y="80" width="36" height="14" rx="3"/><text x="280" y="120">hoofd</text></g>'
       '<g class="gk-al"></g><g class="gk-g"></g><text class="gk-lbl" x="26" y="34">Uw groepenkast</text></svg>')
SEC = ('<section class="x-sec gkc" id="check"><div class="c"><div class="x-head"><div><p class="eyebrow">Groepenkast-check in 30 seconden</p><h2>Groepenkast vervangen of uitbreiden? Klik wat u ziet</h2></div>'
       '<p class="x-lead">Klik aan wat er nu in uw meterkast zit en wat u van plan bent. De groepenkast verandert mee en u ziet direct ons advies.</p></div>'
       '<div class="gk-g2c" data-gk><div class="gk-q">'
       '<p class="gk-h">Wat zit erin?</p><div class="gk-b">' + opt('zek', 'automaten', 'Automaten (schakelaartjes)', True) + opt('zek', 'stoppen', 'Draaistoppen (smeltzekeringen)') + '</div>'
       '<p class="gk-h">Aardlekschakelaars</p><div class="gk-b">' + opt('al', '0', 'Geen') + opt('al', '1', 'Eén', True) + opt('al', '2', 'Twee of meer') + '</div>'
       '<p class="gk-h">Hoofdschakelaar</p><div class="gk-b">' + opt('hs', 'ja', 'Ja', True) + opt('hs', 'nee', 'Nee') + opt('hs', '?', 'Weet ik niet') + '</div>'
       '<p class="gk-h">Lege plekken in de kast?</p><div class="gk-b">' + opt('ruimte', 'ja', 'Ja, er is ruimte', True) + opt('ruimte', 'nee', 'Nee, hij is vol') + '</div>'
       '<p class="gk-h">Wat bent u van plan?</p><div class="gk-b gk-b--p">' + opt('plan', 'inductie', 'Inductie koken') + opt('plan', 'warmtepomp', 'Warmtepomp') + opt('plan', 'laadpaal', 'Laadpaal') + opt('plan', 'batterij', 'Thuisbatterij') + '</div>'
       '</div><div class="gk-v">' + SVG +
       '<div class="gk-adv" aria-live="polite"><div class="gk-m"><i></i></div><b></b><ul></ul></div>'
       '<a class="btn btn-cta" data-gk-go href="{{U}}/offerte/?dienst=groepenkast&amp;bron=groepenkast-check">Vraag een vaste prijs aan</a>'
       '<small class="gk-note">Een eerste indicatie. Na een foto of opname krijgt u een vaste prijs vooraf.</small></div></div></div></section>\n')
CSS = r'''
/* gk1 */
.gkc{background:linear-gradient(180deg,#f4f8f6 0,#fff 70%)}
.gk-g2c{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px 44px;align-items:start}
.gk-h{font-weight:800;margin:14px 0 8px}.gk-h:first-child{margin-top:0}
.gk-b{display:flex;flex-wrap:wrap;gap:8px}
.gk-b button{padding:10px 14px;border-radius:999px;border:1.5px solid #d3e0da;background:#fff;font-weight:700;font-size:14.5px;cursor:pointer;transition:background .2s,border-color .2s,color .2s,transform .2s}
.gk-b button:hover{transform:translateY(-1px)}
.gk-b button[aria-pressed="true"]{background:#0b3d2c;border-color:#0b3d2c;color:#ffd36b}
.gk-b--p button[aria-pressed="true"]{background:#2fa36f;border-color:#2fa36f;color:#fff}
.gk-v{position:sticky;top:96px}
.gk-svg{width:100%;height:auto;display:block;border-radius:18px;background:#0b3d2c;box-shadow:0 24px 60px rgba(11,61,44,.25)}
.gk-box{fill:#f2f5f3;stroke:#c8d6d0;stroke-width:2}.gk-rail{fill:#9fb1a9}
.gk-lbl{font:700 13px system-ui;fill:#5a6a64}
.gk-hs rect{fill:#fff;stroke:#3b4a44;stroke-width:1.5}.gk-hs .gk-hsl{fill:#e53935;stroke:none}.gk-hs text{font:600 10px system-ui;fill:#5a6a64;text-anchor:middle}
.gk-hs{opacity:.12;transition:opacity .4s}.gk-hs.on{opacity:1}
.gk-alm rect{fill:#fff;stroke:#3b4a44;stroke-width:1.5}.gk-alm .gk-lv{fill:#0b3d2c}.gk-alm circle{fill:#ffb800}.gk-alm text{font:700 9px system-ui;text-anchor:middle;fill:#0b3d2c}
.gk-alm{animation:gkin .45s both;animation-delay:calc(var(--i)*.08s)}
.gk-none,.gk-vol{font:700 12px system-ui;fill:#c62828}
.gk-au rect{fill:#fff;stroke:#3b4a44;stroke-width:1.5}.gk-au .gk-lv{fill:#0b3d2c;stroke:none}
.gk-st circle{fill:#e8dcc4;stroke:#7a6a4f;stroke-width:1.5}.gk-st circle+circle{fill:#c9a86b}
.gk-old .gk-box{fill:#efe8da}
.gk-free{fill:none;stroke:#9fb1a9;stroke-width:1.5;stroke-dasharray:4 4}
.gk-new rect{fill:#ffe08a;stroke:#b07d00;stroke-width:1.5}.gk-new text{font:700 9px system-ui;fill:#0b3d2c;text-anchor:middle}
.gk-new{animation:gkin .5s both;animation-delay:calc(var(--i)*.1s)}
@keyframes gkin{from{opacity:0;transform:translateY(-14px)}to{opacity:1;transform:none}}
.gk-adv{margin-top:14px;padding:16px 18px;border-radius:14px;background:#fff;border:1.5px solid #d3e0da}
.gk-adv.pop{animation:tb3pop .4s both}
.gk-adv.gk-0 b{color:#0b3d2c}.gk-adv b{display:block;font:800 19px/1.25 var(--f-head);margin:10px 0 6px}
.gk-adv ul{margin:0;padding-left:18px;color:#3d4d47}.gk-adv li{margin:3px 0}
.gk-m{height:8px;border-radius:99px;background:#e6eeea;overflow:hidden}.gk-m i{display:block;height:100%;width:20%;border-radius:99px;transition:width .6s ease,background .4s}
.gk-r{border-color:#f0b4ab}.gk-r b{color:#b3261e}.gk-r .gk-m i{background:#e53935}
.gk-o{border-color:#f4d58a}.gk-o b{color:#8a5a00}.gk-o .gk-m i{background:#ffb800}
.gk-g2{border-color:#a8dcc3}.gk-g2 b{color:#1f7a50}.gk-g2 .gk-m i{background:#2fa36f}
.gk-v .btn{width:100%;justify-content:center;margin-top:12px}
.gk-note{display:block;margin-top:8px;color:#5a6a64;font-size:13px}
@media (max-width:900px){.gk-g2c{grid-template-columns:1fr}.gk-v{position:static}}
'''
def run():
    p = os.path.join(C, 'groepenkast-vervangen.html'); s = open(p, encoding='utf-8').read()
    if 'data-gk' not in s:
        k = s.index('</section>', s.index('<section class="x-hero">')) + len('</section>')
        s = s[:k] + '\n' + SEC + s[k:]
        s = s.replace('<div class="x-act"><a class="btn btn-cta" href="{{U}}/offerte/?dienst=groepenkast">Offerte aanvragen</a>',
                      '<div class="x-act"><a class="btn btn-cta" href="#check">Doe de groepenkast-check</a><a class="btn btn-line" href="{{U}}/offerte/?dienst=groepenkast">Offerte aanvragen</a>', 1)
        open(p, 'w', encoding='utf-8').write(s)
    M = os.path.join(C, 'manifest.json'); m = json.load(open(M, encoding='utf-8'))
    sc = m['groepenkast-vervangen'].setdefault('scripts', [])
    if 'gk.js' not in sc: sc.append('gk.js'); json.dump(m, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    cp = os.path.join(A, 'style.css'); st = open(cp, encoding='utf-8').read()
    if '/* gk1 */' in st:
        i = st.index('\n/* gk1 */'); j = st.find('\n/* ', i + 5); st = st[:i] + (st[j:] if j > 0 else '')
    open(cp, 'w', encoding='utf-8').write(st + CSS)
    return 'ok'
if __name__ == '__main__': print(run())
