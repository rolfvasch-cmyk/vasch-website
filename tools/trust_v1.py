"""Homepage: keuzekaarten + feitenbalk (vertrouwen), Sinds 2016 + 'U betaalt pas als alles werkt'."""
import os
B=os.path.join(os.path.dirname(__file__),'..','vasch-site','content','index.html')
s=open(B).read()
I=lambda d:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
HOUSE=I('<path d="M3 11l9-7 9 7v9H3z"/><path d="M10 20v-6h4v6"/>')
BIZ=I('<rect x="4" y="3" width="16" height="18" rx="1.5"/><path d="M8 7h2M14 7h2M8 11h2M14 11h2M8 15h2M14 15h2M11 21v-3h2v3"/>')
KEU=I('<rect x="3" y="10" width="18" height="10" rx="1.5"/><path d="M3 14h18M8 6v4M12 4v6M16 6v4"/>')
BOLT=I('<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>')
CAL=I('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>')
STAR=I('<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>')
SHIELD=I('<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>')
CHECK=I('<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.5 2.5L16 9.5"/>')
CLOCK=I('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>')
blk=f'''<section class="tr" aria-label="Kies uw situatie">
 <div class="nw-c">
  <div class="tr-cards">
   <a class="tr-card" href="{{{{U}}}}/diensten/"><span class="tr-ic">{HOUSE}</span><b>Voor uw woning</b><span>Groepenkast, elektra en verlichting</span><em>Bekijk de diensten</em></a>
   <a class="tr-card" href="{{{{U}}}}/zakelijk/"><span class="tr-ic">{BIZ}</span><b>Voor bedrijven</b><span>Installaties, NEN 3140 en beheer</span><em>Naar zakelijk</em></a>
   <a class="tr-card" href="{{{{U}}}}/keuken-voorbereiden/"><span class="tr-ic">{KEU}</span><b>Keuken voorbereiden</b><span>Van sloop tot schilderwerk</span><em>Bekijk de keukens</em></a>
   <a class="tr-card tr-st" href="tel:+31332022455"><span class="tr-ic">{BOLT}</span><b>Storing?</b><span>Dag en nacht bereikbaar</span><em>Bel 033 202 24 55</em></a>
  </div>
  <ul class="tr-bar">
   <li>{CAL}<span><b>Sinds 2016</b> in Amersfoort</span></li>
   <li>{STAR}<span><b>{{{{RV_S}}}} uit {{{{RV_N}}}}</b> Google-reviews</span></li>
   <li>{SHIELD}<span><b>NEN 1010, NEN 3140</b> en VCA</span></li>
   <li>{CHECK}<span><b>U betaalt pas</b> als alles werkt</span></li>
   <li>{CLOCK}<span><b>24/7</b> storingsdienst</span></li>
  </ul>
 </div>
</section>
'''
if 'class="tr"' not in s:
    a=s.index(' <div class="nw-c"><ul class="nw-proof">');b=s.index('</ul></div>',a)+len('</ul></div>\n')
    s=s[:a]+s[b:]
    e=s.index('</section>',s.index('<section class="nw-s nw-hero'))+len('</section>\n')
    s=s[:e]+'\n'+blk+s[e:]
old='<ul class="nw-chk"><li>Gecertificeerd: NEN 1010, NEN 3140 en VCA</li><li>Vaste prijs vooraf, geen verrassingen achteraf</li><li>Nette oplevering met nieuw groepenschema</li><li>Storingsdienst 24/7 op 033 202 24 55</li></ul>'
new='<ul class="nw-chk"><li>Sinds 2016 elektricien in Amersfoort</li><li>Gecertificeerd: NEN 1010, NEN 3140 en VCA</li><li>Vaste prijs vooraf, en u betaalt pas als alles werkt</li><li>Storingsdienst 24/7 op 033 202 24 55</li></ul>'
s=s.replace(old,new)
open(B,'w').write(s);print('ok', s.count('class="tr"'), s.count('Sinds 2016'))
