import re,os
os.chdir('/home/claude/vasch-website/vasch-site')
p='content/_header.html'; s=open(p).read()
CH='<svg class="ic chev" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'
BAT='<svg class="ic h2-bat" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="7" width="16" height="11" rx="2"/><path d="M21 11v3M12 9.5l-2.5 3.5h3l-2.5 3.5"/></svg>'
L=[('thuisbatterij','Thuisbatterij installeren'),('thuisbatterij-berekenen','Thuisbatterij berekenen'),('thuisbatterij-amersfoort','Thuisbatterij in Amersfoort'),('kennisbank-thuisbatterij-subsidie','Subsidie en aanmelden'),('kennisbank-thuisbatterij-terugverdientijd','Terugverdientijd'),('kennisbank-thuisbatterij-hoeveel-kwh','5, 10 of 20 kWh?'),('kennisbank-stekkerbatterij-of-thuisbatterij','Stekker- of vaste batterij'),('kennisbank-terugleverkosten-2027','Salderen en terugleverkosten 2027')]
for a,_ in L:
    if a!='thuisbatterij-berekenen': assert os.path.exists(f'content/{a}.html'),a
ul=''.join(f'<li><a href="{{{{U}}}}/{a}/">{t}</a></li>' for a,t in L)
desk=(f'<div class="h2-it h2-it--tb"><button type="button" class="h2-a">{BAT}Thuisbatterij {CH}</button><div class="dd2"><ul>{ul}</ul>'
 f'<a class="dd2-ft" href="{{{{U}}}}/thuisbatterij-berekenen/"><span class="dd2-ft-i"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h2M12 11h2M8 15h2M12 15h2M16 11v4"/></svg></span><span><b>Thuisbatterij berekenen <em>Rekenhulp</em></b><small>Welk formaat past bij u en wat levert het op?</small></span></a></div></div> ')
desk=desk.replace('class="h2-a">','class="h2-a" aria-expanded="false">',1)
mob=('<details class="h2-md-tb"><summary>Thuisbatterij <svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></summary><div>'
 + ''.join(f'<a href="{{{{U}}}}/{a}/">{t}</a>' for a,t in L) + '<a class="h2-mft" href="{{U}}/thuisbatterij-berekenen/">Thuisbatterij berekenen (rekenhulp)</a></div></details> ')
s=re.sub(r'<div class="h2-it h2-it--tb">.*?</div></div> ','',s,flags=re.S)
s=re.sub(r'<details class="h2-md-tb">.*?</details> ','',s,flags=re.S)
k=s.find('<div class="h2-it"><a class="h2-a h2-st"'); s=s[:k]+desk+s[k:]
k=s.find('<a class="h2-ml h2-ml-st"'); s=s[:k]+mob+s[k:]
open(p,'w').write(s); print('ok', s.count('h2-it--tb'), s.count('h2-md-tb'))
