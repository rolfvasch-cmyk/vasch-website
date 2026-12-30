# bouwt de intro-scène (huis -> deur -> gang -> meterkast) voor de keuken-check
L='#d7e6df'; Y='#f2b134'
ext=f'''<svg class="kgh-svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs><radialGradient id="kgkhs" cx="50%" cy="38%" r="70%"><stop offset="0" stop-color="#123f30"/><stop offset="1" stop-color="#05170f"/></radialGradient>
<radialGradient id="kgkhw" cx="50%" cy="60%" r="65%"><stop offset="0" stop-color="#f2b134" stop-opacity=".55"/><stop offset="1" stop-color="#f2b134" stop-opacity="0"/></radialGradient></defs>
<rect width="1600" height="900" fill="url(#kgkhs)"/>
<g class="kgh-stars" fill="{L}" opacity=".5"><circle cx="210" cy="120" r="2"/><circle cx="1330" cy="90" r="2"/><circle cx="1180" cy="190" r="1.5"/><circle cx="380" cy="220" r="1.5"/><circle cx="1470" cy="260" r="1.5"/></g>
<path d="M0 772 H1600" stroke="{L}" stroke-width="3" opacity=".7"/>
<path class="kgh-cab" d="M0 812 H620 V772" stroke="{Y}" stroke-width="3" fill="none" stroke-dasharray="14 10"/>
<g fill="none" stroke="{L}" stroke-width="3" stroke-linejoin="round">
<path d="M1010 250 V168 H1060 V292"/>
<path d="M470 392 L800 168 L1130 392" fill="#0b2a20"/>
<rect x="520" y="380" width="560" height="392" fill="#0b2a20"/>
<rect x="580" y="420" width="140" height="104" class="kgh-win"/><path d="M650 420 V524 M580 472 H720"/>
<rect x="880" y="420" width="140" height="104" class="kgh-win"/><path d="M950 420 V524 M880 472 H1020"/>
<rect x="580" y="590" width="120" height="120" class="kgh-win"/><path d="M640 590 V710"/>
<rect x="900" y="590" width="120" height="120" class="kgh-win"/><path d="M960 590 V710"/>
<rect x="734" y="514" width="132" height="258"/>
<path d="M710 772 H890"/>
<path d="M330 772 C330 700 380 660 420 700 C460 650 520 700 500 772" opacity=".6"/>
<path d="M1150 772 C1140 690 1210 660 1240 700 C1290 660 1330 720 1300 772" opacity=".6"/>
</g>
<rect x="740" y="520" width="120" height="252" fill="#03110b"/>
<rect x="740" y="520" width="120" height="252" fill="url(#kgkhw)" class="kgh-glow"/>
<circle cx="880" cy="640" r="5" fill="{Y}"/>
<g fill="{Y}" opacity=".16"><rect x="582" y="422" width="136" height="100"/><rect x="882" y="422" width="136" height="100"/><rect x="582" y="592" width="116" height="116"/><rect x="902" y="592" width="116" height="116"/></g>
</svg>'''
door=f'''<svg viewBox="0 0 120 252" preserveAspectRatio="none" aria-hidden="true"><rect x="1.5" y="1.5" width="117" height="249" rx="2" fill="#123a2c" stroke="{L}" stroke-width="3"/>
<rect x="24" y="22" width="72" height="70" fill="#f2b134" fill-opacity=".22" stroke="{L}" stroke-width="2.5"/><rect x="24" y="118" width="72" height="104" fill="none" stroke="{L}" stroke-width="2.5"/>
<circle cx="100" cy="132" r="5" fill="{Y}"/></svg>'''
intr=f'''<svg class="kgh-svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<defs><radialGradient id="kgkhl" cx="48%" cy="22%" r="60%"><stop offset="0" stop-color="#1c4a39"/><stop offset="1" stop-color="#071c14"/></radialGradient>
<radialGradient id="kgkhlamp" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#f2b134" stop-opacity=".5"/><stop offset="1" stop-color="#f2b134" stop-opacity="0"/></radialGradient></defs>
<rect width="1600" height="900" fill="url(#kgkhl)"/>
<circle cx="700" cy="250" r="190" fill="url(#kgkhlamp)"/>
<g fill="none" stroke="{L}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">
<path d="M0 790 H1600" opacity=".8"/><path d="M0 110 H1600" opacity=".5"/>
<path d="M120 790 L520 250 M190 790 L590 250"/>
<path d="M190 790 V720 H242 V650 H294 V580 H346 V510 H398 V440 H450 V370 H502 V300 H554" opacity=".85"/>
<path d="M700 110 V196"/><path d="M670 196 H730 L716 226 H684 Z" fill="{Y}" fill-opacity=".85" stroke="{Y}"/>
<path d="M760 430 H880 M780 430 V452 M820 430 V452 M860 430 V452" opacity=".7"/>
<rect x="1220" y="330" width="16" height="26" rx="3" opacity=".8"/>
</g>

<rect x="958" y="248" width="204" height="534" fill="none" stroke="{L}" stroke-width="4"/>
<g class="kgh-mki">
<rect x="962" y="252" width="196" height="526" fill="#0a2a1f"/>
<rect x="962" y="252" width="196" height="526" fill="url(#kgkhlamp)" opacity=".9"/>
<path d="M962 520 H1158 M962 534 H1158" stroke="{L}" stroke-width="3"/>
<path d="M975 300 H1145 V400 H975 Z M1032 300 V400 M1088 300 V400" stroke="{L}" stroke-width="2.5" fill="none"/>
<path d="M1060 252 V290 M1045 290 H1075 L1068 304 H1052 Z" stroke="{Y}" stroke-width="3" fill="{Y}" fill-opacity=".7"/>
<path d="M975 534 V700 H1145 V534 M1032 534 V700 M1088 534 V700" stroke="{L}" stroke-width="2.5" fill="none"/>
<path d="M1000 470 V440" stroke="{Y}" stroke-width="3"/><circle cx="1000" cy="470" r="6" fill="{Y}"/><circle cx="1110" cy="470" r="6" fill="{Y}"/>
</g>
</svg>'''
mkdoor=f'''<svg viewBox="0 0 196 526" preserveAspectRatio="none" aria-hidden="true"><rect x="2" y="2" width="192" height="522" fill="#163f31" stroke="{L}" stroke-width="3"/>
<g fill="#f2b134" fill-opacity=".28" stroke="{L}" stroke-width="2.5"><rect x="28" y="30" width="140" height="70"/><rect x="28" y="112" width="140" height="70"/><rect x="28" y="194" width="140" height="70"/></g>
<rect x="28" y="300" width="140" height="190" fill="none" stroke="{L}" stroke-width="2.5"/>
<rect x="160" y="276" width="12" height="36" rx="5" fill="{Y}"/></svg>'''
html=('<div class="kgh" hidden><div class="kgh-cam kgh-c1">'
 '<div class="kgh-ext">'+ext+'<div class="kgh-door">'+door+'</div></div></div>'
 '<div class="kgh-cam kgh-c2"><div class="kgh-int">'+intr+'<div class="kgh-mkd">'+mkdoor+'</div></div></div>'
 '<p class="kgh-cap" aria-live="polite">Op weg naar uw keuken</p><button type="button" class="kgh-skip">Overslaan</button></div>')
import re
html=re.sub(r'\n','',html)
p='/home/claude/vasch-website/vasch-site/content/keuken-check.html'
s=open(p).read()
s=re.sub(r'<div class="kg?h"( aria-hidden="true")? hidden>.*?Overslaan</button></div>','',s,flags=re.S)
o='<div class="kc2-bar">'
assert s.count(o)==1
s=s.replace(o,html+o)
open(p,'w').write(s); print('ok',len(html))
