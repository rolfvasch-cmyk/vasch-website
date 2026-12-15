"""Vertrouwensbalk homepage mooier (Rolf 15 dec): iconen in badges, titel + subregel. Idempotent."""
import os, re
B = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
P = os.path.join(B, 'content', 'index.html'); CSSP = os.path.join(B, 'assets', 'style.css')
def ic(d): return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
T = [('<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>', '<b>NEN 1010</b> en <b>NEN 3140</b>', 'Veilig volgens de norm'),
     ('<path d="M2.5 18h19"/><path d="M4.5 18v-2a7.5 7.5 0 0115 0v2"/><path d="M9.5 9V6.5a2.5 2.5 0 015 0V9"/>', '<b>VCA</b>-gecertificeerd', 'Veilig werken op locatie'),
     ('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', '<b>24/7</b> storingsdienst', 'Dag en nacht bereikbaar'),
     ('<path d="M14 3H7a2 2 0 00-2 2v14a2 2 0 002 2h10a2 2 0 002-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>', '<b>Vaste prijs</b> vooraf', 'Geen verrassingen achteraf')]
ul = '<ul class="hc-trust hc-trust--i c">' + ''.join(f'<li><span class="hct-i">{ic(d)}</span><span><span class="hct-t">{t}</span><small>{s}</small></span></li>' for d, t, s in T) + '</ul>'
h = open(P, encoding='utf-8').read()
h = re.sub(r'<ul class="hc-trust[^"]*">.*?</ul>', lambda m: ul, h, count=1, flags=re.S)
open(P, 'w', encoding='utf-8').write(h)
CSS = """
/* hctrust */
section.hc-quick .hc-qg.c{padding:0;overflow:hidden;max-width:1280px}
@media(max-width:1340px){section.hc-quick .hc-qg.c{margin-left:var(--gut);margin-right:var(--gut)}}
.hc-trust--i{display:grid;grid-template-columns:repeat(4,1fr);gap:0;border-top:1px solid rgba(255,255,255,.12);padding-top:22px}
.hc-trust--i li{display:flex;align-items:center;gap:14px;padding:0 18px;border-left:1px solid rgba(255,255,255,.1);font-size:15px;color:#fff}
.hc-trust--i li:first-child{border-left:0;padding-left:0}
.hct-i{display:grid;place-items:center;flex:none;width:44px;height:44px;border-radius:12px;background:rgba(242,178,0,.14);border:1px solid rgba(242,178,0,.28)}
.hct-i .ic{width:22px;height:22px;color:#f2b200;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.hct-t{display:block;line-height:1.25;white-space:nowrap}
.hc-trust--i small{display:block;color:rgba(255,255,255,.6);font-size:13px;margin-top:2px}
@media(max-width:900px){.hc-trust--i{grid-template-columns:1fr 1fr;row-gap:16px}.hc-trust--i li{border-left:0;padding:0}}
@media(max-width:480px){.hc-trust--i li{gap:10px;font-size:13.5px}.hct-i{width:36px;height:36px;border-radius:10px}.hct-i .ic{width:18px;height:18px}.hc-trust--i small{font-size:11.5px}.hct-t{white-space:normal}}
"""
c = open(CSSP, encoding='utf-8').read()
c = re.sub(r'\n/\* hctrust \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)', '', c, flags=re.S)
open(CSSP, 'w', encoding='utf-8').write(c.rstrip() + '\n' + CSS)
print('ok')
