"""22 dec 18:00: mini-checks op 3-fase, NEN 3140, stopcontacten en verlichting. De bestaande lijst op de pagina
wordt aanklikbaar (mc.js); advies komt uit de tekst die al op de pagina staat. Idempotent."""
import os, json
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); C = os.path.join(R, 'vasch-site', 'content')
JOBS = [('3-fase-aansluiting', '<li>Inductie koken én een warmtepomp</li>', '3fase'),
        ('nen-3140-inspectie', '<li>Kantoren en praktijken</li>', 'nen'),
        ('stopcontacten', '<li>Extra stopcontacten in woonkamer of slaapkamer</li>', 'wcd'),
        ('verlichting', '<li>Inbouwspots in plafond of keuken</li>', 'licht')]
CSS = r'''
/* mc1 */
.mc-h{font-weight:700;color:#0f2a22;margin:0 0 10px;font-size:15px}
ul.mc-l{list-style:none;padding:0;display:grid;gap:8px}
ul.mc-l>li{padding:0!important;margin:0!important;border:0!important;background:none!important}
ul.mc-l>li::before{display:none!important}
.mc-o{all:unset;box-sizing:border-box;display:flex;align-items:center;gap:12px;width:100%;padding:12px 14px;border:1.5px solid #d5e2dc;border-radius:10px;background:#fff;cursor:pointer;font:inherit;color:#0f2a22;line-height:1.35;transition:border-color .15s,background .15s}
.mc-o::before{content:"";flex:0 0 20px;height:20px;border:2px solid #9bb3a9;border-radius:6px;background:#fff center/14px no-repeat}
[role=radiogroup] .mc-o::before{border-radius:50%}
.mc-o:focus-visible{outline:3px solid #ffb800;outline-offset:2px}
@media (hover:hover){.mc-o:hover{border-color:#1c6a50}}
li.on>.mc-o{border-color:#1c6a50;background:#edf7f3}
li.on>.mc-o::before{background-color:#1c6a50;border-color:#1c6a50;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M3 8.5l3 3 7-7' fill='none' stroke='%23fff' stroke-width='2.4'/%3E%3C/svg%3E")}
.mc-r{margin-top:14px;padding:16px 18px;border-radius:12px;background:#f3f6f5;border:1px solid #e1e9e5}
.mc-r b{display:block;font-size:17px;color:#0f2a22}
.mc-r p{margin:4px 0 12px;color:#3c4f48}
.mc-r .btn{display:none}
.mc-r.on{background:#0f2a22;border-color:#0f2a22}
.mc-r.on b{color:#fff}.mc-r.on p{color:#d6e4de}
.mc-r.on .btn{display:inline-flex}
'''
def run():
    out = []
    for slug, li, key in JOBS:
        p = os.path.join(C, slug + '.html'); s = open(p, encoding='utf-8').read()
        if f'data-mc="{key}"' not in s:
            i = s.index(li); u = s.rfind('<ul', 0, i)
            tag = s[u:s.index('>', u)]
            s = s[:u] + tag + f' data-mc="{key}"' + s[u + len(tag):]
            open(p, 'w', encoding='utf-8').write(s); out.append(slug)
    M = os.path.join(C, 'manifest.json'); m = json.load(open(M, encoding='utf-8'))
    for slug, _, _ in JOBS:
        sc = m[slug].setdefault('scripts', [])
        if 'mc.js' not in sc: sc.append('mc.js')
    json.dump(m, open(M, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    cp = os.path.join(R, 'vasch-site', 'assets', 'style.css'); st = open(cp, encoding='utf-8').read()
    if '/* mc1 */' in st:
        i = st.index('\n/* mc1 */'); k = st.find('\n/* ', i + 5); st = st[:i] + (st[k:] if k > 0 else '')
    open(cp, 'w', encoding='utf-8').write(st + CSS)
    return out
if __name__ == '__main__': print(run())
