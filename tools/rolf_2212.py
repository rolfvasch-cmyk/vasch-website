"""22 dec (Rolf, overzicht): ontbrekende punten van 21 dec inbouwen. Idempotent.
A. Homepage: logo-intro bij binnenkomst terug (zoals ontwerp 'Van Asch homepage concept'), daarna start de tekening;
   'Voor wie wij werken' met foto's vóór 'Alle elektrotechniek' (zoals ontwerp); disciplines als donkere lijst (zoals ontwerp).
B. Storingspagina: 'Zo werkt de storingsdienst' als donkere band direct na 'Eerst zelf kijken'; gele belbalk onderaan.
C. Dienstpagina's: 'Uit ons eigen werk' als donkere band; footer donker (ontwerp).
D. /thuisbatterij/: eigen H2's in Rolfs volgorde, geen dubbele 'welke past'/'wat kost', los kopje 'Uitleg' weg.
E. /thuisbatterij-amersfoort/: 'Waarom nu?' en 'Meer weten?' duidelijker.
Oude versies: tools/backup/*_voor_2212.html"""
import os, re, shutil
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
C = os.path.join(R, 'vasch-site', 'content')
B = os.path.join(R, 'tools', 'backup')
os.makedirs(B, exist_ok=True)

def rd(n): return open(os.path.join(C, n), encoding='utf-8').read()
def wr(n, s):
    bk = os.path.join(B, n.replace('.html', '_voor_2212.html'))
    if not os.path.exists(bk): shutil.copy(os.path.join(C, n), bk)
    open(os.path.join(C, n), 'w', encoding='utf-8').write(s)

ARR = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

# ---------------------------------------------------------------- A. homepage
s = rd('index.html')
if 'class="intro"' not in s:
    INTRO = ('<div class="intro" aria-hidden="true"><span class="intro-bg"></span><video class="intro-v" muted playsinline preload="auto" disablepictureinpicture disableremoteplayback controlslist="nodownload nofullscreen noremoteplayback noplaybackrate" oncontextmenu="return false" tabindex="-1" poster="{{T}}/img/logo-intro.jpg" width="832" height="400"><source src="{{T}}/img/logo-intro.webm" type="video/webm"><source src="{{T}}/img/logo-intro.mp4" type="video/mp4"></video></div>\n'
             "<script>(function(){var i=document.currentScript.previousElementSibling,d=document.documentElement,v=i.querySelector('video'),done=0;var seen=0;try{var r=document.referrer;seen=(r&&/(^|\\.)vasch\\.nl$/.test(new URL(r).hostname))||/(^|; )vi=1/.test(document.cookie)||localStorage.getItem('vi')>Date.now()-864e5||sessionStorage.getItem('vi')||matchMedia('(prefers-reduced-motion:reduce)').matches;if(/[?&]intro\\b/.test(location.search))seen=0}catch(e){}if(seen){i.remove();return}try{sessionStorage.setItem('vi','1');localStorage.setItem('vi',Date.now());document.cookie='vi=1;path=/;max-age=86400;SameSite=Lax'+(/vasch\\.nl$/.test(location.hostname)?';domain=.vasch.nl':'')}catch(e){}\n"
             "d.classList.add('intro-on','vi-hide');scrollTo(0,0);i.classList.add('go');\n"
             "function fly(){if(done)return;done=1;var l=document.querySelector('.logo img'),q=v.getBoundingClientRect();if(l){var r=l.getBoundingClientRect();if(r.width&&r.top>-60){var s=r.width/(q.width*.903);v.style.transform='translate('+(r.left-q.left-q.width*.048*s)+'px,'+(r.top-q.top-q.height*.128*s)+'px) scale('+s+')'}}i.classList.add('fly');d.classList.remove('intro-on');setTimeout(function(){d.classList.remove('vi-hide');i.remove()},620)}\n"
             "v.addEventListener('ended',function(){setTimeout(fly,120)});v.addEventListener('error',fly,true);\n"
             "v.defaultPlaybackRate=v.playbackRate=1.6;var p=v.play();if(p&&p.catch)p.catch(function(){setTimeout(fly,900)});setTimeout(fly,2800)})();</script>\n")
    k = s.find('<section class="hc-hero')
    assert k >= 0
    s = s[:k] + INTRO + s[k:]

MK = re.search(r'<section class="hc-sec hc-sec--d">.*?</section>', s, re.S)
EX = re.search(r'<section class="hc-sec"><div class="c"><div class="hc-head"><div><p class="hc-k">Onze disciplines</p>.*?</section>', s, re.S)
if MK and EX:
    mk = MK.group(0)
    PH = {'Particulieren': ('groepenkast-nieuw-3fase.webp', '1200', '900', 'Nieuwe groepenkast in een woning', '50% 40%'),
          'Bedrijven': ('batterijopslag-bedrijf.webp', '1200', '900', 'Energieopslag bij een bedrijf', '50% 50%'),
          "VvE's en beheerders": ('tussenmeters-vve.webp', '1200', '900', 'Meterruimte met tussenmeters', '50% 45%'),
          'Aannemers en keukenzaken': ('nieuwbouw-vloer.webp', '1000', '750', 'Leidingwerk in een nieuwbouwvloer', '50% 50%')}
    def card(m):
        href, b, p = m.group(1), m.group(2), m.group(3)
        f, w, h, alt, pos = PH[b]
        return (f'<a class="hc-mc" href="{href}"><span class="hc-mc-i"><img width="{w}" height="{h}" src="{{{{T}}}}/img/p/{f}" alt="{alt}" loading="lazy" style="object-position:{pos}"></span>'
                f'<b>{b}</b><p>{p}</p></a>')
    cards = re.sub(r'<a class="hc-wc" href="([^"]+)"><b>(.*?)</b><p>(.*?)</p><span>.*?</span></a>', card, mk, flags=re.S)
    assert cards.count('hc-mc"') == 4, cards.count('hc-mc"')
    newmk = cards.replace('<section class="hc-sec hc-sec--d">', '<section class="hc-sec hc-mk">').replace('class="hc-wg"', 'class="hc-mg"')
    ex = EX.group(0)
    rows = ''.join(f'<a class="hc-xr" href="{h}"><span>{b}<small>{sm}</small></span>{ARR}</a>'
                   for h, b, sm in re.findall(r'<a class="hc-dc" href="([^"]+)">.*?<b>(.*?)</b><small>(.*?)</small>.*?</a>', ex, re.S))
    assert rows.count('hc-xr') == 6
    newex = ('<section class="hc-sec hc-xl"><div class="c hc-xl-g"><div class="hc-xl-h"><p class="hc-k">Onze disciplines</p><h2>Alle elektrotechniek onder één dak</h2>'
             '<p>Van advies en ontwerp tot installatie, inspectie en onderhoud.</p><a class="hc-link" href="{{U}}/diensten/">Alle diensten</a></div>'
             f'<div class="hc-xl-l">{rows}</div></div></section>')
    s = s.replace(mk, '').replace(ex, newmk + '\n' + newex)
wr('index.html', s)

# ---------------------------------------------------------------- B. storingen
s = rd('storingen.html')
ZW = re.search(r'<section class="x-sec"><div class="c">(?:(?!</section>).)*?Zo werkt de storingsdienst.*?</section>', s, re.S)
if ZW and 's3-dk' not in s:
    zw = ZW.group(0)
    s = s.replace(zw, '')
    zw2 = zw.replace('<section class="x-sec">', '<section class="x-sec s3-dk">', 1)
    k = s.find('<section class="x-sec x-sec--stone">')  # Storingen die wij verhelpen
    assert 'Storingen die wij verhelpen' in s[k:k + 400]
    s = s[:k] + zw2 + '\n' + s[k:]
if 's3-band' not in s:
    k = s.find('<section class="sd-end"')
    assert k > 0
    band = ('<section class="s3-band"><div class="c"><b>Storing? Bel dag en nacht</b><a href="tel:+31332022455">033 202 24 55</a>'
            '<small>Na sluitingstijd: blijf na het bandje aan de lijn.</small></div></section>\n')
    s = s[:k] + band + s[k:]
wr('storingen.html', s)

# ---------------------------------------------------------------- D. thuisbatterij hub
s = rd('thuisbatterij.html')
if 'tb4-sec' not in s:
    secs = list(re.finditer(r'<section[^>]*>.*?</section>', s, re.S))
    def find(sub):
        r = [m for m in secs if sub in m.group(0)[:400]]
        assert len(r) == 1, sub
        return r[0].group(0)
    sizes = find('tbx-sizes'); faq = find('tbx-faq'); s5 = find('Zonnepanelen, noodstroom en uw meterkast')
    s7 = find('tbww'); merken = find('class="x-sec mrk"'); pf = find('class="x-sec pf"'); rv = find('class="rv-mini"')
    tools_ = find('tbt-sec'); s6 = find('tbv3'); sgc = find('id="samenstellen"')
    D = {}
    for m in re.finditer(r'<details id="([^"]+)"><summary><h3>(.*?)</h3></summary><div class="tbx-b">(.*?)</div></details>', faq, re.S):
        D[m.group(1)] = (m.group(2), m.group(3))
    assert len(D) == 10, list(D)
    fq = faq[faq.find('<h3 class="tbx-h">Veelgestelde vragen</h3>'):]
    fq = fq[fq.find('<div class="x-faq">'):]
    e = fq.rfind('</details>') + len('</details>')
    assert fq[e:e + 6] == '</div>'
    tail = fq[fq.find('<div class="tbx-read">'):fq.rfind('</div></section>')]
    assert tail.startswith('<div class="tbx-read">') and 'x-near' in tail, tail[:80]
    fq = fq[:e + 6] + tail
    assert fq.count('<details>') >= 5 and fq.count('<div') == fq.count('</div>'), (fq.count('<div'), fq.count('</div>'))
    def blk(id_, h2, eyebrow, body, extra=''):
        return (f'<section class="x-sec tb4-sec" id="{id_}"><div class="c tb4"><div class="tb4-h"><p class="eyebrow">{eyebrow}</p><h2>{h2}</h2></div>'
                f'<div class="tb4-b">{body}{extra}</div></div></section>')
    def h3(k): return f'<h3 id="{k}">{D[k][0]}</h3>{D[k][1]}'
    # welke past: formaten + uitleg (kopje en tekst 1x)
    sizes2 = sizes.replace('<p class="eyebrow">Formaten en kosten</p><h2>Welke thuisbatterij past bij u, en wat kost hij?</h2>',
                           '<p class="eyebrow">Kiezen</p><h2 id="welke-thuisbatterij-past-bij-u">Welke thuisbatterij past bij u?</h2>')
    assert sizes2 != sizes
    sizes2 = sizes2.replace('</div></section>', '<div class="tb4-b tb4-in">' + D['welke-thuisbatterij-past-bij-u'][1]
                            + h3('stekkerbatterij-of-vaste-batterij') + h3('energieopslag-voor-bedrijven-en-vve-s') + '</div></div></section>', 1) \
        if sizes.count('</div></section>') == 1 else None
    assert sizes2
    kosten = blk('wat-kost-een-thuisbatterij', 'Wat kost een thuisbatterij?', 'Kosten', D['wat-kost-een-thuisbatterij'][1])
    opbr = blk('wat-levert-een-thuisbatterij-op', 'Wat levert een thuisbatterij op?', 'Opbrengst', D['wat-levert-een-thuisbatterij-op'][1], h3('slim-laden-en-ontladen'))
    subs = blk('subsidie-en-aanmelden', 'Subsidie en aanmelden', 'Subsidie', D['subsidie-en-aanmelden'][1])
    # meterkast en noodstroom: extra tekst uit 'Wat moet er in de meterkast gebeuren?' bij het meterkastblok
    s5b = s5.replace('<h2>Zonnepanelen, noodstroom en uw meterkast</h2>', '<h2 id="wat-moet-er-in-de-meterkast-gebeuren">Meterkast, noodstroom en zonnepanelen</h2>')
    # tekst 'Wat moet er in de meterkast gebeuren?' staat al in 'Aansluiten op uw meterkast' (dubbel); alleen de link naar de check erbij
    s5b = s5b.replace('<a href="{{U}}/3-fase-aansluiting/">Meer over 1-fase en 3-fase', '<p>Twijfelt u over uw kast? Doe de <a href="{{U}}/meterkast-check/">meterkast-check</a>.</p><a href="{{U}}/3-fase-aansluiting/">Meer over 1-fase en 3-fase', 1)
    assert 'meterkast-check' in s5b
    s7b = s7.replace('<p class="eyebrow">Zo werken wij</p><h2>Van advies tot een werkende batterij</h2>',
                     '<p class="eyebrow">Installatie</p><h2 id="zo-gaat-de-installatie">Zo gaat de installatie</h2>')
    assert s7b != s7
    s7b = s7b.replace('</ol></div></section>', '</ol><div class="tb4-b tb4-in">' + D['zo-gaat-de-installatie'][1] + h3('waar-komt-de-batterij') + '</div></div></section>')
    assert 'waar-komt-de-batterij' in s7b
    faqsec = ('<section class="x-sec tb4-sec tb4-faq" id="veelgestelde-vragen"><div class="c tb4"><div class="tb4-h"><p class="eyebrow">Vragen</p>'
              f'<h2>Veelgestelde vragen over de thuisbatterij</h2></div><div class="tb4-b">{fq}</div></div></section>')
    order = [sizes2, sgc, kosten, opbr, subs, s5b, s6, s7b, merken, pf, rv, tools_, faqsec]
    first = s.find(sizes); last = s.find(faq) + len(faq)
    mid_old = s[first:last]
    for part in [sizes, sgc, s5, s6, s7, merken, pf, rv, tools_, faq]:
        assert part in mid_old
        mid_old = mid_old.replace(part, '', 1)
    rest = re.sub(r'<!--.*?-->', '', mid_old, flags=re.S)
    assert rest.strip() == '', rest[:300]
    marks = ''.join(re.findall(r'<!--.*?-->', mid_old, re.S))
    s = s[:first] + marks + '\n' + '\n'.join(order) + s[last:]
    assert s.count('<h3 class="tbx-h">') == 0
    wr('thuisbatterij.html', s)

# ---------------------------------------------------------------- E. thuisbatterij-amersfoort
s = rd('thuisbatterij-amersfoort.html')
s2 = s.replace('<h2>Waarom nu?</h2>', '<h2>Waarom nu een thuisbatterij in Amersfoort?</h2>') \
      .replace('<h2 id="veel-gestelde-zoekvragen">Meer weten?</h2>', '<h2 id="veel-gestelde-zoekvragen">Meer lezen over thuisbatterijen</h2>')
if s2 != s: wr('thuisbatterij-amersfoort.html', s2)

# ---------------------------------------------------------------- CSS
CSS = r"""
/* canvas2212 */
.intro-on .hcb *,.intro-on .hcb{animation-play-state:paused!important}
.hc-mk{background:#fff}
.hc-mg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:28px}
.hc-mc{display:block;color:#16241f;text-decoration:none}
.hc-mc-i{display:block;overflow:hidden;aspect-ratio:4/5;background:#e9efec}
.hc-mc-i img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .5s ease}
.hc-mc:hover img{transform:scale(1.04)}
.hc-mc b{display:block;margin:18px 0 6px;font:600 21px/1.2 var(--f-head);color:#16241f}
.hc-mc p{margin:0;color:#5a6a64;font-size:15.5px;line-height:1.5}
.hc-xl{background:#0b3d2c;color:#cfe0d8}
.hc-xl-g{display:grid;grid-template-columns:minmax(0,440px) minmax(0,1fr);gap:48px 96px;align-items:start}
.hc-xl-h h2{color:#fff;margin:0 0 18px}
.hc-xl-h .hc-k{color:#ffb800}
.hc-xl-h p{margin:0;color:#cfe0d8}
.hc-xl-h .hc-link{display:inline-block;margin-top:26px;color:#ffb800;font-weight:600}
.hc-xl-l{border-top:1px solid rgba(255,255,255,.18)}
.hc-xr{display:flex;align-items:center;justify-content:space-between;gap:20px;padding:24px 0;border-bottom:1px solid rgba(255,255,255,.18);color:#fff;text-decoration:none;font:600 22px/1.25 var(--f-head);transition:padding .25s ease,color .25s ease}
.hc-xr small{display:block;margin-top:5px;font:400 15px/1.4 var(--f-body,inherit);color:#a9c4b9}
.hc-xr svg{flex:none;color:#ffb800;transition:transform .25s ease}
.hc-xr:hover{padding-left:10px;color:#ffd966}
.hc-xr:hover svg{transform:translateX(4px)}
.s3-dk{background:#0b3d2c;color:#cfe0d8}
.s3-dk h2,.s3-dk b,.s3-dk h3{color:#fff}
.s3-dk p,.s3-dk li{color:#cfe0d8}
.s3-dk .x-lead,.s3-dk .muted{color:#a9c4b9}
.s3-dk li>span:first-child{color:#ffb800}
.s3-band{background:#ffb800;color:#16241f}
.s3-band .c{display:flex;align-items:center;gap:14px 34px;flex-wrap:wrap;padding-top:40px;padding-bottom:40px}
.s3-band b{font:600 clamp(22px,2.4vw,30px)/1.2 var(--f-head)}
.s3-band a{font:700 clamp(28px,3.4vw,44px)/1 var(--f-head);color:#16241f;text-decoration:none;letter-spacing:-.01em}
.s3-band small{max-width:22em;font-size:15px}
.x-sec.pf,body .x-sec.pf{background:#0b3d2c!important}
.tbx3 .x-head,.tbww .x-head{display:block}
.f4-k img{background:#fff;border-radius:6px;padding:4px 8px}
.x-sec.pf h2,.x-sec.pf .x-headlink{color:#fff}
.x-sec.pf .x-headlink:hover{color:#ffd966}
.f4{background:var(--va,#0b3d2c);color:#cfe0d8;border-top:0}
.f4 a,.f4 .f4-lg button{color:#e6efeb}
.f4 a:hover,.f4 .f4-lg button:hover{color:#ffd966}
.f4 h3,.f4 h4,.f4 .f4-h dt,.f4 address b{color:#fff}
.f4-top,.f4-k,.f4-bot{border-color:rgba(255,255,255,.16)}
.f4-bot,.f4-n,.f4-land{color:#a9c4b9}
.f4-land b{color:#ffd966}
.f4-logo img{content:url(img/logo-wit.png)}
.f4 summary{color:#fff}
.f4-k span{background:#fff}
.tb4-sec .tb4{display:grid;grid-template-columns:minmax(0,360px) minmax(0,1fr);gap:24px 72px;align-items:start}
.tb4-h h2{margin:0}
.tb4-b{max-width:46em}
.tb4-b>p:first-child{margin-top:0}
.tb4-b h3{margin:28px 0 8px}
.tb4-in{margin-top:36px}
.tb4-sec+.tb4-sec{padding-top:0}
@media (max-width:980px){.hc-mg{grid-template-columns:1fr 1fr;gap:22px 16px}.hc-mc b{font-size:18px}.hc-mc p{font-size:14.5px}
.hc-xl-g,.tb4-sec .tb4{grid-template-columns:1fr;gap:18px}.hc-xr{font-size:19px;padding:18px 0}.s3-band .c{padding-top:28px;padding-bottom:28px}}
"""
cp = os.path.join(R, 'vasch-site', 'assets', 'style.css')
st = open(cp, encoding='utf-8').read()
if '/* canvas2212 */' not in st:
    open(cp, 'a', encoding='utf-8').write(CSS)
print('ok')
