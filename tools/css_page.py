"""Snelheid (22 dec, avond): per pagina een eigen, kleine CSS (assets/pc/<slug>.css).
Strenger dan css_build.py (geen page-* veiligheidsmarge, ongebruikte keyframes eruit), en alleen tegen díe pagina + header/footers + alle JS + PHP.
De plugin laadt assets/pc/<slug>.css als die bestaat, anders style.min.css (WP-berichten, 404, ...).
Draai na css_build.py, vóór repack.py."""
import os, subprocess, glob, json
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); S = os.path.join(R, 'vasch-site')
NODE = os.environ.get('LH', '/tmp/lh/node_modules')
src = os.path.join(S, 'assets', 'style.css'); outd = os.path.join(S, 'assets', 'pc')
os.makedirs(outd, exist_ok=True)
for f in glob.glob(os.path.join(outd, '*.css')): os.remove(f)
man = json.load(open(os.path.join(S, 'content', 'manifest.json'), encoding='utf-8'))
common = [os.path.join(S, 'content', x) for x in ('_header.html', '_header_zk.html', '_footer.html', '_footer_zk.html')] \
    + [os.path.join(S, 'assets', 'site.js')] + glob.glob(os.path.join(S, '*.php')) + glob.glob(os.path.join(S, 'inc', '*.php'))
jobs = []
for p in sorted(glob.glob(os.path.join(S, 'content', '*.html'))):
    slug = os.path.basename(p)[:-5]
    if slug.startswith('_'): continue
    mf = f'/tmp/pc/{slug}.man.txt'
    open(mf, 'w', encoding='utf-8').write(json.dumps(man.get('' if slug == 'index' else slug, {}), ensure_ascii=False))
    scr = [os.path.join(S, 'assets', x) for x in man.get('' if slug == 'index' else slug, {}).get('scripts', [])]
    jobs.append({'slug': slug, 'content': [p, mf] + common + scr})
json.dump({'jobs': jobs, 'css': src, 'out': outd}, open('/tmp/pc/jobs.json', 'w'))
js = r"""
const {PurgeCSS}=require('NODE/purgecss');const csso=require('NODE/csso');const fs=require('fs');
const J=require('/tmp/pc/jobs.json');
const sl={standard:[/^is-/,/^has-/,'in','on','pop','cur','open','set','dis','kk-js','kh-user','admin-bar','sticky'],deep:[/^wp-/,/^vck/,/^ofs?-/,/^oq/],greedy:[/data-/,/aria-/]};
(async()=>{let tot=0;for(const j of J.jobs){
 const r=await new PurgeCSS().purge({content:j.content,css:[J.css],safelist:sl,keyframes:true,fontFace:false,variables:false,defaultExtractor:t=>t.match(/[A-Za-z0-9_-]+/g)||[]});
 const m=csso.minify(r[0].css,{restructure:false}).css.replace(/url\((['"]?)([^'")]*)/g,(w,q,u)=>/^(data:|https?:|\/|#|\.\.\/)/.test(u)?w:'url('+q+'../'+u); fs.writeFileSync(J.out+'/'+j.slug+'.css',m); tot+=m.length;}
 console.log('pagina-css', J.jobs.length, 'gem', Math.round(tot/J.jobs.length));})();
""".replace('NODE', NODE)
subprocess.run(['node', '-e', js], check=True)
