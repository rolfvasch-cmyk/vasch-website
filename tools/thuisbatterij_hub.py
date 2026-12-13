"""Hub /thuisbatterij/ compacter en specialistischer: kerncijfers, rekentools, formaatkaarten,
lange tekst in uitklapblokken. Draai als laatste (na seo/seo2/anim/calc/tools). Idempotent."""
import os, re, importlib.util
os.chdir('/home/claude/vasch-website/vasch-site')
spec = importlib.util.spec_from_file_location('tt', '/home/claude/vasch-website/tools/thuisbatterij_tools.py')
tt = importlib.util.module_from_spec(spec); spec.loader.exec_module(tt)
U = '{{U}}'; ARR = tt.ARR

STATS = [
 ('1 jan 2027', 'Salderen stopt', 'Teruggeleverde stroom levert dan netto nog maar 0 tot 4 cent per kWh op.'),
 ('60–80%', 'zonnestroom zelf gebruiken', 'Met een batterij, tegen ongeveer 30% zonder.'),
 ('ca. € 6.500', 'indicatie 10 kWh', 'Exacte prijs via een vrijblijvende offerte.'),
 ('Achteraf', 'betalen', 'U betaalt pas na oplevering, als alles werkt.'),
]
SIZES = [
 (5, '1 tot 2 personen', '6 tot 10 panelen', 'Eén tot twee personen, laag avondverbruik.', 30),
 (10, '2 tot 4 personen', '10 tot 16 panelen', 'Het meest gekozen formaat voor een gezin.', 55),
 (15, 'Gezin met warmtepomp of auto', '16 tot 24 panelen', 'Veel avond- en nachtverbruik.', 78),
 (20, 'Groot verbruik', '24 panelen of meer', 'Of veel slim laden met een dynamisch contract.', 100),
]

def stats():
    c = ''.join(f'<div class="tbx-st"><b>{a}</b><span>{b}</span><small>{d}</small></div>' for a, b, d in STATS)
    return f'<section class="tbx-stats" data-tbx><div class="c"><div class="tbx-sg">{c}</div></div></section>'

def sizes():
    cards = ''
    for k, who, pv, d, lv in SIZES:
        cards += (f'<a class="tbx-sz" href="{U}/thuisbatterij-berekenen/"><span class="tbx-bat" aria-hidden="true"><i style="height:{lv}%"></i></span>'
                  f'<span class="tbx-szt"><b>{k} kWh</b><em>{who}</em><small>{pv} · {d}</small><strong>ca. € {tt.PRIJS[k]:,}'.replace(',', '.') +
                  f'</strong><small class="tbx-p">indicatie incl. installatie</small></span></a>')
    return (f'<section class="x-sec tbx-sizes" data-tbx><div class="c"><div class="tbt-head"><p class="eyebrow">Formaten</p><h2>Welke thuisbatterij past bij u?</h2>'
            f'<p class="x-lead">De juiste grootte hangt af van uw zonnepanelen en hoeveel stroom u \'s avonds gebruikt. Gemiddelde marktprijzen; van ons krijgt u een vaste prijs vooraf.</p></div>'
            f'<div class="tbx-szg">{cards}</div><p class="tbx-more"><a class="btn btn-dark" href="{U}/thuisbatterij-berekenen/">Bereken welke batterij past {ARR}</a></p></div></section>')

CSS = r'''/* ===== Thuisbatterij hub (tbx) ===== */
.tbx-stats{background:#0b2c22;color:#fff;padding:34px 0}
.tbx-sg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0}
.tbx-st{padding:6px 24px;border-left:1px solid rgba(255,255,255,.14)}.tbx-st:first-child{border-left:0;padding-left:0}
.tbx-st b{display:block;font-family:var(--f-head);font-size:clamp(26px,2.6vw,36px);font-weight:800;color:#f2b200;line-height:1.1}
.tbx-st span{display:block;font-weight:800;margin:4px 0 6px}.tbx-st small{display:block;color:#9fc3b4;font-size:14px;line-height:1.45}
.tbx-szg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.tbx-sz{display:flex;gap:18px;align-items:flex-start;padding:22px;border:1px solid var(--line);border-radius:20px;background:#fff;color:var(--ink);text-decoration:none;transition:transform .2s,box-shadow .2s,border-color .2s}
.tbx-sz:hover{transform:translateY(-4px);box-shadow:0 18px 40px rgba(8,36,30,.1);border-color:#0b3d2c}
.tbx-bat{position:relative;flex:none;width:40px;height:78px;border:3px solid #0b3d2c;border-radius:9px;padding:3px;display:flex;align-items:flex-end;margin-top:6px}
.tbx-bat:before{content:"";position:absolute;top:-8px;left:11px;width:12px;height:5px;border-radius:2px;background:#0b3d2c}
.tbx-bat i{display:block;width:100%;border-radius:4px;background:linear-gradient(180deg,#7cf5b8,#1fa36a);transform-origin:bottom;animation:tbxFill 1.6s cubic-bezier(.2,.7,.2,1) both}
@keyframes tbxFill{from{transform:scaleY(0)}}
@media (prefers-reduced-motion:reduce){.tbx-bat i{animation:none}}
.tbx-szt{display:flex;flex-direction:column;gap:3px;min-width:0}
.tbx-szt b{font-family:var(--f-head);font-size:26px;font-weight:800;line-height:1}.tbx-szt em{font-style:normal;font-weight:700;margin-top:4px}
.tbx-szt small{color:var(--muted);font-size:14px;line-height:1.45}.tbx-szt strong{font-size:18px;font-weight:800;color:#0b3d2c;margin-top:8px}.tbx-szt .tbx-p{font-size:12.5px;margin-top:-2px}
.tbx-more{margin-top:26px}
.tbx-acc{max-width:880px}
.tbx-acc details{border:1px solid var(--line);border-radius:16px;background:#fff;margin-bottom:10px;overflow:hidden}
.tbx-acc summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:14px;padding:18px 22px}
.tbx-acc summary::-webkit-details-marker{display:none}
.tbx-acc summary h3{margin:0;font-size:19px;line-height:1.3}
.tbx-acc summary:after{content:"+";flex:none;display:grid;place-items:center;width:32px;height:32px;border-radius:50%;background:var(--mint);font-size:22px;font-weight:700;color:#0b3d2c;transition:transform .2s}
.tbx-acc details[open] summary:after{transform:rotate(45deg)}
.tbx-acc .tbx-b{padding:0 22px 18px}.tbx-acc .tbx-b>*:first-child{margin-top:0}
.tbx-links{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:40px}.tbx-links h3{font-size:20px;margin:0 0 12px}
@media (max-width:1100px){.tbx-sg,.tbx-szg{grid-template-columns:repeat(2,minmax(0,1fr))}.tbx-st{border-left:0;padding:10px 0}.tbx-sg{gap:18px 24px}}
@media (max-width:700px){.tbx-szg,.tbx-links{grid-template-columns:1fr}.tbx-stats{padding:26px 0}}
.tbh-tools{margin-top:18px}.tbh-tools p{font-size:13px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--leaf);margin:0 0 10px}
.tbh-tools>div{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.tbh-tools a{display:flex;align-items:center;gap:10px;padding:10px 12px;border:1px solid var(--line);border-radius:12px;background:#fff;font-weight:700;font-size:14.5px;color:var(--ink);text-decoration:none;min-height:48px;transition:border-color .2s,transform .2s}
.tbh-tools a:hover{border-color:#0b3d2c;transform:translateY(-2px)}
.tbh-tools span{flex:none;display:grid;place-items:center;width:30px;height:30px;border-radius:8px;background:#0b3d2c}.tbh-tools svg{width:18px;height:18px;fill:none;stroke:#f2b200;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.tbx-2{display:grid;grid-template-columns:1fr 1fr;gap:28px 40px;align-items:start}.tbx-h{font-size:15px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--leaf);margin:0 0 14px}
.tbx-faq .tbx-acc{max-width:none}
.tbx-read{margin-top:40px}.tbx-read b,.tbx-faq .x-near b{display:block;font-weight:800;margin-bottom:10px}.tbx-faq .x-near{margin-top:22px}
@media (max-width:900px){.tbx-2{grid-template-columns:1fr}}
/* ===== /tbx ===== */'''

def accordion(article):
    """article-HTML met h2's -> uitklapblokken; laatste twee linklijsten blijven zichtbaar."""
    parts = re.split(r'(<h2 id="[^"]+">.*?</h2>)', article)
    head, rest = parts[0], parts[1:]
    items, links = [], []
    for h, body in zip(rest[0::2], rest[1::2]):
        hid = re.search(r'id="([^"]+)"', h).group(1)
        title = re.sub(r'<[^>]+>', '', h)
        if hid in ('alles-over-thuisbatterijen', 'merken-uitgelegd'):
            links.append(f'<div><h3 id="{hid}">{title}</h3>{body}</div>')
        else:
            items.append(f'<details id="{hid}"><summary><h3>{title}</h3></summary><div class="tbx-b">{body}</div></details>')
    return (f'<div class="tbx-acc">{"".join(items)}</div>' + (f'<div class="tbx-links">{"".join(links)}</div>' if links else ''))

def _sec(s, pred):
    """Geeft (start, eind) van de eerste <section> waarvoor pred(blok) waar is."""
    for m in re.finditer(r'<section[^>]*>', s):
        j = s.find('</section>', m.end()) + len('</section>')
        if pred(s[m.start():j]):
            return m.start(), j
    return None

def compact(s):
    if 'data-tbx-compact' in s:
        return s
    cut = lambda s, pred: (lambda r: s[:r[0]] + s[r[1]:].lstrip('\n') if r else s)(_sec(s, pred))
    # weg: 'Waarom nu', 'Zo werken wij'
    s = cut(s, lambda b: 'Waarom nu een thuisbatterij?' in b)
    s = cut(s, lambda b: '<h2>Zo werken wij</h2>' in b)
    # FAQ en 'Ook interessant' uitlezen en weghalen
    r = _sec(s, lambda b: 'veelgestelde vragen</h2>' in b.lower() and 'x-faq' in b)
    faq = re.search(r'<div class="x-faq">.*</details></div>', s[r[0]:r[1]], re.S).group(0); s = s[:r[0]] + s[r[1]:].lstrip('\n')
    r = _sec(s, lambda b: 'Ook interessant</h2>' in b)
    near = re.search(r'<div class="x-near".*?</div></div>', s[r[0]:r[1]], re.S).group(0); s = s[:r[0]] + s[r[1]:].lstrip('\n')
    # uitleg-sectie ombouwen: uitklapblokken links, FAQ rechts, leeslinks als chips
    r = _sec(s, lambda b: 'tbx-sec' in b[:60])
    b = s[r[0]:r[1]]
    acc = re.search(r'<div class="tbx-acc">.*?</div>(?=<div class="tbx-links">)', b, re.S).group(0)
    acc = re.sub(r'<details id="merken-waarmee-wij-werken">.*?</details>', '', acc, flags=re.S)
    links = re.findall(r'<a class="x-row" href="([^"]+)"><b>(.*?)</b>', b)
    chips = ''.join(f'<a href="{h}">{re.sub(r":.*$", "", t)}</a>' for h, t in links)
    near = near.replace('style="margin-top:28px"', '')
    new = (f'<section class="x-sec tbx-sec tbx-faq" data-tbx-compact><div class="c"><div class="tbt-head"><p class="eyebrow">Meer weten</p><h2>Uitleg en veelgestelde vragen</h2></div>'
           f'<div class="tbx-2"><div><h3 class="tbx-h">Uitleg</h3>{acc}</div><div><h3 class="tbx-h">Veelgestelde vragen</h3>{faq}</div></div>'
           f'<div class="tbx-read"><b>Lees verder</b><div class="x-chips">{chips}</div></div>{near}</div></section>')
    return s[:r[0]] + new + s[r[1]:]

def put():
    p = 'content/thuisbatterij.html'; s = open(p).read()
    # 1. oude uitleg-animatie (fx) eruit
    s = re.sub(r'<section class="x-sec fxs">.*?</section><script>.*?</script>\n?', '', s, flags=re.S)
    # 2. kerncijfers + rekentools + formaten direct onder de hero
    s = re.sub(r'<section class="tbx-stats" data-tbx>.*?</section>\n?', '', s, flags=re.S)
    s = re.sub(r'<section class="x-sec tbt-sec" data-tbt-tools>.*?</section>\n?', '', s, flags=re.S)
    s = re.sub(r'<section class="x-sec tbx-sizes" data-tbx>.*?</section>\n?', '', s, flags=re.S)
    h = s.find('</section>', s.find('<section class="x-hero">')) + len('</section>')
    s = s[:h] + '\n' + stats() + '\n' + tt.toolcards() + '\n' + sizes() + '\n' + s[h:].lstrip('\n')
    # 3. lange tekst in uitklapblokken
    i = s.find('<section class="x-sec lf">')
    if i >= 0:
        j = s.find('</section>', i)
        b = s[i:j]
        a0 = b.find('<article class="lf-a">') + len('<article class="lf-a">'); a1 = b.rfind('</article>')
        art = b[a0:a1]
        art = art.replace("Daarom noemen wij geen bedrag op de website, maar krijgt u van ons een vaste prijs vooraf, zonder verrassingen achteraf.",
                          f"Als indicatie: gemiddeld kost een thuisbatterij inclusief installatie en btw ongeveer € 4.500 voor 5 kWh tot € 9.500 voor 20 kWh. Uw exacte prijs hangt af van merk, meterkast en plaatsing. Die krijgt u vooraf als vaste prijs in onze vrijblijvende offerte, zonder verrassingen achteraf. Reken met de <a href=\"{U}/thuisbatterij-terugverdientijd-berekenen/\">terugverdientijd-rekentool</a> uit wat het bij u oplevert.")
        new = (f'<section class="x-sec tbx-sec"><div class="c"><div class="tbt-head"><p class="eyebrow">Uitleg</p><h2>Alles wat u wilt weten over een thuisbatterij</h2>'
               f'<p class="x-lead">Kort en eerlijk uitgelegd. Klik een onderwerp open.</p></div>{accordion(art)}</div>')
        s = s[:i] + new + s[j:]
    s = compact(s)
    open(p, 'w').write(s)
    c = 'assets/style.css'; t = open(c).read()
    t = re.sub(r'\n?/\* ===== Thuisbatterij hub \(tbx\) ===== \*/.*?/\* ===== /tbx ===== \*/', '', t, flags=re.S)
    open(c, 'w').write(t.rstrip('\n') + '\n' + CSS + '\n')
    # footer: rekentools bij keuzehulpen
    fp = 'content/_footer.html'; ft = open(fp).read()
    ft = re.sub(r'<li data-tbt><a[^>]*>[^<]*</a></li>', '', ft)
    k = ft.find('<li><a href="{{U}}/keuken-check/">Keuken-check</a></li>') ; assert k > 0
    k = ft.find('</li>', k) + 5
    ft = ft[:k] + ''.join(f'<li data-tbt><a href="{U}/{slug}/">{t}</a></li>' for slug, t in [
        ('thuisbatterij-berekenen', 'Thuisbatterij berekenen'), ('thuisbatterij-terugverdientijd-berekenen', 'Terugverdientijd berekenen'),
        ('salderen-stopt-berekenen', 'Salderen 2027 berekenen'), ('thuisbatterij-dynamisch-contract-berekenen', 'Dynamisch contract berekenen')]) + ft[k:]
    open(fp, 'w').write(ft)
    # homepage: 4 rekentools in het thuisbatterijblok (vervangt de enkele rekenlink)
    ip = 'content/index.html'; ix = open(ip).read()
    ix = re.sub(r'<div class="tbh-tools">.*?</div></div>', '', ix, flags=re.S)
    ix = re.sub(r'<a class="tbh-calc"[^>]*>.*?</a>', '', ix, count=1, flags=re.S)
    k = ix.find('<p class="tbh-more">'); k = ix.find('</p>', k) + 4
    mini = ''.join(f'<a href="{U}/{slug}/"><span>{tt.IC[ic]}</span>{t}</a>' for ic, slug, t, d in tt.TOOLS)
    ix = ix[:k] + f'<div class="tbh-tools"><p>Gratis rekentools</p><div>{mini}</div></div>' + ix[k:]
    open(ip, 'w').write(ix)
    # kennisbank: rekentool bovenaan relevante artikelen
    for art, slug, t in [('kennisbank-thuisbatterij-terugverdientijd', 'thuisbatterij-terugverdientijd-berekenen', 'Reken uw terugverdientijd direct uit'),
                         ('kennisbank-salderen-stopt-thuisbatterij', 'salderen-stopt-berekenen', 'Bereken wat het einde van salderen u kost'),
                         ('kennisbank-terugleverkosten-2027', 'salderen-stopt-berekenen', 'Bereken wat het einde van salderen u kost'),
                         ('kennisbank-thuisbatterij-dynamisch-contract', 'thuisbatterij-dynamisch-contract-berekenen', 'Bereken wat een dynamisch contract oplevert')]:
        ap = f'content/{art}.html'; a = open(ap).read()
        a = re.sub(r'<p class="tbc-kb tbt-kb">.*?</p>', '', a, flags=re.S)
        k = a.find('<article class="lf-a">'); assert k > 0, art; k += len('<article class="lf-a">')
        a = a[:k] + f'<p class="tbc-kb tbt-kb"><a class="tbh-calc" href="{U}/{slug}/">{ARR}{t} met onze rekentool</a></p>' + a[k:]
        open(ap, 'w').write(a)
    j = 'assets/site.js'; t = open(j).read()
    t = re.sub(r'\n?/\* tbx \*/.*?/\* /tbx \*/', '', t, flags=re.S)
    t = t.rstrip('\n') + "\n/* tbx */(function(){function o(){var h=location.hash.slice(1);if(!h)return;var d=document.getElementById(h);if(d&&d.tagName==='DETAILS'){d.open=true;d.scrollIntoView()}}addEventListener('hashchange',o);o()})();/* /tbx */\n"
    open(j, 'w').write(t)
    print('tbx ok', len(re.sub('<[^>]+>', ' ', s).split()), 'woorden')

if __name__ == '__main__':
    put()
