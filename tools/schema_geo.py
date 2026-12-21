#!/usr/bin/env python3
"""Bedrijfsschema (Electrician, {{U}}/#org): kaartlink en coördinaten. Idempotent.
Coördinaten alleen invullen als ze uit een betrouwbare bron komen (PDOK Locatieserver)."""
import json, os, sys
F = os.path.join(os.path.dirname(__file__), '..', 'vasch-site', 'content', 'manifest.json')
MAP = 'https://www.google.com/maps/search/?api=1&query=Van+Asch+Elektrotechniek+Bitterkruid+23+3824+ND+Amersfoort'
GEO = (52.200773, 5.386767)  # PDOK Locatieserver: Bitterkruid 23, 3824ND Amersfoort
if len(sys.argv) == 3:
    GEO = (float(sys.argv[1]), float(sys.argv[2]))
m = json.load(open(F))
ld = json.loads(m['']['ld'])
for n in ld['@graph']:
    if n.get('@id') == '{{U}}/#org':
        n['hasMap'] = MAP
        if GEO:
            n['geo'] = {'@type': 'GeoCoordinates', 'latitude': round(GEO[0], 6), 'longitude': round(GEO[1], 6)}
m['']['ld'] = json.dumps(ld, ensure_ascii=False, separators=(',', ':')) if ',"' in m['']['ld'] and ', "' not in m['']['ld'] else json.dumps(ld, ensure_ascii=False)
json.dump(m, open(F, 'w'), ensure_ascii=False, indent=1)
print('ok', 'geo' if GEO else 'alleen hasMap')
