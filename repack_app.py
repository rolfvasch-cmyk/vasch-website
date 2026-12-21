"""Pakt vasch-app/ in als vasch-app.zip. Verhoog eerst Version en VAPP_VER in vasch-app/vasch-app.php."""
import os, zipfile
R = os.path.dirname(os.path.abspath(__file__))
with zipfile.ZipFile(os.path.join(R, 'vasch-app.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
    for d, _, fs in sorted(os.walk(os.path.join(R, 'vasch-app'))):
        for f in sorted(fs):
            p = os.path.join(d, f)
            z.write(p, os.path.relpath(p, R))
print('vasch-app.zip', os.path.getsize(os.path.join(R, 'vasch-app.zip')) // 1024, 'KB')
