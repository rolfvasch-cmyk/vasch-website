"""(1) Homepage: 4e spotlightkaart thuisbatterij met bewegende batterij. (2) Scroll-reveal voor
thuisbatterij-kaarten. (3) HTML-sitemap /sitemap/ uit het manifest + footerlink. Idempotent; draai na hub.py."""
import os, re, json
os.chdir('/home/claude/vasch-website/vasch-site')
U = '{{U}}'
ARR = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

# ---------- 1. spotlightkaart ----------
CARD = (f'<a class="hs hs--b" href="{U}/thuisbatterij-terugverdientijd-berekenen/" data-hsb><span class="hs-tag"><span class="hsb-dot"></span><span data-salderen>Salderen stopt 1-1-2027</span></span>'
        '<span class="hsb-bat" aria-hidden="true"><i></i><svg viewBox="0 0 24 24"><path d="M13 3 6 14h5l-1 7 7-11h-5z"/></svg></span>'
        '<b>Thuisbatterij</b><span class="hs-d">Bereken in 1 minuut wat een batterij u oplevert.</span>'
        f'<span class="hs-go">Naar de rekentools {ARR}</span></a>')

CSS = r'''/* ===== Motion + sitemap (vms) ===== */
.hh-spot{grid-template-columns:1.25fr 1fr 1fr 1fr}
.hs--b{background:linear-gradient(140deg,#f2b200 0%,#ffd24d 100%);color:#0b2c22}
.hs--b .hs-tag{color:#0b2c22;font-weight:800;padding-right:52px}.hs--b>b{padding-right:48px}
.hsb-dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:#0b2c22;margin-right:6px;animation:hsbPulse 1.6s ease-in-out infinite}
.hsb-bat{position:absolute;right:18px;top:18px;width:34px;height:58px;border:3px solid #0b2c22;border-radius:8px;padding:3px;display:flex;align-items:flex-end}
.hsb-bat:before{content:"";position:absolute;top:-8px;left:9px;width:10px;height:5px;border-radius:2px;background:#0b2c22}
.hsb-bat i{display:block;width:100%;height:100%;border-radius:3px;background:#0b2c22;transform-origin:bottom;animation:hsbFill 4s ease-in-out infinite}
.hsb-bat svg{position:absolute;inset:0;margin:auto;width:20px;height:20px;fill:#f2b200;animation:hsbBolt 4s ease-in-out infinite}
@keyframes hsbFill{0%{transform:scaleY(.12)}55%,75%{transform:scaleY(1)}100%{transform:scaleY(.12)}}
@keyframes hsbBolt{0%,50%{opacity:1}60%,90%{opacity:0}100%{opacity:1}}
@keyframes hsbPulse{50%{transform:scale(1.5);opacity:.5}}
@media (max-width:1100px){.hh-spot{grid-template-columns:1fr 1fr}}
@media (max-width:700px){.hh-spot{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){.hsb-bat i,.hsb-bat svg,.hsb-dot{animation:none}.hsb-bat i{transform:scaleY(.8)}}
html.js-rv .rv{opacity:0;transform:translateY(26px);transition:opacity .6s ease,transform .6s cubic-bezier(.2,.7,.2,1);transition-delay:calc(var(--i,0)*90ms)}
html.js-rv .rv.in{opacity:1;transform:none}
html.js-rv .tbx-sz .tbx-bat i{animation:none;transform:scaleY(0);transition:transform 1.4s cubic-bezier(.2,.7,.2,1) .3s}
html.js-rv .tbx-sz.in .tbx-bat i{transform:scaleY(1)}
@media (prefers-reduced-motion:reduce){html.js-rv .rv{opacity:1;transform:none;transition:none}html.js-rv .tbx-sz .tbx-bat i{transform:none}}
.smp-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:36px 48px}
.smp-g h2{font-size:20px;margin:0 0 12px;padding-bottom:8px;border-bottom:2px solid var(--y)}
.smp-g ul{list-style:none;margin:0;padding:0;columns:1}.smp-g li{margin:0 0 7px;break-inside:avoid}
.smp-g a{color:var(--ink);text-decoration:none;font-size:15px;line-height:1.4;display:inline-block;min-height:24px}.smp-g a:hover{text-decoration:underline}
.smp-g .smp-w{grid-column:1/-1}.smp-g .smp-w ul{columns:3;column-gap:48px}
@media (max-width:900px){.smp-g{grid-template-columns:1fr 1fr}.smp-g .smp-w ul{columns:2}}
@media (max-width:600px){.smp-g{grid-template-columns:1fr}.smp-g .smp-w ul{columns:1}}
/* ===== /vms ===== */'''

JS = r'''/* vms */(function(){var S='.tbt-card,.tbx-sz,.tbx-st,.tbh-tools a';var E=document.querySelectorAll(S);if(!E.length||!('IntersectionObserver' in window))return;document.documentElement.classList.add('js-rv');
var g={};E.forEach(function(e){var p=e.parentNode;g[p]=(g[p]||0);e.classList.add('rv');e.style.setProperty('--i',[].indexOf.call(p.children,e))});
var io=new IntersectionObserver(function(x){x.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}})},{threshold:.15,rootMargin:'0px 0px -40px 0px'});E.forEach(function(e){io.observe(e)})})();/* /vms */'''

# ---------- 3. HTML-sitemap ----------
def label(slug, m):
    t = m[slug].get('title', slug).split('|')[0].strip()
    return t[:70]

def sitemap(m):
    groups = {k: [] for k in ['Diensten', 'Thuisbatterij en energie', 'Rekentools en keuzehulpen', 'Keukens', 'Zakelijk', 'Over Van Asch', 'Werkgebied', 'Kennisbank']}
    for slug in m:
        if slug.startswith('_') or slug in ('sitemap', 'bedankt') or re.match(r'^(privacy|cookie|algemene)', slug):
            continue
        if slug.startswith('kennisbank-'):
            g = 'Kennisbank'
        elif re.search(r'(berekenen|check|keuzehulp)$', slug):
            g = 'Rekentools en keuzehulpen'
        elif slug.startswith('thuisbatterij') or 'salderen' in slug:
            g = 'Thuisbatterij en energie'
        elif slug.startswith('elektricien-') or slug.endswith('-amersfoort') or slug == 'werkgebied':
            g = 'Werkgebied'
        elif 'keuken' in slug or 'inductie' in slug:
            g = 'Keukens'
        elif re.search(r'(bedrijf|zakelijk|nen-3140|beheer|nieuwbouw|elektrotechnische)', slug):
            g = 'Zakelijk'
        elif slug in ('', 'index', 'over-ons', 'werkwijze', 'projecten', 'contact', 'offerte', 'kennisbank', 'diensten', 'storingen'):
            g = 'Over Van Asch' if slug not in ('diensten', 'storingen') else 'Diensten'
        else:
            g = 'Diensten'
        groups[g].append(slug)
    out = ''
    for g, items in groups.items():
        if not items:
            continue
        items.sort(key=lambda s: label(s, m).lower())
        li = ''.join(f'<li><a href="{U}/{s + "/" if s not in ("index", "") else ""}">{label(s, m)}</a></li>' for s in items)
        wide = ' class="smp-w"' if g in ('Kennisbank', 'Werkgebied') else ''
        out += f'<div{wide}><h2>{g}</h2><ul>{li}</ul></div>'
    return (f'<section class="x-hero"><div class="c"><nav class="crumb" aria-label="Kruimelpad"><a href="{U}/">Home</a> / <span>Sitemap</span></nav>'
            f'<h1>Sitemap</h1><p class="x-lead">Alle pagina\'s van Van Asch Elektrotechniek op een rij: diensten, thuisbatterijen, rekentools, werkgebied en kennisbank.</p></div></section>'
            f'<section class="x-sec"><div class="c smp-g">{out}</div></section>')

def put():
    # homepage spotlight
    p = 'content/index.html'; s = open(p).read()
    s = re.sub(r'<a class="hs hs--b"[^>]*data-hsb>.*?</a>\s?', '', s, flags=re.S)
    i = s.find('<div class="c hh-spot">'); j = s.find('</div>', s.rfind('</a>', i, s.find('</section>', i)))
    k = s.rfind('</a>', i, s.find('</section>', i)) + 4
    s = s[:k] + ' ' + CARD + s[k:]
    open(p, 'w').write(s)
    # css + js
    c = 'assets/style.css'; t = open(c).read()
    t = re.sub(r'\n?/\* ===== Motion \+ sitemap \(vms\) ===== \*/.*?/\* ===== /vms ===== \*/', '', t, flags=re.S)
    open(c, 'w').write(t.rstrip('\n') + '\n' + CSS + '\n')
    j = 'assets/site.js'; t = open(j).read()
    t = re.sub(r'\n?/\* vms \*/.*?/\* /vms \*/', '', t, flags=re.S)
    open(j, 'w').write(t.rstrip('\n') + '\n' + JS + '\n')
    # sitemap
    mp = 'content/manifest.json'; m = json.load(open(mp))
    m['sitemap'] = {**m.get('sitemap', {}), "title": "Sitemap | Alle pagina's | Van Asch Elektrotechniek",
                    "desc": "Overzicht van alle pagina's van Van Asch Elektrotechniek: diensten, thuisbatterijen, rekentools, werkgebied Amersfoort en omgeving en de kennisbank.",
                    "ld": "", "bodycls": "page-ds2", "focus": "sitemap"}
    open('content/sitemap.html', 'w').write(sitemap(m))
    open(mp, 'w').write(json.dumps(m, ensure_ascii=False, indent=1))
    f = 'content/_footer.html'; ft = open(f).read()
    if '/sitemap/' not in ft:
        ft = ft.replace('<a href="{{U}}/privacyverklaring/">Privacyverklaring</a>', '<a href="{{U}}/privacyverklaring/">Privacyverklaring</a><a href="{{U}}/sitemap/">Sitemap</a>', 1)
        assert '/sitemap/' in ft
        open(f, 'w').write(ft)
    print('vms ok', s.count('data-hsb'), len(m))

if __name__ == '__main__':
    put()
