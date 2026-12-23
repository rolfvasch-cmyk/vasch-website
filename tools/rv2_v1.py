"""Reviewblok + merken homepage, versie 2 (Rolf 23 dec 06:24/06:30: 'nog niet mooi genoeg', 'wij werken met mooier').
Donker scorepaneel + 3 reviewkaarten op één rij; merken als tegels met waar ze voor zijn. Idempotent."""
import os, re, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); S = os.path.join(R, 'vasch-site')
p = os.path.join(S, 'content', 'index.html'); h = open(p, encoding='utf-8').read()
b = os.path.join(R, 'tools', 'backup', 'index_voor_rv2.html')
if not os.path.exists(b): shutil.copy(p, b)
G = 'https://g.page/r/CUSOZhNLhjOJEBE'
REV = [('Roland van der Poel', 'RP', 'Nieuwe meterkast geplaatst en nieuwe groep. Vakmanschap en zeer betrouwbaar.'),
       ('Xavier', 'X', 'Meterkast laten plaatsen, reageert snel en komt zijn afspraken na.'),
       ('Valerie Jehee', 'VJ', 'Wat fijn dat er snel hulp kwam. Fijn in de omgang en snelle communicatie.')]
BR = [('ABB', 'Groepenkasten en schakelmateriaal'), ('Schneider Electric', 'Groepenkasten en schakelmateriaal'),
      ('Sigenergy', 'Thuisbatterijen en omvormers'), ('Enphase', 'Omvormers voor zonnepanelen'),
      ('KSTAR', 'Thuisbatterijen en omvormers'), ('Solis', 'Omvormers voor zonnepanelen'),
      ('Dyness', 'Thuisbatterijen'), ('Pylontech', 'Thuisbatterijen')]
ST = '<span class="rv2-st" role="img" aria-label="5 van 5 sterren">★★★★★</span>'
cards = ''.join(f'<figure class="rv2-c"><blockquote><p>{t}</p></blockquote><figcaption><span class="rv2-av" aria-hidden="true">{ini}</span>'
                f'<span><b>{n}</b>{ST}</span></figcaption></figure>' for n, ini, t in REV)
new = ('<section class="nw-s nw-quote rv2">\n <div class="nw-c">\n'
       '  <h2>Wat klanten zeggen</h2>\n'
       '  <div class="rv2-g"><div class="rv2-sc"><small>Google-reviews</small><b>5,0</b>'
       '<span class="rv2-st" aria-hidden="true">★★★★★</span><p>Gemiddeld uit 12 reviews van klanten</p>'
       f'<a class="rv2-all" href="{G}" target="_blank" rel="noopener">Lees alle reviews</a></div>'
       f'<div class="rv2-cs">{cards}</div></div>\n'
       '  <div class="rv2-br"><h3>Merken die wij installeren</h3><ul>' +
       ''.join(f'<li><b>{n}</b><small>{c}</small></li>' for n, c in BR) + '</ul></div>\n'
       ' </div>\n</section>')
i = h.find('<section class="nw-s nw-quote'); j = h.find('</section>', i) + 10
assert i > 0
h = h[:i] + new + h[j:]
open(p, 'w', encoding='utf-8').write(h)
css = os.path.join(S, 'assets', 'style.css'); s = open(css, encoding='utf-8').read()
s = re.sub(r'/\* rv2 \*/.*?/\* rv2-end \*/\n?', '', s, flags=re.S)
s += """/* rv2 */
.rv2 h2{margin-bottom:30px}
.rv2-g{display:grid;grid-template-columns:minmax(250px,300px) 1fr;gap:16px;align-items:stretch}
.rv2-sc{display:flex;flex-direction:column;padding:28px 26px 26px;border-radius:18px;background:var(--nw-kast);color:#fff}
.rv2-sc small{font-size:13.5px;font-weight:600;color:#b9cbc3}
.rv2-sc b{margin-top:10px;font-size:92px;line-height:.85;font-stretch:125%;font-weight:800;letter-spacing:-.04em;color:#fff}
.rv2-st{display:block;color:var(--nw-geel);letter-spacing:2px;font-size:20px;line-height:1}
.rv2-sc .rv2-st{margin-top:14px}
.rv2-sc p{margin:8px 0 22px;font-size:14.5px;line-height:1.4;color:#c9d7d1}
.rv2 .rv2-all{margin-top:auto;display:flex;align-items:center;justify-content:center;height:50px;border-radius:10px;background:var(--nw-geel);color:var(--nw-kast)!important;font-weight:700;text-decoration:none}
.rv2-all:hover{background:#ffc933}
.rv2-cs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.rv2-c{position:relative;margin:0;display:flex;flex-direction:column;justify-content:space-between;gap:22px;padding:30px 24px 22px;background:#fff;border:1px solid #dfe5e1;border-radius:18px}
.rv2-c:before{content:"\\201C";position:absolute;top:8px;left:22px;font-size:64px;line-height:1;font-weight:800;color:var(--nw-geel)}
.rv2-c blockquote{margin:0;padding:18px 0 0;border:0}
.rv2-c p{margin:0;font-size:18px;line-height:1.5;font-weight:500;color:var(--nw-ink)}
.rv2-c figcaption{display:flex;align-items:center;gap:12px;padding-top:16px;border-top:1px solid #eef2ef}
.rv2-av{flex:none;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:#e8eeea;color:var(--nw-kast);font-weight:700;font-size:14px}
.rv2-c figcaption b{display:block;font-size:15px;line-height:1.2;color:var(--nw-ink)}
.rv2-c .rv2-st{font-size:13px;letter-spacing:1px;margin-top:4px}
.rv2-br{margin-top:64px}
.rv2 .rv2-br h3{margin:0 0 18px;font-size:clamp(22px,2.2vw,28px)}
.rv2-br ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.rv2-br li{display:flex;flex-direction:column;gap:4px;padding:16px 18px;border:1px solid #dfe5e1;border-radius:14px;background:#fff}
.rv2-br li b{font-size:19px;font-stretch:112%;font-weight:760;letter-spacing:-.01em;color:var(--nw-ink)}
.rv2-br li small{font-size:13.5px;line-height:1.35;color:var(--nw-grijs)}
@media (max-width:1100px){.rv2-g{grid-template-columns:1fr}.rv2-sc{display:grid;grid-template-columns:auto 1fr;grid-template-areas:"s s" "b st" "b p" "a a";column-gap:20px;padding:24px}.rv2-sc small{grid-area:s}.rv2-sc b{grid-area:b;font-size:76px;margin-top:8px}.rv2-sc .rv2-st{grid-area:st;align-self:end;margin:0}.rv2-sc p{grid-area:p;margin:6px 0 0}.rv2 .rv2-all{grid-area:a;margin-top:22px}}
@media (max-width:900px){.rv2-cs{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;padding-bottom:6px;scrollbar-width:none}.rv2-cs::-webkit-scrollbar{display:none}.rv2-c{flex:0 0 86%;scroll-snap-align:start}.rv2-br ul{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.rv2 h2{margin-bottom:22px}.rv2-sc b{font-size:64px}.rv2-c p{font-size:17px}.rv2-br{margin-top:48px}.rv2-br li{padding:14px}.rv2-br li b{font-size:17px}}
/* rv2-end */
"""
open(css, 'w', encoding='utf-8').write(s); print('ok')
