"""Snellere CSS (22 dec): style.css blijft de bron; dit maakt assets/style.min.css = alleen regels die op de site
gebruikt worden (PurgeCSS over alle pagina's, header/footer, plugin-PHP en alle JS) en daarna verkleind (csso zonder herstructureren).
De plugin laadt style.min.css als die er is. Draai na elke CSS-wijziging, vóór repack.py.
Vereist: npm i purgecss@6 lightningcss-cli@1 in /tmp/lh (of pas NODE aan)."""
import os, subprocess, glob, sys, json, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); S = os.path.join(R, 'vasch-site')
NODE = os.environ.get('LH', '/tmp/lh/node_modules/.bin')
src = os.path.join(S, 'assets', 'style.css'); tmp = '/tmp/style.purged.css'; out = os.path.join(S, 'assets', 'style.min.css')
content = glob.glob(os.path.join(S, 'content', '*.html')) + [os.path.join(S, 'content', 'manifest.json')] + glob.glob(os.path.join(S, 'assets', '*.js')) + glob.glob(os.path.join(S, '*.php')) + glob.glob(os.path.join(S, 'inc', '*.php'))
cfg = {'content': content, 'css': [src], 'output': '/tmp', 'safelist': {'standard': [r'/^is-/', r'/^has-/', 'in', 'on', 'pop', 'cur', 'open', 'set', 'dis', 'kk-js', 'kh-user', 'admin-bar', 'sticky'],
       'deep': [r'/^wp-/', r'/^page-/', r'/^vck/', r'/^ofs?-/', r'/^oq/'], 'greedy': [r'/data-/', r'/aria-/']},
       'keyframes': False, 'fontFace': False, 'variables': False}
json.dump(cfg, open('/tmp/purgecss.config.json', 'w'))
js = ("const {PurgeCSS}=require('" + NODE.replace('/.bin', '') + "/purgecss');const c=require('/tmp/purgecss.config.json');"
      "const rx=s=>typeof s==='string'&&s.startsWith('/')?new RegExp(s.slice(1,-1)):s;for(const k of ['standard','deep','greedy'])c.safelist[k]=c.safelist[k].map(rx);"
      "c.defaultExtractor=t=>t.match(/[A-Za-z0-9_-]+/g)||[];"
      "new PurgeCSS().purge(c).then(r=>{require('fs').writeFileSync('" + tmp + "',r[0].css);console.log('purged',r[0].css.length)})")
subprocess.run(['node', '-e', js], check=True)
subprocess.run([os.path.join(NODE, 'csso'), tmp, '--no-restructure', '-o', out], check=True)  # alleen verkleinen, geen regels samenvoegen
print('bron', os.path.getsize(src), '-> min', os.path.getsize(out))
