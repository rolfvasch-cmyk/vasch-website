"""Pakt vasch-site/ opnieuw in als vasch-site.zip, met nieuwe versie en cache-hash.

Sinds 6 dec 2026 is vasch-site/ de bron: de Python-generator in bron/ loopt achter
(kennisbank kb1-kb5, werkwijze, contactblokken, Site Kit-koppeling ontbreken daar).
Pas dus de bestanden in vasch-site/ aan en draai daarna: python3 repack.py
"""
import datetime, glob, hashlib, os, re, zipfile

REPO = os.path.dirname(os.path.abspath(__file__))
import subprocess, sys
subprocess.run([sys.executable, os.path.join(REPO, 'tools', 'lastmod.py')], check=True)  # echte <lastmod> per pagina
OUT = os.path.join(REPO, 'vasch-site')
PHP = os.path.join(OUT, 'vasch-site.php')

files = sorted(p for p in glob.glob(OUT + '/**/*', recursive=True) if os.path.isfile(p) and p != PHP)
ver = hashlib.md5(b''.join(open(p, 'rb').read() for p in files)).hexdigest()[:8]
php = open(PHP).read()
php = re.sub(r"define\('VASCH_VER', '[^']*'\)", f"define('VASCH_VER', '{ver}')", php)
php = re.sub(r' \* Version: [\d.]+', ' * Version: 2.' + datetime.datetime.now().strftime('%Y%m%d.%H%M'), php, count=1)
open(PHP, 'w').write(php)

z = os.path.join(REPO, 'vasch-site.zip')
if os.path.exists(z):
    os.remove(z)
with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
    for p in sorted(glob.glob(OUT + '/**/*', recursive=True)):
        if os.path.isfile(p):
            zf.write(p, 'vasch-site/' + os.path.relpath(p, OUT))
print('versie', ver, 'zip', os.path.getsize(z) // 1024, 'KB')
