#!/usr/bin/env python3
"""Exporteert de statische build naar de WordPress-plugin 'vasch-site'.
Draai eerst build.py. Uitvoer: /home/claude/vasch-website/vasch-site/ + vasch-site.zip"""
import re, glob, json, os, shutil, hashlib, zipfile

SRC = os.path.dirname(os.path.abspath(__file__))
REPO = '/home/claude/vasch-website'
OUT = os.path.join(REPO, 'vasch-site')
SITE = 'https://www.vasch.nl'

def slug_of(fn):
    s = fn[:-5]
    return '' if s == 'index' else s

def link(m_slug, rest=''):
    return '{{U}}/' + ('' if m_slug == 'index' else m_slug + '/') + rest

def fix_html(s):
    # absolute site-URL's (canonical, JSON-LD, og)
    s = re.sub(re.escape(SITE) + r'/img/', '{{T}}/img/', s)
    s = re.sub(re.escape(SITE) + r'/([a-z0-9-]+)\.html', lambda m: link(m.group(1)), s)
    s = s.replace(SITE + '/', '{{U}}/').replace(SITE, '{{U}}')
    # relatieve links
    s = re.sub(r'(href|action)="([a-z0-9-]+)\.html([?#][^"]*)?"',
               lambda m: f'{m.group(1)}="{link(m.group(2), m.group(3) or "")}"', s)
    # assets
    s = re.sub(r'(["\'(\s,])img/', r'\1{{T}}/img/', s)
    s = re.sub(r'\{\{T\}\}/(img/[\w/.-]+?)\.jpg', lambda m: '{{T}}/' + m.group(1) + ('.webp' if m.group(1) + '.jpg' in WEBP else '.jpg'), s)
    # formulieren
    s = s.replace('data-endpoint=""', 'data-endpoint="{{REST}}"')
    s = re.sub(r'(<input[^>]*type="file"[^>]*name=")([a-z_]+)(")', r'\1\2[]\3', s)
    s = re.sub(r'(<input[^>]*name=")([a-z_]+)("[^>]*type="file")', r'\1\2[]\3', s)
    return s

def fix_js(s):
    s = re.sub(r'href="([a-z0-9-]+)\.html', lambda m: 'href="\'+(window.VB||\'\')+\'/' + ('' if m.group(1) == 'index' else m.group(1) + '/'), s)
    s = re.sub(r"'([a-z0-9-]+)\.html", lambda m: "(window.VB||'')+'/" + ('' if m.group(1) == 'index' else m.group(1) + '/'), s)
    return s

WEBP = set()

def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT + '/content'); os.makedirs(OUT + '/assets')
    shutil.copytree(SRC + '/fonts', OUT + '/assets/fonts')
    shutil.copytree(SRC + '/img', OUT + '/assets/img')
    # foto's ook als WebP (veel kleiner); verwijzingen in de HTML wijzen daarna naar .webp
    from PIL import Image
    global WEBP
    WEBP = set()
    for jp in glob.glob(OUT + '/assets/img/**/*.jpg', recursive=True):
        rel = os.path.relpath(jp, OUT + '/assets/')
        if os.path.basename(jp) in ('vasch-delen.jpg', 'logo-intro.jpg'): continue
        wp = jp[:-4] + '.webp'
        Image.open(jp).save(wp, 'WEBP', quality=78, method=6)
        if os.path.getsize(wp) < os.path.getsize(jp): WEBP.add(rel); os.remove(jp)
        else: os.remove(wp)
    shutil.copy(SRC + '/style.css', OUT + '/assets/style.css')
    for js in glob.glob(SRC + '/*.js'):
        open(OUT + '/assets/' + os.path.basename(js), 'w').write(fix_js(open(js).read()))

    man = {}
    redirects = {}
    hdr = ftr = None
    for fn in sorted(os.path.basename(f) for f in glob.glob(SRC + '/*.html')):
        s = open(SRC + '/' + fn).read()
        if 'http-equiv="refresh"' in s:
            redirects[slug_of(fn)] = re.search(r'url=([a-z0-9-]+)\.html', s).group(1)
            continue
        sl = slug_of(fn)
        if fn == '404.html':
            mn = s.split('<main id="main">', 1)[1].split('</main>', 1)[0]
            open(OUT + '/content/_404.html', 'w').write(fix_html(mn.strip()) + '\n')
            continue
        title = re.search(r'<title>(.*?)</title>', s, re.S).group(1)
        desc = re.search(r'<meta name="description" content="(.*?)">', s, re.S).group(1)
        ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1)
        extra = re.search(r'application/ld\+json">.*?</script>(.*?)</head>', s, re.S).group(1).strip()
        scripts = re.findall(r'<script src="([a-z0-9-]+\.js)"', extra)
        bodycls = re.search(r'<body class="(.*?)">', s).group(1)
        body = s.split('Naar inhoud</a>', 1)[1]
        h, rest = body.split('<main id="main">', 1)
        mn, f = rest.split('</main>', 1)
        f = f.split('<script src="site.js"', 1)[0]
        hdr = hdr or h; ftr = ftr or f
        man[sl] = {'title': title, 'desc': desc, 'ld': fix_html(ld), 'bodycls': bodycls, 'scripts': scripts}
        open(f'{OUT}/content/{sl or "index"}.html', 'w').write(fix_html(mn.strip()) + '\n')
    open(OUT + '/content/_header.html', 'w').write(fix_html(hdr.strip()) + '\n')
    open(OUT + '/content/_footer.html', 'w').write(fix_html(ftr.strip()) + '\n')
    json.dump(man, open(OUT + '/content/manifest.json', 'w'), ensure_ascii=False, indent=0)
    json.dump(redirects, open(OUT + '/content/redirects.json', 'w'), indent=0)

    ver = hashlib.md5(b''.join(open(p, 'rb').read() for p in sorted(glob.glob(OUT + '/**/*', recursive=True)) if os.path.isfile(p))).hexdigest()[:8]
    import datetime
    php = open(SRC + '/wp/vasch-site.php').read().replace(' * Version: {{VERSION}}', ' * Version: 2.' + datetime.datetime.now().strftime('%Y%m%d.%H%M')).replace('{{VERSION}}', ver)
    open(OUT + '/vasch-site.php', 'w').write(php)

    z = REPO + '/vasch-site.zip'
    if os.path.exists(z):
        os.remove(z)
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(glob.glob(OUT + '/**/*', recursive=True)):
            if os.path.isfile(p):
                zf.write(p, 'vasch-site/' + os.path.relpath(p, OUT))
    leftover = []
    for p in glob.glob(OUT + '/**/*.*', recursive=True):
        if p.endswith(('.html', '.js', '.json')):
            t = open(p).read()
            leftover += [(os.path.basename(p), m) for m in re.findall(r'[\w-]+\.html', t)]
    print('pagina\'s:', len(man), 'versie:', ver, 'zip:', os.path.getsize(z) // 1024, 'KB')
    print('resterende .html-verwijzingen:', sorted(set(leftover))[:20])

if __name__ == '__main__':
    main()
