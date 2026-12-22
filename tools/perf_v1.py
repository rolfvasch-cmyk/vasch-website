"""22 dec: snelheid. Kleine webp van het witte logo; plugin laadt style.min.css (gemaakt door tools/css_build.py) als die bestaat. Idempotent."""
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); S = os.path.join(R, 'vasch-site')
for f in ['keuken-voorbereiden', 'keuken-check']:
    p = os.path.join(S, 'content', f + '.html'); s = open(p, encoding='utf-8').read()
    t = re.sub(r'<img src="\{\{T\}\}/img/logo-wit\.png"([^>]*?)>', lambda m: '<img src="{{T}}/img/logo-wit-s.webp"' + m.group(1).replace(' loading="lazy"', '') + ' loading="lazy">', s)
    if t != s: open(p, 'w', encoding='utf-8').write(t)
c = os.path.join(S, 'assets', 'style.css'); s = open(c, encoding='utf-8').read()
if 'url(img/logo-wit.png)' in s: open(c, 'w', encoding='utf-8').write(s.replace('url(img/logo-wit.png)', 'url(img/logo-wit-s.webp)'))
p = os.path.join(S, 'vasch-site.php'); s = open(p, encoding='utf-8').read()
old = "    wp_enqueue_style('vasch', $T . '/style.css', [], VASCH_VER);"
new = "    wp_enqueue_style('vasch', $T . (file_exists(__DIR__ . '/assets/style.min.css') ? '/style.min.css' : '/style.css'), [], VASCH_VER);"
if old in s: open(p, 'w', encoding='utf-8').write(s.replace(old, new))
print('ok')
