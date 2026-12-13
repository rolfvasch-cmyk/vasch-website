"""SEO: homepage wordt de pagina voor 'elektricien Amersfoort'.
/elektricien-amersfoort/ concurreerde met de homepage (positie 47 vs 32). Die pagina gaat met 301 naar /,
de wijkenkaart verhuist naar de homepage en alle interne links met 'Elektricien Amersfoort' wijzen naar /.
Idempotent; draai opnieuw als oude builders de pagina terugzetten."""
import json, re, os, glob
R = os.path.join(os.path.dirname(__file__), '..', 'vasch-site')
C = os.path.join(R, 'content')
OLD = 'elektricien-amersfoort'
lp = os.path.join(C, OLD + '.html')

idx = open(os.path.join(C, 'index.html'), encoding='utf-8').read()
if os.path.exists(lp) and 'class="wkm"' not in idx:
    h = open(lp, encoding='utf-8').read()
    wk = re.search(r'<section class="x-sec x-sec--stone wk-sec">.*?</section>', h, re.S).group(0)
    wk = wk.replace('<h2>Elektricien in de buurt, in elke wijk van Amersfoort</h2>', '<h2>Uw elektricien in de buurt, in elke wijk van Amersfoort</h2>')
    k = idx.find('<h2>Elektricien in Amersfoort en omgeving</h2>')
    e = idx.find('</section>', k) + len('</section>')
    idx = idx[:e] + wk + idx[e:]

# alle links naar de oude pagina wijzen naar de homepage
def fix(t):
    t = t.replace('href="{{U}}/' + OLD + '/"', 'href="{{U}}/"')
    return t
idx = fix(idx)
# dubbele chip 'Elektricien Amersfoort' op de homepage zelf (link naar zichzelf) weg
idx = idx.replace('<a href="{{U}}/">Elektricien Amersfoort</a>', '')
open(os.path.join(C, 'index.html'), 'w', encoding='utf-8').write(idx)

n = 0
for f in glob.glob(os.path.join(C, '*.html')):
    if f.endswith('index.html') or f == lp: continue
    t = open(f, encoding='utf-8').read(); t2 = fix(t)
    if t2 != t: open(f, 'w', encoding='utf-8').write(t2); n += 1

m = json.load(open(os.path.join(C, 'manifest.json'), encoding='utf-8'))
m.pop(OLD, None)
m['']['title'] = 'Elektricien Amersfoort | Van Asch Elektrotechniek'
m['']['desc'] = 'Elektricien in Amersfoort nodig? Van Asch zit aan het Bitterkruid en werkt in elke wijk, van Vathorst tot het Bergkwartier. Vaste prijs vooraf, 24/7 storingsdienst.'
json.dump(m, open(os.path.join(C, 'manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if os.path.exists(lp): os.remove(lp)

rp = os.path.join(C, 'redirects.json')
rd = json.load(open(rp, encoding='utf-8'))
rd[OLD] = ''
open(rp, 'w', encoding='utf-8').write('{\n' + ',\n'.join(f'{json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}' for k, v in rd.items()) + '\n}\n')

php = os.path.join(R, 'vasch-site.php')
p = open(php, encoding='utf-8').read()
p = p.replace("$top = ['', 'elektricien-amersfoort', ", "$top = ['', ")
open(php, 'w', encoding='utf-8').write(p)
print('ok, pagina\'s aangepast:', n)
