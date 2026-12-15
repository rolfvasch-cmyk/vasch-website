"""Rolf 15 dec: Projecten, Over ons en Contact rechts in de menubalk (naast Storing/telefoon/Offerte). Idempotent."""
import os,re
B=os.path.join(os.path.dirname(__file__),'..','vasch-site')
p=os.path.join(B,'content','_header.html');h=open(p,encoding='utf-8').read()
h=h.replace('<div class="h2-it"><a class="h2-a" href="{{U}}/projecten/">Projecten</a></div>','<div class="h2-it h2-it--r"><a class="h2-a" href="{{U}}/projecten/">Projecten</a></div>',1)
assert 'h2-it--r' in h
open(p,'w',encoding='utf-8').write(h)
CSS="""
/* mrechts */
@media(min-width:1061px){.h2-nav{flex:1 1 auto;margin-right:6px}.h2-nav>.h2-it--r{margin-left:auto}.h2-r{margin-left:0}.h2-nav>.h2-it--r~.h2-it .dd2{left:auto;right:-8px}.h2-nav>.h2-it--r::before{content:"";width:1px;height:22px;background:currentColor;opacity:.15;margin-right:10px}}
"""
cp=os.path.join(B,'assets','style.css');c=open(cp,encoding='utf-8').read()
c=re.sub(r'\n/\* mrechts \*/.*?(?=\n/\* [a-z0-9]+ \*/|\n/\* =====|\Z)','',c,flags=re.S)
open(cp,'w',encoding='utf-8').write(c.rstrip()+'\n'+CSS)
print('ok')
