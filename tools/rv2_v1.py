"""Rolf 22 dec 23:21 'Dit moet mooier' (reviewblok homepage). Nieuwe reviewkaarten + merken als labels.
Werkt op content/index.html (vervangt <section class="nw-s nw-quote">...), CSS tussen /* rv2 */ en /* rv2-end */. Idempotent."""
import os, re, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); S = os.path.join(R, 'vasch-site')
p = os.path.join(S, 'content', 'index.html'); h = open(p, encoding='utf-8').read()
b = os.path.join(R, 'tools', 'backup', 'index_voor_rv2.html')
if not os.path.exists(b): shutil.copy(p, b)
G = 'https://g.page/r/CUSOZhNLhjOJEBE'
REV = [('Roland van der Poel', 'RP', 'Nieuwe meterkast geplaatst en nieuwe groep. Vakmanschap en zeer betrouwbaar.'),
       ('Xavier', 'X', 'Meterkast laten plaatsen, reageert snel en komt zijn afspraken na.'),
       ('Valerie Jehee', 'VJ', 'Wat fijn dat er snel hulp kwam. Fijn in de omgang en snelle communicatie.')]
BR = ['ABB', 'Schneider Electric', 'Sigenergy', 'Enphase', 'KSTAR', 'Solis', 'Dyness', 'Pylontech']
cards = ''.join(f'<figure class="rv2-c"><div class="rv2-h"><span class="rv2-av" aria-hidden="true">{ini}</span><div><b>{n}</b><span class="rv2-st" role="img" aria-label="5 van 5 sterren">★★★★★</span></div></div>'
                f'<blockquote><p>{t}</p></blockquote><figcaption>Review op Google</figcaption></figure>' for n, ini, t in REV)
new = ('<section class="nw-s nw-quote rv2">\n <div class="nw-c">\n'
       '  <div class="rv2-top"><div><h2>Wat klanten zeggen</h2>'
       '<div class="rv2-score"><b>5,0</b><div><span class="rv2-st" aria-hidden="true">★★★★★</span><small>Gemiddeld uit 12 Google-reviews</small></div></div></div>'
       f'<a class="rv2-all" href="{G}" target="_blank" rel="noopener">Lees alle reviews op Google</a></div>\n'
       f'  <div class="rv2-g">{cards}</div>\n'
       '  <div class="rv2-br"><p>Wij werken met onder andere</p><ul>' + ''.join(f'<li>{x}</li>' for x in BR) + '</ul></div>\n'
       ' </div>\n</section>')
i = h.find('<section class="nw-s nw-quote'); j = h.find('</section>', i) + 10
assert i > 0
h = h[:i] + new + h[j:]
open(p, 'w', encoding='utf-8').write(h)
css = os.path.join(S, 'assets', 'style.css'); s = open(css, encoding='utf-8').read()
s = re.sub(r'/\* rv2 \*/.*?/\* rv2-end \*/\n?', '', s, flags=re.S)
s += """/* rv2 */
.rv2-top{display:flex;align-items:flex-end;justify-content:space-between;gap:20px 32px;flex-wrap:wrap;margin-bottom:34px}
.rv2-top h2{margin:0 0 18px!important;font-size:clamp(30px,3.6vw,48px)}
.rv2-score{display:flex;align-items:center;gap:16px}
.rv2-score b{font-size:64px;line-height:.9;font-stretch:125%;font-weight:800;letter-spacing:-.03em;color:var(--nw-ink)}
.rv2-st{display:block;color:#d99a00;letter-spacing:2px;font-size:19px;line-height:1}
.rv2-score small{display:block;margin-top:6px;color:var(--nw-grijs);font-size:14.5px}
.rv2-all{display:inline-flex;align-items:center;justify-content:center;height:50px;padding:0 22px;border:1.5px solid var(--nw-ink);border-radius:10px;background:#fff;color:var(--nw-ink);font-weight:700;text-decoration:none;transition:background .15s,color .15s}
.rv2-all:hover{background:var(--nw-ink);color:#fff}
.rv2-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.rv2-c{margin:0;display:flex;flex-direction:column;gap:16px;padding:22px 22px 18px;background:#fff;border:1px solid #dfe5e1;border-radius:14px}
.rv2-h{display:flex;align-items:center;gap:12px}
.rv2-av{flex:none;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:var(--nw-kast);color:#fff;font-weight:700;font-size:15px;letter-spacing:.02em}
.rv2-h b{display:block;font-size:16px;line-height:1.2;color:var(--nw-ink)}
.rv2-h .rv2-st{font-size:13.5px;letter-spacing:1px;margin-top:4px}
.rv2-c blockquote{margin:0;padding:0;border:0}
.rv2-c p{margin:0;font-size:17px;line-height:1.55;color:var(--nw-ink)}
.rv2-c figcaption{margin-top:auto;font-size:13px;color:var(--nw-grijs)}
.rv2-br{margin-top:44px;padding-top:24px;border-top:1px solid var(--nw-lijn);display:flex;align-items:center;flex-wrap:wrap;gap:12px 18px}
.rv2-br p{margin:0;font-size:14.5px;font-weight:650;color:var(--nw-ink)}
.rv2-br ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.rv2-br li{padding:6px 13px;border:1px solid #dfe5e1;border-radius:999px;background:#fff;font-size:14px;font-weight:600;color:#3a4842}
@media (max-width:900px){.rv2-g{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;padding-bottom:8px;scrollbar-width:none}.rv2-g::-webkit-scrollbar{display:none}.rv2-c{flex:0 0 84%;scroll-snap-align:start}}
@media (max-width:560px){.rv2-top{margin-bottom:24px}.rv2-score b{font-size:54px}.rv2-all{width:100%}.rv2-br{margin-top:32px}}
/* rv2-end */
"""
open(css, 'w', encoding='utf-8').write(s); print('ok')
