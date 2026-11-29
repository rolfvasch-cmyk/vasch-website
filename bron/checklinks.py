import re,glob,os,collections
pages={f for f in glob.glob('*.html')}
redir={f for f in pages if 'http-equiv="refresh"' in open(f).read()}
bad=collections.Counter()
for f in pages-redir:
    for u in re.findall(r'href="([a-z0-9-]+\.html)',open(f).read()):
        if u not in pages: bad[('ontbreekt',u)]+=1
        elif u in redir: bad[('redirect',u)]+=1
for k,v in sorted(bad.items()): print(k,v)
print('ok' if not bad else '')
